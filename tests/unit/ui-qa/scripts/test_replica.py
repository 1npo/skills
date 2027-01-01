import base64
import json

import pytest
import replica


def entry(key, **extra):
    return {
        'key': key,
        'slug': replica.slug(key),
        'name': key,
        'label': 'Replica',
        'file': f'{key}.html',
        'size': [800, 600],
        'theme': 'light',
        **extra,
    }


class TestSlug:
    def test_name_with_punctuation_returns_dashed_lowercase(self):
        assert replica.slug('Invite dialog: 2 errors!') == 'invite-dialog-2-errors'

    def test_name_without_latin_characters_returns_placeholder(self):
        assert replica.slug('設定') == 'screen'


class TestLoadManifest:
    def test_url_screen_without_sizes_gets_default_size_and_theme(self, write_manifest):
        path = write_manifest([{'name': 'Home', 'url': 'http://127.0.0.1:1/'}])

        _, group, shots, _ = replica.load_manifest(path)

        assert group == 'screens'
        assert [(shot['size'], shot['theme']) for shot in shots] == [
            ([1280, 800], 'light')
        ]

    def test_sizes_and_themes_return_one_shot_per_combination(self, write_manifest):
        path = write_manifest(
            [{'name': 'Home', 'url': 'http://127.0.0.1:1/'}],
            sizes=[[800, 600], [390, 844]],
            themes=['light', 'dark'],
        )

        _, _, shots, _ = replica.load_manifest(path)

        assert len({shot['slug'] for shot in shots}) == 4

    def test_relative_page_becomes_a_file_url(self, write_manifest, tmp_path):
        (tmp_path / 'a.html').write_text('a')
        path = write_manifest([{'name': 'A', 'url': 'a.html'}])

        _, _, shots, _ = replica.load_manifest(path)

        assert shots[0]['source'] == (tmp_path / 'a.html').as_uri()

    def test_names_in_another_script_get_distinct_files(self, write_manifest):
        path = write_manifest(
            [{'name': name, 'url': 'http://127.0.0.1:1/'} for name in ('設定', '削除')]
        )

        _, _, shots, _ = replica.load_manifest(path)

        assert shots[0]['slug'] != shots[1]['slug']

    def test_terminal_screen_is_dark_unless_it_says_otherwise(
        self, write_manifest, tmp_path
    ):
        (tmp_path / 'out.txt').write_text('hi')
        path = write_manifest(
            [
                {'name': 'A', 'ansi': 'out.txt'},
                {'name': 'B', 'ansi': 'out.txt', 'themes': ['light']},
            ],
            themes=['light', 'dark'],
        )

        _, _, shots, _ = replica.load_manifest(path)

        assert [(shot['name'], shot['theme']) for shot in shots] == [
            ('A', 'dark'),
            ('B', 'light'),
        ]

    def test_names_sharing_their_latin_characters_get_distinct_files(
        self, write_manifest
    ):
        path = write_manifest(
            [
                {'name': name, 'url': 'http://127.0.0.1:1/'}
                for name in ('設定 1', '削除 1')
            ]
        )

        _, _, shots, _ = replica.load_manifest(path)

        assert shots[0]['slug'] != shots[1]['slug']

    @pytest.mark.parametrize(
        'screens',
        [
            [],
            [{'name': 'No source'}],
            [{'name': 'Two sources', 'url': 'http://x/', 'image': 'a.png'}],
            [{'name': 'Missing file', 'image': 'none.png'}],
            [{'name': 'Bad step', 'url': 'http://x/', 'steps': [{'tap': '#a'}]}],
            [
                {'name': 'Twice', 'url': 'http://x/'},
                {'name': 'Twice', 'url': 'http://x/'},
            ],
            [
                {'name': 'Same file', 'url': 'http://x/'},
                {'name': 'same-file', 'url': 'http://x/'},
            ],
            ['a.html'],
            [{'name': 'Theme', 'url': 'http://x/', 'themes': ['Dark']}],
            [{'name': 'Sizes', 'url': 'http://x/', 'sizes': [800, 600]}],
            [{'name': 'Size', 'url': 'http://x/', 'size': [800]}],
            [{'name': 'Fill', 'url': 'http://x/', 'steps': [{'fill': '#a'}]}],
            [{'name': 'Note', 'url': 'http://x/', 'note': ['a']}],
        ],
    )
    def test_invalid_manifest_raises_manifest_error(self, write_manifest, screens):
        path = write_manifest(screens)

        with pytest.raises(replica.ManifestError):
            replica.load_manifest(path)


