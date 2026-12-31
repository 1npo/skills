"""replica.py against a real browser: the replica has to look like the page."""

import json
import re
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import pytest
import replica

pytest.importorskip('playwright')

PAGE = (
    """<!doctype html><meta charset="utf-8"><title>Fixture</title>
<style>
  :root { color-scheme: light dark }
  body { margin: 8px; font: 12px/1.45 sans-serif }
  .card p { margin: 20px 0 }
  h1::before { content: "> "; color: teal }
  li::marker { color: red }
  button:hover { background: teal; color: white }
  .scroll { height: 60px; overflow: auto; border: 1px solid }
  .tag::before { content: "Room "; font: 12px/1.7 sans-serif }
  iframe { border: 6px solid teal; padding: 4px }
  .flowed::after, .flowed span { content: "after"; position: absolute; right: 9px }
  .flowed span { right: 90px }
  .pair { display: flex; gap: 8px; width: 200px }
  .pair::before { content: "Reason for failure"; white-space: nowrap }
  dialog::backdrop { background: rgba(40, 0, 60, .5) }
</style>
<h1>Fixture</h1>
<div class="card"><p>Margins collapse through this card.</p></div><p>Next</p>
<ul><li>one</li></ul>
<h3 class="flowed">Flowed <span>span</span></h3>
<div class="pair">No space left on the destination disk of the backup server</div>
<input id="name" placeholder="Name"><input type="checkbox" checked><select><option>a</option></select>
<button id="save">Save</button><progress value=".4"></progress><input type="date" id="day">
<iframe srcdoc="<p>Framed</p>" width="120" height="50"></iframe><div class="tag">one</div><div class="tag">two</div><div class="tag">three</div>
<img src="pic.svg" alt="">
<div class="scroll" id="list">"""
    + ''.join(f'<div>row {n}</div>' for n in range(20))
    + """</div>
<dialog id="ask"><p>Delete?</p><button>Cancel</button></dialog>
<h2>Heading</h2><p>Line</p><h2>Heading</h2><p>Line</p><div style="height: 900px"></div><p>End</p>
"""
)
PICTURE = '<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40"><rect width="40" height="40" fill="teal"/></svg>'
SPRITE = (
    '<svg xmlns="http://www.w3.org/2000/svg"><symbol id="t" viewBox="0 0 10 10">'
    '<rect width="10" height="10" fill="red"/></symbol></svg>'
)
LINES = ''.join(f'line {n}\n' for n in range(20))
ITEMS = ''.join(f'<option>{n}</option>' for n in range(20))
# Each of these once gave a replica unlike its page, or stopped the run: the page, then
# the script that brings it to the state to copy.
HARD = {
    'Scrolled text area': (
        f'<textarea rows=4>{LINES}</textarea><select size=3>{ITEMS}</select>',
        "for (const e of document.querySelectorAll('textarea, select')) e.scrollTop = 60",
    ),
    'Popover over a dialog': (
        '<dialog id="d" style="width:400px;height:300px"><p>Dialog</p>'
        '<div id="m" popover style="width:100px;height:80px;background:teal">Menu</div></dialog>',
        'd.showModal(); m.showPopover()',
    ),
    'Positioned body': (
        '<style>body{position:relative;margin:40px}</style><p>a</p>'
        '<iframe srcdoc="<p>x</p>" width="200" height="60"></iframe>',
        None,
    ),
    'Symbol from another file': (
        '<svg width="32" height="32"><use href="icons.svg#t"/></svg>',
        None,
    ),
    'Image chosen from a set': (
        '<img srcset="wide.svg 800w" sizes="300px" src="wide.svg" alt="">',
        None,
    ),
    'Hidden sprite from another file': (
        '<p>Hello</p><svg width="0" height="0" style="position:absolute">'
        '<defs><use href="icons.svg#t"/></defs></svg><p>World</p>',
        None,
    ),
    'Text area scrolled out of view': (
        f'<textarea rows=4>{LINES}</textarea><div style="height:2000px"></div>',
        "document.querySelector('textarea').scrollTop = 60; scrollTo(0, 900)",
    ),
    'Lazy images far below': (
        '<div style="height:5000px"></div><img loading="lazy" src="pic.svg" alt="">'
        '<img loading="lazy" src="pic.svg" srcset="pic.svg 1x" alt="">',
        None,
    ),
    'Lazy image never loaded': (
        '<div style="display:none"><img loading="lazy" src="pic.svg" alt=""></div><p>Shown</p>',
        None,
    ),
}
# A script, a handler and a typed password, none of which may reach the replica.
PRIVATE = """<!doctype html><input type="password" id="pw"><button onclick="steal()">Go</button>
<script>function steal() {}</script>"""


