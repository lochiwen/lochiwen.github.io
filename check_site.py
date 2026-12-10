#!/usr/bin/env python3
"""Check local portfolio references; optionally probe published URLs without login."""
import argparse
import concurrent.futures
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parent
DEFAULT_BASE = 'https://lochiwen.github.io/'

class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.refs, self.ids = [], set()
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        for key in ('href', 'src', 'poster'):
            if attrs.get(key):
                self.refs.append((tag, key, attrs[key]))

def probe(url):
    try:
        req = Request(url, headers={'User-Agent': 'PortfolioLinkCheck/1.0', 'Range': 'bytes=0-1023'})
        with urlopen(req, timeout=20) as response:
            response.read(1024)
            return {'url': url, 'status': response.status, 'final_url': response.url, 'result': 'http_reachable'}
    except HTTPError as exc:
        return {'url': url, 'status': exc.code, 'result': 'browser_review_required'}
    except Exception as exc:
        return {'url': url, 'error': str(exc), 'result': 'unverified'}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-url', default=DEFAULT_BASE)
    parser.add_argument('--online', action='store_true')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    base = args.base_url.rstrip('/') + '/'
    pages = {p.name: Page(p.read_text(encoding='utf-8')) for p in ROOT.glob('*.html')}
    errors, refs = [], []
    for name, page in pages.items():
        for tag, attr, raw in page.refs:
            url = urljoin(base + name, raw)
            parsed = urlsplit(raw)
            refs.append({'page': name, 'tag': tag, 'attribute': attr, 'raw': raw, 'url': url})
            if parsed.scheme or parsed.netloc:
                continue
            target = (ROOT / unquote(parsed.path or name)).resolve()
            if not target.is_relative_to(ROOT) or not target.is_file():
                errors.append({'page': name, 'reference': raw, 'error': 'missing_local_file'})
            elif parsed.fragment and target.suffix == '.html':
                target_page = pages.get(target.name) or Page(target.read_text(encoding='utf-8'))
                if unquote(parsed.fragment) not in target_page.ids:
                    errors.append({'page': name, 'reference': raw, 'error': 'missing_fragment'})
    urls = sorted({urlunsplit(urlsplit(x['url'])._replace(fragment='')) for x in refs if urlsplit(x['url']).scheme in ('http', 'https')})
    network = []
    if args.online:
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            network = list(pool.map(probe, urls))
    report = {'base_url': base, 'page_count': len(pages), 'reference_count': len(refs), 'local_errors': errors,
              'references': refs, 'http_checks': network,
              'notice': 'HTTP reachability is not content/access verification. Review redirects, sign-in walls, third-party content, media playback, and mailto behavior in a browser.'}
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps({'pages': len(pages), 'references': len(refs), 'local_errors': errors, 'http_checks': len(network)}, indent=2))
    return 1 if errors else 0

if __name__ == '__main__':
    raise SystemExit(main())
