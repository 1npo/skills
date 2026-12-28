"""Check that relative links and heading anchors in Markdown files resolve.

Usage: python check_links.py FILE_OR_FOLDER [...]

Folders are searched for *.md files. External URLs are not checked. Exits with 1 if any
link is broken.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

FENCE = re.compile(r'^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1[`~]*[ \t]*$', re.DOTALL | re.MULTILINE)
HEADING = re.compile(r'^#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$', re.MULTILINE)
HTML_ANCHOR = re.compile(r'<a\s+(?:id|name)="([^"]+)"', re.IGNORECASE)
LINK = re.compile(r'\]\(\s*(?:<([^>]+)>|([^)\s]+))(?:\s+"[^"]*")?\s*\)')


def read(path: Path) -> str:
    """Return the file's text without fenced code blocks."""
    return FENCE.sub('', path.read_text(encoding='utf-8-sig'))


def slugify(heading: str) -> str:
    """Return the anchor GitHub generates for a heading."""
    text = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', heading).lower()
    return re.sub(r'\s', '-', re.sub(r'[^\w\- ]', '', text))


def anchors(path: Path) -> set[str]:
    """Return every anchor in a Markdown file, numbering repeated headings."""
    text = read(path)
    found = set(HTML_ANCHOR.findall(text))
    counts: dict[str, int] = {}
    for heading in HEADING.findall(text):
        slug = slugify(heading)
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        found.add(f'{slug}-{count}' if count else slug)
    return found


def check(path: Path) -> tuple[int, list[str]]:
    """Return the number of local links in a file, and a message per broken one."""
    text = re.sub(r'`[^`\n]*`', '', read(path))
    total, problems = 0, []
    for bracketed, plain in LINK.findall(text):
        url = bracketed or plain
        if re.match(r'[a-z][a-z0-9+.-]*:|//', url, re.IGNORECASE):
            continue
        total += 1
        file_part, _, anchor = unquote(url).partition('#')
        target = path.parent / file_part if file_part else path
        if not target.exists():
            problems.append(f'{path}: missing file: {url}')
        elif anchor and target.suffix.lower() == '.md' and anchor not in anchors(target):
            problems.append(f'{path}: missing anchor: {url}')
    return total, problems


def main() -> int:
    """Check every file named on the command line."""
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    files: list[Path] = []
    for arg in map(Path, sys.argv[1:]):
        files.extend(sorted(arg.rglob('*.md')) if arg.is_dir() else [arg])
    total, problems = 0, []
    for file in files:
        if not file.is_file():
            problems.append(f'{file}: no such file')
            continue
        count, broken = check(file)
        total += count
        problems.extend(broken)
    for problem in problems:
        print(problem)
    print(f'{total} local links in {len(files)} files, {len(problems)} problems')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
