#!/usr/bin/env python3
"""Put benchmark pages in the site's shell.

Wraps each page in the same nav, dark theme, type and footer as the rest of
whyuser.com, and gives it the home page's #access CTA ("Get your top 10 gaps").

  python3 _tools/benchmark_shell.py            # convert every page not yet converted
  python3 _tools/benchmark_shell.py --force    # rebuild from the originals in _tools/bench-orig/

Pages it handles (both are written by the whyuser-playbook2 skills):
  benchmarks/ai-infra-2026q4/index.html   the benchmark data page
  benchmarks/2026/cards/*/index.html      the private side-by-side cards

Shared parts are copied, never retyped, so a nav, footer or CTA change on the
site carries over the next time this runs:
  nav, footer, nav script, GTM   <- benchmarks/index.html
  #access CTA                    <- index.html
A converted page carries MARK; its original is kept in _tools/bench-orig/ so
--force can rebuild after a nav/footer/CTA change.
"""
import html
import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
MARK = '<!-- WHYUSER:BENCH-SHELL v1 -->'
BACKUP = ROOT / '_tools/bench-orig'
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


# ── shared parts ────────────────────────────────────────────────────────────
def between(text, start, end, inclusive=True):
    i = text.index(start)
    j = text.index(end, i) + len(end)
    return text[i:j] if inclusive else text[i + len(start):j - len(end)]


def section_by_id(text, sid):
    """The whole <section id=sid>…</section>, nested sections counted."""
    i = text.index(f'<section id="{sid}"')
    depth = 0
    for m in re.finditer(r'<section\b|</section>', text[i:]):
        depth += 1 if m.group(0) == '<section' else -1
        if depth == 0:
            return text[i:i + m.end()]
    raise ValueError(sid)


def from_depth1(s, prefix):
    """benchmarks/index.html links start with ../ ; point them at `prefix`."""
    return re.sub(r'(\b(?:href|src)=")\.\./', lambda m: m.group(1) + prefix, s)


def from_root(s, prefix):
    """index.html links are root-relative files; point them at `prefix`."""
    def fix(m):
        v = m.group(2)
        if re.match(r'(https?:|mailto:|tel:|#|/|data:|javascript:)', v):
            return m.group(0)
        return f'{m.group(1)}{prefix}{v}"'
    s = re.sub(r'(\b(?:href|src|action)=")([^"]*)"', fix, s)
    return s.replace("window.location.href = 'success.html'", f"window.location.href = '{prefix}success.html'")


def shared():
    tpl = (ROOT / 'benchmarks/index.html').read_text()
    home = (ROOT / 'index.html').read_text()
    access = section_by_id(home, 'access')
    # Tell the inbox which page the request came from.
    access = access.replace(
        "var notes = 'Gap list request\\nWebsite: ' + site + (rivals ? '\\nRivals: ' + rivals : '');",
        "var notes = 'Gap list request\\nWebsite: ' + site + (rivals ? '\\nRivals: ' + rivals : '') + '\\nPage: ' + location.pathname;")
    return {
        'gtm': between(tpl, '<!-- Google Tag Manager -->', '<!-- End Google tag (gtag.js) -->'),
        'noscript': between(tpl, '<noscript><iframe src="https://www.googletagmanager.com', '</noscript>'),
        'nav': between(tpl, '<!-- WHYUSER:NAV:START -->', '<!-- WHYUSER:NAV:END -->'),
        'footer': between(tpl, '<!-- WHYUSER:FOOTER:START -->', '<!-- WHYUSER:FOOTER:END -->'),
        'navjs': between(tpl, '<!-- Nav behaviour', '</script>'),
        'access': '<!-- FREE GAP LIST · same block as the home page (index.html#access). -->\n' + access,
    }


