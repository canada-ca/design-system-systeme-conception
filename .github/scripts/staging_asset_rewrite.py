#!/usr/bin/env python3
"""Prefix authored root paths after Jekyll renders the preview."""
import argparse
from pathlib import Path
import re

ATTR = re.compile(r"""(\b(?:src|href|poster|data[\w-]*|srcset)\s*=\s*)(["'])(.*?)\2""", re.I | re.S)
CSS = re.compile(r"""(url\(\s*["']?)(/[^"')\s]*)""", re.I)


def rewrite(text, baseurl, html):
    def prefix(path):
        if not path.startswith('/') or path.startswith('//'):
            return path
        if path == baseurl or path.startswith(baseurl + '/'):
            return path
        return baseurl + path

    def attribute(match):
        name, quote, value = match.groups()
        if 'srcset' in name.lower():
            value = re.sub(r'(^|,)(\s*)(/[^,\s]*)',
                           lambda m: m[1] + m[2] + prefix(m[3]), value)
        else:
            value = prefix(value)
        return name + quote + value + quote

    if html:
        text = ATTR.sub(attribute, text)
    return CSS.sub(lambda m: m[1] + prefix(m[2]), text)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', required=True, type=Path)
    parser.add_argument('--baseurl', required=True)
    args = parser.parse_args()
    for path in args.root.rglob('*'):
        if path.suffix.lower() in ('.html', '.css', '.xml'):
            original = path.read_bytes().decode()
            result = rewrite(original, args.baseurl, path.suffix != '.css')
            if result != original:
                path.write_bytes(result.encode())


if __name__ == '__main__':
    main()
