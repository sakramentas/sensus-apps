#!/usr/bin/env python3
"""Is there public source for each package in the store list? The GPL asks for it, and it is easy to forget.

The current version of an app needs a link in README.md to a tag of sensus-slint (upstream or bundled here), whose app.conf has the same ID and version.
An older version that Homebrew can go back to must be named in README.md, next to where its source is."""
import json
import re
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
readme, bad = (ROOT / 'README.md').read_text(encoding='utf-8'), []
tags = dict(re.findall(r'https://github\.com/AYastrebov/sensus-slint/tree/([\w.-]+)/(apps/[\w-]+)', readme))


def conf(tag, folder):
    url = f'https://raw.githubusercontent.com/AYastrebov/sensus-slint/{tag}/{folder}/app.conf'
    for wait in (5, 15, 45, 0):      # the server is not always there; only 404 means that the file is missing
        try:
            with urllib.request.urlopen(url, timeout=30) as f: text = f.read().decode()
            break
        except OSError as e:
            if getattr(e, 'code', 0) == 404 or not wait: return {'missing': f'{tag}: {e}'}
            time.sleep(wait)
    return parse(text)


def parse(text):
    return {k: v.split(';')[0].strip() for k, v in re.findall(r'^(\w+)\s*=\s*(.*)$', text, re.M)}


def bundled_files(tag):
    # The fork ships a self-contained Git bundle, including its own release tag.
    # Read the tagged files in an empty bare repo without checking out or running them.
    bundle = ROOT / 'source' / f'{tag}.bundle'
    ref = f'refs/tags/{tag}'
    try:
        with tempfile.TemporaryDirectory() as tmp:
            def git(*args):
                return subprocess.check_output(['git', *args], cwd=tmp, text=True, timeout=30)
            git('init', '-q', '--bare')
            git('fetch', '-q', '--no-tags', str(bundle), f'{ref}:{ref}')
            for path in ['src/inventory.rs', 'src/files.rs', 'src/lib.rs', 'qml/main.qml', 'Makefile']:
                git('cat-file', '-e', f'{ref}:apps/files/{path}')
            app = parse(git('show', f'{ref}:apps/files/app.conf'))
            if tag != 'files-' + app.get('VersionName', '') or app.get('ApplicationName') != 'Files':
                return {'missing': f'{tag}: wrong app or version'}
            return app
    except (OSError, subprocess.SubprocessError) as e:
        return {'missing': f'{tag}: {e}'}


public = [conf(*t) for t in tags.items()]
public += [bundled_files(tag) for tag in set(re.findall(r'\]\(source/(files-[\w.-]+)\.bundle\)', readme))]
bad += [f'no source under the tag {c["missing"]}' for c in public if 'missing' in c]
for app in json.loads((ROOT / 'spappstore.json').read_text(encoding='utf-8'))['apps']:
    name = f'{app["name"]} {app["version"]}'
    if not any(int(c.get('PackageID', '0'), 0) == int(app['id'], 0) and c.get('VersionName') == app['version'] for c in public): bad.append(f'{name}: README.md links no tag with this ID and version')
    else: print('ok   ', name)
    for old in app.get('versions', []):
        if old['version'].removesuffix('-beta') not in readme: bad.append(f'{app["name"]} {old["version"]} (older): README.md does not say where its source is')
        else: print('ok   ', app['name'], old['version'], '(older)')
for b in bad: print('BAD  ', b)
sys.exit(bool(bad))
