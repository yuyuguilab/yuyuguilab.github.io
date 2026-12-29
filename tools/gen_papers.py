#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the paper landing pages — /papers/<slug>/ (English) and /zh/papers/<slug>/
(Chinese) — from the published state of the paper repositories on GitHub.

Why these pages exist: Google Scholar indexes a paper from a page that (a) carries the
three required Highwire tags (citation_title, citation_author, citation_publication_date),
(b) shows the author-written abstract, and (c) links the full-text PDF through
citation_pdf_url to a file in the SAME directory as the page. A cross-host PDF link is
ignored, and Zenodo itself is not crawled at all — so the PDFs live in this repository.

What is read, per paper, at the latest non-draft GitHub release tag (the published
state, never a local working tree):
  paper.tex | paper_en.tex, paper_zh.tex   title, author block, abstract
  README.md                                the canonical BibTeX block (concept DOI)
  .zenodo.json                             ORCID, affiliation, licence, keywords
  paper.pdf | paper_en.pdf, paper_zh.pdf   copied next to the landing page
GitHub Releases supplies the version list and dates (Asia/Shanghai).

Run after every paper release, then build and check:
  python3 tools/gen_papers.py && node tools/build.js && python3 tools/check_papers.py

Needs the `gh` CLI, authenticated with read access to yuyuguilab/*.
"""
import datetime
import html
import io
import json
import os
import re
import subprocess
import sys
import unicodedata
import zoneinfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OWNER = 'yuyuguilab'
SITE = 'https://yuyuguilab.github.io'
SH = zoneinfo.ZoneInfo('Asia/Shanghai')
MAX_PDF_BYTES = 5 * 1024 * 1024      # Google Scholar's per-file limit
LICENSE = {'cc-by-4.0': ('CC BY 4.0', 'https://creativecommons.org/licenses/by/4.0/'),
           'cc-by-sa-4.0': ('CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/')}

# repo name (= URL slug and directory name), explainer post slug on this site
# (same file name under source/_posts/ and source-en/_posts/); None = no explainer
PAPERS = [
    ('failure-data-audit', 'failure-data-audit'),
    ('practice-fitting-theory', 'agi-fitting-theory'),
    ('practice-fitting-methodology', 'fitting-methodology'),
    ('machine-heart-two-goals', 'machine-heart-two-goals'),
    ('four-concepts', 'four-concepts'),
    ('world-models', 'world-models'),
    ('embodied-intelligence', 'embodied-intelligence'),
    ('ai-always-a-tool', 'ai-always-a-tool'),
    ('agi-deconstruction', 'agi-deconstruction'),
    ('emotional-intelligence', 'emotional-intelligence'),
    ('social-intelligence', 'social-intelligence'),
    ('ai-generalization', 'ai-generalization'),
    ('reference-frames', 'reference-frames'),
]

LANGS = {
    'en': {'dir': 'source-en', 'prefix': '/papers/', 'tex': ('paper.tex', 'paper_en.tex'),
           'pdf_in': ('paper.pdf', 'paper_en.pdf'), 'pdf_out': 'paper.pdf'},
    'zh': {'dir': 'source', 'prefix': '/zh/papers/', 'tex': ('paper_zh.tex',),
           'pdf_in': ('paper_zh.pdf',), 'pdf_out': 'paper_zh.pdf'},
}


# ---------------------------------------------------------------- GitHub
def gh_json(path):
    out = subprocess.run(['gh', 'api', path], capture_output=True)
    if out.returncode != 0:
        sys.exit('gh api %s failed: %s' % (path, out.stderr.decode('utf-8', 'replace')[:300]))
    return json.loads(out.stdout.decode('utf-8'))


def gh_raw(repo, path, tag):
    out = subprocess.run(
        ['gh', 'api', '-H', 'Accept: application/vnd.github.raw',
         'repos/%s/%s/contents/%s?ref=%s' % (OWNER, repo, path, tag)], capture_output=True)
    return out.stdout if out.returncode == 0 else None


def sh_date(iso):
    dt = datetime.datetime.fromisoformat(iso.replace('Z', '+00:00')).astimezone(SH)
    return dt.date().isoformat()


def published_releases(repo):
    rel = [r for r in gh_json('repos/%s/%s/releases?per_page=100' % (OWNER, repo)) if not r['draft']]
    rel.sort(key=lambda r: tuple(int(x) for x in re.findall(r'\d+', r['tag_name'])))
    if not rel:
        sys.exit('%s: no published release' % repo)
    return rel


# ---------------------------------------------------------------- LaTeX
CJK = ((0x2013, 0x2014), (0x2026, 0x2026), (0x3000, 0x303F), (0x3400, 0x4DBF),
       (0x4E00, 0x9FFF), (0xF900, 0xFAFF), (0xFF00, 0xFFEF))
FMT = {'textbf': ('<strong>', '</strong>'), 'textit': ('<em>', '</em>'), 'emph': ('<em>', '</em>'),
       'texttt': ('<code>', '</code>')}
DROP1 = ('text', 'textsc', 'textrm', 'textsf', 'textnormal', 'textup', 'textmd', 'textsl',
         'mbox', 'textsuperscript', 'textsubscript', 'underline')
DROP0 = ('noindent', 'small', 'footnotesize', 'scriptsize', 'normalsize', 'large', 'Large',
         'centering', 'itshape', 'bfseries', 'mdseries', 'upshape', 'scshape', 'ttfamily',
         'rmfamily', 'sffamily', 'raggedright', 'hfill', 'strut')
ACCENT = {"'": 0x0301, '`': 0x0300, '^': 0x0302, '"': 0x0308, '~': 0x0303, '=': 0x0304,
          '.': 0x0307, 'c': 0x0327, 'v': 0x030C, 'u': 0x0306, 'H': 0x030B, 'r': 0x030A}
LETTER = {'i': 'i', 'j': 'j', 'o': 'ø', 'O': 'Ø', 'l': 'ł', 'L': 'Ł', 'aa': 'å', 'AA': 'Å',
          'ae': 'æ', 'AE': 'Æ', 'oe': 'œ', 'OE': 'Œ', 'ss': 'ß'}


def is_cjk(ch):
    return bool(ch) and any(lo <= ord(ch) <= hi for lo, hi in CJK)


def is_cjk_punct(ch):
    return bool(ch) and (0x3000 <= ord(ch) <= 0x303F or 0xFF00 <= ord(ch) <= 0xFFEF)


def brace_arg(src, cmd):
    """Argument of the first \\cmd{...}, with balanced braces; None if absent."""
    i = src.find('\\' + cmd + '{')
    if i < 0:
        return None
    i += len(cmd) + 2
    depth = 1
    for j in range(i, len(src)):
        if src[j] == '{':
            depth += 1
        elif src[j] == '}':
            depth -= 1
            if depth == 0:
                return src[i:j]
    raise ValueError('unbalanced braces in \\%s' % cmd)


def collapse_ws(s):
    """Collapse whitespace runs; drop them between two CJK characters or beside CJK
    punctuation (how xeCJK treats a source line break, so 中文 titles joined across
    lines stay unspaced)."""
    out, i, n = [], 0, len(s)
    while i < n:
        if not s[i].isspace():
            out.append(s[i])
            i += 1
            continue
        j = i
        while j < n and s[j].isspace():
            j += 1
        k = len(out)
        while k and out[k - 1] in '\x01\x02\x03\x04\x05\x06':
            k -= 1
        nxt = j
        while nxt < n and s[nxt] in '\x01\x02\x03\x04\x05\x06':
            nxt += 1
        if not (k and nxt < n and (is_cjk_punct(out[k - 1]) or is_cjk_punct(s[nxt])
                                   or (is_cjk(out[k - 1]) and is_cjk(s[nxt])))):
            out.append(' ')
        i = j
    return ''.join(out).strip()


def tex_fragment(seg):
    """One paragraph of LaTeX text mode -> HTML carrying only <em>/<strong>/<code>."""
    seg = re.sub(r'(?<!\\)%[^\n]*', '', seg)                      # comments
    seg = seg.replace('\\\\', '\n')                               # LaTeX line break
    seg = re.sub(r'\\(?=\s)', ' ', seg)                           # control space

    def math(m):
        inner = re.sub(r'\\(?:mathrm|text|mathit|mathbf|operatorname|textnormal)\{([^{}]*)\}', r'\1', m.group(1))
        for a, b in (('\\times', '×'), ('\\leq', '≤'), ('\\ge', '≥'), ('\\neq', '≠'),
                     ('\\%', '%'), ('\\,', ' '), ('\\;', ' '), ('\\ ', ' ')):
            inner = inner.replace(a, b)
        inner = inner.replace('{', '').replace('}', '')
        if '\\' in inner:
            raise ValueError('unsupported math: %r' % m.group(0))
        return '<em>%s</em>' % inner.strip() if re.fullmatch(r'[A-Za-z]', inner.strip()) else inner.strip()

    seg = re.sub(r'\$([^$]+)\$', math, seg)
    seg = re.sub(r'\\\((.*?)\\\)', lambda m: ' ' + m.group(1) + ' ', seg)
    for k, (o, c) in enumerate(FMT.values()):                     # innermost first
        pat = re.compile(r'\\(%s)\{([^{}]*)\}' % '|'.join(
            cmd for cmd, tag in FMT.items() if tag == (o, c)))
        while True:
            m = pat.search(seg)
            if not m:
                break
            seg = seg[:m.start()] + chr(1 + 2 * k) + m.group(2) + chr(2 + 2 * k) + seg[m.end():]
    for cmd in DROP1:
        seg = re.sub(r'\\%s\{([^{}]*)\}' % cmd, r'\1', seg)
    seg = re.sub(r"\\(['`^\"~=.cvuHr])(?:\{([A-Za-z])\}|([A-Za-z])(?![A-Za-z]))",
                 lambda m: unicodedata.normalize('NFC', (m.group(2) or m.group(3)) + chr(ACCENT[m.group(1)])), seg)
    seg = re.sub(r'\\(%s)\b' % '|'.join(sorted(LETTER, key=len, reverse=True)),
                 lambda m: LETTER[m.group(1)], seg)
    seg = re.sub(r'\\(?:%s)\b' % '|'.join(DROP0), '', seg)
    for a, b in (('---', '\x00em\x00'), ('--', '\x00en\x00'), ('``', '\x00lq\x00'), ("''", '\x00rq\x00'),
                 ('\\dots', '\x00ldots\x00'), ('\\ldots', '\x00ldots\x00'), ('\\textendash', '\x00en\x00'),
                 ('\\textemdash', '\x00em\x00'), ('\\%', '%'), ('\\&', '&'), ('\\_', '_'), ('\\#', '#'),
                 ('\\$', '$'), ('\\{', '{'), ('\\}', '}'), ('\\textbackslash', '\\'),
                 ('\\newline', ' '), ('\\linebreak', ' '), ('\\pagebreak', ' '), ('~', ' ')):
        seg = seg.replace(a, b)
    seg = re.sub(r'\\[ ,:;!?]', ' ', seg)
    left = sorted(set(re.findall(r'\\[A-Za-z]+', seg)))
    if left:
        raise ValueError('unsupported LaTeX in abstract/title: %s' % left)
    seg = seg.replace('{', '').replace('}', '')
    seg = collapse_ws(seg)
    seg = html.escape(seg, quote=False)
    for k, (o, c) in enumerate(FMT.values()):
        seg = seg.replace(chr(1 + 2 * k), o).replace(chr(2 + 2 * k), c)
    return re.sub(r'\x00(\w+)\x00', lambda m: {'em': '—', 'en': '–', 'lq': '“', 'rq': '”', 'ldots': '…'}[m.group(1)], seg)


def plain(fragment_html):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', fragment_html)).strip()


def abstract_paras(tex):
    """The abstract environment as a list of HTML paragraphs."""
    env = re.search(r'\\begin\{abstract\}(.*)\\end\{abstract\}', tex, re.S)
    if not env:
        raise ValueError('no abstract environment')
    return [tex_fragment(p) for p in
            re.split(r'\n\s*\n', env.group(1).replace('\\par', '\n\n').strip()) if p.strip()]


def paper_text(tex):
    title = plain(tex_fragment(brace_arg(tex, 'title')))
    paras = abstract_paras(tex)
    abstract = ''.join('<p>%s</p>' % p for p in paras)
    author = re.sub(r'(?<!\\)%[^\n]*', '', brace_arg(tex, 'author'))
    author = re.sub(r'\\(?:texttt|thanks|href)\{[^{}]*\}(?:\{[^{}]*\})?', '', author)
    parts = [plain(tex_fragment(p)) for p in re.split(r'\\\\', author)]
    parts = [p for p in parts if p]
    if len(parts) < 2 or not title or not paras:
        raise ValueError('could not parse title/author/abstract')
    return title, parts[0], ' '.join(parts[1:]), abstract


def bibtex_of(readme):
    blocks = re.findall(r'```(?:bibtex|bib)\s*\n(.*?)```', readme, re.S)
    if not blocks:
        raise ValueError('README has no bibtex block')
    lines = []
    for line in blocks[0].strip('\n').splitlines():
        s = line.strip()
        if '=' not in s and lines and not s.startswith('@') and s != '}':
            lines[-1] += ' ' + s                                      # wrapped field value
        else:
            lines.append(line)
    block = '\n'.join(l.rstrip() for l in lines)
    doi = re.search(r'^\s*doi\s*=\s*\{([^{}]+)\}', block, re.M)
    return block, (doi.group(1).strip() if doi else None)


# ---------------------------------------------------------------- output
def q(s):
    """YAML/JSON double-quoted scalar."""
    return json.dumps(s, ensure_ascii=False)


def teaser(text, zh, limit=240):
    """Meta description: the abstract cut at the latest sentence end within `limit`
    characters (preferring one past 100 characters), else at a word/character boundary."""
    if len(text) <= limit:
        return text
    head = text[:limit]
    ends = [m.end() for m in re.finditer(r'[。！？]' if zh else r'\.(?= [A-Z“])', head)]
    pos = max([p for p in ends if p >= 100], default=max(ends) if ends else 0)
    if pos:
        return head[:pos].rstrip()
    return head + '…' if zh else head.rsplit(' ', 1)[0].rstrip(',;:') + '…'


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    old = io.open(path, encoding='utf-8').read() if os.path.exists(path) else None
    if old != text:
        io.open(path, 'w', encoding='utf-8').write(text)
        return True
    return False


def write_bytes(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not (os.path.exists(path) and io.open(path, 'rb').read() == data):
        io.open(path, 'wb').write(data)
        return True
    return False


def collect(repo, explainer):
    rel = published_releases(repo)
    latest = rel[-1]
    tag = latest['tag_name']
    paper = {'repo': repo, 'explainer': explainer, 'tag': tag,
             'first': sh_date(rel[0]['published_at']), 'latest': sh_date(latest['published_at'])}
    zen = json.loads(gh_raw(repo, '.zenodo.json', tag).decode('utf-8'))
    paper['keywords'] = [str(k) for k in zen.get('keywords', [])]
    lic = str(zen.get('license', 'cc-by-4.0')).lower()
    paper['license'], paper['license_url'] = LICENSE.get(lic, (lic, ''))
    if lic not in LICENSE:
        print('  note: unknown licence id %r' % lic)
    creator = (zen.get('creators') or [{}])[0]
    paper['affiliation'] = creator.get('affiliation') or 'YYG Strategy Lab'
    paper['orcid'] = creator.get('orcid') or ''
    if zen.get('version') and zen['version'] != tag:
        print('  note: .zenodo.json version %s != release tag %s' % (zen['version'], tag))
    readme = gh_raw(repo, 'README.md', tag).decode('utf-8')
    paper['bibtex'], paper['doi'] = bibtex_of(readme)
    if not paper['doi'] or not re.match(r'^10\.\d{4,9}/\S+$', paper['doi']):
        raise ValueError('no concept DOI in the README BibTeX block')
    paper['license_url'] = paper['license_url'] or 'https://doi.org/' + paper['doi']
    for lang, cfg in LANGS.items():
        for name in cfg['tex']:
            raw = gh_raw(repo, name, tag)
            if raw:
                break
        else:
            raise ValueError('no %s tex file at %s' % (lang, tag))
        d = paper.setdefault(lang, {})
        try:
            d['title'], d['author'], d['affiliation'], d['abstract'] = paper_text(raw.decode('utf-8'))
        except ValueError as exc:
            # Some papers define their abstract's counts as LaTeX numeric macros (\NDocs{} etc.).
            # For those, take the already-expanded abstract from .zenodo.json of the same tag,
            # while keeping title/author/affiliation from the tex source.
            if 'unsupported LaTeX in abstract/title' not in str(exc):
                raise
            d['title'] = plain(tex_fragment(brace_arg(raw.decode('utf-8'), 'title')))
            author = re.sub(r'(?<!\\)%[^\n]*', '', brace_arg(raw.decode('utf-8'), 'author'))
            author = re.sub(r'\\(?:texttt|thanks|href)\{[^{}]*\}(?:\{[^{}]*\})?', '', author)
            parts = [plain(tex_fragment(x)) for x in re.split(r'\\\\', author)]
            parts = [x for x in parts if x]
            d['author'], d['affiliation'] = parts[0], ' '.join(parts[1:])
            if lang == 'en':
                abs_text = zen.get('description', '')
                d['abstract'] = '<p>%s</p>' % html.escape(abs_text, quote=False) if abs_text else ''
            else:
                zh_ads = [x['description'] for x in zen.get('additional_descriptions', [])
                          if re.search(r'[\u4e00-\u9fff]', x.get('description', ''))]
                d['abstract'] = ''.join('<p>%s</p>' % html.escape(a, quote=False) for a in zh_ads)
            if not d['abstract']:
                raise
            print('  note: %s abstract taken from .zenodo.json (numeric macros in tex)' % lang)
        if d['affiliation'] and not paper.get('affiliation'):
            paper['affiliation'] = d['affiliation']
        for name in cfg['pdf_in']:
            pdf = gh_raw(repo, name, tag)
            if pdf:
                break
        if not pdf or not pdf.startswith(b'%PDF'):
            raise ValueError('no %s PDF at %s' % (lang, tag))
        if len(pdf) > MAX_PDF_BYTES:
            raise ValueError('%s PDF is %.1f MB, over the 5 MB limit' % (lang, len(pdf) / 1e6))
        d['pdf'] = pdf
    if zen.get('title') != paper['en']['title']:
        print('  note: .zenodo.json title differs from the paper.tex title')
    bib_title = re.search(r'^\s*title\s*=\s*\{(.*)\},?\s*$', paper['bibtex'], re.M)
    if not bib_title or re.sub(r'\s+', ' ', bib_title.group(1)).strip() != paper['en']['title']:
        raise ValueError('README BibTeX title differs from paper.tex title:\n  %s\n  %s' % (
            bib_title and bib_title.group(1), paper['en']['title']))
    return paper


def landing(paper, lang):
    olk = 'zh' if lang == 'en' else 'en'          # the other edition
    cfg, d, o_cfg = LANGS[lang], paper[lang], LANGS[olk]
    pdf_url = SITE + cfg['prefix'] + paper['repo'] + '/' + cfg['pdf_out']
    desc = plain(d['abstract'])
    cut = teaser(desc, lang == 'zh')
    pub = {
        'slug': paper['repo'], 'lang': lang, 'repo': paper['repo'],
        'first_published': paper['first'], 'doi': paper['doi'],
        'pdf': cfg['pdf_out'], 'author_display': d['author'],
        'affiliation': d['affiliation'] or paper['affiliation'],
        'orcid': paper['orcid'], 'license': paper['license'], 'license_url': paper['license_url'],
        'keywords': paper['keywords'],
        'repo_url': 'https://github.com/%s/%s' % (OWNER, paper['repo']),
        'abstract': d['abstract'], 'bibtex': paper['bibtex'],
        'other': {'title': paper[olk]['title'], 'page': SITE + o_cfg['prefix'] + paper['repo'] + '/',
                  'pdf': SITE + o_cfg['prefix'] + paper['repo'] + '/' + o_cfg['pdf_out']},
        'explainer': paper['explainer'],
    }
    fm = [
        '---', 'title: %s' % q(d['title']), 'layout: paper',
        'date: %s 00:00:00' % paper['first'], 'updated: %s 00:00:00' % paper['latest'],
        'description: %s' % q(cut), 'paper: %s' % json.dumps(pub, ensure_ascii=False),
        'citation_title: %s' % q(d['title']), 'citation_author: "Yugui Yu"',
        'citation_publication_date: "%s"' % paper['first'].replace('-', '/'),
        'citation_online_date: "%s"' % paper['latest'].replace('-', '/'),
        'citation_doi: "%s"' % paper['doi'], 'citation_abstract: %s' % q(desc),
        'citation_keywords: %s' % json.dumps(paper['keywords'], ensure_ascii=False),
        'citation_pdf_url: "%s"' % pdf_url, '---', '',
    ]
    return '\n'.join(fm), d['pdf'], cfg


def index_page(papers, lang):
    zh = lang == 'zh'
    head = [
        '---', 'title: "%s"' % ('论文' if zh else 'Papers'), 'layout: page',
        'description: %s' % q('余玉桂（余玉桂战略研究室）的论文预印本：每篇有独立落地页，含摘要、PDF、DOI 与引用方式。'
                             if zh else 'Preprints by Yugui Yu (YYG Strategy Lab). Each paper has its own landing page with '
                                       'the abstract, the PDF, the DOI and a citation.'),
        '---', '',
        ('余玉桂（余玉桂战略研究室）的论文预印本。每篇论文有独立落地页，含摘要、PDF、DOI 与引用方式。' if zh else
         'Preprints by Yugui Yu (YYG Strategy Lab). Each paper has its own landing page with the abstract, the PDF, the DOI and a citation.'),
        '',
    ]
    olk = 'en' if zh else 'zh'                  # the other edition
    o_cfg = LANGS[olk]
    # 条目放静态信息（题名/别名/首发日期/PDF/DOI）——版本号与更新时间不入列表页，
    # 论文发新版时列表页文字不需要跟着改。
    for p in sorted(papers, key=lambda p: p['first'], reverse=True):
        here, other = p[lang], p[olk]
        cfg = LANGS[lang]
        base = cfg['prefix'] + p['repo'] + '/'
        other_pdf = o_cfg['prefix'] + p['repo'] + '/' + o_cfg['pdf_out']
        kind = '预印本' if zh else 'Preprint'
        pub = ('%s 发布' % p['first']) if zh else ('Published %s' % p['first'])
        other_label = '英文版 PDF' if zh else 'Chinese edition (PDF)'
        head += ['### [%s](%s)' % (here['title'], base), '',
                 other['title'], '',
                 '%s · %s · [PDF](%s) · [%s](%s) · DOI [%s](https://doi.org/%s)' % (
                     kind, pub, base + cfg['pdf_out'], other_label, other_pdf, p['doi'], p['doi']), '']
    return '\n'.join(head)


def main():
    papers = []
    for repo, explainer in PAPERS:
        for sub in ('source-en/_posts', 'source/_posts'):
            if explainer and not os.path.exists(os.path.join(ROOT, sub, explainer + '.md')):
                sys.exit('%s: explainer %s/%s.md not found' % (repo, sub, explainer))
        print('%-32s %s' % (repo, '…'), end='', flush=True)
        p = collect(repo, explainer)
        papers.append(p)
        print('%s  %s → %s  %d kw  PDF en %.0fKB zh %.0fKB' % (
            p['tag'], p['first'], p['latest'], len(p['keywords']),
            len(p['en']['pdf']) / 1024, len(p['zh']['pdf']) / 1024))
    changed = 0
    for p in papers:
        for lang in LANGS:
            text, pdf, cfg = landing(p, lang)
            d = os.path.join(ROOT, cfg['dir'], 'papers', p['repo'])
            changed += write_bytes(os.path.join(d, cfg['pdf_out']), pdf)
            changed += write(os.path.join(d, 'index.md'), text)
    for lang, cfg in LANGS.items():
        changed += write(os.path.join(ROOT, cfg['dir'], 'papers', 'index.md'), index_page(papers, lang))
    for cfg in LANGS.values():
        base = os.path.join(ROOT, cfg['dir'], 'papers')
        if os.path.isdir(base):
            for name in os.listdir(base):
                if os.path.isdir(os.path.join(base, name)) and name not in [p['repo'] for p in papers]:
                    print('  stale: %s/%s is not in PAPERS' % (cfg['dir'], name))
    print('%d files written/updated (%d papers × 2 languages + 2 index pages)' % (changed, len(papers)))


if __name__ == '__main__':
    main()
