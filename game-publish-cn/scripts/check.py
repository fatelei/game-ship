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
            self.issues.append('行内事件请改用 addEventListener')
        if any((v or '').strip().lower().startswith('javascript:') for _, v in attrs):
            self.issues.append('禁止 javascript: URI')
        if tag == 'script':
            src = urlsplit((a.get('src') or '').strip())
            if src.scheme or src.netloc or not src.path.lower().endswith('.js'):
                self.issues.append('脚本必须外置并引用包内 .js')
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
            raise ValueError('微信请传开发者工具工程目录')
        cfg = json.loads((root/'project.config.json').read_text('utf-8-sig'))
        if cfg.get('compileType') != 'game':
            errors.append('compileType 应为 game')
        if not cfg.get('appid') or cfg.get('appid') in ('touristappid', 'testappid'):
            warnings.append('请核对正式 AppID')
        ignore = cfg.get('packOptions', {}).get('ignore', [])
        game = (root/(cfg.get('miniprogramRoot') or '.')).resolve(strict=True)
        if not game.is_relative_to(root):
            raise ValueError('游戏根超出工程，需单独核实')
        root = game

    def add(name, size):
        if not name or name.startswith('/') or '\\' in name or ':' in name or any(
                p in ('', '.', '..') for p in name.split('/')):
            errors.append('不安全路径 '+repr(name))
        elif name in files:
            errors.append('重名条目 '+name)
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
                errors.append('符号链接需独立检查 '+n)
            elif p.is_file():
                add(n, p.stat().st_size)
        if wx:
            print('微信按 file/folder 排除规则估算，最终以开发者工具包体分析为准')
    else:
        archive = zipfile.ZipFile(root)
        print('ZIP SHA256', sha256(root))
        for info in archive.infolist():
            if stat.S_ISLNK(info.external_attr >> 16) or info.flag_bits & 1:
                errors.append('链接或加密条目 '+info.filename)
            elif not info.is_dir():
                add(info.filename, info.file_size)
            elif '..' in info.filename.split('/') or info.filename.startswith('/'):
                errors.append('目录越界 '+info.filename)
        if not errors and sum(files.values()) <= 256*1024*1024:
            broken = archive.testzip()
            if broken:
                errors.append('CRC 异常 '+broken)
        else:
            warnings.append('未执行全包 CRC 检查')

    print(len(files), '个文件，展开后', sum(files.values()), '字节')
    if len(files) != len({n.casefold() for n in files}):
        warnings.append('存在仅大小写不同的路径')
    if platform == 'toy' and len(files) > 10000:
        errors.append('Toy 文件超过 10000 个，请合并资源并核对平台限制')
    for n in files:
        p = PurePosixPath(n)
        if '.git' in p.parts or p.name.startswith('.env') or p.suffix.lower() in ('.key','.pem','.p12') or p.name in ('credentials.json','id_rsa'):
            errors.append('疑似私密或仓库文件 '+n)
        if p.name == '.DS_Store' or 'node_modules' in p.parts or p.suffix.lower() in ('.map','.zip','.docx','.ts','.tsx','.cjs','.mjs'):
            warnings.append('检查是否应从上传范围排除 '+n)
        if wx and p.parts[0] in ('toy','taptap','dist','bilibili','xhs'):
            warnings.append('疑似其他端构建 '+n)

    def read(name):
        if not files.get(name):
            errors.append('缺失或为空 '+name)
            return ''
        if files[name] > 16*1024*1024:
            warnings.append('文件较大，跳过解析 '+name)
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
                errors.append('小红书要求恰好一个 HTML 入口')
                pages = []
            if pages:
                entry = pages[0]
                prefix = posixpath.dirname(entry)
                prefix = prefix+'/' if prefix else ''
            for name in files:
                ext = PurePosixPath(name).suffix.lower()[1:]
                if ext not in allowed:
                    errors.append('小红书不支持文件 '+name)
                elif ext == 'js' and files[name]:
                    js = read(name)
                    if re.search(r'\b(localStorage|sessionStorage|indexedDB)\b', js):
                        warnings.append('核查容器存档兼容或迁移条件 '+name)
                    if re.search(r'\b(WebAssembly|SharedArrayBuffer|eval|new\s+Function)\b', js):
                        warnings.append('核查禁用能力 '+name)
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
                    errors.append("小红书禁止外部资源 "+str(u.hostname or u.scheme))
                elif not (platform=='toy' and u.hostname=='s1.hdslb.com' and u.path=='/bfs/seed/toy/app/sdk/toy-sdk.js'):
                    warnings.append('核对外部资源和 CSP '+str(u.hostname or u.scheme))
                continue
            n = posixpath.normpath(unquote(u.path))
            if n.startswith('/') or n=='..' or n.startswith('../'):
                errors.append('资源未使用包内相对路径 '+n)
            elif not files.get(prefix+n):
                errors.append('入口引用资源缺失或为空 '+n)
        print('仅检查入口静态引用，另测 JS 动态加载、CSS 与运行时请求')
    else:
        if not files.get('game.js'):
            errors.append('缺少有效 game.js')
        for name in (['game.json'] if wx else ['game.json','project.config.json']):
            raw = read(name)
            if raw:
                config = json.loads(raw)
                if not isinstance(config,dict):
                    errors.append(name+' 根应为对象')
                elif name=='game.json' and config.get('openDataContext'):
                    sub = config['openDataContext'].rstrip('/')+'/index.js'
                    if wx and not files.get(sub):
                        errors.append('缺少开放数据域入口 '+sub)
                    if not wx:
                        warnings.append('检查微信开放数据域残留')
    if archive:
        archive.close()
    for label,items in [('警告',warnings),('错误',errors)]:
        for item in items[:12]:
            print(label,item)
        if len(items)>12:
            print(label,'共',len(items),'项')
    print('本地结构检查', '失败' if errors else '通过', '警告',len(warnings))
    return int(bool(errors))


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('platform', choices=['toy','tap','wx','h5','xhs'])
    parser.add_argument('path', type=Path)
    args = parser.parse_args()
    try:
        sys.exit(check(args.platform,args.path))
    except (OSError,ValueError,RuntimeError,zipfile.BadZipFile,TypeError,AttributeError) as e:
        sys.exit('检查失败 '+str(e))
