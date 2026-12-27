import unittest
from unittest.mock import patch, MagicMock
from urllib.error import URLError
from check_readme import image_urls, main


class ImageURLTests(unittest.TestCase):
    def test_markdown_image(self):
        self.assertEqual(image_urls('![badge](https://example.com/badge.svg)'), ['https://example.com/badge.svg'])

    def test_html_image(self):
        self.assertEqual(image_urls('<img width="50%" src="https://example.com/a.png"/>'), ['https://example.com/a.png'])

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


if __name__ == '__main__':
    unittest.main()
