"""Build public Markdown copies only from the explicit reviewed manifest.

Run `python scripts/sync_notes.py`, or just `mkdocs build/serve/gh-deploy`.
No Git operations happen here. Original notes are never modified by this script.
"""
import hashlib
import json
import logging
import os
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote, unquote

LOG = logging.getLogger('mkdocs.sync-notes')
IMAGE_EXTENSIONS = {'.png','.jpg','.jpeg','.svg','.gif','.webp','.bmp','.avif'}
DENIED = {'project','research','实验','homework','os-26fall','re','node_modules','.git'}
CODE = re.compile(r'(?ms)^[ \t]*(?:> ?)*(`{3,}|~{3,})[^\n]*\n.*?^[ \t]*(?:> ?)*\1[ \t]*$')

def normalize_math(text):
    """Separate display math from prose, while keeping fenced examples literal."""
    def prose(part):
        lines=part.splitlines(keepends=True)
        result=[]
        opened=False
        for index,line in enumerate(lines):
            token=re.match(r'^([ \t]*(?:>[ \t]*)*)\$\$(.*?)\$\$[ \t]*\n?$',line)
            delimiter=re.match(r'^([ \t]*(?:>[ \t]*)*)\$\$[ \t]*\n?$',line)
            if token or delimiter:
                prefix=(token or delimiter)[1]
                blank=prefix.rstrip()+'\n'
                next_is_blank=index+1<len(lines) and not lines[index+1].strip(' \t\r\n>')
                if not opened and result and result[-1].strip(' \t\r\n>'):result.append(blank)
                result.append(line)
                if token:
                    if not next_is_blank:result.append(blank)
                else:
                    opened=not opened
                    if not opened and not next_is_blank:result.append(blank)
            else:
                # Double dollars embedded in a sentence denote inline content here.
                line=re.sub(r'\$\$([^$\n]+)\$\$',r'$\1$',line)
                result.append(line)
        if opened:raise RuntimeError('Unmatched display-math delimiter; check the source note.')
        return ''.join(result)
    parts=[];offset=0
    for match in CODE.finditer(text):
        parts.extend([prose(text[offset:match.start()]),match[0]]);offset=match.end()
    parts.append(prose(text[offset:]))
    return ''.join(parts)

def write_changed(path, data):
    if path.is_file() and path.read_bytes() == data:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name+'.sync-tmp')
    temporary.write_bytes(data)
    temporary.replace(path)
    return True

