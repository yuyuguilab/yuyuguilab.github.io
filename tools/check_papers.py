#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Check the built paper landing pages against Google Scholar's inclusion guidelines.

Run after `node tools/build.js`:
  python3 tools/check_papers.py             # offline, on public/
  python3 tools/check_papers.py --online    # also resolve every external link (DOI, ORCID, GitHub, licence)
  python3 tools/check_papers.py --live      # after publishing: live pages and PDFs match the local build

Per landing page — public/papers/<slug>/index.html and public/zh/papers/<slug>/index.html:
  1. the three required metas are present: citation_title, citation_author,
     citation_publication_date (Y/M/D or a bare year)
  2. citation_pdf_url is absolute, on this site, and names a file in the SAME directory
     as the page (Scholar ignores a PDF that lives elsewhere)
  3. that PDF exists, starts with %PDF and is at most 5 MB
  4. the PDF is text-searchable and is the right paper: the text of its first two pages
     contains the title, whitespace-insensitive
  5. the title is the page's <h1>, and the abstract is visible in the body
  6. every site-internal link on the page resolves to a file under public/
Site-wide:
  7. sitemap.xml lists every paper page; robots.txt allows crawling
  8. each index page (/papers/, /zh/papers/) links to all of its landing pages, so every
     paper is reachable from the nav in three clicks
