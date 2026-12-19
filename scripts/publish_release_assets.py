#!/usr/bin/env python3
"""Create/update GitHub Releases and upload assets listed in releases/manifest.json."""
import json
import mimetypes
import os
import pathlib
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPO = os.environ['GITHUB_REPOSITORY']
TOKEN = os.environ['GH_TOKEN']
API = f'https://api.github.com/repos/{REPO}'
HEADERS = {
    'Authorization': 'Bearer ' + TOKEN,
    'Accept': 'application/vnd.github+json',
    'User-Agent': 'rt950-release-publisher',
}

def req(url, method='GET', data=None, headers=None, timeout=180):
    h = dict(HEADERS)
    if headers:
        h.update(headers)
    r = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(r, timeout=timeout) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as e:
        body = e.read()
        return e.code, body

def release_by_tag(tag):
    code, body = req(f'{API}/releases/tags/{urllib.parse.quote(tag)}')
    if code == 200:
        return json.loads(body)
    if code == 404:
        return None
    raise RuntimeError(f'GET release {tag}: HTTP {code} {body[:200]}')

def asset_names(rel):
    return {a['name'] for a in rel.get('assets', [])}

manifest = json.loads((ROOT / 'releases' / 'manifest.json').read_text(encoding='utf-8'))
for item in manifest:
    tag = item['tag']
    folder = ROOT / 'releases' / item['dir']
    rel = release_by_tag(tag)
    if rel is None:
        payload = {
            'tag_name': tag,
            'target_commitish': item.get('target_commitish', 'zh-cn'),
            'name': item['name'],
            'body': (folder / 'README.md').read_text(encoding='utf-8'),
            'draft': False,
            'prerelease': bool(item.get('prerelease', False)),
        }
        code, body = req(f'{API}/releases', method='POST', data=json.dumps(payload).encode(),
                         headers={'Content-Type': 'application/json'})
        if code not in (200, 201):
            raise RuntimeError(f'POST release {tag}: HTTP {code} {body[:300]}')
        rel = json.loads(body)
        print('created release', tag, rel['id'], flush=True)
    else:
        if item.get('replace'):
            payload = {
                'name': item['name'],
                'body': (folder / 'README.md').read_text(encoding='utf-8'),
                'prerelease': bool(item.get('prerelease', False)),
            }
            code, body = req(f'{API}/releases/{rel["id"]}', method='PATCH',
                             data=json.dumps(payload).encode(), headers={'Content-Type': 'application/json'})
            if code != 200:
                raise RuntimeError(f'PATCH release {tag}: HTTP {code} {body[:300]}')
            rel = json.loads(body)
            print('release updated', tag, rel['id'], flush=True)
        else:
            print('release exists', tag, rel['id'], flush=True)
    existing = {a['name']: a for a in rel.get('assets', [])}
    for name in item['assets']:
        if name in existing:
            if not item.get('replace'):
                print('  asset exists', name, flush=True)
                continue
            code, body = req(f'{API}/releases/assets/{existing[name]["id"]}', method='DELETE')
            if code not in (200, 204):
                raise RuntimeError(f'delete asset {name}: HTTP {code} {body[:200]}')
            print('  asset removed for replace', name, flush=True)
        path = folder / name
        data = path.read_bytes()
        ctype = mimetypes.guess_type(name)[0] or 'application/octet-stream'
        if name.endswith('.apk'):
            ctype = 'application/vnd.android.package-archive'
        elif name.endswith('.zip'):
            ctype = 'application/zip'
        elif name.endswith('.txt') or name.endswith('.md'):
            ctype = 'text/plain; charset=utf-8'
        url = f'https://uploads.github.com/repos/{REPO}/releases/{rel["id"]}/assets?name={urllib.parse.quote(name)}'
        code, body = req(url, method='POST', data=data,
                         headers={'Content-Type': ctype, 'Content-Length': str(len(data))}, timeout=600)
        if code not in (200, 201):
            raise RuntimeError(f'upload {name}: HTTP {code} {body[:300]}')
        out = json.loads(body)
        if out.get('size') != len(data):
            raise RuntimeError(f'upload size mismatch {name}: {out.get("size")} != {len(data)}')
        print('  uploaded', name, out['size'], out.get('browser_download_url'), flush=True)
print('all releases published')