class TestAnsiToHtml:
    def test_color_codes_become_styled_spans(self):
        page = replica.ansi_to_html('\x1b[1;31mError\x1b[0m done')

        assert '<span style="color:#cd3131;font-weight:bold">Error</span> done' in page

    def test_256_and_true_colors_are_converted(self):
        page = replica.ansi_to_html('\x1b[38;5;196ma\x1b[0m\x1b[48;2;1;2;3mb')

        assert 'color:#ff0000' in page
        assert 'background:#010203' in page

    def test_underline_styles_and_colors_are_not_read_as_other_codes(self):
        page = replica.ansi_to_html(
            '\x1b[4:3;58:5:196ma\x1b[0m\x1b[58;2;1;3;7mb\x1b[38:2::1:2:3mc'
        )

        assert '<span style="text-decoration:underline">a</span>b' in page
        assert '<span style="color:#010203">c</span>' in page

    def test_reverse_swaps_the_theme_colors(self):
        page = replica.ansi_to_html('\x1b[7mx', theme='light')

        assert '<span style="color:#ffffff;background:#1f1f1f">x</span>' in page

    def test_markup_in_the_output_is_escaped(self):
        page = replica.ansi_to_html('<script>alert(1)</script>')

        assert '<script>' not in page

    def test_other_escape_sequences_are_dropped(self):
        page = replica.ansi_to_html('\x1b]0;title\x07\x1b[2Kplain')

        assert '<pre>\nplain</pre>' in page


class TestTerminalSize:
    def test_size_grows_with_the_longest_line_and_line_count(self):
        width, height = replica.terminal_size('\x1b[31m' + 'x' * 100 + '\nshort\n')

        assert (width, height) == (882, 68)


class TestInlineCssUrls:
    def test_relative_url_is_resolved_against_the_base_and_replaced(self):
        asked = []

        css = replica.inline_css_urls(
            "a{background:url('../img/a.png')}",
            'http://h/css/site.css',
            lambda url: asked.append(url) or 'data:x',
        )

        assert asked == ['http://h/img/a.png']
        assert css == 'a{background:url("data:x")}'

    def test_data_and_fragment_urls_are_left_alone(self):
        css = 'a{fill:url("#g");mask:url(data:image/png;base64,AA==)}'

        assert replica.inline_css_urls(css, 'http://h/', lambda url: 'changed') == css


class TestAssemble:
    def test_result_carries_a_content_policy_and_inlined_data(self):
        frozen = {
            'doctype': '<!doctype html>',
            'html': '<html><head><meta charset="utf-8"><style>replica-css</style></head>'
            '<body><img src="replica-url:0"><img src="replica-raster:0"></body></html>',
            'css': '.r0{fill:url("http://h/p.html#g");content:"</style>"}',
            'faces': [],
            'urls': ['http://h/a.png'],
        }

        document = replica.assemble(
            frozen, 'http://h/p.html#top', lambda url: f'data:{url[-5:]}', ['data:raster']
        )

        assert replica.CSP in document
        assert 'src="data:a.png"' in document and 'src="data:raster"' in document
        assert 'url("#g")' in document
        assert document.count('</style>') == 1


class TestFetcher:
    def test_file_beside_a_file_page_is_read(self, tmp_path):
        (tmp_path / 'a.css').write_text('a{}')
        page = type('Page', (), {'url': (tmp_path / 'p.html').as_uri()})

        uri = replica.fetcher(None, page, [])((tmp_path / 'a.css').as_uri())

        assert uri == 'data:text/css;base64,' + base64.b64encode(b'a{}').decode()

    def test_local_file_asked_for_by_a_web_page_is_refused(self, tmp_path):
        (tmp_path / 'secret').write_text('s')
        context = type(
            'Context', (), {'request': type('R', (), {'get': staticmethod(self._refuse)})}
        )
        page = type('Page', (), {'url': 'http://127.0.0.1/'})
        missing = []

        uri = replica.fetcher(context, page, missing)((tmp_path / 'secret').as_uri())

        assert uri == 'data:,'
        assert missing == [(tmp_path / 'secret').as_uri()]

    @staticmethod
    def _refuse(url):
        raise OSError(url)


class TestPlace:
    def test_screenshot_is_copied_and_labeled(self, tmp_path):
        source = tmp_path / 'shot.PNG'
        source.write_bytes(b'png')
        shot = {'kind': 'image', 'source': str(source), 'slug': 'main', 'label': None}

        result = replica.place(shot, tmp_path)

        assert result == {'file': 'main.png', 'label': 'Screenshot', 'ok': True}
        assert (tmp_path / 'main.png').read_bytes() == b'png'

    def test_terminal_capture_becomes_a_page_with_its_size(self, tmp_path):
        source = tmp_path / 'out.txt'
        source.write_text('hello')
        shot = {
            'kind': 'ansi',
            'source': str(source),
            'slug': 'out',
            'label': None,
            'theme': 'dark',
            'size': None,
        }

        result = replica.place(shot, tmp_path)

        assert (result['label'], result['size']) == ('Terminal output', [320, 50])
        assert 'hello' in (tmp_path / 'out.html').read_text()