def head(parts, p, page_meta, page_css):
    return f'''<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
{MARK}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
{parts['gtm']}
<meta name="theme-color" content="#0b0d12" media="(not (prefers-color-scheme: light))">
<meta name="theme-color" content="#08080b" media="(prefers-color-scheme: light)">
<meta name="color-scheme" content="dark light">
{page_meta}
<link rel="icon" href="{p}favicon.ico?v=3" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="{p}images/whyuser-favicon-192.png?v=3">
<link rel="apple-touch-icon" href="{p}apple-touch-icon.png?v=3">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="dns-prefetch" href="https://cdnjs.cloudflare.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..700;1,9..144,400..700&family=Figtree:ital,wght@0,300..800;1,300..800&family=Geist+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
<link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css" rel="stylesheet">
<!-- Load order matters: shell, components, then the dark theme LAST so its tokens win. -->
<link rel="stylesheet" href="{p}assets/whyuser-shell.css">
<link rel="stylesheet" href="{p}assets/whyuser-core.css">
<link rel="stylesheet" href="{p}assets/whyuser-type-fix.css">
<link rel="stylesheet" href="{p}assets/whyuser-readability.css">
<link rel="stylesheet" href="{p}assets/whyuser-slides.css">
<link rel="stylesheet" href="{p}assets/whyuser-r3.css">
<link rel="stylesheet" href="{p}assets/whyuser-fonts.css">
<link rel="stylesheet" href="{p}assets/whyuser-v3.css">
<link rel="stylesheet" href="{p}assets/whyuser-viz.css">
<link rel="stylesheet" href="{p}assets/whyuser-cta.css">
<style>
{page_css}
</style>
<script src="{p}assets/whyuser-anchors.js" defer></script>
<link rel="stylesheet" href="{p}assets/dark-theme.css">
</head>
<body>
{parts['noscript']}

'''


def body_end(parts, p, page_js=''):
    return f'''
{from_root(parts['access'], p)}

</main>

{from_depth1(parts['footer'], p)}

{from_depth1(parts['navjs'], p)}
{page_js}
<script src="{p}assets/whyuser-hubspot.js" defer></script>

<!-- WHYUSER:ANALYTICS:START -->
<script src="{p}assets/whyuser-analytics.js" defer></script>
<!-- WHYUSER:ANALYTICS:END -->
</body>
</html>
'''


def nav(parts, p):
    n = from_depth1(parts['nav'], p)
    # The CTA is on this page, so the nav's "Free top 10 gaps" scrolls to it.
    return n.replace(f'href="{p}#access"', 'href="#access"')


def nice_date(s):
    def f(m):
        y, mo, d = m.groups()
        return f'{int(d)} {MONTHS[int(mo) - 1]} {y}'
    return re.sub(r'(\d{4})-(\d{2})-(\d{2})', f, s)


def e(s):
    return html.escape(s, quote=True)


