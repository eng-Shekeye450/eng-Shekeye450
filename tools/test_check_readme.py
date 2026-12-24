import unittest
from check_readme import image_urls


class ImageURLTests(unittest.TestCase):
    def test_markdown_image(self):
        self.assertEqual(image_urls('![badge](https://example.com/badge.svg)'), ['https://example.com/badge.svg'])

    def test_html_image(self):
        self.assertEqual(image_urls('<img width="50%" src="https://example.com/a.png"/>'), ['https://example.com/a.png'])

    def test_deduplicates_and_sorts(self):
        self.assertEqual(image_urls('![b](https://example.com/b) ![a](https://example.com/a) <img src="https://example.com/b">'), ['https://example.com/a', 'https://example.com/b'])

    def test_ignores_non_https_and_normal_links(self):
        self.assertEqual(image_urls('![local](local.png) <img src="http://example.com/a"> [link](https://example.com)'), [])


if __name__ == '__main__':
    unittest.main()