class TestSaveEntries:
    def test_second_run_replaces_named_screens_and_keeps_the_rest(self, tmp_path):
        replica.save_entries(tmp_path, 'T', [entry('a'), entry('b')])

        replica.save_entries(tmp_path, 'T', [entry('a', label='Proposal')])

        saved = json.loads((tmp_path / 'entries.json').read_text())['entries']
        assert [(item['key'], item['label']) for item in saved] == [
            ('a', 'Proposal'),
            ('b', 'Replica'),
        ]


class TestWriteIndex:
    def test_index_frames_every_group_and_escapes_names(self, tmp_path):
        for group, name in (('session-1', '<b>'), ('session-2', 'two')):
            (tmp_path / group).mkdir()
            replica.save_entries(tmp_path / group, 'Invites', [entry(name, slug=group)])

        replica.write_index(tmp_path)

        index = (tmp_path / 'index.html').read_text()
        assert index.count('<iframe sandbox ') == 2
        assert '&lt;b&gt;' in index and '<b>' not in index

    def test_screenshot_is_shown_as_an_image(self, tmp_path):
        (tmp_path / 'screens').mkdir()
        replica.save_entries(
            tmp_path / 'screens', 'Watch', [entry('face', file='face.png', size=None)]
        )

        replica.write_index(tmp_path)

        assert '<img src="screens/face.png"' in (tmp_path / 'index.html').read_text()


class TestReadablePage:
    def test_notes_become_headings_and_bullets_with_markup_escaped(self):
        result = replica.prose('## Decide\n- **Now** <b>\n- Later\nDone')

        assert result == (
            '<div class="note"><h3>Decide</h3><ul><li><b>Now</b> &lt;b&gt;</li>'
            '<li>Later</li></ul><p>Done</p></div>'
        )

    def test_before_and_after_are_paired_light_then_dark(self):
        entries = [
            {'name': f'{screen}, {side}', 'theme': theme, 'size': [800, 600]}
            for screen in ('B', 'A')
            for side in ('before', 'after')
            for theme in ('light', 'dark')
        ]

        result = [(e['name'], e['theme']) for e in replica.paired(entries)]

        assert result[:4] == [
            ('B, before', 'light'),
            ('B, after', 'light'),
            ('B, before', 'dark'),
            ('B, after', 'dark'),
        ]
        assert result[4][0] == 'A, before'


class TestMain:
    def test_wrong_arguments_return_2(self):
        assert replica.main([]) == 2

    def test_invalid_manifest_returns_2(self, tmp_path):
        assert replica.main([str(tmp_path / 'none.json'), str(tmp_path / 'out')]) == 2

    def test_missing_playwright_returns_2_without_writing(
        self, write_manifest, tmp_path, monkeypatch, capsys
    ):
        monkeypatch.setattr(replica, 'sync_playwright', None)
        path = write_manifest([{'name': 'A', 'url': 'http://127.0.0.1:1/'}])

        status = replica.main([str(path), str(tmp_path / 'out')])

        assert status == 2
        assert 'ask the user' in capsys.readouterr().err
        assert not (tmp_path / 'out').exists()

    def test_captures_without_a_browser_still_write_the_index(
        self, write_manifest, tmp_path
    ):
        (tmp_path / 'out.txt').write_text('hi')
        path = write_manifest([{'name': 'Run', 'ansi': 'out.txt'}], title='CLI')

        status = replica.main([str(path), str(tmp_path / 'review')])

        assert status == 0
        assert 'Run' in (tmp_path / 'review' / 'index.html').read_text()


class TestNotes:
    def test_page_and_screen_notes_are_shown_as_text(self, write_manifest, tmp_path):
        (tmp_path / 'out.txt').write_text('hi')
        path = write_manifest(
            [{'name': 'Run', 'ansi': 'out.txt', 'note': 'Look at <b>'}],
            notes='What changed',
        )

        replica.main([str(path), str(tmp_path / 'review')])

        page = (tmp_path / 'review' / 'index.html').read_text()
        assert '<div class="note"><p>What changed</p></div>' in page
        assert '<div class="note"><p>Look at &lt;b&gt;</p></div>' in page

    def test_run_without_notes_keeps_the_earlier_ones(self, tmp_path):
        replica.save_entries(tmp_path, 'T', [entry('a')], notes='What changed')

        replica.save_entries(tmp_path, 'T', [entry('b')])

        record = json.loads((tmp_path / 'entries.json').read_text())
        assert record['notes'] == 'What changed'
