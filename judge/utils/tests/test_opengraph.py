from django.test import SimpleTestCase

from judge.utils.opengraph import generate_opengraph


class GenerateOpengraphTestCase(SimpleTestCase):
    def test_plain_first_paragraph(self):
        self.assertEqual(
            generate_opengraph('test-plain', 'Hello world, this is the first paragraph.', 'problem'),
            ('Hello world, this is the first paragraph.', None),
        )

    def test_style_tag_before_first_paragraph(self):
        self.assertEqual(
            generate_opengraph(
                'test-style',
                '<style>.table{width:auto;}</style>\n\nHello world, this is the first paragraph.',
                'problem',
            ),
            ('Hello world, this is the first paragraph.', None),
        )

    def test_script_tag_before_first_paragraph(self):
        self.assertEqual(
            generate_opengraph(
                'test-script',
                '<script>var x = 1;</script>\n\nHello world, this is the first paragraph.',
                'problem',
            ),
            ('Hello world, this is the first paragraph.', None),
        )

    def test_first_paragraph_with_inline_html(self):
        self.assertEqual(
            generate_opengraph(
                'test-inline',
                'Hello <b>bold</b> world, this is the first paragraph.',
                'problem',
            ),
            ('Hello bold world, this is the first paragraph.', None),
        )

    def test_no_paragraph(self):
        self.assertEqual(generate_opengraph('test-empty', '', 'problem'), ('None', None))