def closed(style):
    """A page drawing a box that can't be copied."""
    return (
        '<!doctype html><div id=box></div><script>'
        "document.getElementById('box').attachShadow({mode: 'closed'}).innerHTML = "
        f'\'<div style="{style}"></div>\';</script>'
    )


# A closed shadow root can't be read, so no replica of it can be right.
UNCOPYABLE = """<!doctype html><div id="box"></div><script>
  document.getElementById('box').attachShadow({mode: 'closed'}).innerHTML =
    '<div style="width:300px;height:200px;background:#c33"></div>';
</script>"""


@pytest.fixture
def site(tmp_path):
    (tmp_path / 'page.html').write_text(PAGE)
    (tmp_path / 'pic.svg').write_text(PICTURE)
    (tmp_path / 'wide.svg').write_text(PICTURE.replace('"40"', '"400"'))
    (tmp_path / 'icons.svg').write_text(SPRITE)
    for number, (page, _) in enumerate(HARD.values()):
        (tmp_path / f'hard-{number}.html').write_text('<!doctype html>' + page)
    handler = partial(SimpleHTTPRequestHandler, directory=str(tmp_path))
    server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f'http://127.0.0.1:{server.server_port}'
    server.shutdown()


def run(manifest, out):
    status = replica.main([str(manifest), str(out)])
    saved = json.loads((out / 'screens' / 'entries.json').read_text())['entries']
    return status, {item['name']: item for item in saved}