# ── benchmark data page ─────────────────────────────────────────────────────
BENCH_CSS = '''
/* Benchmark data page. Site tokens only, so light and dark both work. */
.bq-stats{display:grid;grid-template-columns:1fr;gap:0;border-top:1px solid var(--rule);margin-top:2.5rem}
@media(min-width:720px){.bq-stats{grid-template-columns:repeat(3,1fr)}}
.bq-stat{padding:1.25rem 1.5rem 1.25rem 0;border-bottom:1px solid var(--rule)}
@media(min-width:720px){.bq-stat{border-bottom:0}.bq-stat+.bq-stat{border-left:1px solid var(--rule);padding-left:1.5rem}}
.bq-stat b{display:block;font-family:'Fraunces',Georgia,serif;font-size:2.25rem;font-weight:600;letter-spacing:-.03em;line-height:1.05;color:var(--ink);font-variant-numeric:tabular-nums}
.bq-stat span{display:block;margin-top:.4rem;color:var(--mute);font-size:.9375rem;line-height:1.4}
.bq-grid{display:grid;grid-template-columns:1fr;gap:1.25rem}
@media(min-width:880px){.bq-grid{grid-template-columns:1fr 1fr}}
.bq-role{grid-column:1/-1;margin:2.25rem 0 .25rem;padding-top:1.5rem;border-top:1px solid var(--rule)}
.bq-role:first-child{margin-top:0;padding-top:0;border-top:0}
.bq-role h3{font-family:var(--mono);font-size:12px;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:var(--ink);margin:0}
.bq-role p{margin:.35rem 0 0;color:var(--mute);font-size:.9375rem}
.bq-card{background:var(--surface);border:1px solid var(--rule);border-radius:12px;padding:1.25rem 1.375rem 1.125rem;display:grid;gap:.75rem;min-width:0;scroll-margin-top:6rem}
.bq-card:target{border-color:var(--brand)}
.bq-top{display:flex;align-items:center;justify-content:space-between;gap:.75rem;flex-wrap:wrap}
.bq-tag{font-family:var(--mono);font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--dim)}
.bq-card h4{font-family:'Fraunces',Georgia,serif;font-weight:600;font-size:1.3125rem;line-height:1.25;letter-spacing:-.015em;margin:0;color:var(--ink)}
.bq-num{color:var(--brand);font-variant-numeric:tabular-nums;white-space:nowrap}
.bq-bar{height:10px;border-radius:5px;background:var(--rule-strong);overflow:hidden}
.bq-bar span{display:block;height:100%;border-radius:5px;background:var(--brand)}
.bq-basis{font-size:.875rem;line-height:1.5;color:var(--mute);margin:0}
.bq-btns{display:flex;gap:.5rem;flex-wrap:wrap}
.bq-card .bq-btns{margin-top:auto;padding-top:.25rem}
.bq-card{grid-template-rows:auto auto auto 1fr auto}
.bq-btn{display:inline-flex;align-items:center;gap:.4rem;font:inherit;font-size:.8125rem;font-weight:600;color:var(--ink-soft);background:transparent;border:1px solid var(--rule-strong);border-radius:999px;padding:.3rem .75rem;cursor:pointer}
.bq-btn:hover{border-color:var(--rule-bold);color:var(--ink)}
.bq-btn i{font-size:11px}
.bq-btn:focus-visible,.bq-check input:focus-visible{outline:2px solid var(--brand);outline-offset:2px}
.bq-panel{background:var(--surface);border:1px solid var(--rule);border-radius:12px;padding:1.5rem;display:grid;gap:1rem}
.bq-dist{display:grid;grid-template-columns:repeat(var(--cols),minmax(0,1fr));gap:clamp(1px,.6vw,5px);align-items:end;height:180px;padding-top:22px}
.bq-dist div{background:var(--brand);border-radius:3px 3px 0 0;position:relative;min-height:2px}
.bq-dist div.z{background:var(--rule-strong)}
.bq-dist em{position:absolute;top:-19px;left:-4px;right:-4px;text-align:center;font-style:normal;font-family:var(--mono);font-size:11px;color:var(--mute)}
.bq-axis{display:grid;grid-template-columns:repeat(var(--cols),minmax(0,1fr));gap:clamp(1px,.6vw,5px);font-family:var(--mono);font-size:11px;color:var(--dim);text-align:center}
@media(max-width:600px){.bq-axis span:nth-child(even){visibility:hidden}.bq-dist em{display:none}}
.bq-checks{display:grid;grid-template-columns:1fr;gap:.25rem 2rem}
@media(min-width:880px){.bq-checks{grid-template-columns:1fr 1fr}}
.bq-check{display:flex;gap:.7rem;align-items:flex-start;padding:.55rem 0;border-bottom:1px solid var(--rule);font-size:.9375rem;line-height:1.45;color:var(--ink-soft);cursor:pointer}
.bq-check input{margin-top:.2rem;width:1rem;height:1rem;flex:none;accent-color:var(--brand)}
.bq-check small{display:block;color:var(--dim);font-size:.8125rem}
.bq-result{position:sticky;bottom:0;z-index:2;margin-top:1.25rem;padding:1rem 1.25rem;border-radius:12px;background:var(--frame);color:var(--frame-text);font-family:'Fraunces',Georgia,serif;font-size:1.25rem;line-height:1.35}
.bq-result b{color:var(--dk-t-c4b5fd,#c4b5fd);font-weight:600}
@media(prefers-reduced-motion:no-preference){.bq-bar span{transition:width .6s ease}}
'''

