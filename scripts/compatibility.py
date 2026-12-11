#!/usr/bin/env python3
"""Build and verify canonical/legacy Pages artifacts. Standard library only."""
import argparse, datetime, hashlib, html, json, os, re, shutil, subprocess, time, urllib.request
from pathlib import Path

CANONICAL = 'https://lochiwen.github.io/'
LEGACY = CANONICAL + 'chi-wen-michelle-lo-portfolio/'
PRIMARY = 'assets/chi-wen-michelle-lo-resume-2026.pdf'
ALIASES = [PRIMARY, 'assets/chi-wen-michelle-lo-resume.pdf']
MANIFEST = 'portfolio-compatibility.json'

def digest(data): return hashlib.sha256(data).hexdigest()
def pdf(data):
    if not (1000 <= len(data) <= 20_000_000 and data.startswith(b'%PDF-') and b'%%EOF' in data[-2048:]):
        raise ValueError('Invalid or unexpectedly sized resume PDF; retaining deployed version')
    return data

def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent':'portfolio-compatibility-check','Cache-Control':'no-cache'})
    with urllib.request.urlopen(request, timeout=30) as response:
        if response.status != 200 or response.url.split('?')[0] != url.split('?')[0]:
            raise ValueError('Unexpected status or redirect: ' + url)
        data = response.read(20_000_001)
        if len(data) > 20_000_000: raise ValueError('Response too large: ' + url)
        return data

def routes(values):
    if not isinstance(values, list) or 'index.html' not in values: raise ValueError('Missing home route')
    if any(not isinstance(p, str) or not re.fullmatch(r'[a-z0-9][a-z0-9-]*\.html', p) for p in values):
        raise ValueError('Unsafe route in manifest')
    return sorted(set(values))

def redirect(path):
    target = CANONICAL + ('' if path == 'index.html' else path)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Portfolio moved | Chi Wen (Michelle) Lo</title><link rel="canonical" href="{html.escape(target)}">
