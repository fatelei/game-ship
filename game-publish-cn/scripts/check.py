"""Offline smoke check. Never extract an archive or call a platform API."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import stat
import sys
from urllib.parse import unquote, urlsplit
import zipfile


class Assets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
        self.issues = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if any(re.fullmatch(r'on[a-z]+', key) for key, _ in attrs):
            self.issues.append('Use addEventListener instead of inline handlers')
        if any((v or '').strip().lower().startswith('javascript:') for _, v in attrs):
            self.issues.append('javascript: URLs are forbidden')
        if tag == 'script':
            src = urlsplit((a.get('src') or '').strip())
            if src.scheme or src.netloc or not src.path.lower().endswith('.js'):
                self.issues.append('Scripts must reference packaged .js files')
        if tag in ('script', 'img', 'audio', 'video', 'source', 'iframe'):
            self.urls.append(a.get('src'))
        if tag == 'link' and a.get('rel') in ('stylesheet', 'icon', 'preload'):
            self.urls.append(a.get('href'))
        if tag == 'video':
            self.urls.append(a.get('poster'))


def sha256(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()


def check(platform, path):
    errors, warnings, files = [], [], {}
    xhs = platform == 'xhs'
    web = xhs or platform in ('toy', 'h5')
    wx = platform == 'wx'
    root = path.resolve(strict=True)
    archive = None
    ignore = []
    if wx:
        if not root.is_dir():
            raise ValueError('Pass the WeChat DevTools project directory')
        cfg = json.loads((root/'project.config.json').read_text('utf-8-sig'))
        if cfg.get('compileType') != 'game':
            errors.append('compileType must be game')
        if not cfg.get('appid') or cfg.get('appid') in ('touristappid', 'testappid'):
            warnings.append('Verify the production AppID')
        ignore = cfg.get('packOptions', {}).get('ignore', [])
        game = (root/(cfg.get('miniprogramRoot') or '.')).resolve(strict=True)
        if not game.is_relative_to(root):
            raise ValueError('Game root is outside the project. Verify it separately.')
        root = game

    def add(name, size):
        if not name or name.startswith('/') or '\\' in name or ':' in name or any(
                p in ('', '.', '..') for p in name.split('/')):
            errors.append('Unsafe path '+repr(name))
        elif name in files:
            errors.append('Duplicate entry '+name)
        else:
            files[name] = size

    if root.is_dir():
        for p in root.rglob('*'):
            n = p.relative_to(root).as_posix()
            if wx and ('.git' in p.parts or any(
                    (r.get('type') == 'folder' and n.startswith(str(r.get('value')).strip('/')+'/'))
                    or (r.get('type') == 'file' and n == r.get('value')) for r in ignore)):
                continue
            if p.is_symlink():
                errors.append('Review symlink '+n)
            elif p.is_file():
                add(n, p.stat().st_size)
        if wx:
            print('WeChat size estimate uses file/folder exclusions. Verify in DevTools.')
    else:
        archive = zipfile.ZipFile(root)
        print('ZIP SHA256', sha256(root))
        for info in archive.infolist():
            if stat.S_ISLNK(info.external_attr >> 16) or info.flag_bits & 1:
                errors.append('Symlink or encrypted entry '+info.filename)
            elif not info.is_dir():
                add(info.filename, info.file_size)
            elif '..' in info.filename.split('/') or info.filename.startswith('/'):
                errors.append('Directory outside archive root '+info.filename)
        if not errors and sum(files.values()) <= 256*1024*1024:
            broken = archive.testzip()
            if broken:
                errors.append('CRC mismatch '+broken)
        else:
            warnings.append('Full archive CRC check skipped')

    print(len(files), 'files,', sum(files.values()), 'bytes unpacked')
    if len(files) != len({n.casefold() for n in files}):
        warnings.append('Paths differ only by case')
    if platform == 'toy' and len(files) > 10000:
        errors.append('Toy exceeds 10,000 files. Combine assets and verify platform limits.')
    for n in files:
        p = PurePosixPath(n)
        if '.git' in p.parts or p.name.startswith('.env') or p.suffix.lower() in ('.key','.pem','.p12') or p.name in ('credentials.json','id_rsa'):
            errors.append('Potential secret or repository file '+n)
        if p.name == '.DS_Store' or 'node_modules' in p.parts or p.suffix.lower() in ('.map','.zip','.docx','.ts','.tsx','.cjs','.mjs'):
            warnings.append('Review upload exclusion for '+n)
        if wx and p.parts[0] in ('toy','taptap','dist','bilibili','xhs'):
            warnings.append('Possible build for another platform '+n)

    def read(name):
        if not files.get(name):
            errors.append('Missing or empty '+name)
            return ''
        if files[name] > 16*1024*1024:
            warnings.append('Skipping large file '+name)
            return ''
        data = archive.read(name) if archive else (root/name).read_bytes()
        return data.decode('utf-8-sig')

    if web:
        prefix = ''
        first = {n.split('/')[0] for n in files}
        if platform == 'toy' and 'index.html' not in files and len(first)==1:
            prefix = next(iter(first))+'/'
        html = Assets()
        entry = prefix+'index.html'
        if xhs:
            allowed = 'html css js png jpg jpeg gif webp svg mp3 m4a aac wav mp4 woff woff2 json'.split()
            pages = [n for n in files if n.lower().endswith('.html')]
            if len(pages) != 1:
                errors.append('MiniTool requires exactly one HTML entry')
                pages = []
            if pages:
                entry = pages[0]
                prefix = posixpath.dirname(entry)
                prefix = prefix+'/' if prefix else ''
            for name in files:
                ext = PurePosixPath(name).suffix.lower()[1:]
                if ext not in allowed:
                    errors.append('Unsupported MiniTool file '+name)
                elif ext == 'js' and files[name]:
                    js = read(name)
                    if re.search(r'\b(localStorage|sessionStorage|indexedDB)\b', js):
                        warnings.append('Check container storage compatibility or migration '+name)
                    if re.search(r'\b(WebAssembly|SharedArrayBuffer|eval|new\s+Function)\b', js):
                        warnings.append('Check for prohibited APIs '+name)
        html.feed(read(entry))
        html.close()
        if xhs:
            errors.extend(html.issues)
        for url in filter(None,html.urls):
            u = urlsplit(url)
            if u.scheme in ('data','blob') or url.startswith('#'):
                continue
            if u.netloc or u.scheme:
                if xhs:
                    errors.append("MiniTool forbids external resources "+str(u.hostname or u.scheme))
                elif not (platform=='toy' and u.hostname=='s1.hdslb.com' and u.path=='/bfs/seed/toy/app/sdk/toy-sdk.js'):
                    warnings.append('Check external resources and CSP '+str(u.hostname or u.scheme))
                continue
            n = posixpath.normpath(unquote(u.path))
            if n.startswith('/') or n=='..' or n.startswith('../'):
                errors.append('Expected a relative path inside the package '+n)
            elif not files.get(prefix+n):
                errors.append('Missing or empty entry dependency '+n)
        print('Only static entry references checked. Test dynamic JS, CSS and runtime requests separately.')
    else:
        if not files.get('game.js'):
            errors.append('Missing or empty game.js')
        for name in (['game.json'] if wx else ['game.json','project.config.json']):
            raw = read(name)
            if raw:
                config = json.loads(raw)
                if not isinstance(config,dict):
                    errors.append(name+' root must be an object')
                elif name=='game.json' and config.get('openDataContext'):
                    sub = config['openDataContext'].rstrip('/')+'/index.js'
                    if wx and not files.get(sub):
                        errors.append('Missing open data entry '+sub)
                    if not wx:
                        warnings.append('Check for leftover WeChat open data settings')
    if archive:
        archive.close()
    for label,items in [('Warning',warnings),('Error',errors)]:
        for item in items[:12]:
            print(label,item)
        if len(items)>12:
            print(label,'total',len(items),'items')
    print('Local structure check', 'failed' if errors else 'passed', 'warnings',len(warnings))
    return int(bool(errors))


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('platform', choices=['toy','tap','wx','h5','xhs'])
    parser.add_argument('path', type=Path)
    args = parser.parse_args()
    try:
        sys.exit(check(args.platform,args.path))
    except (OSError,ValueError,RuntimeError,zipfile.BadZipFile,TypeError,AttributeError) as e:
        sys.exit('Check failed '+str(e))