BENCH_JS = r'''
<!-- Benchmark: cards, distribution, self-score, Save (PNG) and Copy. Counted facts only. -->
<script>
const P = __P__;
const BASE = P.base_url || location.href.split('#')[0];
const ROLES = {eb: ['What the budget holder can find', 'Price, cost, terms and how to buy'],
  td: ['What the technical decision maker can find', 'Integration, reliability, security and docs'],
  ch: ['What the champion can forward', 'Proof that makes the case inside the company']};
const ORDER = ['eb', 'td', 'ch'];
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ');
const nice = d => { const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(d); return m ? `${+m[3]} ${MON[+m[2]-1]} ${m[1]}` : d; };
const dated = P.checked_from === P.checked_to ? `on ${nice(P.checked_to)}` : `${nice(P.checked_from)} to ${nice(P.checked_to)}`;
const basis = q => `${q.n} companies, counted on their own public pages` + (q.n < P.n ? ` (it does not apply to the other ${P.n - q.n}).` : '.');
const BTN = id => `<div class="bq-btns"><button type="button" class="bq-btn" data-save="${id}"><i class="fa-solid fa-download" aria-hidden="true"></i>Save</button><button type="button" class="bq-btn" data-copy="${id}"><i class="fa-regular fa-copy" aria-hidden="true"></i>Copy</button></div>`;

const qs = [...P.questions].sort((a,b) => (ORDER.indexOf(a.role) - ORDER.indexOf(b.role)) || (a.yes/a.n - b.yes/b.n));
const cards = document.getElementById('cards');
let lastRole = null, out = '';
qs.forEach(q => {
  if (q.role && ROLES[q.role] && q.role !== lastRole) {
    out += `<div class="bq-role"><h3>${esc(ROLES[q.role][0])}</h3><p>${esc(ROLES[q.role][1])}</p></div>`; lastRole = q.role; }
  out += `<article class="bq-card" id="${q.id}">
    <span class="bq-tag">${q.role_label ? esc(q.role_label) + ' · counted' : 'Counted'}</span>
    <h4><span class="bq-num">${q.yes} of ${q.n}</span> ${esc(q.short)}</h4>
    <div class="bq-bar" role="img" aria-label="${q.yes} of ${q.n}"><span style="width:${(100*q.yes/q.n).toFixed(1)}%"></span></div>
    <p class="bq-basis">${esc(q.q)}. ${esc(basis(q))}</p>${BTN(q.id)}</article>`;
});
cards.innerHTML = out;

const D = P.distribution, ks = Object.keys(D).map(Number).sort((a,b)=>a-b), mx = Math.max(...ks.map(k=>D[k]), 1);
const dist = document.getElementById('dist'), axis = document.getElementById('axis');
dist.style.setProperty('--cols', ks.length); axis.style.setProperty('--cols', ks.length);
dist.innerHTML = ks.map(k => `<div class="${D[k] ? '' : 'z'}" style="height:${(100*D[k]/mx).toFixed(1)}%" title="${D[k]} companies pass ${k}"><em>${D[k] || ''}</em></div>`).join('');
axis.innerHTML = ks.map(k => `<span>${k}</span>`).join('');

const checks = document.getElementById('checks');
checks.innerHTML = P.questions.map(q => `<label class="bq-check"><input type="checkbox" id="chk-${q.id}" value="${q.id}"><span>${esc(q.q)}<small>${q.yes} of ${q.n} companies do</small></span></label>`).join('');
function score() { const k = checks.querySelectorAll('input:checked').length;
  document.getElementById('result').innerHTML = `You pass <b>${k} of ${P.n_questions}</b>. The median of ${P.n} companies passes ${P.median}.`; }
checks.addEventListener('change', score); score();

function spec(id) {
  if (id === 'distribution') return {head: `Median company: ${P.median} of ${P.n_questions}`, sub: 'checks a buyer can answer from public pages', frac: P.median / P.n_questions, link: BASE + '#distribution', n: P.n};
  const q = P.questions.find(x => x.id === id);
  return {head: `${q.yes} of ${q.n}`, sub: q.short, frac: q.yes / q.n, link: BASE + '#' + id, q: q.q, role: q.role_label || '', n: q.n};
}
function copyText(id) { const s = spec(id); return `${s.head} ${s.sub}. ${s.n} companies, counted on their own public pages ${dated}. ${s.link}`; }
document.addEventListener('click', async ev => {
  const c = ev.target.closest('[data-copy]'), v = ev.target.closest('[data-save]');
  if (c) { const t = copyText(c.dataset.copy), lbl = c.innerHTML;
    const done = m => { c.textContent = m; setTimeout(() => c.innerHTML = lbl, 1600); };
    try { await navigator.clipboard.writeText(t); done('Copied'); }
    catch (_) { const ta = document.createElement('textarea'); ta.value = t; document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); done('Copied'); } catch (__) { done('Select and copy'); } ta.remove(); } }
  if (v) { await document.fonts.ready; const cv = draw(spec(v.dataset.save)); const a = document.createElement('a');
    a.href = cv.toDataURL('image/png'); a.download = `whyuser-${v.dataset.save}.png`; document.body.appendChild(a); a.click(); a.remove(); }
});
function wrap(ctx, text, x, y, w, lh) { const words = text.split(' '); let line = '', yy = y;
  for (const wd of words) { const t = line ? line + ' ' + wd : wd; if (ctx.measureText(t).width > w && line) { ctx.fillText(line, x, yy); line = wd; yy += lh; } else line = t; }
  ctx.fillText(line, x, yy); return yy; }
/* The saved PNG uses the page's own colours, so it matches the site. */
function tok(name, fb) { const v = getComputedStyle(document.documentElement).getPropertyValue(name).trim(); return v || fb; }
function draw(s) {
  const C = {bg: tok('--paper', '#0b0d12'), ink: tok('--ink', '#f2f4f8'), mute: tok('--mute', '#b0b6c4'), brand: tok('--brand', '#8aa8ff'), track: tok('--rule-strong', 'rgba(255,255,255,.16)')};
  const cv = document.createElement('canvas'); cv.width = 1200; cv.height = 675; const x = cv.getContext('2d');
  x.fillStyle = C.bg; x.fillRect(0,0,1200,675);
  x.font = '600 30px Figtree, Arial'; x.fillStyle = C.ink; x.fillText('Why', 72, 92); const w = x.measureText('Why').width; x.fillStyle = C.brand; x.fillText('User', 72 + w, 92);
  x.font = '600 18px "Geist Mono", monospace'; x.fillStyle = C.mute; x.fillText((s.role ? s.role.toUpperCase() + ' · ' : '') + 'COUNTED ON PUBLIC PAGES · ' + nice(P.checked_to).toUpperCase(), 72, 140);
  x.font = '600 112px Fraunces, Georgia'; x.fillStyle = C.brand; x.fillText(s.head, 68, 288);
  x.font = '500 52px Fraunces, Georgia'; x.fillStyle = C.ink; const yy = wrap(x, s.sub, 72, 360, 1050, 62);
  const by = Math.max(yy + 50, 430); x.fillStyle = C.track; x.fillRect(72, by, 1056, 24); x.fillStyle = C.brand; x.fillRect(72, by, Math.max(4, 1056 * s.frac), 24);
  x.font = '400 22px Figtree, Arial'; x.fillStyle = C.mute; wrap(x, (s.q ? s.q + '. ' : '') + basis(s), 72, by + 68, 1056, 30);
  x.font = '600 22px Figtree, Arial'; x.fillStyle = C.brand; x.fillText(s.link.replace(/^https?:\/\//, ''), 72, 630);
  return cv; }
</script>
'''


