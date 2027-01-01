"""Make script-free HTML replicas of rendered screens and check them against the originals.

    python replica.py MANIFEST OUT_DIR

MANIFEST is JSON:

    {
      "title": "Team invites",
      "notes": "## What you are deciding\n- Which invite dialog to build",
      "group": "session-1",
      "sizes": [[1280, 800], [390, 844]],
      "themes": ["light", "dark"],
      "screens": [
        {"name": "Invite dialog", "url": "http://127.0.0.1:8000/team",
         "note": "What to look at here.",
         "steps": [{"click": "#invite"}, {"wait": "dialog"}]},
        {"name": "Version A", "url": "version-a.html", "label": "Proposal"},
        {"name": "Pebble main", "image": "pebble.png", "size": [144, 168]},
        {"name": "sync output", "ansi": "capture.txt"}
      ]
    }

Only "screens" is required, and each screen needs "name" and one of "url", "image" (a
screenshot) or "ansi" (text from `tmux capture-pane -p -e`). A screen may set its own "sizes"
or "size", "themes", "label" and "note". "notes" and "note" are shown on the page, at the top and
above the screen: a line "## ..." is a heading, "- ..." a bullet and **...** bold; the rest is
text. Screens named "X, before" and "X, after" are shown together, before then after, the light
theme before the dark. A run without "notes" keeps the group's earlier ones. The
top-level "sizes" and "themes" apply to url screens only: terminal text is shown dark unless
its screen sets "themes". Themes are "light" and "dark".
Paths are relative to the manifest. Steps run in order:
click, hover, focus (a selector), fill ([selector, value]), press (a key), wait (a selector or
milliseconds) and eval (JavaScript).

OUT_DIR/index.html shows every screen of every group. Running again with the same group
replaces the screens named and keeps the rest; a screen that fails is taken off the page. The
checks/ folder of a group holds screenshots of the real screens.

If Playwright's own Chromium can't start, the browser at REPLICA_BROWSER is used, or an
installed Chromium or Chrome.

Exit status: 0 when every replica matches, 1 when a screen failed or did not match, 2 when
nothing could run.
"""

from __future__ import annotations

import base64
import contextlib
import hashlib
import html
import json
import mimetypes
import os
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import urldefrag, urljoin, urlsplit
from urllib.request import url2pathname

try:
    from playwright.sync_api import Error as BrowserError
    from playwright.sync_api import sync_playwright
except ImportError:
    BrowserError = Exception
    sync_playwright = None

# A pixel differs when a channel is off by more than CHANNEL. A replica matches when no more
# than MAX_DIFFERENT of all pixels differ, and no TILE x TILE block is more than MAX_TILE
# different, which catches a small missing element on a large screen.
CHANNEL = 4
TILE = 16
MAX_DIFFERENT = 0.001
MAX_TILE = 0.1

DEFAULT_SIZES = [[1280, 800]]
DEFAULT_THEMES = ['light']
TERMINAL_THEMES = ['dark']
THEMES = ('light', 'dark')
STEPS = ('click', 'hover', 'focus', 'fill', 'press', 'wait', 'eval')
CSP = "default-src 'none'; style-src 'unsafe-inline'; img-src data:; font-src data:"
URL_IN_CSS = re.compile(
    r"""url\(\s*(?:"((?:[^"\\]|\\.)*)"|'((?:[^'\\]|\\.)*)'|([^)\s]*))\s*\)"""
)
FONT_FACE = re.compile(r'@font-face\s*{[^}]*}')


class ManifestError(ValueError):
    pass


# Manifest


