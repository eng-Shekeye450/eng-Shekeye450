"""Check HTTPS image URLs in the profile README using the standard library."""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError

class ImageSourceParser(HTMLParser):
    """Collect actual src attributes from HTML image elements."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.urls = []

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            for name, value in attrs:
                if name == "src" and value:
                    self.urls.append(value)
                    break


def image_urls(markdown):
    parser = ImageSourceParser()
    parser.feed(markdown)
    parser.close()
    html = parser.urls
    md = re.findall(r'!\[[^\]]*\]\((https://[^\s)]+)\)', markdown)
    return sorted(set(url for url in html + md if url.startswith("https://")))

def main():
    readme = Path(__file__).resolve().parents[1] / "README.md"
    failures = 0
    for url in image_urls(readme.read_text(encoding="utf-8")):
        try:
            request = Request(url, headers={"User-Agent": "ProfileReadmeCheck/1.0"})
            with urlopen(request, timeout=15) as response:
                if not response.headers.get_content_type().startswith("image/"):
                    raise ValueError("Response is not an image")
            print("OK", url)
        except (URLError, OSError, ValueError) as exc:
            failures += 1
            print("FAIL", url, exc)
    return int(failures > 0)

if __name__ == "__main__":
    sys.exit(main())