def convert_benchmark(src, depth, parts):
    s = BeautifulSoup(src, 'html.parser')
    p = '../' * depth

    keep = [s.title]
    for sel in ('meta[name=description]', 'meta[name=robots]', 'link[rel=canonical]',
                'meta[property^="og:"]', 'meta[name^="twitter:"]', 'script[type="application/ld+json"]'):
        keep += s.select(sel)
    page_meta = '\n'.join(str(t) for t in keep if t)

    m = re.search(r'const P = (\{.*?\});\n', src, re.S)
    P = json.loads(m.group(1))

    hd = s.find('header')
    eyebrow = nice_date(hd.select_one('.eyebrow').get_text(' ', strip=True))
    h1 = hd.find('h1').get_text(' ', strip=True)
    lead = hd.select_one('.lead').get_text(' ', strip=True)
    tiles = [(t.select_one('.v').get_text(strip=True), t.select_one('.k').get_text(strip=True)) for t in s.select('.tile')]
    cards_sec = s.find(id='cards').find_parent('section')
    sec_h = cards_sec.find('h2').get_text(' ', strip=True)
    sec_p = cards_sec.find('p').get_text(' ', strip=True)
    crumb = (P.get('category_short') or 'AI infra, Q4 2026')
    for t in s.select('script[type="application/ld+json"]'):
        try:
            for node in json.loads(t.string)['@graph']:
                if node.get('@type') == 'BreadcrumbList':
                    crumb = node['itemListElement'][-1]['name']
        except Exception:
            pass

    stats = ''.join(f'<div class="bq-stat"><b>{e(v)}</b><span>{e(k)}</span></div>' for v, k in tiles)
    method = ''.join(f'<p>{e(nice_date(x))}</p>' for x in P['method'])
    span = (f"{nice_date(P['checked_from'])} to {nice_date(P['checked_to'])}"
            if P['checked_from'] != P['checked_to'] else nice_date(P['checked_to']))

    main = f'''
<main>
<section id="top" class="page-head">
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb">
      <a href="{p}">WhyUser</a> <span aria-hidden="true">/</span> <a href="{p}benchmarks/">Benchmarks</a> <span aria-hidden="true">/</span> <span>{e(crumb)}</span>
    </nav>
    <span class="section-eyebrow">{e(eyebrow)}</span>
    <h1 class="h1">{e(h1)}</h1>
    <p class="standfirst">{e(lead)}</p>
    <div class="microrow">
      <span>{P['n']} companies</span><span class="sep">&middot;</span>
      <span>{P['n_questions']} buyer questions</span><span class="sep">&middot;</span>
      <span>Counted {span}</span><span class="sep">&middot;</span>
      <span>Every card saves as an image</span>
    </div>
    <div class="bq-stats" aria-label="Summary">{stats}</div>
  </div>
</section>

<section id="findings" class="section-rule">
  <div class="wrap">
    <div class="section-head">
      <span class="section-eyebrow">Findings</span>
      <h2 class="h2">{e(sec_h)}</h2>
      <p>{e(sec_p)}</p>
    </div>
    <div class="bq-grid" id="cards"></div>
  </div>
</section>

<section id="spread" class="section-rule">
  <div class="wrap">
    <div class="section-head">
      <span class="section-eyebrow">Distribution</span>
      <h2 class="h2">How many of the {P['n_questions']} checks each company passes</h2>
      <p>The median company passes {P['median']}. The best passes {P['max']}, the lowest {P['min']}.</p>
    </div>
    <article class="bq-panel" id="distribution">
      <div class="bq-top"><span class="bq-tag">Counted &middot; {P['n']} companies</span><div class="bq-btns"><button type="button" class="bq-btn" data-save="distribution"><i class="fa-solid fa-download" aria-hidden="true"></i>Save</button><button type="button" class="bq-btn" data-copy="distribution"><i class="fa-regular fa-copy" aria-hidden="true"></i>Copy</button></div></div>
      <div class="bq-dist" id="dist"></div><div class="bq-axis" id="axis"></div>
      <p class="bq-basis">Bar height = number of companies passing that many checks.</p>
    </article>
  </div>
</section>

<section id="score" class="section-rule">
  <div class="wrap">
    <div class="section-head">
      <span class="section-eyebrow">Self-score</span>
      <h2 class="h2">Score your own site</h2>
      <p>Tick what a buyer can find on your public pages today. Nothing is sent anywhere.</p>
    </div>
    <div class="bq-checks" id="checks"></div>
    <div class="bq-result" id="result" aria-live="polite"></div>
  </div>
</section>

<section id="method" class="section-rule">
  <div class="wrap">
    <div class="section-head">
      <span class="section-eyebrow">How we counted</span>
      <h2 class="h2">Method</h2>
    </div>
    <div class="legal">
      {method}
      <p>Published by WhyUser. Want to see how each buyer on the committee reads a page, not just what it says? <a href="{p}question-coverage.html">See how Buyer-Question Gaps works</a>.</p>
    </div>
  </div>
</section>
'''
    js = BENCH_JS.replace('__P__', json.dumps(P, ensure_ascii=False))
    return head(parts, p, page_meta, BENCH_CSS) + nav(parts, p) + main + body_end(parts, p, js)


