"""Render bilingual source registers. Python 3.10+, standard library."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).resolve().parent
rows = json.loads((root/'claims.json').read_text(encoding='utf8'))
families = dict(basics='Foundations / 基础问题', cycles='Cycles and circulants / 环与循环图',
    paths='Paths and spin chains / 路径与自旋链', groups='Cayley graphs and schemes / Cayley 图与结合方案',
    products='Products and grids / 积图与网格', local='Local and weighted models / 局部与带权模型',
    tools='Transferable methods and resources / 可迁移方法与资源')
topics = dict(I='Instantaneous / 瞬时', R='Random time / 随机时间', E='Approximate / 近似',
    C='Cesàro / 长时间平均', S='Resources / 采样资源', D='Spectral tests / 谱判据', L='Local / 局部')
methods = dict(spectral='Projectors / 谱投影', tensor='Tensor products / 张量积',
    characters='Fourier characters / 傅里叶特征标', arithmetic='Arithmetic and transcendence / 算术与超越性',
    moments='Moment constraints / 矩约束', convex='Convex geometry / 凸几何', algebra='Polynomial and matrix methods / 多项式与矩阵',
    representation='Group representations / 群表示', interval='Interval certificates / 区间证书', protocol='Measurement protocols / 测量协议')
states = dict(settled='Established / 已解决', claimed='Reported solution / 已报告解决', conditional='Conditional / 条件性',
    partial='Partial or scoped / 部分或限域', disputed='Correction or dispute / 更正或争议', open='Open in scope / 检索范围内开放')
evidence = dict(J='Journal or proceedings / 期刊或会议', P='Preprint / 预印本', R='Other public record / 其他公开记录',
    X='Computational evidence / 计算证据', L='Formal proof reported / 有形式化记录', V='External check or reading / 有外部核查或审读')
assert len(rows)==len({r['id'] for r in rows})
for r in rows:
    assert re.fullmatch('[A-Z][0-9]{2,}', r['id']) and r['family'] in families and r['status'] in states
    assert r['sources'] and r['credit'] and r['zh'] and r['en']
    for k, choices in [('evidence',evidence),('methods',methods),('topics',topics)]:
        assert r[k] and set(r[k]) <= choices.keys(), r['id']
    for url in r['sources']+r['code']+r['review']:
        u = urlsplit(url)
        assert u.scheme=='https' and u.hostname and not u.username and ' ' not in url, url


record_ids = {r['id'] for r in rows}
def link_mentions(sentence):
    """Resolve explicit claim IDs only, including IDs next to Chinese text."""
    def link(match):
        key = match.group()
        return f'[{key}](#{key.lower()})' if key in record_ids else key
    return re.sub(r'(?<![A-Za-z0-9])[A-Z][0-9]{2,}(?![A-Za-z0-9])', link, sentence)


def source_label(url):
    parts = urlsplit(url)
    host = parts.hostname
    path = parts.path.strip('/').split('/')
    if host == 'github.com' and len(path) >= 2:
        if len(path) >= 4 and path[2] in ('issues', 'pull'):
            return f'{path[0]} #{path[3]}'
        if len(path) >= 5 and path[2:4] == ['releases','download']:
            return path[-1]
        if len(path) > 2 and path[2] == 'blob':
            return path[-1]
        return path[0] + '/' + path[1] if len(path[1]) < 44 else path[0]
    if host == 'doi.org':
        return '/'.join(path)
    if host == 'arxiv.org':
        return path[-1] + (' ' + parts.fragment if parts.fragment else '')
    return host.removeprefix('www.')


def render(zh):
    def t(s):
        return s.split(' / ')[int(zh)]
    suffix = '.zh-CN.md' if zh else '.md'
    alt = '.md' if zh else '.zh-CN.md'
    def links(data):
        return ' · '.join(f"[{r['id']}](#{r['id'].lower()})" for r in data)
    lines = ['# '+t('Evidence register / 证据与来源目录'),
        f"[{t('Map / 地图')}](README{suffix}) · [{t('中文 / English')}](evidence{alt}) · [{t('Priorities / 优先问题')}](frontier{suffix}) · [{t('Attribution / 归属核查')}](sources{suffix}) · [JSON](claims.json)",
        f"{max(r['checked'] for r in rows)} · {len(rows)} "+t('records. Multiple records can concern one claim. A dash means no matching code was located. / 条记录。同一命题可有多条记录。横线表示本次未定位到对应代码。'),
        t('Publication, formalization and external reading are independent attributes. See each entry for the scope of a check. / 发表、形式化和外部审读是独立属性。核查范围以各条说明为准。')]
    for label,key,choices in [('Families / 图族','family',families),('Questions / 问题','topics',topics),
          ('Methods / 方法','methods',methods),('Status / 结论状态','status',states),('Evidence / 证据','evidence',evidence)]:
        lines.append('## '+t(label))
        table=['| '+t(label)+' | ID |','|---|---|']
        for k,v in choices.items():
            chosen=[r for r in rows if (r[key]==k if isinstance(r[key],str) else k in r[key])]
            table.append(f"| {k+' · ' if len(k)==1 else ''}{t(v)} | {links(chosen)} |")
        lines.append('\n'.join(table))
    for fam,title in families.items():
        lines.append('## '+t(title))
        for r in sorted((x for x in rows if x['family']==fam),key=lambda x:(x['year'],x['id'])):
            lines.extend(['### '+r['id'],f"**{r['year']} · {r['locator']}**  \n"+', '.join(r['credit']),
                '**'+t(states[r['status']])+'** · '+'+'.join(r['evidence'])+' · '+', '.join(t(methods[k]) for k in r['methods']),
                link_mentions(r['zh' if zh else 'en'])])
            refs=[]
            for field,lbl in [('sources','Source / 原文'),('code','Code / 代码'),('review','Review / 核查')]:
                for i,url in enumerate(r[field],1):
                    tag = source_label(url)
                    refs.append(f'[{t(lbl)} {i} · {tag}]({url})')
                if field=='code' and not r[field]:
                    refs.append(t('Code — / 代码 —'))
            lines.append(' · '.join(refs))
    lines.append('## '+t('Authors, accounts and projects / 研究者、账号与项目'))
    lines.append('\n'.join(['| '+t('Credit / 归属')+' | ID |','|---|---|']+
        [f"| {name} | "+links([r for r in rows if name in r['credit']])+' |'
         for name in sorted({name for r in rows for name in r['credit']},key=str.casefold)]))
    path = root/('evidence'+suffix)
    out='\n\n'.join(lines)+'\n'
    if '--check' in sys.argv:
        assert path.read_text(encoding='utf8')==out, path
    else:
        path.write_text(out,encoding='utf8')
    print(path.name,len(rows))


for chinese in (False,True):
    render(chinese)
