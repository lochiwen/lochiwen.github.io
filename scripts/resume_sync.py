#!/usr/bin/env python3
"""PDF-only compatibility. Never edits portfolio pages or redirect stubs."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import time
import urllib.request

CANONICAL = 'https://lochiwen.github.io/'
LEGACY = CANONICAL + 'chi-wen-michelle-lo-portfolio/'
PRIMARY = 'assets/chi-wen-michelle-lo-resume-2026.pdf'
ALIASES = (PRIMARY, 'assets/chi-wen-michelle-lo-resume.pdf')
STATE = '.resume-sync-state.json'
LIMIT = 20_000_000

def digest(data):
    return hashlib.sha256(data).hexdigest()

def pdf(data):
    if not (1000 <= len(data) <= LIMIT and data.startswith(b'%PDF-') and b'%%EOF' in data[-2048:]):
        raise ValueError('Invalid resume PDF; existing public copies are retained')
    return data

def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'portfolio-resume-sync', 'Cache-Control': 'no-cache'})
    with urllib.request.urlopen(request, timeout=30) as response:
        if response.status != 200 or response.url != url:
            raise ValueError('Unexpected HTTP status or redirect: ' + url)
        data = response.read(LIMIT + 1)
        if len(data) > LIMIT:
            raise ValueError('Oversized download: ' + url)
        return data

def public_source():
    # Read only the deployed PDF, never an unpublished raw repository file.
    data = pdf(fetch(CANONICAL + PRIMARY))
    if fetch(CANONICAL + ALIASES[1]) != data or fetch(CANONICAL + PRIMARY) != data:
        raise ValueError('Canonical PDFs differ or deployment changed during download; retry later')
    return data

def safe_path(root, relative):
    path = root / relative
    if path.is_symlink() or root not in path.resolve().parents:
        raise ValueError('Unsafe destination: ' + relative)
    return path

def write_changed(root, relative, data, changed):
    path = safe_path(root, relative)
    if not path.exists() or path.read_bytes() != data:
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_name(path.name + '.resume-tmp')
        if temporary.exists() or temporary.is_symlink():
            raise ValueError('Unexpected temporary file')
        temporary.write_bytes(data)
        temporary.replace(path)
        changed.append(relative)

def prepare(root, mode, expected_sha=None):
    root = root.resolve()
    data = pdf(safe_path(root, PRIMARY).read_bytes()) if mode == 'canonical' else public_source()
    if expected_sha and digest(data) != expected_sha:
        raise ValueError('Public source no longer matches the requested PDF; no aliases changed')
    paths = ALIASES[1:] if mode == 'canonical' else ALIASES
    # Complete source and destination validation before touching either alias.
    for name in (*paths, STATE):
        safe_path(root, name)
    changed = []
    for name in paths:
        write_changed(root, name, data, changed)
    if mode == 'legacy':
        # Verified monthly activity keeps the public-repo schedule from going idle.
        state = {'verified_month': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m'), 'resume_sha256': digest(data)}
        write_changed(root, STATE, (json.dumps(state, indent=2) + '\n').encode(), changed)
    return changed, digest(data)

def build(root, output):
    output.mkdir(parents=True, exist_ok=False)
    # Retain this repository's existing site. Never import another site's pages.
    for path in root.iterdir():
        if path.is_file() and not path.is_symlink() and (path.suffix in {'.html', '.css', '.js', '.ico', '.txt', '.xml'} or path.name in {'CNAME', '.nojekyll', 'portfolio-compatibility.json'}):
            shutil.copy2(path, output / path.name)
    assets = root / 'assets'
    if assets.is_symlink() or any(p.is_symlink() for p in assets.rglob('*')):
        raise ValueError('Symlink asset not allowed')
    shutil.copytree(assets, output / 'assets')
    (output / '.nojekyll').touch()

def commit(root, changed):
    if not changed:
        return
    if not set(changed) <= {*ALIASES, STATE}:
        raise ValueError('Refusing to commit non-resume changes')
    def git(*args):
        return subprocess.run(['git', '-C', str(root), *args], check=True, capture_output=True, text=True).stdout.strip()
    if git('diff', '--cached', '--name-only'):
        raise ValueError('Refusing pre-existing staged changes')
    git('add', '--', *changed)
    git('-c', 'user.name=github-actions[bot]', '-c', 'user.email=41898282+github-actions[bot]@users.noreply.github.com', 'commit', '-m', 'Synchronize approved resume PDF aliases')
    git('push', 'origin', 'HEAD')  # Non-force; concurrent writes reject safely.

def verify(mode, expected):
    bases = (CANONICAL,) if mode == 'canonical' else (CANONICAL, LEGACY)
    for base in bases:
        for path in ALIASES:
            if digest(pdf(fetch(base + path))) != expected:
                raise ValueError('Public PDF does not match approved source: ' + base + path)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['prepare', 'verify'])
    parser.add_argument('--mode', choices=['canonical', 'legacy'], required=True)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--output', type=Path)
    parser.add_argument('--commit', action='store_true')
    parser.add_argument('--expected-sha', default='')
    parser.add_argument('--attempts', type=int, default=1)
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        if args.command == 'prepare':
            if not args.output:
                parser.error('--output required')
            changed, sha = prepare(root, args.mode, args.expected_sha)
            needed = True
            if args.mode == 'legacy' and not changed:
                try:
                    verify(args.mode, sha)
                    needed = False
                except Exception:
                    pass  # Repair missing/stale public delivery without changing content.
            if needed:
                build(root, args.output.resolve())
            if args.commit:
                commit(root, changed)
            if os.environ.get('GITHUB_OUTPUT'):
                with open(os.environ['GITHUB_OUTPUT'], 'a') as stream:
                    stream.write('deploy_needed=' + str(needed).lower() + '\n')
            print(json.dumps({'changed': changed, 'sha256': sha, 'deploy_needed': needed}))
        else:
            sha = digest(pdf((root / PRIMARY).read_bytes()))
            for attempt in range(args.attempts):
                try:
                    verify(args.mode, sha)
                    break
                except Exception:
                    if attempt + 1 == args.attempts:
                        raise
                    time.sleep(10)
            message = ('Verified 2' if args.mode == 'canonical' else 'Verified all 4') + ' public PDF URLs; SHA-256 ' + sha
            print(message)
            if os.environ.get('GITHUB_STEP_SUMMARY'):
                with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as stream:
                    stream.write(message + '\n')
    except Exception as error:
        print('::error::' + str(error))
        raise

if __name__ == '__main__':
    main()