def slug(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-') or 'screen'


def is_size(value):
    return (
        isinstance(value, list)
        and len(value) == 2
        and all(isinstance(side, int) and side > 0 for side in value)
    )


def check_screen(screen, data):
    """Raise ManifestError unless `screen` and the defaults it takes can be used."""
    if not isinstance(screen, dict):
        raise ManifestError(f'each screen is an object, not {screen!r}')
    name = screen.get('name')
    for source, field in ((data, 'notes'), (screen, 'note')):
        if not isinstance(source.get(field, ''), str):
            raise ManifestError(f'"{field}" is text')
    kinds = [kind for kind in ('url', 'image', 'ansi') if kind in screen]
    if not isinstance(name, str) or not name or len(kinds) != 1:
        raise ManifestError(
            f'each screen needs "name" and one of url, image or ansi: {screen}'
        )
    if not isinstance(screen[kinds[0]], str):
        raise ManifestError(f'{name}: {kinds[0]} is a path or address')
    for step in screen.get('steps', []):
        if not isinstance(step, dict) or len(step) != 1 or next(iter(step)) not in STEPS:
            raise ManifestError(f'{name}: unknown step {step}')
        ((action, value),) = step.items()
        if action == 'fill':
            valid = isinstance(value, list) and len(value) == 2
        else:
            valid = isinstance(value, str) or (
                action == 'wait' and isinstance(value, (int, float))
            )
        if not valid:
            raise ManifestError(f'{name}: bad value in step {step}')
    for source in (screen, data):
        sizes = source.get('sizes', [])
        if not isinstance(sizes, list) or not all(map(is_size, sizes)):
            raise ManifestError(f'{name}: "sizes" is a list of [width, height]')
        themes = source.get('themes', [])
        if not isinstance(themes, list) or not all(theme in THEMES for theme in themes):
            raise ManifestError(f'{name}: "themes" is a list of light and dark')
    if 'size' in screen and not is_size(screen['size']):
        raise ManifestError(f'{name}: "size" is [width, height]')
    return name, kinds[0]


def load_manifest(path):
    """Return the title, the group, one shot per screen, size and theme, and the notes."""
    path = Path(path).resolve()
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as error:
        raise ManifestError(f"can't read {path}: {error}") from error
    if not isinstance(data, dict) or not data.get('screens'):
        raise ManifestError('the manifest needs a "screens" list')

    shots = []
    seen = set()
    for screen in data['screens']:
        name, kind = check_screen(screen, data)
        source = screen[kind]
        if kind != 'url' or '://' not in source:
            file = path.parent / source
            if not file.is_file():
                raise ManifestError(f'{name}: no such file {file}')
            source = file.as_uri() if kind == 'url' else str(file)

        sizes = [screen['size']] if 'size' in screen else screen.get('sizes')
        themes = screen.get('themes')
        if kind == 'url':
            sizes = sizes or data.get('sizes') or DEFAULT_SIZES
            themes = themes or data.get('themes') or DEFAULT_THEMES
        else:
            sizes = sizes or [None]
            themes = themes or ([None] if kind == 'image' else TERMINAL_THEMES)

        for size in sizes:
            for theme in themes:
                key = ' '.join(
                    [name, 'x'.join(map(str, size)) if size else '', theme or '']
                ).strip()
                if key in seen:
                    raise ManifestError(f'two screens are called {key}')
                seen.add(key)
                file_slug = slug(key)
                # Letters a slug drops can be all that tells two names apart.
                if len(file_slug) > 80 or slug(name) == 'screen' or not name.isascii():
                    file_slug = (
                        f'{file_slug[:60]}-{hashlib.sha1(key.encode()).hexdigest()[:8]}'
                    )
                shots.append(
                    {
                        'key': key,
                        'slug': file_slug,
                        'name': name,
                        'kind': kind,
                        'source': source,
                        'size': size,
                        'theme': theme,
                        'label': screen.get('label'),
                        'note': screen.get('note'),
                        'steps': screen.get('steps', []),
                    }
                )
    if len({shot['slug'] for shot in shots}) != len(shots):
        raise ManifestError('two screen names differ only in punctuation or case')
    title = data.get('title') or path.stem
    return title, slug(data.get('group') or 'screens'), shots, data.get('notes')


# Terminal output

PALETTE = [
    "#000000", "#cd3131", "#0dbc79", "#e5e510", "#2472c8", "#bc3fbc", "#11a8cd", "#e5e5e5",
    "#666666", "#f14c4c", "#23d18b", "#f5f543", "#3b8eea", "#d670d6", "#29b8db", "#ffffff",
]  # fmt: skip
ESCAPE = re.compile(
    r'\x1b(?:\[([0-?]*)[ -/]*([@-~])|\][^\x07\x1b]*(?:\x07|\x1b\\)|[@-_()].?)'
)
COLORS = {'light': ('#1f1f1f', '#ffffff'), 'dark': ('#d4d4d4', '#1e1e1e')}


def _color_256(index):
    if index < 16:
        return PALETTE[index]
    if index < 232:
        levels = [0, 95, 135, 175, 215, 255]
        index -= 16
        return f'#{levels[index // 36]:02x}{levels[index // 6 % 6]:02x}{levels[index % 6]:02x}'
    gray = 8 + (index - 232) * 10
    return f'#{gray:02x}{gray:02x}{gray:02x}'


def _sgr_codes(parameters):
    """Flatten the colon forms, such as 4:3 for a curly underline, into plain codes."""
    codes = []
    for part in parameters.split(';'):
        head, *rest = [int(code) if code.isdigit() else 0 for code in part.split(':')]
        if not rest:
            codes.append(head)
        elif head == 4:
            codes.append(4 if rest[0] else 24)
        elif head in (38, 48):
            codes += [head, 2, *rest[-3:]] if rest[0] == 2 else [head, *rest]
    return codes


def _apply_sgr(state, parameters):
    codes = _sgr_codes(parameters)
    flags = {1: 'bold', 2: 'dim', 3: 'italic', 4: 'underline', 7: 'reverse', 9: 'strike'}
    offs = {
        22: ('bold', 'dim'),
        23: ('italic',),
        24: ('underline',),
        27: ('reverse',),
        29: ('strike',),
    }
    while codes:
        code = codes.pop(0)
        if code == 0:
            state.clear()
        elif code in flags:
            state[flags[code]] = True
        elif code in offs:
            for flag in offs[code]:
                state.pop(flag, None)
        elif 30 <= code <= 37 or 90 <= code <= 97:
            state['fg'] = PALETTE[code - 30 if code < 90 else code - 82]
        elif 40 <= code <= 47 or 100 <= code <= 107:
            state['bg'] = PALETTE[code - 40 if code < 100 else code - 92]
        elif code in (39, 49):
            state.pop('fg' if code == 39 else 'bg', None)
        elif code in (38, 48, 58) and codes:
            mode = codes.pop(0)
            color = None
            if mode == 5 and codes:
                color = _color_256(codes.pop(0) % 256)
            elif mode == 2 and len(codes) >= 3:
                color = '#' + ''.join(f'{codes.pop(0) % 256:02x}' for _ in range(3))
            # 58 colors the underline, which isn't shown, but its numbers have to be used up.
            if color and code != 58:
                state['fg' if code == 38 else 'bg'] = color


def _span(text, state, theme):
    foreground, background = COLORS[theme]
    fg, bg = state.get('fg'), state.get('bg')
    if state.get('reverse'):
        fg, bg = bg or background, fg or foreground
    css = [
        fg and f'color:{fg}',
        bg and f'background:{bg}',
        state.get('bold') and 'font-weight:bold',
        state.get('dim') and 'opacity:.6',
        state.get('italic') and 'font-style:italic',
    ]
    lines = [
        name
        for flag, name in (('underline', 'underline'), ('strike', 'line-through'))
        if state.get(flag)
    ]
    if lines:
        css.append('text-decoration:' + ' '.join(lines))
    style = ';'.join(filter(None, css))
    text = html.escape(text)
    return f'<span style="{style}">{text}</span>' if style else text


def ansi_to_html(text, theme='dark'):
    """Turn terminal text with color codes into a self-contained HTML page."""
    state, parts, position = {}, [], 0
    for match in ESCAPE.finditer(text):
        if match.start() > position:
            parts.append(_span(text[position : match.start()], state, theme))
        if match.group(2) == 'm':
            _apply_sgr(state, match.group(1) or '0')
        position = match.end()
    if position < len(text):
        parts.append(_span(text[position:], state, theme))
    foreground, background = COLORS[theme]
    return (
        f'<!doctype html><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="{CSP}">'
        f'<style>body{{margin:0;background:{background};color:{foreground}}}'
        "pre{margin:0;padding:12px;font:14px/18px 'DejaVu Sans Mono',Menlo,Consolas,monospace}</style>"
        f'<pre>\n{"".join(parts)}</pre>'
    )


def terminal_size(text):
    lines = ESCAPE.sub('', text).rstrip('\n').split('\n')
    return [max(320, round(max(map(len, lines)) * 8.5) + 32), len(lines) * 18 + 32]


# Freezing a rendered page

SETTLE_JS = """async () => {
  for (const animation of document.getAnimations()) {
    try { animation.finish(); } catch { animation.cancel(); }
  }
  await document.fonts.ready;
  // The replica runs no scripts, which loads every lazy image, so the page has to as well.
  for (const image of document.images) image.loading = 'eager';
  // An image that never arrives mustn't stop the run.
  const images = Promise.all([...document.images].map((image) => image.decode().catch(() => {})));
  await Promise.race([images, new Promise((done) => setTimeout(done, 3000))]);
}"""

FREEZE_JS = r"""() => {
  const HTML = 'http://www.w3.org/1999/xhtml';
  const SKIP = new Set(['script', 'style', 'link', 'meta', 'template', 'noscript', 'base', 'title',
    'head', 'source', 'track']);
  const DROP = new Set(['class', 'style', 'srcset', 'sizes', 'autofocus', 'contenteditable', 'nonce',
    'integrity', 'action', 'formaction', 'ping', 'popover']);
  // These keep their computed value ('auto', '50%', a line height of 1.45), not the pixels it
  // came to, so that layout, rounding and margin collapsing work as they did on the page.
  const SIZING = /^(width|height|min-|max-|inline-size|block-size|line-height|margin|padding|top$|right$|bottom$|left$|inset)/;
  const OMIT = /^(--|animation|transition|scroll-snap|scroll-behavior)/;
  const MARKER = /^(color|content|direction|font|letter-spacing|text-shadow|unicode-bidi|white-space)/;
  // Restating a native control's own border or background switches off its native look.
  const CONTROL = ['button', 'input', 'meter', 'progress', 'select', 'textarea'];
  const APPEARANCE = /^(border-(?!collapse|spacing)|background-)/;

  // A page that follows the viewer's theme is pinned to the theme it was captured in.
  const theme = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  const pinned = (scheme) => (/light/.test(scheme) && /dark/.test(scheme) ? theme : scheme);

  const out = document.implementation.createHTMLDocument('');
  const classes = new Map(), rules = [], urls = [], scrolled = [], layered = [], shadows = [];
  // What can't be copied is pictured: the pixels on screen in its box, laid over the replica.
  const pictured = [];
  const BLANK = 'data:image/gif;base64,R0lGODlhAQABAAAAACwAAAAAAQABAAA=';
  // A focused date or time field highlights one of its own parts, which only a picture shows.
  const PARTED = ['date', 'datetime-local', 'month', 'time', 'week'];

  const placeholder = (url) => 'replica-url:' + (urls.push(url) - 1);

  function picture(element) {
    const box = element.getBoundingClientRect();
    if (!box.width || !box.height) return;
    const left = Math.floor(box.left), top = Math.floor(box.top);
    pictured.push([left, top, Math.ceil(box.right) - left, Math.ceil(box.bottom) - top]);
  }

  // The control as the browser draws it unstyled: page styles don't reach into a shadow tree.
  function isUnstyled(element, resolved) {
    const host = document.body.appendChild(document.createElement('div'));
    host.style.colorScheme = resolved.colorScheme;
    const control = document.createElement(element.localName);
    if (element.localName === 'input') control.type = element.type;
    control.disabled = element.disabled;
    host.attachShadow({ mode: 'open' }).append(control);
    const plain = getComputedStyle(control);
    const same = [...resolved].every((property) => !APPEARANCE.test(property) ||
      resolved.getPropertyValue(property) === plain.getPropertyValue(property));
    host.remove();
    return same;
  }

  // A pseudo-element has no computedStyleMap. While it isn't drawn, though, its sizes read as
  // computed values and not as rounded pixels.
  const hider = new CSSStyleSheet();
  hider.replaceSync('[data-replica-hidden="::before"]::before, [data-replica-hidden="::after"]::after ' +
    '{ display: none !important }');

  function sizesWhileHidden(element, pseudo) {
    const root = element.getRootNode(), sheets = root.adoptedStyleSheets;
    root.adoptedStyleSheets = [...sheets, hider];
    element.setAttribute('data-replica-hidden', pseudo);
    const style = getComputedStyle(element, pseudo);
    const sizes = new Map([...style].filter((property) => SIZING.test(property))
      .map((property) => [property, style.getPropertyValue(property)]));
    element.removeAttribute('data-replica-hidden');
    root.adoptedStyleSheets = sheets;
    return sizes;
  }

  // Layout works in 64ths of a pixel, and resolved values are cut to a few decimals.
  const exact = (value) => value.replace(/([\d.]+)px/g, (all, number) => Math.round(number * 64) / 64 + 'px');
  const OPPOSITE = { top: 'bottom', left: 'right' };

  function declarations(element, pseudo) {
    const resolved = getComputedStyle(element, pseudo);
    const computed = pseudo === '::before' || pseudo === '::after' ? sizesWhileHidden(element, pseudo)
      : pseudo ? null : element.computedStyleMap();
    const native = !pseudo && CONTROL.includes(element.localName) && isUnstyled(element, resolved);
    let text = '';
    for (const property of resolved) {
      if (OMIT.test(property) || (native && APPEARANCE.test(property))) continue;
      if (pseudo === '::marker' && !MARKER.test(property)) continue;
      let value = resolved.getPropertyValue(property);
      // An automatic minimum is only reported as such while the box is drawn, so that one stands.
      if (computed && SIZING.test(property) && !(property.startsWith('min-') && value === 'auto')) {
        value = String(computed.get(property) ?? value);
      }
      // Grid tracks only read as the pixels they came to.
      if (property === 'grid-template-columns' || property === 'grid-template-rows') value = exact(value);
      // A positioned box with neither side set sits where it would have flowed. Its display is
      // reported as blockified, which would flow elsewhere, so give the place it came to.
      if (computed && OPPOSITE[property] && ['absolute', 'fixed'].includes(resolved.position) &&
          value === 'auto' && String(computed.get(OPPOSITE[property])) === 'auto') {
        value = exact(resolved.getPropertyValue(property));
      }
      // A line height in fractions of a pixel came from a ratio. A pseudo-element only reports
      // the pixels, so give the ratio back.
      if (pseudo && property === 'line-height' && value.endsWith('px') && !Number.isInteger(parseFloat(value))) {
        value = String(Math.round((parseFloat(value) / parseFloat(resolved.fontSize)) * 1000) / 1000);
      }
      if (property === 'color-scheme') value = pinned(value);
      text += property + ':' + value + ';';
    }
    return text;
  }

  function classFor(element) {
    const blocks = [['', declarations(element)]];
    for (const pseudo of ['::before', '::after']) {
      const content = getComputedStyle(element, pseudo).content;
      if (content && content !== 'none' && content !== 'normal') blocks.push([pseudo, declarations(element, pseudo)]);
    }
    if (getComputedStyle(element).display === 'list-item') blocks.push(['::marker', declarations(element, '::marker')]);
    if (element.getAttribute('placeholder') !== null) blocks.push(['::placeholder', declarations(element, '::placeholder')]);
    const key = JSON.stringify(blocks);
    if (!classes.has(key)) {
      const name = 'r' + classes.size;
      classes.set(key, name);
      for (const [pseudo, text] of blocks) rules.push('.' + name + pseudo + '{' + text + '}');
    }
    return classes.get(key);
  }

  function copyAttributes(from, to, keepStyle) {
    for (const attribute of from.attributes) {
      const name = attribute.name.toLowerCase();
      if (name.startsWith('on') || (!keepStyle && DROP.has(name))) continue;
      if (name === 'href' && (from.localName === 'a' || from.localName === 'area')) continue;
      try { to.setAttributeNS(attribute.namespaceURI, attribute.name, attribute.value); } catch {}
    }
  }

  function childrenOf(element) {
    if (element.shadowRoot) { shadows.push(element.shadowRoot); return element.shadowRoot.childNodes; }
    if (element.localName === 'slot' && element.assignedNodes().length) return element.assignedNodes();
    return element.childNodes;
  }

  function walk(node, referenced) {
    if (node.nodeType === Node.TEXT_NODE) return out.createTextNode(node.data);
    if (node.nodeType !== Node.ELEMENT_NODE) return null;
    const name = node.localName, isHtml = node.namespaceURI === HTML;
    if (SKIP.has(name)) return null;
    const style = getComputedStyle(node);
    if (isHtml && style.display === 'none' && name !== 'option') return null;

    const raster = ['iframe', 'video', 'object', 'embed'].includes(name);
    let pixels = null;
    if (name === 'canvas') { try { pixels = node.toDataURL(); } catch {} }
    const isLayered = isHtml && (node.matches(':modal') || node.matches(':popover-open'));
    let tag = name;
    if (raster || name === 'canvas') tag = 'img';
    else if (isLayered && name === 'dialog') tag = 'div';
    const copy = out.createElementNS(node.namespaceURI, tag);
    const inReference = referenced || name === 'defs' || name === 'symbol';
    copyAttributes(node, copy, inReference);
    if (isLayered) copy.removeAttribute('open');

    if (inReference) {
      // <use> styles these, so only gradient colors are fixed here.
      if (name === 'stop') copy.setAttribute('style', 'stop-color:' + style.stopColor + ';stop-opacity:' + style.stopOpacity);
    } else {
      copy.setAttribute('class', classFor(node));
    }

    if (raster || (name === 'canvas' && !pixels)) {
      picture(node);
      const box = node.getBoundingClientRect();
      copy.setAttribute('src', BLANK);
      copy.setAttribute('style', 'box-sizing:border-box;visibility:hidden;width:' + box.width + 'px;height:' + box.height + 'px');
      return copy;
    }
    if (pixels) { copy.setAttribute('src', pixels); return copy; }
    // Listed before its children, so that a layer lies below the layers inside it.
    if (isLayered) layered.push([node, copy]);

    if (name === 'img') copy.setAttribute('src', placeholder(node.currentSrc || node.src));
    // The size of an image chosen from a set doesn't follow from the one file that is copied.
    if (name === 'img' && node.naturalWidth && (node.srcset || node.parentElement?.localName === 'picture')) {
      copy.setAttribute('style', 'width:' + style.width + ';height:' + style.height);
    }
    // A symbol kept in another file can't be referred to from the replica.
    if (name === 'use' && node.ownerSVGElement && !node.href.baseVal.startsWith('#')) {
      copy.removeAttribute('href');
      copy.removeAttributeNS('http://www.w3.org/1999/xlink', 'href');
      picture(node.ownerSVGElement);
    }
    if (name === 'image' && node.href) copy.setAttribute('href', placeholder(new URL(node.href.baseVal, document.baseURI).href));
    if (name === 'input') {
      if (node.type === 'checkbox' || node.type === 'radio') copy.toggleAttribute('checked', node.checked);
      else if (node.type === 'image') copy.setAttribute('src', placeholder(node.src));
      else if (node.type !== 'file') copy.setAttribute('value', node.type === 'password' ? 'x'.repeat(node.value.length) : node.value);
    }
    if (name === 'option') copy.toggleAttribute('selected', node.selected);
    if (name === 'input' && PARTED.includes(node.type) && node.getRootNode().activeElement === node) picture(node);
    if (name === 'textarea') {
      copy.textContent = (node.value.startsWith('\n') ? '\n' : '') + node.value;
    } else {
      for (const child of childrenOf(node)) {
        const cloned = walk(child, inReference);
        if (cloned) copy.appendChild(cloned);
      }
      // The parser drops a newline that directly follows <pre>.
      if (name === 'pre' && copy.firstChild?.nodeType === Node.TEXT_NODE && copy.firstChild.data.startsWith('\n')) {
        copy.firstChild.data = '\n' + copy.firstChild.data;
      }
    }

    if (node !== document.documentElement && node !== document.body && (node.scrollTop || node.scrollLeft)) {
      // A text area can't hold the marker that scrolls a container back.
      if (name === 'textarea') picture(node);
      else scrolled.push([copy, node.scrollLeft, node.scrollTop, style.position === 'static']);
    }
    return isLayered ? null : copy;
  }

  const root = walk(document.documentElement, false);
  const body = root.querySelector('body') || root.appendChild(out.createElement('body'));

  // Dialogs and popovers in the top layer become fixed boxes over their backdrops.
  layered.forEach(([node, copy], index) => {
    const box = node.getBoundingClientRect();
    const backdrop = out.createElement('div');
    backdrop.setAttribute('style', declarations(node, '::backdrop') +
      'display:block;position:fixed;top:0;right:0;bottom:0;left:0;width:auto;height:auto;' +
      'inline-size:auto;block-size:auto;z-index:' + (2147483000 + index * 2));
    copy.setAttribute('style', 'position:fixed;box-sizing:border-box;margin:0;right:auto;bottom:auto;' +
      'left:' + box.left + 'px;top:' + box.top + 'px;width:' + box.width + 'px;height:' + box.height + 'px;' +
      'min-width:0;min-height:0;max-width:none;max-height:none;transform:none;translate:none;scale:none;' +
      'z-index:' + (2147483001 + index * 2));
    body.append(backdrop, copy);
  });

  // What is added to the body is placed from the body when the body is positioned.
  const positioned = getComputedStyle(document.body).position !== 'static';
  const bodyBox = document.body.getBoundingClientRect();
  const originX = positioned ? bodyBox.left + scrollX + document.body.clientLeft : 0;
  const originY = positioned ? bodyBox.top + scrollY + document.body.clientTop : 0;

  pictured.forEach(([left, top], index) => {
    const image = body.appendChild(out.createElement('img'));
    image.setAttribute('src', 'replica-raster:' + index);
    image.setAttribute('style', 'position:absolute;margin:0;z-index:2147483647;left:' +
      (Math.max(left, 0) + scrollX - originX) + 'px;top:' + (Math.max(top, 0) + scrollY - originY) + 'px');
  });

  // Without scripts, a snap point is what puts a scrolled container back where it was.
  function restoreScroll(container, holder, left, top, needsPosition) {
    container.setAttribute('style', (container.getAttribute('style') || '') +
      ';scroll-snap-type:both mandatory;scroll-padding:0' + (needsPosition ? ';position:relative' : ''));
    const mark = out.createElement('div');
    mark.setAttribute('style', 'position:absolute;margin:0;width:1px;height:1px;scroll-snap-align:start;' +
      'left:' + left + 'px;top:' + top + 'px');
    holder.appendChild(mark);
  }
  for (const [copy, left, top, isStatic] of scrolled) restoreScroll(copy, copy, left, top, isStatic);
  if (scrollX || scrollY) restoreScroll(root, body, scrollX - originX, scrollY - originY, false);

  const faces = [], blocked = [];
  function collect(list, base) {
    for (const rule of list) {
      if (rule instanceof CSSFontFaceRule) faces.push({ css: rule.cssText, base });
      else if (rule instanceof CSSImportRule) read(rule.styleSheet, base);
      else if (rule.cssRules) collect(rule.cssRules, base);
    }
  }
  function read(sheet, base) {
    if (!sheet) return;
    try { collect(sheet.cssRules, sheet.href || base); } catch { if (sheet.href) blocked.push(sheet.href); }
  }
  for (const scope of [document, ...shadows]) {
    for (const sheet of [...scope.styleSheets, ...scope.adoptedStyleSheets]) read(sheet, document.baseURI);
  }

  const head = out.createElement('head');
  head.appendChild(out.createElement('meta')).setAttribute('charset', 'utf-8');
  for (const meta of document.querySelectorAll('meta[name=viewport], meta[name=color-scheme]')) {
    const copy = head.appendChild(out.importNode(meta));
    if (meta.name === 'color-scheme') copy.content = pinned(meta.content);
  }
  head.appendChild(out.createElement('title')).textContent = document.title;
  head.appendChild(out.createElement('style')).textContent = 'replica-css';
  root.insertBefore(head, root.firstChild);

  return {
    doctype: document.doctype ? '<!doctype html>' : '',
    html: root.outerHTML,
    css: rules.join('\n'),
    faces, blocked, urls, pictured,
    scrolled: Boolean(scrollX || scrollY),
  };
}"""


def inline_css_urls(css, base, fetch):
    """Replace every url() in `css` with the data it points to. `fetch` returns a data URI."""

    def replace(match):
        url = next((group for group in match.groups() if group is not None), '')
        if not url or url.startswith(('data:', '#')):
            return match.group(0)
        return f'url("{fetch(urljoin(base, url))}")'

    return URL_IN_CSS.sub(replace, css)


def data_uri(body, content_type):
    return f'data:{content_type};base64,{base64.b64encode(body).decode()}'


def assemble(frozen, page_url, fetch, rasters):
    """Put the pieces from the page together into one self-contained document."""
    page = urldefrag(page_url).url

    def fetch_or_reference(url):
        address, fragment = urldefrag(url)
        return f'#{fragment}' if fragment and address == page else fetch(url)

    faces = [
        inline_css_urls(face['css'], face['base'], fetch_or_reference)
        for face in frozen['faces']
    ]
    css = '\n'.join(
        faces + [inline_css_urls(frozen['css'], page_url, fetch_or_reference)]
    )
    document = frozen['html']
    document = re.sub(
        r'replica-url:(\d+)', lambda m: fetch(frozen['urls'][int(m[1])]), document
    )
    # A part that couldn't be pictured is left out: an empty image shows as a broken one.
    document = re.sub(
        r'<img src="replica-raster:(\d+)"[^>]*>',
        lambda m: '' if rasters[int(m[1])] == 'data:,' else m[0],
        document,
    )
    document = re.sub(r'replica-raster:(\d+)', lambda m: rasters[int(m[1])], document)
    document = document.replace(
        '<meta charset="utf-8">',
        f'<meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="{CSP}">',
        1,
    )
    document = document.replace(
        '<style>replica-css</style>',
        '<style>' + css.replace('</', '<\\/') + '</style>',
        1,
    )
    return frozen['doctype'] + document


# Browser work


def launch(playwright):
    try:
        return playwright.chromium.launch()
    except BrowserError as error:
        installed = [
            shutil.which(name)
            for name in ('chromium', 'chromium-browser', 'google-chrome')
        ]
        executable = next(
            filter(None, [os.environ.get('REPLICA_BROWSER'), *installed]), None
        )
        if executable is None:
            raise error
        return playwright.chromium.launch(executable_path=executable)


def run_step(page, step):
    (action, value), *_ = step.items()
    if action == 'fill':
        page.fill(*value)
    elif action == 'press':
        page.keyboard.press(value)
    elif action == 'wait' and isinstance(value, (int, float)):
        page.wait_for_timeout(value)
    elif action == 'wait':
        page.wait_for_selector(value)
    elif action == 'eval':
        page.evaluate(value)
    else:
        getattr(page, action)(value)


def settle(page):
    # A page that polls never goes idle.
    with contextlib.suppress(BrowserError):
        page.wait_for_load_state('networkidle', timeout=3000)
    page.evaluate(SETTLE_JS)


def fetcher(context, page, missing):
    cache = {}

    def fetch(url):
        if url.startswith('data:'):
            return url
        if url not in cache:
            try:
                address = urldefrag(url).url
                if address.startswith('file:') and page.url.startswith('file:'):
                    file = Path(url2pathname(urlsplit(address).path))
                    cache[url] = data_uri(
                        file.read_bytes(),
                        mimetypes.guess_type(file.name)[0] or 'application/octet-stream',
                    )
                elif address.startswith('blob:'):
                    cache[url] = page.evaluate(
                        """async (url) => { const blob = await (await fetch(url)).blob();
                        return await new Promise((done) => { const reader = new FileReader();
                        reader.onload = () => done(reader.result); reader.readAsDataURL(blob); }); }""",
                        url,
                    )
                else:
                    response = context.request.get(address)
                    if not response.ok:
                        raise OSError(response.status)
                    cache[url] = data_uri(
                        response.body(),
                        response.headers.get('content-type', '').split(';')[0],
                    )
            except (OSError, BrowserError):
                missing.append(url)
                cache[url] = 'data:,'
        return cache[url]

    return fetch


def picture_box(page, box, full_page):
    """Picture the part of the screen in `box`, taking the screenshot as `capture` does."""
    left, top, width, height = box
    clip = {
        'x': max(left, 0),
        'y': max(top, 0),
        'width': width + min(left, 0),
        'height': height + min(top, 0),
    }
    try:
        return data_uri(page.screenshot(clip=clip, full_page=full_page), 'image/png')
    except BrowserError:
        return 'data:,'  # The box is off the screen.


def freeze(context, page, requested):
    """Return the replica of what `page` shows now and what could not be copied."""
    missing = []
    fetch = fetcher(context, page, missing)
    frozen = page.evaluate(FREEZE_JS)
    for href in frozen['blocked']:
        uri = fetch(href)
        if uri == 'data:,':
            continue
        text = base64.b64decode(uri.split(',', 1)[1]).decode('utf-8', errors='replace')
        frozen['faces'] += [
            {'css': face, 'base': href} for face in FONT_FACE.findall(text)
        ]

    def used(face):
        urls = [
            urljoin(face['base'], next(g for g in m.groups() if g is not None))
            for m in URL_IN_CSS.finditer(face['css'])
        ]
        remote = [url for url in urls if url.startswith('http')]
        return not remote or any(url in requested for url in remote)

    frozen['faces'] = [face for face in frozen['faces'] if used(face)]
    rasters = [
        picture_box(page, box, not frozen['scrolled']) for box in frozen['pictured']
    ]
    if 'data:,' in rasters:
        missing.append('a part of the screen that is scrolled out of view')
    return assemble(frozen, page.url, fetch, rasters), missing


COMPARE_JS = """async ([first, second, channel, size]) => {
  const load = async (source) => createImageBitmap(await (await fetch(source)).blob());
  const [a, b] = [await load(first), await load(second)];
  const width = Math.max(a.width, b.width), height = Math.max(a.height, b.height);
  const pixels = (image) => {
    const context = new OffscreenCanvas(width, height).getContext('2d');
    context.drawImage(image, 0, 0);
    return context.getImageData(0, 0, width, height);
  };
  const left = pixels(a).data, right = pixels(b).data;
  const tiles = new Map(), mask = new OffscreenCanvas(width, height), draw = mask.getContext('2d');
  draw.drawImage(a, 0, 0);
  draw.fillStyle = 'rgba(255,255,255,.7)';
  draw.fillRect(0, 0, width, height);
  draw.fillStyle = 'red';
  let different = 0;
  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      const i = (y * width + x) * 4;
      if ([0, 1, 2, 3].every((c) => Math.abs(left[i + c] - right[i + c]) <= channel)) continue;
      different++;
      draw.fillRect(x, y, 1, 1);
      const tile = Math.floor(x / size) + ',' + Math.floor(y / size);
      tiles.set(tile, (tiles.get(tile) || 0) + 1);
    }
  }
  const png = await mask.convertToBlob();
  const diff = await new Promise((done) => {
    const reader = new FileReader();
    reader.onload = () => done(reader.result);
    reader.readAsDataURL(png);
  });
  return {
    different: different / (width * height),
    tile: Math.max(0, ...tiles.values()) / (size * size),
    sizes: [[a.width, a.height], [b.width, b.height]],
    diff,
  };
}"""


def compare(page, first, second):
    result = page.evaluate(
        COMPARE_JS,
        [data_uri(first, 'image/png'), data_uri(second, 'image/png'), CHANNEL, TILE],
    )
    sizes = result.pop('sizes')
    result['matches'] = (
        sizes[0] == sizes[1]
        and result['different'] <= MAX_DIFFERENT
        and result['tile'] <= MAX_TILE
    )
    return result


def capture(browser, shot, folder):
    """Render one url shot, write its replica and check it. Return the index entry."""
    width, height = shot['size']
    options = {
        'viewport': {'width': width, 'height': height},
        'color_scheme': shot['theme'],
    }
    checks = folder / 'checks'
    checks.mkdir(exist_ok=True)
    app = checks / f'{shot["slug"]}-app.png'
    copy = folder / f'{shot["slug"]}.html'

    context = browser.new_context(**options)
    # The replica is opened under the other theme: it has to look the same for any viewer.
    other = 'light' if shot['theme'] == 'dark' else 'dark'
    frozen_context = browser.new_context(
        java_script_enabled=False, **options | {'color_scheme': other}
    )
    try:
        page = context.new_page()
        page.set_default_timeout(10000)
        requested = set()
        page.on('request', lambda request: requested.add(request.url))
        page.goto(shot['source'])
        for step in shot['steps']:
            run_step(page, step)
        settle(page)
        scrolled = page.evaluate('Boolean(scrollX || scrollY)')
        app.write_bytes(page.screenshot(full_page=not scrolled))
        document, missing = freeze(context, page, requested)
        copy.write_text(document, encoding='utf-8')

        view = frozen_context.new_page()
        view.goto(copy.as_uri())
        view.wait_for_timeout(200)
        copied = view.screenshot(full_page=not scrolled)
        (checks / f'{shot["slug"]}-replica.png').write_bytes(copied)
        blank = context.new_page()
        result = compare(blank, app.read_bytes(), copied)
    finally:
        context.close()
        frozen_context.close()

    entry = {'different': result['different'], 'missing': missing, 'app': str(app)}
    difference = checks / f'{shot["slug"]}-diff.png'
    difference.unlink(missing_ok=True)
    if result['matches']:
        entry |= {'file': copy.name, 'label': shot['label'] or 'Replica', 'ok': True}
    else:
        difference.write_bytes(base64.b64decode(result['diff'].split(',', 1)[1]))
        fallback = folder / f'{shot["slug"]}.png'
        shutil.copyfile(app, fallback)
        unmatched = "Screenshot: the replica didn't match"
        entry |= {
            'file': fallback.name,
            # The screen's own label says what it is, such as a proposal, so it stays.
            'label': f'{shot["label"]} · {unmatched}' if shot['label'] else unmatched,
            'ok': False,
            'diff': str(difference),
        }
    return entry


def place(shot, folder):
    """Copy a screenshot or turn terminal text into a page. Return the index entry."""
    source = Path(shot['source'])
    if shot['kind'] == 'image':
        target = folder / f'{shot["slug"]}{source.suffix.lower()}'
        shutil.copyfile(source, target)
        return {'file': target.name, 'label': shot['label'] or 'Screenshot', 'ok': True}
    text = source.read_text(encoding='utf-8', errors='replace')
    target = folder / f'{shot["slug"]}.html'
    target.write_text(ansi_to_html(text, shot['theme']), encoding='utf-8')
    return {
        'file': target.name,
        'label': shot['label'] or 'Terminal output',
        'ok': True,
        'size': shot['size'] or terminal_size(text),
    }


# Index


def save_entries(folder, title, entries, failed=(), notes=None):
    """Add `entries` to the group in `folder`, replacing those with the same key.

    The keys in `failed` are removed, so that an older picture isn't shown as current.
    """
    record = folder / 'entries.json'
    data = json.loads(record.read_text(encoding='utf-8')) if record.is_file() else {}
    known = data.get('entries', [])
    if notes is None:
        notes = data.get('notes')
    merged = {entry['key']: entry for entry in known if entry['key'] not in failed}
    merged.update({entry['key']: entry for entry in entries})
    record.write_text(
        json.dumps(
            {'title': title, 'notes': notes, 'entries': list(merged.values())}, indent=1
        ),
        encoding='utf-8',
    )


def prose(text):
    """Headings, bullets, bold and paragraphs from `text`, with all its markup escaped."""
    blocks, bullets = [], []

    def close():
        if bullets:
            blocks.append(f'<ul>{"".join(bullets)}</ul>')
            bullets.clear()

    for line in (text or '').splitlines():
        line = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', html.escape(line.strip()))
        if line.startswith('- '):
            bullets.append(f'<li>{line[2:]}</li>')
            continue
        close()
        if line.startswith('## '):
            blocks.append(f'<h3>{line[3:]}</h3>')
        elif line:
            blocks.append(f'<p>{line}</p>')
    close()
    return f'<div class="note">{"".join(blocks)}</div>' if blocks else ''


def paired(entries):
    """Order `entries` so that each before and after of a screen sit side by side.

    Screens keep the order they first appear in, and so do a screen's sizes.
    """
    screens, sizes = {}, {}

    def key(entry):
        match = re.fullmatch(r'(.*), (before|after)', entry['name'], re.IGNORECASE)
        screen, side = (match[1], match[2].lower()) if match else (entry['name'], '')
        size = str(entry.get('size'))
        return (
            screens.setdefault(screen, len(screens)),
            sizes.setdefault((screen, size), len(sizes)),
            entry.get('theme') == 'dark',
            side != 'before',
        )

    return sorted(entries, key=key)


def write_index(out):
    groups = [
        (record.parent.name, json.loads(record.read_text(encoding='utf-8')))
        for record in sorted(out.glob('*/entries.json'))
    ]
    title = html.escape(groups[0][1]['title'])
    several = len(groups) > 1
    links, sections = [], []
    notes = ''.join(prose(data.get('notes')) for _, data in groups)
    for group, data in groups:
        for entry in paired(data['entries']):
            anchor = f'{group}-{entry["slug"]}'
            name = html.escape(entry['name'])
            size, theme = entry.get('size'), entry.get('theme')
            facts = [
                entry['label'],
                size and f'{size[0]} × {size[1]}',
                theme,
                several and group,
            ]
            badges = ''.join(
                f'<span>{html.escape(str(fact))}</span>' for fact in facts if fact
            )
            path = html.escape(f'{group}/{entry["file"]}')
            if not entry['file'].endswith('.html'):
                frame = f'<img src="{path}" alt="{name}" loading="lazy">'
            else:
                width, height = size
                frame = f'<iframe sandbox src="{path}" width="{width}" height="{height}" loading="lazy" title="{name}"></iframe>'
            links.append(f'<li><a href="#{anchor}">{name}</a> {badges}</li>')
            sections.append(
                f'<section id="{anchor}"><h2>{name}</h2><p>{badges}<a href="{path}">Open</a></p>{prose(entry.get("note"))}{frame}</section>'
            )
    (out / 'index.html').write_text(
        f'<!doctype html><meta charset="utf-8"><title>{title}</title>'
        '<style>body{margin:24px;font:14px system-ui,sans-serif;background:#d9d9de;color:#111}'
        'h1{font-size:20px}h2{font-size:16px;margin:40px 0 4px}ul{padding:0;list-style:none;line-height:2}'
        'span{display:inline-block;margin-right:8px;padding:0 8px;border-radius:10px;background:#fff;font-size:12px}'
        '.note{max-width:70ch;line-height:1.5}.note h3{font-size:15px;margin:16px 0 4px}.note p{margin:4px 0}'
        '.note ul{list-style:disc;padding-left:20px;margin:4px 0}'
        'iframe,img{display:block;border:0;background:#fff;box-shadow:0 1px 6px #0004}</style>'
        f'<h1>{title}</h1>{notes}<ul>{"".join(links)}</ul>{"".join(sections)}',
        encoding='utf-8',
    )


def main(arguments):
    if len(arguments) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        title, group, shots, notes = load_manifest(arguments[0])
    except ManifestError as error:
        print(f'replica: {error}', file=sys.stderr)
        return 2
    needs_browser = any(shot['kind'] == 'url' for shot in shots)
    if needs_browser and sync_playwright is None:
        print(
            'replica: this Python has no Playwright. Run it with one that does, '
            'or ask the user before installing it.',
            file=sys.stderr,
        )
        return 2

    out = Path(arguments[1]).expanduser().resolve()
    folder = out / group
    folder.mkdir(parents=True, exist_ok=True)

    playwright = browser = None
    if needs_browser:
        playwright = sync_playwright().start()
        try:
            browser = launch(playwright)
        except BrowserError as error:
            playwright.stop()
            print(
                f'replica: no browser. Ask the user before installing one.\n{error}',
                file=sys.stderr,
            )
            return 2

    entries, failed, mismatched = [], [], False
    try:
        for shot in shots:
            fields = ('key', 'slug', 'name', 'size', 'theme', 'note')
            base = {name: shot[name] for name in fields}
            try:
                result = (
                    capture(browser, shot, folder)
                    if shot['kind'] == 'url'
                    else place(shot, folder)
                )
            except (BrowserError, OSError) as error:
                failed.append(shot['key'])
                print(f'FAILED    {shot["key"]}: {error}')
                continue
            entries.append(base | result)
            mismatched |= not result['ok']
            line = f'{"ok" if result["ok"] else "MISMATCH":<10}{shot["key"]}'
            if 'different' in result:
                line += (
                    f'  {result["different"]:.3%} different  real screen: {result["app"]}'
                )
            if result.get('diff'):
                line += f'  difference: {result["diff"]}'
            print(line)
            for url in result.get('missing', []):
                print(f'          not copied: {url[:200]}')
    finally:
        if browser:
            browser.close()
            playwright.stop()

    if entries or (folder / 'entries.json').is_file():
        save_entries(folder, title, entries, failed, notes)
        write_index(out)
        print(f'index: {out / "index.html"}')
    return 1 if failed or mismatched else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