# ── side-by-side card pages ─────────────────────────────────────────────────
CARD_CSS = '''
/* Side-by-side card page. Site tokens only. */
.sx-split{display:grid;grid-template-columns:1fr;gap:2.5rem;align-items:start}
@media(min-width:980px){.sx-split{grid-template-columns:minmax(0,25rem) minmax(0,1fr);gap:3.5rem}.sx-fig{position:sticky;top:6rem}}
.sx-fig{margin:0}
.sx-fig img{display:block;width:100%;max-width:30rem;height:auto;border:1px solid var(--rule);border-radius:12px;background:var(--surface)}
.sx-fig figcaption{margin-top:.75rem;font-size:.8125rem;color:var(--dim)}
.sx-rows{border-top:1px solid var(--rule)}
.sx-row{display:grid;grid-template-columns:minmax(0,1fr);gap:.4rem 1.5rem;padding:1.25rem 0;border-bottom:1px solid var(--rule)}
@media(min-width:620px){.sx-row{grid-template-columns:10rem minmax(0,1fr)}}
.sx-row.me{background:var(--brand-soft);border:1px solid var(--rule-strong);border-radius:12px;padding:1.25rem;margin:.75rem 0}
.sx-who{font-weight:600;color:var(--ink)}
.sx-tag{display:block;margin-top:.25rem;font-family:var(--mono);font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--dim);line-height:1.4}
.sx-row.me .sx-tag{color:var(--brand)}
.sx-row blockquote{margin:0;font-family:'Fraunces',Georgia,serif;font-size:1.1875rem;line-height:1.45;color:var(--ink-soft)}
.sx-src{margin-top:.5rem;font-size:.8125rem;word-break:break-all}
.sx-src a{color:var(--brand)}
.sx-src a:hover{text-decoration:underline;text-underline-offset:3px}
.sx-why{font-family:'Fraunces',Georgia,serif;font-size:clamp(1.25rem,2.2vw,1.5rem);line-height:1.45;color:var(--ink);max-width:44rem;margin:0}
.sx-fine{margin-top:2rem;max-width:44rem;color:var(--mute);font-size:.9375rem;line-height:1.6}
.sx-sign{margin-top:1rem;font-weight:600;color:var(--ink)}
'''


