"""replica.py against a real browser: the replica has to look like the page."""

import json
import re
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import pytest

import replica

pytest.importorskip("playwright")

PAGE = """<!doctype html><meta charset="utf-8"><title>Fixture</title>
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
<div class="scroll" id="list">""" + "".join(f"<div>row {n}</div>" for n in range(20)) + """</div>
<dialog id="ask"><p>Delete?</p><button>Cancel</button></dialog>
<h2>Heading</h2><p>Line</p><h2>Heading</h2><p>Line</p><div style="height: 900px"></div><p>End</p>
"""
PICTURE = '<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40"><rect width="40" height="40" fill="teal"/></svg>'
# A closed shadow root can't be read, so no replica of it can be right.
UNCOPYABLE = """<!doctype html><div id="box"></div><script>
  document.getElementById('box').attachShadow({mode: 'closed'}).innerHTML =
    '<div style="width:300px;height:200px;background:#c33"></div>';
</script>"""


@pytest.fixture
def site(tmp_path):
    (tmp_path / "page.html").write_text(PAGE)
    (tmp_path / "pic.svg").write_text(PICTURE)
    handler = partial(SimpleHTTPRequestHandler, directory=str(tmp_path))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


def run(manifest, out):
    status = replica.main([str(manifest), str(out)])
    saved = json.loads((out / "screens" / "entries.json").read_text())["entries"]
    return status, {item["name"]: item for item in saved}


class TestCapture:
    def test_states_in_both_themes_match_the_page(self, site, write_manifest, tmp_path):
        url = f"{site}/page.html"
        manifest = write_manifest(
            [
                {"name": "Rest", "url": url},
                {"name": "Used", "url": url, "steps": [
                    {"fill": ["#name", "Ada"]},
                    {"eval": "document.querySelector('#list').scrollTop = 90"},
                    {"hover": "#save"},
                ]},
                {"name": "Dialog", "url": url, "steps": [{"eval": "document.querySelector('#ask').showModal()"}]},
                {"name": "Date", "url": url, "steps": [{"fill": ["#day", "2026-12-31"]}]},
                {"name": "Scrolled", "url": url, "steps": [{"eval": "scrollTo(0, 200)"}]},
                {"name": "From a file", "url": "page.html"},
            ],
            sizes=[[600, 500]],
            themes=["light", "dark"],
        )

        status, _ = run(manifest, tmp_path / "out")

        entries = json.loads((tmp_path / "out" / "screens" / "entries.json").read_text())["entries"]
        assert [(e["key"], e["different"]) for e in entries if not e["ok"]] == []
        assert status == 0 and len(entries) == 12

    def test_replica_has_no_scripts_or_outside_references(self, site, write_manifest, tmp_path):
        manifest = write_manifest([{"name": "Rest", "url": f"{site}/page.html"}])

        _, entries = run(manifest, tmp_path / "out")

        document = (tmp_path / "out" / "screens" / entries["Rest"]["file"]).read_text()
        assert "<script" not in document
        assert not re.search(r"""(src|href)="(?!data:|#)|url\("?(http|file)""", document)

    def test_line_height_ratio_is_kept_rather_than_its_pixels(self, site, write_manifest, tmp_path):
        manifest = write_manifest([{"name": "Rest", "url": f"{site}/page.html"}])

        _, entries = run(manifest, tmp_path / "out")

        document = (tmp_path / "out" / "screens" / entries["Rest"]["file"]).read_text()
        assert "line-height:1.45;" in document and "line-height:17.4px" not in document

    def test_screen_that_cannot_be_copied_is_given_as_a_labeled_screenshot(self, write_manifest, tmp_path):
        (tmp_path / "closed.html").write_text(UNCOPYABLE)
        manifest = write_manifest([{"name": "Closed", "url": "closed.html"}])

        status, entries = run(manifest, tmp_path / "out")

        assert status == 1
        assert entries["Closed"]["file"].endswith(".png")
        assert entries["Closed"]["label"].startswith("Screenshot")
        assert (tmp_path / "out" / "screens" / "checks" / "closed-1280x800-light-diff.png").is_file()

    def test_failed_step_reports_it_and_captures_the_other_screens(self, write_manifest, tmp_path, capsys, monkeypatch):
        (tmp_path / "a.html").write_text("<p>a</p>")
        monkeypatch.setattr(replica, "run_step", self._fail)
        manifest = write_manifest(
            [{"name": "Broken", "url": "a.html", "steps": [{"click": "#none"}]}, {"name": "Fine", "url": "a.html"}]
        )

        status, entries = run(manifest, tmp_path / "out")

        assert status == 1
        assert list(entries) == ["Fine"]
        assert "FAILED    Broken" in capsys.readouterr().out

    @staticmethod
    def _fail(page, step):
        raise replica.BrowserError("no element")
