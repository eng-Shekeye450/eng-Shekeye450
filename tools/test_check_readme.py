import unittest
from unittest.mock import patch, MagicMock
from urllib.error import URLError
from check_readme import image_urls, main


class ImageURLTests(unittest.TestCase):
    def test_markdown_image(self):
        self.assertEqual(image_urls('![badge](https://example.com/badge.svg)'), ['https://example.com/badge.svg'])

    def test_html_image(self):
        self.assertEqual(image_urls('<img width="50%" src="https://example.com/a.png"/>'), ['https://example.com/a.png'])

    def test_html_attribute_variants(self):
        self.assertEqual(
            image_urls("<IMG SRC='https://example.com/a.png'> "
                       "<img src=https://example.com/b.png>"),
            ["https://example.com/a.png", "https://example.com/b.png"],
        )

    def test_ignores_data_src_and_html_comments(self):
        self.assertEqual(
            image_urls('<img data-src="https://example.com/a.png"> '
                       '<!-- <img src="https://example.com/b.png"> -->'),
            [],
        )

    def test_html_decodes_entities(self):
        self.assertEqual(
            image_urls('<img src="https://example.com/a?x=1&amp;y=2">'),
            ["https://example.com/a?x=1&y=2"],
        )

    def test_deduplicates_and_sorts(self):
        self.assertEqual(image_urls('![b](https://example.com/b) ![a](https://example.com/a) <img src="https://example.com/b">'), ['https://example.com/a', 'https://example.com/b'])

    def test_ignores_non_https_and_normal_links(self):
        self.assertEqual(image_urls('![local](local.png) <img src="http://example.com/a"> [link](https://example.com)'), [])


class MainTests(unittest.TestCase):
    def setUp(self):
        self.readme = patch("check_readme.Path", new_callable=MagicMock).start()
        self.addCleanup(patch.stopall)
        path = self.readme.return_value.resolve.return_value.parents.__getitem__.return_value.__truediv__.return_value
        path.read_text.return_value = "![badge](https://example.com/badge.svg)"
        self.urlopen = patch("check_readme.urlopen").start()
        self.output = patch("builtins.print").start()

    def test_image_response_succeeds(self):
        response = self.urlopen.return_value.__enter__.return_value
        response.headers.get_content_type.return_value = "image/svg+xml"
        self.assertEqual(main(), 0)

    def test_non_image_response_fails(self):
        response = self.urlopen.return_value.__enter__.return_value
        response.headers.get_content_type.return_value = "text/html"
        self.assertEqual(main(), 1)

    def test_network_error_fails(self):
        self.urlopen.side_effect = URLError("offline")
        self.assertEqual(main(), 1)


    def test_no_images_skips_network(self):
        path = self.readme.return_value.resolve.return_value.parents.__getitem__.return_value.__truediv__.return_value
        path.read_text.return_value = "No images here"
        self.assertEqual(main(), 0)
        self.urlopen.assert_not_called()

    def test_failure_does_not_skip_remaining_images(self):
        path = self.readme.return_value.resolve.return_value.parents.__getitem__.return_value.__truediv__.return_value
        path.read_text.return_value = "![a](https://example.com/a) ![b](https://example.com/b)"
        response = self.urlopen.return_value.__enter__.return_value
        response.headers.get_content_type.side_effect = ["text/html", "image/png"]
        self.assertEqual(main(), 1)
        self.assertEqual(self.urlopen.call_count, 2)

if __name__ == '__main__':
    unittest.main()