Exit status is 1 when any check fails.
"""
import html
import io
import os
import re
import subprocess
import sys
import unicodedata
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC = os.path.join(ROOT, 'public')
SITE = 'https://yuyuguilab.github.io'
MAX_PDF_BYTES = 5 * 1024 * 1024
REQUIRED = ('citation_title', 'citation_author', 'citation_publication_date')
INDEX = {'/papers/': os.path.join(PUBLIC, 'papers'), '/zh/papers/': os.path.join(PUBLIC, 'zh', 'papers')}
LIGATURE = {'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl', '–': '-', '—': '-'}


def read(path):
    return io.open(path, encoding='utf-8').read()


def squash(s):
    """Compare ignoring whitespace, ligatures and dash width (pdftotext rewraps lines)."""
    for a, b in LIGATURE.items():
        s = s.replace(a, b)
    return re.sub(r'\s+', '', unicodedata.normalize('NFC', s))


def metas(doc):
    return {m.group(1): html.unescape(m.group(2)) for m in
            re.finditer(r'<meta name="(citation_[a-z_]+)" content="([^"]*)"', doc)}


def local_path(url_path):
    """URL path on this site -> file under public/ ('' if it does not exist)."""
    p = urllib.parse.urlsplit(url_path).path
    rel = urllib.parse.unquote(p).lstrip('/')
    for cand in (rel, os.path.join(rel, 'index.html')):
        full = os.path.join(PUBLIC, cand)
        if os.path.isfile(full):
            return full
    return ''


def check_page(path, prefix, problems):
    rel = os.path.relpath(path, PUBLIC)
    doc = read(path)
    meta = metas(doc)

    def bad(msg):
        problems.append('%s: %s' % (rel, msg))

    for key in REQUIRED:
        if not meta.get(key):
            bad('missing %s' % key)
    if meta.get('citation_publication_date') and not re.fullmatch(
            r'\d{4}(/\d{1,2}/\d{1,2})?', meta['citation_publication_date']):
        bad('citation_publication_date %r is not Y/M/D' % meta['citation_publication_date'])

    pdf_url = meta.get('citation_pdf_url', '')
    parts = urllib.parse.urlsplit(pdf_url)
    if parts.scheme != 'https' or parts.netloc != 'yuyuguilab.github.io':
        bad('citation_pdf_url is not an absolute URL on this site: %r' % pdf_url)
        return
    page_dir = os.path.dirname(parts.path)
    if os.path.dirname(parts.path) != '/' + os.path.dirname(rel).replace(os.sep, '/'):
        bad('citation_pdf_url %r is not in the page directory %r' % (parts.path, '/' + os.path.dirname(rel)))
    pdf = local_path(pdf_url)
    if not pdf:
        bad('PDF not built: %s' % parts.path)
        return
    data = io.open(pdf, 'rb').read()
    if not data.startswith(b'%PDF'):
        bad('%s is not a PDF' % os.path.basename(pdf))
    if len(data) > MAX_PDF_BYTES:
        bad('%s is %.1f MB, over the 5 MB limit' % (os.path.basename(pdf), len(data) / 1e6))

    title = meta.get('citation_title', '')
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', doc, re.S)
    if not h1 or html.unescape(h1.group(1)).strip() != title:
        bad('<h1> differs from citation_title')
    body = squash(re.sub(r'<[^>]+>', '', doc.split('<body', 1)[-1]))
    abstract = squash(meta.get('citation_abstract', ''))
    if len(abstract) < 80 or abstract[:40] not in body:
        bad('abstract is not visible in the page body')
    if 'noindex' in doc:
        bad('page carries a noindex directive')

    out = subprocess.run(['pdftotext', '-l', '2', pdf, '-'], capture_output=True)
    text = squash(out.stdout.decode('utf-8', 'replace'))
    if len(text) < 200:
        bad('%s has almost no extractable text (not text-searchable)' % os.path.basename(pdf))
    elif squash(title)[:14] not in text:
        bad('%s: title not found on its first two pages' % os.path.basename(pdf))

    for href in re.findall(r'href="([^"]+)"', doc):
        path = href[len(SITE):] if href.startswith(SITE) else href      # same-site absolute links are internal
        if path.startswith('/') and not local_path(path):
            bad('broken internal link %s' % href)


def check_live(pages, problems):
    """After publishing: every page is live with the local metas, and every PDF URL serves
    exactly the local file."""
    for url, page in pages:
        local = metas(read(page))
        try:
            with urllib.request.urlopen(urllib.request.Request(
                    SITE + url, headers={'User-Agent': 'Mozilla/5.0 (paper-landing-page-check)'}), timeout=30) as r:
                live = metas(r.read().decode('utf-8', 'replace'))
        except Exception as e:
            problems.append('%s not live: %s' % (url, getattr(e, 'code', None) or str(e)[:40]))
            continue
        for key in ('citation_title', 'citation_author', 'citation_publication_date', 'citation_pdf_url', 'citation_online_date'):
            if live.get(key) != local.get(key):
                problems.append('%s: live %s %r != local %r' % (url, key, live.get(key), local.get(key)))
        pdf = os.path.join(PUBLIC, urllib.parse.urlsplit(local['citation_pdf_url']).path.lstrip('/'))
        size = os.path.getsize(pdf)
        try:
            with urllib.request.urlopen(urllib.request.Request(
                    local['citation_pdf_url'], method='HEAD', headers={'User-Agent': 'Mozilla/5.0'}), timeout=30) as r:
                ctype, length = r.headers.get('Content-Type', ''), r.headers.get('Content-Length')
        except Exception as e:
            problems.append('%s: PDF not live (%s)' % (local['citation_pdf_url'], getattr(e, 'code', None) or str(e)[:40]))
            continue
        if 'pdf' not in ctype or (length and int(length) != size):
            problems.append('%s: served as %s, %s bytes (local %d)' % (local['citation_pdf_url'], ctype, length, size))
    print('live pages compared with the local build: %d' % len(pages))


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def external_status(url):
    """github.com is unreachable from this network, so GitHub links go through the API
    instead of HTTP; doi.org links are accepted when they resolve (a 3xx to the registrar)."""
    m = re.match(r'https://github\.com/([\w.-]+)/([\w.-]+)(/releases(?:/tag/([\w.-]+))?)?/?$', url)
    if m:
        path = 'repos/%s/%s' % (m.group(1), m.group(2))
        if m.group(4):
            path += '/releases/tags/' + m.group(4)
        elif m.group(3):
            path += '/releases'
        out = subprocess.run(['gh', 'api', path], capture_output=True)
        return 200 if out.returncode == 0 else 'gh api failed'
    try:
        opener = urllib.request.build_opener(NoRedirect if '://doi.org/' in url else urllib.request.HTTPRedirectHandler())
        req = urllib.request.Request(url, method='HEAD', headers={'User-Agent': 'Mozilla/5.0 (paper-landing-page-check)'})
        with opener.open(req, timeout=25) as r:
            return r.status
    except Exception as e:
        return getattr(e, 'code', None) or str(e)[:40]


def main():
    online = '--online' in sys.argv
    problems, pages = [], []
    for prefix, folder in INDEX.items():
        for name in sorted(os.listdir(folder)):
            page = os.path.join(folder, name, 'index.html')
            if os.path.isfile(page):
                pages.append((prefix + name + '/', page))
    if len(pages) < 2:
        sys.exit('no landing pages found under %s — run tools/gen_papers.py and node tools/build.js first' % PUBLIC)

    for url, page in pages:
        check_page(page, url, problems)

    sitemap = read(os.path.join(PUBLIC, 'sitemap.xml'))
    robots = read(os.path.join(PUBLIC, 'robots.txt'))
    if not re.search(r'User-agent:\s*\*', robots) or 'Allow: /' not in robots or 'Disallow: /' in robots:
        problems.append('robots.txt does not allow crawling')
    for prefix, folder in INDEX.items():
        index_doc = read(os.path.join(folder, 'index.html'))
        links = re.findall(r'href="([^"]+)"', index_doc)
        other_prefix = '/zh/papers/' if prefix == '/papers/' else '/papers/'
        other_pdf = 'paper_zh.pdf' if prefix == '/papers/' else 'paper.pdf'
        mine = [url for url, _ in pages if url.startswith(prefix)]
        for url in mine:
            if '<loc>%s%s</loc>' % (SITE, url) not in sitemap:
                problems.append('%s missing from sitemap.xml' % url)
            if url not in links:
                problems.append('%s is not linked from %s' % (url, prefix))
        other_links = [h for h in links if h.startswith(other_prefix) and h.endswith('/' + other_pdf)]
        if sorted(other_links) != sorted(other_prefix + os.path.basename(u.rstrip('/')) + '/' + other_pdf for u in mine):
            problems.append('%s: the other-edition PDF links are wrong (%d found for %d papers)' % (
                prefix, len(other_links), len(mine)))
        for href in links:
            if href.startswith('/') and not local_path(href):
                problems.append('%s: broken internal link %s' % (prefix, href))
        if '<loc>%s%s</loc>' % (SITE, prefix) not in sitemap:
            problems.append('%s missing from sitemap.xml' % prefix)

    externals = set()
    if '--live' in sys.argv:
        check_live(pages, problems)
    if online:
        for _, page in pages:
            externals |= {u for u in re.findall(r'href="(https?://[^"]+)"', read(page)) if not u.startswith(SITE)}
        for url in sorted(externals):
            status = external_status(url)
            if not (isinstance(status, int) and 200 <= status < 400):
                problems.append('external link %s -> %s' % (url, status))
        print('external links checked: %d' % len(externals))

    print('landing pages checked: %d' % len(pages))
    if problems:
        print('\n'.join('FAIL ' + p for p in problems))
        sys.exit(1)
    print('OK — every page carries the required metas, a same-directory searchable PDF under 5 MB, '
          'a visible abstract and valid internal links; sitemap, robots and index links are in place.')


if __name__ == '__main__':
    main()
