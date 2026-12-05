"""Pin the 5 reference pages cited by the dev pairs revised in r2 (Claude, 2026-12-05; Yassin's go-ahead: "Yes, pin them").

Downloads each page once with the project's own fetcher (scripts/collect.py: fixed generic User-Agent, rate limits, sha256)
into data/raw/devpairs_refs_2026-12-05/:
  raw/<sha256>                the bytes exactly as served, listed in download_manifest.jsonl (same format as other sources)
  text/<sha256>.txt           a plain-text copy of each page, so quotes can be checked without a browser,
                              listed in text_manifest.jsonl with the method used:
                                HTML: Python html.parser (scripts and styles dropped, entities decoded)
                                PDF:  macOS PDFKit (PDFDocument.string) through osascript
  pin_record.json             what was pinned, why, and for what use
These pages are evidence for draft dev-set labels only. They are not training data.
Refuses to run if the folder already exists, so a pinned copy is never replaced silently.
Run from cyber_dataset_starter/:
  .venv/bin/python -I results/v0.2/diagnosis/devpairs_pin_refs.py
"""
import html.parser
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, 'scripts')
from collect import Fetcher, now  # noqa: E402  the project's downloader
from common import sha, write_jsonl  # noqa: E402

OUT = Path('data/raw/devpairs_refs_2026-12-05')
URLS = [
    'https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf',
    'https://www.postgresql.org/docs/current/sql-createpolicy.html',
    'https://www.postgresql.org/docs/current/sql-grant.html',
    'https://www.php.net/manual/en/function.libxml-disable-entity-loader.php',
    'https://www.php.net/manual/en/libxml.constants.php',
]
BLOCK = {'p', 'div', 'li', 'td', 'th', 'tr', 'dt', 'dd', 'pre', 'br', 'table', 'section', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
         'blockquote', 'ul', 'ol', 'dl', 'header', 'footer', 'nav'}
PDF_JS = ('function run(a){ObjC.import("PDFKit"); var d=$.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath(a[0])); '
          'return d.string.js;}')


class HtmlText(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.skip += 1
        elif tag in BLOCK:
            self.parts.append('\n')

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip = max(0, self.skip - 1)
        elif tag in BLOCK:
            self.parts.append('\n')

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def to_text(path, data):
    if data[:5] == b'%PDF-':
        out = subprocess.run(['osascript', '-l', 'JavaScript', '-e', PDF_JS, str(path.resolve())],
                             capture_output=True, text=True, check=True).stdout
        return out, 'PDF: macOS PDFKit PDFDocument.string via osascript'
    parser = HtmlText()
    parser.feed(data.decode('utf-8'))
    return ''.join(parser.parts), 'HTML: Python html.parser, scripts and styles dropped, entities decoded'


if OUT.exists():
    sys.exit(f'{OUT} already exists; pinned copies are never replaced. Use a new folder name for a new snapshot.')
(OUT / 'raw').mkdir(parents=True)
(OUT / 'text').mkdir()
fetch = Fetcher(OUT)
texts = []
for url in URLS:
    data = fetch.get(url)
    raw = OUT / 'raw' / sha(data)
    text, method = to_text(raw, data)
    if len(text.split()) < 200:
        sys.exit(f'{url}: the text copy has only {len(text.split())} words; stopping before anything is relied on')
    t = text.encode('utf-8')
    (OUT / 'text' / f'{sha(data)}.txt').write_bytes(t)
    texts.append({'url': url, 'raw_sha256': sha(data), 'text_sha256': sha(t), 'text_words': len(text.split()), 'method': method,
                  'made_at': now()})
    print(f'pinned {url}\n   raw {sha(data)[:12]}… {len(data):,} bytes | text {sha(t)[:12]}… {len(text.split()):,} words')
write_jsonl(OUT / 'download_manifest.jsonl', fetch.manifest)
write_jsonl(OUT / 'text_manifest.jsonl', texts)
(OUT / 'pin_record.json').write_text(json.dumps({
    'pinned_by': 'Claude', 'date': '2026-12-05', 'approval': 'Yassin, in chat: "Yes, pin them"',
    'why': 'evidence quotes for the dev pairs revised in r2 (data/devpairs_draft_2026-12-05.jsonl): pairs 8, 9, 12 and 15',
    'use': 'evidence for draft dev-set labels only; not training data',
    'licence': 'not reviewed; only short quotes are used',
    'urls': URLS}, indent=2, ensure_ascii=False) + '\n')
print(f'wrote {OUT}/download_manifest.jsonl, text_manifest.jsonl and pin_record.json')