def sync(root):
    root = Path(root).resolve()
    manifest = json.loads((root/'publish-manifest.json').read_text(encoding='utf-8'))
    notes = manifest['notes']
    docs = root/'docs'
    source_targets={(root/n['source']).resolve(): n['target'] for n in notes}
    targets={n['target']: n['target'] for n in notes}
    targets.update({n['target'].replace('_',' '): n['target'] for n in notes})
    if any(' ' in n['target'] for n in notes):
        raise RuntimeError('Publication targets must use underscores instead of spaces.')
    expected_count = len(notes)
    present = [n for n in notes if (root/n['source']).is_file()]
    if not present:
        LOG.info('Local sources unavailable; using committed publication copies.')
        return
    if len(present) != expected_count:
        missing = [n['source'] for n in notes if not (root/n['source']).is_file()]
        raise RuntimeError('Partial local note tree; sync stopped. Missing: '+', '.join(missing))

    by_name = defaultdict(list)
    asset_roots = {root/p for p in ['attachments','assets','images']}
    for n in notes:
        parent=(root/n['source']).parent
        asset_roots.update([parent/'images',parent/'assets'])
    for folder in sorted(asset_roots):
        if not folder.is_dir(): continue
        for base, dirs, files in os.walk(folder):
            dirs[:] = [d for d in dirs if d.casefold() not in DENIED and not d.startswith('.')]
            for name in files:
                path=Path(base)/name
                if path.suffix.lower() in IMAGE_EXTENSIONS:
                    by_name[name.casefold()].append(path)
    planned = {}
    errors = []
    for note in notes:
        source=(root/note['source']).resolve()
        destination=(docs/note['target']).resolve()
        if not source.is_relative_to(root) or not destination.is_relative_to(docs):
            raise RuntimeError('Manifest path outside the note workspace.')
        if any(part.casefold() in DENIED for part in source.relative_to(root).parts):
            raise RuntimeError('Project path is not allowed: '+note['source'])

        def image_url(raw):
            raw = raw.strip()
            if re.match(r'^(?:https?:|data:|//)',raw,re.I): return raw
            clean=unquote(raw).replace('\\','/').split('#')[0].split('?')[0]
            candidates=[]
            for p in [source.parent/clean,root/clean]:
                if p.is_file():
                    candidates=[p.resolve()]; break
            if not candidates: candidates=by_name.get(Path(clean).name.casefold(),[])
            candidates=list(dict.fromkeys(candidates))
            fingerprints={}
            for p in candidates:
                if not p.is_relative_to(root) or any(part.casefold() in DENIED for part in p.relative_to(root).parts):
                    errors.append(f'{note["source"]}: excluded attachment {raw}');return raw
                data=p.read_bytes();digest=hashlib.sha256(data).hexdigest()
                fingerprints[digest]=(p,data)
            if len(fingerprints)!=1:
                errors.append(f'{note["source"]}: missing or ambiguous image {raw}');return raw
            digest,(path,data)=next(iter(fingerprints.items()))
            asset=docs/'assets'/(digest[:24]+path.suffix.lower())
            planned[asset]=data
            return quote(os.path.relpath(asset,destination.parent).replace('\\','/'),safe='/')

        def transform(text):
            def wiki(m):
                target,_,size=m[1].partition('|')
                if Path(target).suffix.lower() not in IMAGE_EXTENSIONS:
                    errors.append(f'{note["source"]}: unsupported embed {target}');return m[0]
                result=f'![]({image_url(target)})'
                if re.fullmatch(r'\d+(?:x\d+)?',size): result+='{{ width="{}" }}'.format(size.split('x')[0])
                return result
            def standard(m):
                raw=m[2]
                if re.match(r'^(?:https?:|data:|//)',raw,re.I):return m[0]
                target=raw[1:raw.index('>')] if raw.startswith('<') else re.sub(r'\s+[\"\x27].*$', '',raw)
                return '!['+m[1]+']('+image_url(target)+')'
            text=re.sub(r'!\[([^\]]*)\]\((<[^>]+>|(?:\\.|[^)\n])+)\)',standard,text)
            def html(m):return m[1]+image_url(m[2])+m[3]
            text=re.sub(r'(<img\b[^>]*\bsrc=[\"\x27])([^\"\x27]+)([\"\x27])',html,text,flags=re.I)
            def note_link(m):
                raw=m[2]
                if re.match(r'^(?:[a-z]+:|//|#)',raw,re.I):return m[0]
                clean,separator,fragment=unquote(raw.strip('<>')).partition('#')
                target=source_targets.get((source.parent/clean).resolve())
                if target is None:
                    relative=os.path.normpath(str(Path(note['target']).parent/clean)).replace('\\','/')
                    target=targets.get(relative)
                if target is None:return m[0]
                link=quote(os.path.relpath(docs/target,destination.parent).replace('\\','/'),safe='/')
                return '['+m[1]+']('+link+(separator+fragment if separator else '')+')'
            text=re.sub(r'(?<!!)\[([^\]]*)\]\((<[^>]+>|[^)\n]+)\)',note_link,text)
            return re.sub(r'!\[\[([^\]]+)\]\]',wiki,text)
        text=normalize_math(source.read_text(encoding='utf-8-sig'))
        parts=[];offset=0
        for match in CODE.finditer(text):
            parts.extend([transform(text[offset:match.start()]),match[0]]);offset=match.end()
        parts.append(transform(text[offset:]))
        planned[destination]=''.join(parts).encode('utf-8')
    if errors: raise RuntimeError('Attachment validation failed; no files written:\n'+'\n'.join(errors))
    home=['# 课程笔记','','像一只🐖一样吃吃睡睡🧠糊涂','','| 课程 | 内容概览 | 篇数 |','| --- | --- | ---: |']
    for course in manifest['courses']:
        selected=[n for n in notes if n['course']==course['directory']]
        overview=['# '+course['title'],'',course['description'],'',f'当前收录 **{len(selected)} 篇**笔记。','','## 章节目录','']
        for n in selected:
            link=quote(os.path.relpath(docs/n['target'],docs/course['directory']).replace('\\','/'),safe='/')
            overview.append(f'- [{n["title"]}]({link})')
        planned[docs/course['directory']/'index.md']=('\n'.join(overview)+'\n').encode('utf-8')
        home.append(f'| [{course["title"]}]({quote(course["directory"],safe="/")}/index.md) | {course["description"]} | {len(selected)} |')
    planned[docs/'index.md']=('\n'.join(home)+'\n').encode('utf-8')
    changed=sum(write_changed(p,data) for p,data in planned.items())
    LOG.info('Synced %s approved notes; %s files changed.',expected_count,changed)
    print(f'Sync: {expected_count} approved notes; {changed} files changed.')

if __name__ == '__main__':
    sync(Path(__file__).resolve().parents[1])