<script>location.replace({json.dumps(target)} + location.search + location.hash);</script>
<noscript><meta http-equiv="refresh" content="0;url={html.escape(target)}"></noscript></head>
<body><p>This portfolio has moved. <a id="destination" href="{html.escape(target)}">Continue to the current portfolio</a>.</p>
<script>document.getElementById("destination").href={json.dumps(target)}+location.search+location.hash;</script></body></html>
'''.encode()

def canonical_data(root):
    data = pdf((root / PRIMARY).read_bytes())
    paths = routes([p.name for p in root.glob('*.html') if p.name != '404.html'])
    return data, {'version':1,'canonical':CANONICAL,'primary_resume':PRIMARY,'resume_aliases':ALIASES,'resume_sha256':digest(data),'resume_bytes':len(data),'routes':paths}

def remote_data():
    raw = fetch(CANONICAL + MANIFEST)
    manifest = json.loads(raw)
    if manifest.get('version') != 1 or manifest.get('canonical') != CANONICAL or manifest.get('primary_resume') != PRIMARY or manifest.get('resume_aliases') != ALIASES:
        raise ValueError('Unexpected canonical manifest')
    routes(manifest['routes'])
    data = pdf(fetch(CANONICAL + PRIMARY))
    if digest(data) != manifest['resume_sha256'] or len(data) != manifest['resume_bytes']:
        raise ValueError('Canonical resume does not match manifest; retry after deployment completes')
    if any(fetch(CANONICAL + p) != data for p in ALIASES): raise ValueError('Canonical resume aliases differ')
    if fetch(CANONICAL + MANIFEST) != raw: raise ValueError('Canonical source changed during sync')
    return data, manifest

def write_changed(root, path, data, changed):
    dest = root / path
    if dest.is_symlink(): raise ValueError('Refusing symlink destination: ' + path)
    if not dest.exists() or dest.read_bytes() != data:
        dest.parent.mkdir(parents=True, exist_ok=True); dest.write_bytes(data); changed.append(path)

def prepare(root, mode, output):
    data, manifest = canonical_data(root) if mode == 'canonical' else remote_data()
    changed = []
    for path in ALIASES: write_changed(root, path, data, changed)
    if mode == 'legacy':
        for path in routes(manifest['routes']): write_changed(root, path, redirect(path), changed)
        # Monthly verified activity prevents GitHub's public-repo 60-day schedule inactivity timeout.
        state = {'verified_month':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m'),'resume_sha256':digest(data)}
        write_changed(root, '.compatibility-state.json', (json.dumps(state, indent=2)+'\n').encode(), changed)
    write_changed(root, MANIFEST, (json.dumps(manifest, indent=2)+'\n').encode(), changed)
    output.mkdir(parents=True, exist_ok=False)
    # Publish only website files, never Git metadata, tools, review notes or credentials.
    for path in root.iterdir():
        if path.is_symlink(): continue
        if path.is_file() and (path.suffix in {'.html','.css','.js','.ico','.txt','.xml'} or path.name in {MANIFEST,'CNAME','.nojekyll'}):
            shutil.copy2(path, output/path.name)
    for folder in ['assets']:
        source=root/folder
        if source.exists():
            for path in source.rglob('*'):
                if path.is_symlink(): raise ValueError('Symlink asset not allowed')
            shutil.copytree(source, output/folder)
    (output/'.nojekyll').touch()
    return changed, manifest

def commit(root, changed):
    if not changed: return
    def git(*args): return subprocess.run(['git','-C',str(root),*args],check=True,capture_output=True,text=True).stdout.strip()
    git('add','--',*changed)
    git('-c','user.name=github-actions[bot]','-c','user.email=41898282+github-actions[bot]@users.noreply.github.com','commit','-m','Maintain verified resume aliases and legacy compatibility')
    git('push','origin','HEAD') # non-force push; concurrent edits reject instead of overwrite

def verify(base, manifest):
    for path in ALIASES:
        data=pdf(fetch(base+path))
        if digest(data)!=manifest['resume_sha256']: raise ValueError('Public resume mismatch: '+base+path)
    for path in routes(manifest['routes']):
        content=fetch(base+('' if path=='index.html' else path))
        if base==LEGACY:
            target=CANONICAL+('' if path=='index.html' else path)
            if target.encode() not in content or b'location.replace' not in content or b'location.search + location.hash' not in content:
                raise ValueError('Missing redirect: '+path)
        elif b'<h1' not in content: raise ValueError('Missing canonical content: '+path)
    if json.loads(fetch(base+MANIFEST)) != manifest: raise ValueError('Public manifest mismatch')

def main():
    parser=argparse.ArgumentParser();parser.add_argument('command',choices=['prepare','verify']);parser.add_argument('--mode',choices=['canonical','legacy'],required=True);parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);parser.add_argument('--output',type=Path);parser.add_argument('--commit',action='store_true');parser.add_argument('--attempts',type=int,default=1);args=parser.parse_args()
    root=args.root.resolve()
    try:
        if args.command=='prepare':
            if not args.output: parser.error('--output required')
            changed,manifest=prepare(root,args.mode,args.output.resolve())
            deploy_needed = True
            if args.mode == 'legacy' and not changed:
                try: verify(LEGACY, manifest); deploy_needed = False
                except Exception: pass # Repair failed public delivery with the verified artifact.
            if args.commit: commit(root,changed)
            if os.environ.get('GITHUB_OUTPUT'):
                with open(os.environ['GITHUB_OUTPUT'], 'a') as outputs: outputs.write('deploy_needed='+str(deploy_needed).lower()+'\n')
            print(json.dumps({'changed':changed,'resume_sha256':manifest['resume_sha256'],'routes':len(manifest['routes'])}))
        else:
            manifest=json.loads((root/MANIFEST).read_text())
            for attempt in range(args.attempts):
                try: verify(CANONICAL if args.mode=='canonical' else LEGACY,manifest);break
                except Exception:
                    if attempt+1==args.attempts: raise
                    time.sleep(10)
            print('Verified public resume aliases, routes and manifest')
    except Exception as error:
        print('::error::'+str(error));raise

if __name__=='__main__':
    raise SystemExit('Automatic compatibility synchronization is paused by the owner. Preserve current public files; use read-only audits instead.')