def convert_card(src, depth, parts):
    s = BeautifulSoup(src, 'html.parser')
    p = '../' * depth
    m = s.find('main')
    hd = m.find('header')
    eyebrow = hd.select_one('.eyebrow').get_text(' ', strip=True)
    h1 = hd.find('h1').get_text(' ', strip=True)
    lede = hd.select_one('.lede').get_text(' ', strip=True)
    img = m.find('img', class_='card')
    secs = m.find_all('section', recursive=False)
    rows_h = secs[0].find('h2').get_text(' ', strip=True)
    why = secs[1].find('p').get_text(' ', strip=True)
    why = why[:1].upper() + why[1:]
    fine = m.find('p', class_='note', recursive=False).get_text(' ', strip=True)
    sign = m.find('footer').get_text(' ', strip=True)
    title = s.title.get_text(strip=True)
    company = title.replace(' Side-by-Side', '').strip()

    def txt(el):
        return ' '.join(el.get_text(' ').split()) if el else ''

    rows = []
    for r in secs[0].select('.row'):
        a = r.select_one('.src a')
        src_html = (f'<div class="sx-src"><a href="{e(a["href"])}" target="_blank" rel="noopener">{e(txt(a))} '
                    f'<i class="fa-solid fa-arrow-up-right-from-square" style="font-size:10px" aria-hidden="true"></i></a></div>') if a else ''
        rows.append(f'''<div class="sx-row{' me' if 'me' in r.get('class', []) else ''}">
        <div><div class="sx-who">{e(txt(r.select_one('.who')))}</div><span class="sx-tag">{e(txt(r.select_one('.tag')))}</span></div>
        <div><blockquote>{e(txt(r.find('blockquote')))}</blockquote>{src_html}</div>
      </div>''')

    page_meta = f'<title>{e(company)} side-by-side | WhyUser</title>\n<meta name="robots" content="noindex,nofollow">'
    main = f'''
<main>
<section id="top" class="page-head">
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb"><a href="{p}">WhyUser</a> <span aria-hidden="true">/</span> <span>Side-by-side for {e(company)}</span></nav>
    <span class="section-eyebrow">{e(eyebrow)}</span>
    <h1 class="h1">{e(h1)}</h1>
    <p class="standfirst">{e(lede)}</p>
    <div class="microrow"><span>Quotes copied exactly</span><span class="sep">&middot;</span><span>Every quote links to its page</span><span class="sep">&middot;</span><span>Yours to keep or forward</span></div>
  </div>
</section>

<section id="quotes" class="section-rule">
  <div class="wrap">
    <div class="sx-split">
      <figure class="sx-fig">
        <img src="{e(img['src'])}" alt="{e(img.get('alt', ''))}" width="{img.get('width', '1080')}" height="{img.get('height', '1350')}">
        <figcaption><a href="{e(img['src'])}" download>Download the card</a> &middot; 1080&times;1350 PNG</figcaption>
      </figure>
      <div>
        <div class="section-head" style="margin-bottom:1.5rem">
          <span class="section-eyebrow">Side by side</span>
          <h2 class="h2">{e(rows_h[:1].upper() + rows_h[1:])}</h2>
        </div>
        <div class="sx-rows">
      {''.join(rows)}
        </div>
      </div>
    </div>
  </div>
</section>

<section id="why" class="section-rule">
  <div class="wrap">
    <div class="section-head" style="margin-bottom:1.25rem"><span class="section-eyebrow">Why it matters</span></div>
    <p class="sx-why">{e(why)}</p>
    <p class="sx-fine">{e(fine)}</p>
    <p class="sx-sign">{e(sign)}</p>
  </div>
</section>
'''
    return head(parts, p, page_meta, CARD_CSS) + nav(parts, p) + main + body_end(parts, p)


def main():
    force = '--force' in sys.argv
    parts = shared()
    jobs = [(ROOT / 'benchmarks/ai-infra-2026q4/index.html', convert_benchmark)]
    jobs += [(f, convert_card) for f in sorted((ROOT / 'benchmarks/2026/cards').glob('*/index.html'))]
    done = skipped = 0
    for path, fn in jobs:
        rel = path.relative_to(ROOT)
        orig = BACKUP / rel                     # _tools/ is not published (Jekyll skips _ folders)
        text = path.read_text()
        if MARK in text:
            if not (force and orig.exists()):
                skipped += 1
                continue
            text = orig.read_text()
        else:
            orig.parent.mkdir(parents=True, exist_ok=True)
            orig.write_text(text)
        depth = len(rel.parts) - 1
        out = fn(text, depth, parts)
        # The CTA is on this page: nav and footer links to it stay on the page.
        pre = '../' * depth
        out = out.replace(f'href="{pre}#access"', 'href="#access"')
        path.write_text(out)
        done += 1
    print(f'converted {done}, already done {skipped}')


if __name__ == '__main__':
    main()
