"""Check HTTPS image URLs in the profile README using the standard library."""
import re
import sys
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError

def image_urls(markdown):
    html = re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', markdown)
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
