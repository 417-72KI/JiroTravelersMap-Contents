#!/usr/bin/env python3
"""Print the og:description content of a saved HTML file.

Exits non-zero if the meta element is missing (e.g. X returned a login or
challenge page with HTTP 200), so that a parse failure is not mistaken for
an empty bio. An explicitly empty content prints an empty line and exits 0.

Usage: extract_og_description.py <html_file>
"""
import sys
from html.parser import HTMLParser


class OGParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.result = None

    def handle_starttag(self, tag, attrs):
        if tag == 'meta' and dict(attrs).get('property') == 'og:description':
            self.result = dict(attrs).get('content') or ''


def main():
    if len(sys.argv) != 2:
        sys.exit(f'usage: {sys.argv[0]} <html_file>')
    p = OGParser()
    with open(sys.argv[1], encoding='utf-8', errors='ignore') as f:
        p.feed(f.read())
    if p.result is None:
        sys.exit('og:description not found (login/challenge page?)')
    print(p.result)


if __name__ == '__main__':
    main()
