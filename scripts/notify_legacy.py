#!/usr/bin/env python3
"""Notify the legacy PDF workflow only when public resume copies need updating."""
import argparse
import json
import os
from pathlib import Path
import time
import urllib.error
import urllib.request
from resume_sync import PRIMARY, digest, pdf, verify

API = 'https://api.github.com/repos/lochiwen/chi-wen-michelle-lo-portfolio'
WORKFLOW = '/actions/workflows/compatibility.yml/dispatches'
SECRET = 'SYNC_NEW_RESUME_TO_OLD_PORTFOLIO_TOKEN'

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # Never forward the authorization header to another location.

def api(path, token, body=None):
    request = urllib.request.Request(API + path, data=None if body is None else json.dumps(body).encode(), headers={
        'Authorization': 'Bearer ' + token,
        'Accept': 'application/vnd.github+json',
        'Content-Type': 'application/json',
        'User-Agent': 'portfolio-resume-dispatch',
        'X-GitHub-Api-Version': '2026-03-10',
    })
    try:
        with urllib.request.build_opener(NoRedirect).open(request, timeout=30) as response:
            return json.loads(response.read(1_000_000))
    except urllib.error.HTTPError as error:
        # Do not echo request headers, credentials or arbitrary response content.
        raise RuntimeError('GitHub dispatch API HTTP ' + str(error.code) + '; check token expiry and legacy Actions permission') from None

def notify(root, force=False, attempts=60, delay=10):
    sha = digest(pdf((root / PRIMARY).read_bytes()))
    verify('canonical', sha)  # Only notify after the approved PDF is public.
    if not force:
        try:
            verify('legacy', sha)
            return {'status': 'already_current', 'sha256': sha}
        except Exception:
            pass
    token = os.environ.get(SECRET, '').strip()
    if not token:
        raise RuntimeError('Missing repository secret ' + SECRET + '; legacy synchronization was not dispatched')
    response = api(WORKFLOW, token, {'ref': 'main', 'inputs': {'source_sha256': sha}})
    run_id = response.get('workflow_run_id')
    if type(run_id) is not int or run_id < 1:
        raise RuntimeError('GitHub did not return a valid workflow run ID; inspect the legacy Actions page')
    print('Legacy PDF workflow: https://github.com/lochiwen/chi-wen-michelle-lo-portfolio/actions/runs/' + str(run_id))
    for attempt in range(attempts):
        run = api('/actions/runs/' + str(run_id), token)
        if run.get('status') == 'completed':
            if run.get('conclusion') != 'success':
                raise RuntimeError('Legacy PDF workflow did not succeed; run ' + str(run_id))
            verify('legacy', sha)  # Workflow success is insufficient without public hashes.
            return {'status': 'verified', 'sha256': sha, 'run_id': run_id}
        if attempt + 1 < attempts:
            time.sleep(delay)
    raise RuntimeError('Timed out waiting for legacy PDF workflow; run ' + str(run_id))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--force', action='store_true', help='Exercise dispatch once with the currently approved PDF')
    args = parser.parse_args()
    try:
        result = notify(args.root.resolve(), args.force)
        print(json.dumps(result))
        if os.environ.get('GITHUB_STEP_SUMMARY'):
            with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as stream:
                stream.write('Legacy PDF notification: ' + result['status'] + '; SHA-256 ' + result['sha256'] + '\n')
    except Exception as error:
        print('::error::' + str(error))
        raise SystemExit(1)

if __name__ == '__main__':
    main()