class TestCapture:
    def test_states_in_both_themes_match_the_page(self, site, write_manifest, tmp_path):
        url = f'{site}/page.html'
        manifest = write_manifest(
            [
                {'name': 'Rest', 'url': url},
                {
                    'name': 'Used',
                    'url': url,
                    'steps': [
                        {'fill': ['#name', 'Ada']},
                        {'eval': "document.querySelector('#list').scrollTop = 90"},
                        {'hover': '#save'},
                    ],
                },
                {
                    'name': 'Dialog',
                    'url': url,
                    'steps': [{'eval': "document.querySelector('#ask').showModal()"}],
                },
                {'name': 'Date', 'url': url, 'steps': [{'fill': ['#day', '2026-12-31']}]},
                {'name': 'Scrolled', 'url': url, 'steps': [{'eval': 'scrollTo(0, 200)'}]},
                {'name': 'From a file', 'url': 'page.html'},
            ],
            sizes=[[600, 500]],
            themes=['light', 'dark'],
        )

        status, _ = run(manifest, tmp_path / 'out')

        entries = json.loads((tmp_path / 'out' / 'screens' / 'entries.json').read_text())[
            'entries'
        ]
        assert [(e['key'], e['different']) for e in entries if not e['ok']] == []
        assert status == 0 and len(entries) == 12

    def test_replica_has_no_scripts_or_outside_references(
        self, site, write_manifest, tmp_path
    ):
        manifest = write_manifest([{'name': 'Rest', 'url': f'{site}/page.html'}])

        _, entries = run(manifest, tmp_path / 'out')

        document = (tmp_path / 'out' / 'screens' / entries['Rest']['file']).read_text()
        assert '<script' not in document
        assert not re.search(r"""(src|href)="(?!data:|#)|url\("?(http|file)""", document)

    def test_cases_that_once_differed_match_the_page(
        self, site, write_manifest, tmp_path
    ):
        screens = [
            {
                'name': name,
                'url': f'{site}/hard-{number}.html',
                'steps': [{'eval': script}] if script else [],
            }
            for number, (name, (_, script)) in enumerate(HARD.items())
        ]
        manifest = write_manifest(screens, sizes=[[600, 500]])

        status, entries = run(manifest, tmp_path / 'out')

        assert [name for name, e in entries.items() if not e['ok']] == []
        assert status == 0 and len(entries) == len(HARD)
        below = entries['Lazy images far below']['file']
        assert (
            'style="width:0px' not in (tmp_path / 'out' / 'screens' / below).read_text()
        )

    def test_scripts_handlers_and_passwords_are_left_out(self, write_manifest, tmp_path):
        (tmp_path / 'private.html').write_text(PRIVATE)
        manifest = write_manifest(
            [
                {
                    'name': 'Private',
                    'url': 'private.html',
                    'steps': [{'fill': ['#pw', 'hunter2']}],
                }
            ]
        )

        _, entries = run(manifest, tmp_path / 'out')

        document = (tmp_path / 'out' / 'screens' / entries['Private']['file']).read_text()
        assert 'hunter2' not in document
        assert (
            '<script' not in document
            and 'onclick' not in document
            and 'steal' not in document
        )

    @pytest.mark.parametrize(
        'style',
        [
            'width:14px;height:14px;background:#c33',
            'width:500px;height:300px;background:#f0f0f0',
        ],
        ids=['small element', 'faint panel'],
    )
    def test_easily_missed_loss_does_not_match(self, style, write_manifest, tmp_path):
        (tmp_path / 'closed.html').write_text(closed(style))
        manifest = write_manifest([{'name': 'Closed', 'url': 'closed.html'}])

        status, entries = run(manifest, tmp_path / 'out')

        assert status == 1 and not entries['Closed']['ok']

    def test_mismatch_keeps_the_label_of_the_screen(self, write_manifest, tmp_path):
        (tmp_path / 'closed.html').write_text(UNCOPYABLE)
        manifest = write_manifest(
            [{'name': 'A', 'url': 'closed.html', 'label': 'Proposal'}]
        )

        _, entries = run(manifest, tmp_path / 'out')

        assert entries['A']['label'] == "Proposal · Screenshot: the replica didn't match"

    def test_screen_failing_on_a_second_run_is_taken_off_the_page(
        self, write_manifest, tmp_path
    ):
        (tmp_path / 'a.html').write_text('<p>a</p>')
        screen = {'name': 'Gone', 'url': 'a.html'}
        run(write_manifest([screen]), tmp_path / 'out')

        status, entries = run(
            write_manifest([screen | {'steps': [{'eval': 'nothing()'}]}]),
            tmp_path / 'out',
        )

        assert status == 1 and entries == {}
        assert 'Gone' not in (tmp_path / 'out' / 'index.html').read_text()

    def test_line_height_ratio_is_kept_rather_than_its_pixels(
        self, site, write_manifest, tmp_path
    ):
        manifest = write_manifest([{'name': 'Rest', 'url': f'{site}/page.html'}])

        _, entries = run(manifest, tmp_path / 'out')

        document = (tmp_path / 'out' / 'screens' / entries['Rest']['file']).read_text()
        assert 'line-height:1.45;' in document and 'line-height:17.4px' not in document

    def test_screen_that_cannot_be_copied_is_given_as_a_labeled_screenshot(
        self, write_manifest, tmp_path
    ):
        (tmp_path / 'closed.html').write_text(UNCOPYABLE)
        manifest = write_manifest([{'name': 'Closed', 'url': 'closed.html'}])

        status, entries = run(manifest, tmp_path / 'out')

        assert status == 1
        assert entries['Closed']['file'].endswith('.png')
        assert entries['Closed']['label'].startswith('Screenshot')
        assert (
            tmp_path / 'out' / 'screens' / 'checks' / 'closed-1280x800-light-diff.png'
        ).is_file()

    def test_failed_step_reports_it_and_captures_the_other_screens(
        self, write_manifest, tmp_path, capsys, monkeypatch
    ):
        (tmp_path / 'a.html').write_text('<p>a</p>')
        monkeypatch.setattr(replica, 'run_step', self._fail)
        manifest = write_manifest(
            [
                {'name': 'Broken', 'url': 'a.html', 'steps': [{'click': '#none'}]},
                {'name': 'Fine', 'url': 'a.html'},
            ]
        )

        status, entries = run(manifest, tmp_path / 'out')

        assert status == 1
        assert list(entries) == ['Fine']
        assert 'FAILED    Broken' in capsys.readouterr().out

    @staticmethod
    def _fail(page, step):
        raise replica.BrowserError('no element')
