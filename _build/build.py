#!/usr/bin/env python3
"""Static site generator for the PRO SEO Cork rebuild.

Run:  python3 _build/build.py     (from the proseocork/ folder or anywhere)
Writes plain HTML pages next to assets/. No dependencies.
URL structure mirrors the live proseocork.ie site so existing rankings/links carry over.
"""
import hashlib, html, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
LONG = json.load(open(os.path.join(HERE, 'longform.json'), encoding='utf8'))

def _ver(f):
    return hashlib.md5(open(os.path.join(OUT, 'assets', f), 'rb').read()).hexdigest()[:8]


CSS_V, JS_V = _ver('site.css'), _ver('site.js')
TEL, TEL_HREF = '021 202 1092', 'tel:0212021092'
EMAIL = 'info@proseocork.ie'
ADDR = 'Phoenix House, Monahan Road, Cork, Co. Cork T12 H1XY'

MAIN = 'https://www.seosolutions.ie'
GREVIEWS = 'https://share.google/wH8EyDudexEotUaJ3'
REVIEW_COUNT = 118
STAR = '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l3.1 6.6 7.1.9-5.2 4.9 1.3 7.100L12 18l-6.300 3.500 1.300-7.100L1.800 9.500l7.100-.9z"/></svg>'
STARS = '<span class="stars" role="img" aria-label="5 out of 5 stars">' + STAR * 5 + '</span>'

NAV = [('seo/', 'SEO'), ('web-design/', 'Web Design'), ('hosting/', 'Hosting'), ('ppc/', 'PPC'),
       ('digital-marketing/', 'Digital Marketing'), ('about/', 'About'), ('category/blog/', 'Blog')]

ARR = '<svg class="arr" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
MAG = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>'


def logo(r, small=True):
    s = '<small>Cork</small>' if small else ''
    return f'<a class="logo" href="{r or "./"}" aria-label="PRO SEO Cork — home">PR<span class="logo-o"><b>S</b></span>EO{s}</a>'


def lines(*parts):
    return ''.join(f'<span class="line"><span>{p}</span></span>' for p in parts)


def serp_rows(n, you_title, you_url):
    rows = []
    for i in range(n - 1):
        rows.append(f'<li class="serp-row" style="--i:{i}"><span class="pos">{i+1}</span><span class="sk"><i></i><i></i><i></i></span></li>')
    rows.append(f'<li class="serp-row you" style="--i:{n-1}"><span class="pos">{n}</span><span><span class="u">{you_url}</span><span class="t">{you_title}</span></span><span class="tag">#1</span></li>')
    return ''.join(rows)


def cta_band(r, h='Can’t find exactly what you need?',
             p='Don’t be afraid to give us a call! It might be that we can help you with your own specific requirements. We’re happy to answer any questions you may have about SEO services in general.'):
    return f'''
<section class="cta-band">
  <div class="wrap" data-reveal>
    <h2>{h}</h2>
    <p>{p}</p>
    <div class="hero-actions">
      <a class="btn" href="{r}contact/">Request a call back {ARR}</a>
      <a class="btn ghost" href="{TEL_HREF}">Call {TEL}</a>
    </div>
  </div>
</section>'''


def page_hero(r, crumb, h1_lines, lead, eyebrow):
    return f'''
<section class="page-hero">
  <div class="page-hero-bg"><i class="orb a"></i></div>
  <i class="ring-deco" aria-hidden="true"></i>
  <div class="wrap">
    <nav class="crumbs fade-up" aria-label="Breadcrumb"><a href="{r or "./"}">Home</a><span>/</span><span>{crumb}</span></nav>
    <div class="page-hero-grid">
      <div>
        <h1>{lines(*h1_lines)}</h1>
      </div>
      <div class="fade-up" style="--d:.15s"><span class="eyebrow">{eyebrow}</span><p class="lead">{lead}</p></div>
    </div>
  </div>
</section>'''


def feats(title, items):
    cards = ''.join(f'<article class="feat" data-reveal style="--d:{i*.1:.1f}s"><span class="n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></article>' for i, (t, d) in enumerate(items))
    return f'''
<section class="section">
  <div class="wrap">
    <div class="section-head" data-reveal><span class="eyebrow">What you get</span><h2>{title}</h2></div>
    <div class="feats">{cards}</div>
  </div>
</section>'''


def explain(q, paras):
    return f'''
<section class="section on-paper">
  <div class="wrap">
    <div class="explain" data-reveal>
      <h2>{q}</h2>
      <div>{''.join(f'<p>{p}</p>' for p in paras)}</div>
    </div>
  </div>
</section>'''


def prose_section(paras, aside_h, aside_p=''):
    return f'''
<section class="section on-paper">
  <div class="wrap split">
    <div class="sticky" data-reveal><h2 class="h2">{aside_h}</h2>{aside_p}</div>
    <div class="prose" data-reveal>{''.join(f'<p>{p}</p>' for p in paras)}</div>
  </div>
</section>'''


def find_more(r, paras, nxt):
    links = ''.join(f'<a href="{r}{u}"><small>{k}</small><b>{t} →</b></a>' for k, t, u in nxt)
    return f'''
<section class="section on-paper">
  <div class="wrap split">
    <div data-reveal><span class="eyebrow">Find out more</span><h2 class="h2" style="margin-top:18px">Let’s talk it through.</h2></div>
    <div class="prose" data-reveal>{''.join(f'<p>{p}</p>' for p in paras)}
      <p><a class="btn" href="{r}contact/" style="color:#1a0d00">Get a free quote {ARR}</a></p></div>
  </div>
  <div class="wrap" style="margin-top:70px"><div class="next-svc" data-reveal>{links}</div></div>
</section>'''


def audit_band(r):
    return f'''
<section class="section on-paper" style="padding-block:clamp(48px,6vw,80px)">
  <div class="wrap audit" data-reveal>
    <div><span class="eyebrow">Free SEO analysis</span><h2 class="h2" style="margin-top:16px">Get a free SEO analysis report of your website.</h2><p style="margin:14px 0 0;max-width:50ch">So you can make an informed decision on your website’s search engine optimisation – explained without jargon or a cheesy sales pitch.</p></div>
    <form class="audit-form" action="{r}contact/" method="get">
      <label for="audit-domain" class="sr">Your website address</label>
      <input id="audit-domain" name="domain" placeholder="yourbusiness.ie" inputmode="url" autocomplete="url" required>
      <button class="btn" type="submit">Get my free analysis {ARR}</button>
    </form>
  </div>
</section>'''


def reviews(r):
    quotes = [
        ('These lads know what they are talking about, and they make this stuff easy to understand. I now have a great looking website, it works well, not only is it top ranked at Google, it now generates real enquiries, and we’re regularly closing sales.', 'Gerry Duffy', 'Videographer · gerryduffy.ie'),
        ('The team has surpassed our expectations. We are ranking exactly where we wanted to be and more! We are amazed at their professionality and expert advice at each turn.', 'Gerry Flynn', 'kidselectriccarsuk.com'),
        ('Within 12 weeks I am ranking in FIRST POSITION for most of my targeted keywords and top 3 for the others. Derek and his team are very professional and straight talking, which also helped me a lot.', 'Lida Hertel', 'Makeup Artist'),
        ('My rankings were absolutely terrible and I was nowhere near my competitors. Now after 6 months I have 18 keywords in number 1 position, with another 21 keywords in the top 2–7 on first page also.', 'Mr. Kambiz Golchin', 'beaconfaceanddermatology.ie'),
    ]
    cards = ''.join(f'<figure class="tcard">{STARS}<blockquote>“{q}”</blockquote><figcaption><b>{n}</b><span>{w}</span></figcaption></figure>' for q, n, w in quotes)
    return f'''
<section class="section">
  <div class="wrap">
    <div class="rev-head" data-reveal>
      <div><span class="eyebrow">Reviews</span><h2 class="h2" style="margin-top:16px"><span data-count="{REVIEW_COUNT}">{REVIEW_COUNT}</span> five-star Google reviews.</h2></div>
      <a class="rev-score" href="{GREVIEWS}" target="_blank" rel="noopener"><b>5.0</b><span>{STARS}<small>Read our reviews on Google {ARR}</small></span></a>
    </div>
    <div class="tcards" data-reveal tabindex="0" aria-label="Client testimonials">{cards}</div>
    <p class="fine" style="margin-top:18px">Reviews and testimonials are for SEO Solutions, our main agency.</p>
  </div>
</section>'''


def main_site(r):
    logos = ''.join(f'<div class="logo-tile"><img src="{r}assets/main/{f}" alt="{a}" loading="lazy"></div>' for f, a in [
        ('kids-electric-cars-uk.svg', 'Kids Electric Cars UK'), ('irishroofers-logo.svg', 'Irish Roofers'), ('tommurphylogo.svg', 'Tom Murphy'), ('peptidesireland-logo.svg', 'Peptides Ireland')])
    logos += f'<div class="logo-tile dark"><img src="{r}assets/oc-architects.jpg" alt="OC Architects &amp; Design, Cork" width="417" height="152" loading="lazy"></div>'
    return f'''
<section class="section on-paper">
  <div class="wrap">
    <div class="main-site" data-reveal>
      <div>
        <span class="eyebrow">Our main site</span>
        <h2 class="h2" style="margin:16px 0 18px">Part of SEO Solutions.</h2>
        <p style="font-size:19px;max-width:54ch">SEO Solutions is the number 1 ranking SEO company in Dublin and Ireland, with over 15 years of experience in the search engine optimisation industry. We deliver real results for our clients without jargon or excuses.</p>
        <div class="hero-actions" style="margin-top:24px"><a class="btn" href="{MAIN}/" target="_blank" rel="noopener">Visit our main site {ARR}</a></div>
      </div>
      <a class="preview" href="{MAIN}/" target="_blank" rel="noopener" aria-label="Open our main site, seosolutions.ie, in a new tab">
        <div class="pv-bar" aria-hidden="true"><span class="pv-dots"><i></i><i></i><i></i></span><span class="pv-url"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>seosolutions.ie</span></div>
        <div class="pv-screen"><img src="{r}assets/main/seosolutions-preview.jpg" alt="The SEO Solutions home page" width="800" height="1500" loading="lazy"><span class="pv-go">Visit seosolutions.ie {ARR}</span></div>
      </a>
    </div>
    <div class="facts" data-reveal>
      <div class="fact"><b><span data-count="15">15</span>+</b><span>years in the SEO industry</span></div>
      <div class="fact"><b data-count="{REVIEW_COUNT}">{REVIEW_COUNT}</b><span>five-star Google reviews</span></div>
      <div class="fact"><b>#1</b><span>ranking SEO company in Dublin and Ireland</span></div>
      <div class="fact"><b>8–5</b><span>support daily, plus emergency out-of-hours help</span></div>
    </div>
    <div class="badges" data-reveal>
      <a class="badge-tile" href="https://www.google.com/partners/agency?id=2642138943" target="_blank" rel="noopener"><img src="{r}assets/main/google-partner.png" alt="Google Partner" width="290" height="278" loading="lazy"><span>We are proud to be a Google Partner</span></a>
      <div class="badge-tile"><img src="{r}assets/award-2023.jpg" alt="2023 Winner – Best Rated SEO Agencies, Cork" width="600" height="600" loading="lazy"><span>Best Rated SEO Agencies, Cork · 2023</span></div>
      <div class="badge-tile"><img src="{r}assets/main/best-seo-agency-dublin.jpg" alt="Best SEO agency Dublin award" width="600" height="600" loading="lazy"><span>Best Rated SEO Agencies, Dublin · 2023</span></div>
      <div class="badge-tile"><img src="{r}assets/main/best-in-ireland.jpg" alt="Best in Ireland award" width="600" height="600" loading="lazy"><span>Best in Ireland</span></div>
    </div>
    <p class="cap" style="margin:clamp(40px,6vw,70px) 0 16px">We work for the best</p>
    <div class="logos" data-reveal>{logos}</div>
  </div>
</section>'''


def estimator():
    ctr = [0.28, 0.155, 0.11, 0.08, 0.065, 0.05, 0.04, 0.032, 0.027, 0.024]
    bars = ''.join(f'<i class="{"one" if i == 0 else ""}" data-p="{i+1}" style="--h:{c/0.28*100:.0f}%"></i>' for i, c in enumerate(ctr))
    return f'''
<div class="tool" id="estimator" data-reveal>
  <div>
    <div class="field"><label for="est-searches">Monthly Google searches for your service <output id="est-searches-out" for="est-searches">2,000</output></label>
      <input type="range" id="est-searches" min="2" max="4.7" step="0.01" value="3.3"></div>
    <div class="field"><label for="est-pos">Where you rank today <output id="est-pos-out" for="est-pos">#8</output></label>
      <input type="range" id="est-pos" min="1" max="21" step="1" value="8"></div>
    <div class="lab" style="font-size:13px;color:var(--muted);margin-bottom:8px">Share of clicks by position on page one</div>
    <div class="ctr-chart" aria-hidden="true">{bars}</div>
    <p class="fine" style="margin-top:40px">A rough guide only. Uses typical industry click-through rates for each Google position; real numbers vary by search term, device and what else appears on the results page.</p>
  </div>
  <div class="tool-out" aria-live="polite">
    <div class="big-num"><span id="est-gain">+0</span><small>extra visitors a month if you held the #1 spot</small></div>
    <div class="kpis">
      <div class="kpi"><b id="est-now">0</b><span>visits / month where you rank now</span></div>
      <div class="kpi"><b id="est-top">0</b><span>visits / month at #1</span></div>
      <div class="kpi"><b id="est-x">—</b><span>more traffic</span></div>
    </div>
  </div>
</div>'''


def footer(r, home):
    svc = ''.join(f'<li><a href="{r}{u}">{t}</a></li>' for u, t in NAV[:5])
    co = ''.join(f'<li><a href="{r}{u}">{t}</a></li>' for u, t in [('about/', 'About'), ('category/blog/', 'Blog'), ('contact/', 'Contact'), ('privacy-policy/', 'Privacy Policy'), ('terms-and-conditions/', 'Terms and Conditions')])
    return f'''
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>{logo(r)}<p style="margin-top:20px">A leading provider of SEO services in Cork and beyond. SEO, PPC, web design and hosting under one roof.</p></div>
      <div><h4>Services</h4><ul>{svc}</ul></div>
      <div><h4>Company</h4><ul>{co}</ul></div>
      <div><h4>Get in touch</h4><address>Phoenix House, Monahan Road,<br>Cork, Co. Cork T12 H1XY</address>
        <ul style="margin-top:14px"><li><a href="{TEL_HREF}">{TEL}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{MAIN}/" target="_blank" rel="noopener">Our main site: seosolutions.ie</a></li></ul></div>
    </div>
    <div class="foot-word" aria-hidden="true">PR<b>O</b> SEO</div>
    <div class="foot-base">
      <span>Copyright © <span id="year">2026</span> PRO SEO Cork</span>
      <span><button type="button" id="replay-intro" data-home="{r or "./"}">Replay intro</button> · Website by <a href="https://almlabmarketing.com/" rel="noopener">ALM Lab</a></span>
    </div>
  </div>
</footer>
<div class="callbar"><a class="btn ghost" href="{TEL_HREF}">Call us</a><a class="btn" href="{r}contact/">Free quote</a></div>'''


def intro():
    return f'''
<div class="intro" id="intro" aria-hidden="true">
  <div class="intro-stage">
    <div class="intro-brand"><span class="logo">PR<span class="logo-o"><b>S</b></span>EO</span></div>
    <div class="serp-bar">{MAG}<span id="intro-q"></span><i class="caret"></i></div>
    <ol class="serp-list">{serp_rows(4, 'PRO SEO Cork', 'proseocork.ie')}</ol>
  </div>
  <button class="intro-skip" type="button">Skip</button>
</div>
<i class="intro-lens" aria-hidden="true"></i>'''


def page(path, title, desc, body, home=False, schema=''):
    depth = 0 if not path else path.strip('/').count('/') + 1
    r = '../' * depth
    nav = ''.join(f'<a href="{r}{u}"{" aria-current=\"page\"" if path == u else ""}>{t}</a>' for u, t in NAV)
    nav += f'<a href="{r}contact/"{" aria-current=\"page\"" if path == "contact/" else ""}>Contact</a>'
    items = [('', 'Home')] + NAV + [('contact/', 'Contact')]
    mnav = ''.join(f'<a class="ml" href="{r}{u}" style="transition-delay:{i*35}ms"{" aria-current=\"page\"" if path == u else ""}><small>{i+1:02d}</small>{t}</a>' for i, (u, t) in enumerate(items))
    intro_js = "if(!m&&(!s||/intro=1/.test(location.search)))d.classList.add('intro-on');" if home else ''
    doc = f'''<!DOCTYPE html>
<html lang="en-IE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<!-- Preview build: remove this noindex line when the site goes live on proseocork.ie -->
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#060f22">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:type" content="website">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600..800&family=Instrument+Sans:wght@400..700&family=JetBrains+Mono:wght@400..600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/site.css?v={CSS_V}">
<script>(function(d){{d.classList.add('js');var m=matchMedia('(prefers-reduced-motion: reduce)').matches,s;try{{s=sessionStorage.getItem('psc-intro')}}catch(e){{}}{intro_js}}})(document.documentElement)</script>
{schema}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<i class="progress" aria-hidden="true"></i>
{intro() if home else ''}
<header class="site-header">
  <div class="wrap bar">
    {logo(r)}
    <nav class="nav" id="nav" aria-label="Main">{nav}</nav>
    <div class="header-cta">
      <a class="header-tel" href="{TEL_HREF}">{TEL}</a>
      <a class="btn sm" href="{r}contact/">Free quote</a>
      <button class="burger" type="button" aria-label="Menu" aria-controls="mnav" aria-expanded="false"><i></i><i></i></button>
    </div>
  </div>
</header>
<nav class="mnav" id="mnav" aria-label="Mobile">{mnav}<div class="mnav-foot"><a class="btn ghost" href="{TEL_HREF}">Call us</a><a class="btn" href="{r}contact/">Free quote</a></div></nav>
<main id="main">
{body(r) if callable(body) else body}
</main>
{footer(r, home)}
<script src="{r}assets/site.js?v={JS_V}" defer></script>
</body>
</html>
'''
    dest = os.path.join(OUT, path, 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w', encoding='utf8').write(doc)
    print('wrote', os.path.relpath(dest, OUT))


# ------------------------------------------------------------------ HOME
def home(r):
    svc = [
        ('seo/', 'SEO', 'Search Engine Optimisation is an extensive bundle that requires consistent monitoring and attention. We’re fully equipped to handle it for you.',
         '<div class="art art-bars">' + ''.join(f'<i style="--h:{h}%;--n:{i}"></i>' for i, h in enumerate([22, 34, 30, 48, 62, 78, 100])) + '</div>'),
        ('web-design/', 'Web Design', 'Your website is your storefront – the very first impression a customer gets of your brand. Make it a good one.',
         '<div class="art art-win"><i></i><i></i><i></i></div>'),
        ('hosting/', 'Hosting', 'Put your web hosting into the hands of a trusted professional and say goodbye to day-to-day technical stress and wasted time.',
         '<div class="art art-rack"><i></i><i></i><i></i></div>'),
        ('ppc/', 'PPC', 'Targeted, effective PPC ads that establish your brand beyond your website. Increase conversions, boost web traffic, or why not do both?',
         '<div class="art art-click"><span class="ring">€</span></div>'),
    ]
    cards = ''.join(f'<a class="svc" href="{r}{u}" data-reveal style="--d:{(i%2)*.1:.1f}s"><span class="num">0{i+1}</span><span class="go">{ARR}</span>{art}<h3>{t}</h3><p>{d}</p></a>' for i, (u, t, d, art) in enumerate(svc))
    marquee = ''.join(f'<span>{t}</span>' for t in ['Search Engine Optimisation', 'Web Design', 'Hosting', 'Pay Per Click', 'Digital Marketing', 'Cork, Ireland'] * 2)
    values = [
        ('High rankings', 'We will vastly improve your current rankings within 30 days! Our systems will generate comprehensive reports to prove these results.', '<path d="M4 18l6-6 4 4 6-9"/><path d="M15 7h5v5"/>'),
        ('Long term effects', 'We use a specialised mix of organic and non-organic SEO techniques that will keep your website constantly ranking at the top of the search engines.', '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
        ('Qualified staff', 'All of our staff are highly motivated, qualified in various disciplines and have many years’ experience in search engine optimisation.', '<path d="M12 3l9 5-9 5-9-5z"/><path d="M7 11v5c3 2 7 2 10 0v-5"/>'),
        ('Support', 'Our staff are delighted to assist you via email, video call, face to face and telephone. We are available from 8am to 5pm daily, with emergency out-of-hours assistance.', '<path d="M4 5h16v11H9l-5 4z"/>'),
        ('Powerful tools', 'We utilise the latest rank tracking software and tools that delve deep into the hidden issues that prevent your website from beating your key competitors.', '<path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>'),
        ('Confidentiality', 'Confidentiality is paramount. We will not work with your direct competitors and never disclose the methods that we have tailored to your website.', '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'),
    ]
    vals = ''.join(f'<article class="value"><span class="ic"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ic}</svg></span><h3>{t}</h3><p>{d}</p></article>' for t, d, ic in values)
    return f'''
<section class="hero">
  <div class="hero-bg"><i class="orb a"></i><i class="orb b"></i></div>
  <div class="wrap hero-grid">
    <div>
      <span class="eyebrow fade-up">SEO company · Cork, Ireland</span>
      <h1>{lines('The #1 SEO', 'company', 'in <em>Cork.<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path d="M4 14 C 70 2, 150 2, 296 10"/></svg></em>')}</h1>
      <p class="hero-lead fade-up" style="--d:.1s">You won’t get noticed on Google without sorting out your website’s SEO. PRO SEO Cork delivers real leads, real conversions and real business – through SEO, PPC, web design and hosting.</p>
      <div class="hero-actions fade-up" style="--d:.2s">
        <a class="btn" href="{r}contact/">Request a call back {ARR}</a>
        <a class="btn ghost" href="{TEL_HREF}">Call for a free quote · {TEL}</a>
      </div>
      <div class="hero-proof fade-up" style="--d:.3s"><span>{REVIEW_COUNT} five-star Google reviews</span><span>Google Partner</span><span>2023 Best Rated SEO Agency, Cork</span><span>Fully Irish owned</span></div>
    </div>
    <div class="serp fade-up" style="--d:.25s" aria-hidden="true">
      <div class="serp-bar">{MAG}<span class="q"></span><i class="caret"></i></div>
      <div class="serp-meta"><b style="font-weight:400">Searching…</b><span>google.ie</span></div>
      <ol class="serp-list">{serp_rows(4, 'Your business', 'yourbusiness.ie')}</ol>
      <div class="serp-foot"><span>Organic visibility</span><svg class="spark" viewBox="0 0 120 34"><path d="M2 30 L20 27 L34 28 L50 20 L64 22 L80 12 L96 10 L118 3"/></svg></div>
    </div>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="marquee-track">{marquee}</div></div>

<section class="section">
  <div class="wrap statement-wrap">
    <p class="statement">Optimising your SEO is the only way to guarantee consistent leads and real customers.</p>
    <div data-reveal>
      <p style="color:var(--muted)">Getting to the top on Google is an impossible feat for someone who lacks the skills and training to do so. For the experts at PRO SEO Cork, Google search ranking is what we do.</p>
      <p style="color:#fff;font-weight:600">Wondering how you found us today? It was probably through our own top-ranking SEO.</p>
      <a class="link-arrow" href="{r}about/">About PRO SEO {ARR}</a>
    </div>
  </div>
</section>
{main_site(r)}

<section class="section on-navy" style="background:linear-gradient(var(--ink),var(--navy))">
  <div class="wrap">
    <div class="section-head" data-reveal><span class="eyebrow">What are you looking for today?</span><h2>An online presence isn’t enough. Dominate search.</h2>
      <p>Whether you need targeted PPC, advanced web design or strategic hosting, take the work off your back and hand it over to an industry professional.</p></div>
    <div class="services">{cards}
      <a class="svc wide" href="{r}digital-marketing/" data-reveal><span class="num">05</span><span class="go">{ARR}</span><h3>Digital Marketing Agency</h3><p>One of the leading digital marketing agencies in Cork. We know what works, and use strategic techniques to constantly improve online marketing campaigns.</p></a>
    </div>
  </div>
</section>

<section class="section on-navy">
  <div class="wrap">
    <div class="section-head" data-reveal><span class="eyebrow">Try it yourself</span><h2>What is the top spot worth to your business?</h2>
      <p>Move the sliders to see roughly how many visitors you’re leaving to competitors each month.</p></div>
    {estimator()}
  </div>
</section>
{audit_band(r)}
<section class="section on-paper" style="padding-top:0">
  <div class="wrap">
    <div class="section-head" data-reveal><span class="eyebrow">How we work</span><h2>A trusted, long-lasting relationship – not a one-off job.</h2></div>
    <div class="steps" data-reveal>
      <div class="step"><h3>Audit</h3><p>We provide an SEO audit of your site, with recommendations and suggestions on going forward with your campaign.</p></div>
      <div class="step"><h3>Strategy</h3><p>We propose and implement strategies that will work for your business and your budget.</p></div>
      <div class="step"><h3>Optimise</h3><p>SEO needs consistent monitoring and attention. We handle it for you, month after month.</p></div>
      <div class="step"><h3>Report</h3><p>Communication is key. You’re kept updated throughout every stage of the process.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split even" style="align-items:center">
    <div data-reveal>
      <div class="stat-xl"><span data-count="95">95</span><sup>%</sup></div>
      <p style="font-size:20px;color:#fff;max-width:26ch;margin-top:18px">of organic traffic goes to the first page of Google search results.</p>
    </div>
    <div data-reveal style="--d:.15s">
      <blockquote class="quote">“If it isn’t on Google, <span>it doesn’t exist.</span>”</blockquote>
      <p class="quote-by">— Jimmy Wales, founder of Wikipedia</p>
    </div>
  </div>
  <div class="wrap" style="margin-top:clamp(56px,8vw,100px)">
    <div class="section-head" data-reveal><span class="eyebrow">Why do our customers love us?</span><h2>Real leads. Real conversions. Real business.</h2></div>
    <div class="values three" data-reveal>{vals}</div>
  </div>
</section>

{reviews(r)}

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="section-head" data-reveal><span class="eyebrow">From the blog</span><h2>Straight-talking SEO advice.</h2></div>
    <a class="post-card" href="{r}how-seo-can-help-cork-businesses/" data-reveal>
      <div class="post-art"></div>
      <div class="post-body"><span class="eyebrow">Blog</span><h3>How SEO Can Help Cork Businesses</h3><p>Every business, whether it is small or big, needs some kind of internet exposure. If you own a website, it is hugely important that your site is ranking high in organic search results.</p><span class="link-arrow">Read more {ARR}</span></div>
    </a>
  </div>
</section>
{cta_band(r)}'''


HOME_SCHEMA = '<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "ProfessionalService", "name": "PRO SEO Cork", "url": "https://proseocork.ie/",
    "telephone": "+353212021092", "email": EMAIL,
    "address": {"@type": "PostalAddress", "streetAddress": "Phoenix House, Monahan Road", "addressLocality": "Cork", "addressRegion": "Co. Cork", "postalCode": "T12 H1XY", "addressCountry": "IE"},
    "areaServed": "Cork", "description": "SEO, PPC, web design and hosting company in Cork, Ireland."}) + '</script>'


# ------------------------------------------------------------------ SEO
def seo(r):
    return page_hero(r, 'SEO', ['Search Engine', 'Optimisation'], 'There is no point in having a website if it is <em>not seen</em> on the internet.', 'SEO Cork') + prose_section([
        'We understand how search engines work better than anyone else. We have many years of experience in SEO and have brought many companies to success.',
        'Our SEO services are extensive and varied, with the main objective of achieving <mark>maximum visibility</mark> for our clients’ online content in search engine results pages.',
        'With a beautifully designed and SEO-friendly site, we can create effective campaigns and drive quality organic traffic to your site. Real leads, real conversions, real business.',
        'Search Engine Optimisation is an extensive bundle that requires consistent monitoring and attention. PRO SEO Cork is fully equipped to handle your SEO for you, working with you in a trusted, long-lasting relationship. We provide a range of competitive marketing packages to suit your individual needs, and believe that communication is key for job success.',
    ], 'Google search ranking is what we do.') + f'''
<section class="section on-navy">
  <div class="wrap">
    <div class="section-head" data-reveal><span class="eyebrow">Try it yourself</span><h2>What is the top spot worth?</h2><p>The first page of Google takes the overwhelming majority of clicks – and the first result takes the biggest share of all.</p></div>
    {estimator()}
  </div>
</section>''' + feats('When you work with PRO SEO on your SEO:', [
        ('An SEO audit of your site', 'We start by looking under the bonnet: a full audit of your site and where it stands in search today.'),
        ('Clear recommendations', 'Recommendations and suggestions on going forward with your campaign – strategies that work for your business and budget.'),
        ('Consistent monitoring', 'Ongoing monitoring and attention, with honest, transparent updates at every stage of the process.'),
    ]) + explain('What is SEO?', [
        'SEO stands for Search Engine Optimisation. It is a process of optimising your site to gain quality and quantity organic traffic through search engines such as Google.',
        'Organic search plays a major part in the overall performance of your website, as well as being a crucial component of many engagements and conversions.',
        f'<a class="link-arrow" href="{r}how-seo-can-help-cork-businesses/">Read: How SEO Can Help Cork Businesses {ARR}</a>',
    ]) + find_more(r, [
        'If you’re interested to learn more about our SEO services, get in touch. We’re happy to answer any questions you may have about SEO in general.',
    ], [('Next service', 'Web Design', 'web-design/'), ('Also', 'PPC', 'ppc/')]) + cta_band(r)


# ------------------------------------------------------------------ WEB DESIGN
def web(r):
    ba = '''
<div class="ba" data-reveal>
  <div class="ba-old" aria-hidden="true">
    <div class="ttl">~ Welcome To Our Web Site ~</div>
    <div class="mq"><span>*** NEW!!! Click here for special offers *** Best viewed in 800x600 *** Sign our guestbook ***</span></div>
    <table><tr><td style="width:28%"><a>Home</a><br><a>About Us</a><br><a>Products</a><br><a>Links</a><br><a>Guestbook</a><br><a>E-mail Us</a></td>
    <td><b>About our company</b><br>We are a company. Please see our products page for more information about our products. This site is under construction.<br><span class="ctr">Visitors: 0004127</span></td></tr></table>
  </div>
  <div class="ba-new" aria-hidden="true">
    <div class="nv"><span>Your Brand</span><span><i></i><i></i><i></i><b>Get a quote</b></span></div>
    <h4>A site customers <span>come back to.</span></h4>
    <div class="cards"><i></i><i></i><i></i></div>
  </div>
  <span class="ba-tag l">Early 2000s</span><span class="ba-tag r">Today</span>
  <i class="ba-handle"></i>
  <input type="range" min="0" max="100" value="50" aria-label="Drag to compare a dated website with a modern one">
</div>'''
    return page_hero(r, 'Web Design', ['Web', 'Design'], 'Getting customers onto your website is essential… but that’s <em>only half</em> the challenge.', 'Web design Cork') + prose_section([
        'When somebody visits your website for the first time, they’re getting the very first impression of your business. Your brand, and everything you stand for, is summed up in your landing page.',
        'Words matter. There’s no denying that they do. But if your website looks like it’s been designed in the early 2000s, or worse, there’s just no easy way to navigate it, your customers will drop away whether they’re interested in what you have to say or not. This is why website design should never be ignored, or even considered second best. It’s one of the most important impressions of your business you can give.',
        'Not many people are blessed with the skills and talent required to produce a clean, fresh, modern website design that really showcases exactly what your business is all about. Luckily, we have designers at Pro SEO who are experienced and equipped with all the technical skills and design flair to produce an enviable design for your website that suits your exact requirements.',
        'If you want to gain trust and respect from your customers, website design is the way forward. We’re all drawn to pretty things, and web browsing is no exception. At Pro SEO, we can design you a website that your customers will want to return to, <mark>time and time again</mark>.',
    ], 'Your website is your storefront.') + f'''
<section class="section on-navy">
  <div class="wrap">
    <div class="section-head" data-reveal><span class="eyebrow">Drag to compare</span><h2>Designed in the early 2000s – or designed to win customers?</h2></div>
    {ba}
  </div>
</section>''' + feats('Working with Pro SEO, we can offer you a guarantee of:', [
        ('A fantastic looking, original website', 'One that will help you stand out from your competitors and appeal to your target audience and beyond.'),
        ('100% uniqueness', 'We don’t rest on pre-produced templates and drag-and-drop graphics. Our designs go beyond pre-made themes and are individually tailored to the specific business we’re working with.'),
        ('Hosting when you’re live', f'Additional hosting services for when the finished product is in place – <a href="{r}hosting/" style="color:var(--orange-2)">find out more on what we offer here</a>.'),
    ]) + explain('What is web design?', [
        'Web design refers to everything related to the appearance of a website, from the type and size of the font used, to the images showcased, the clickable features, and the colour palette featured. Every website you visit is characterised by its own design – and it’s likely that you have your favourites and your not-so-favourites of the bunch.',
        'Web design is the most effective from a sales perspective when you outsource the job to somebody else. Why? Because it gives you originality, which is key when it comes to succeeding in digital marketing.',
    ]) + find_more(r, [
        'At Pro SEO, we’re on hand to assist you with all aspects of website design, no matter how big or small. Whether you’ve got a good idea of what you’re after, or you’d like to put your trust in our hands to produce something exceptional, we’re here to help.',
        'Don’t hesitate to get in touch with any enquiries you might have, or to discover more about the competitive web design packages we have on offer.',
    ], [('Next service', 'Hosting', 'hosting/'), ('Also', 'SEO', 'seo/')]) + cta_band(r)


# ------------------------------------------------------------------ HOSTING
def hosting(r):
    ok = '<span class="ok">● Looked after</span>'
    panel = f'''
<div class="status" data-reveal aria-hidden="true">
  <div class="status-top"><span>yourbusiness.ie</span><span class="live">Online</span></div>
  <div class="status-row"><div><b>Site management</b><span>Alterations and updates handled for you</span></div>{ok}</div>
  <div class="status-row"><div><b>Security</b><span>Login protection and advanced security features</span></div>{ok}</div>
  <div class="status-row"><div><b>Analytics</b><span>Know how your site is performing</span></div>{ok}</div>
  <div class="status-row"><div><b>Traffic monitoring</b><span>We’re first to let you know of any issues</span></div>{ok}</div>
  <svg class="pulse-line" viewBox="0 0 600 34" preserveAspectRatio="none"><path d="M0 17 H120 L135 4 L150 30 L165 17 H300 L315 6 L330 28 L345 17 H470 L485 4 L500 30 L515 17 H600"/></svg>
</div>'''
    return page_hero(r, 'Hosting', ['Hosting'], 'Running a website is <em>hard work</em>. Hosting it shouldn’t be.', 'Web hosting Cork') + f'''
<section class="section on-paper">
  <div class="wrap split">
    <div class="sticky" data-reveal><h2 class="h2">Some hosts are acceptable. We aim for exceptional.</h2></div>
    <div class="prose" data-reveal>
      <p>There’s so much to consider. Site updates. Blog posts. SEO. Product alterations. And that’s without the added pressure of hosting the whole thing yourself.</p>
      <p>When you publish a website for the world to see, your site has to move onto a hosting platform where it can effectively “live” online. The problem is, there’s a lot of pressure involved in choosing the right host. You might panic and find the cheapest option you come across. Or you might be drawn to a “good deal” that seems impossible to turn down. This can often lead to disappointment.</p>
      <p>When it comes to web hosting, you want a partner you can trust. Someone you can count on to be the first to let you know of any issues, and who solves them as quickly as possible. Someone who can help you deal with website alterations and updates immediately. Here at Pro SEO, <mark>our mission is to be that someone</mark>.</p>
      <p>We offer the best web hosting for businesses of every kind. Site management, security, analytics, and traffic monitoring all rolled into one. Whether you’re getting your website started or you’re looking to move from an old host, we’re here to make the experience as simple and valuable as possible.</p>
    </div>
  </div>
</section>
<section class="section on-navy">
  <div class="wrap split even" style="align-items:center">
    <div data-reveal><span class="eyebrow">All rolled into one</span><h2 class="h2" style="margin:18px 0">A partner you can trust with your website’s home.</h2><p style="color:var(--muted);font-size:19px">Start from scratch or transfer an old site for optimum performance on our platform.</p></div>
    {panel}
  </div>
</section>''' + feats('When you work with Pro SEO, we can offer you:', [
        ('Exceptional speed', 'Optimum performance that’ll make navigation simple and, most importantly, won’t frustrate your customers.'),
        ('Security you can rely on', 'Greatly minimising your risk of falling prey to some of the nastier bots that roam the internet, with protection on logins and advanced security features throughout your site.'),
        ('Simplicity at every stage', 'Technology is complicated enough. We can take your website live within minutes, and we’re always on hand to help whenever you need us.'),
    ]) + explain('What is hosting?', [
        'A web hosting server is the location where your website sits when it’s live – sort of like its online home. The job of the web hosts behind this server is to help you to manage and look after your website as smoothly as possible.',
        'Web hosting is essential if you want your website to actually go out beyond your own personal device, so there’s no getting around it.',
    ]) + find_more(r, [
        'Web hosting is what you make of it, and we understand that everyone has very different needs when it comes to their own particular websites. The most important thing is that your website is performing successfully through our hosting services, without the stresses of hosting your site on a private web server.',
        'Making the decision on a hosting service provider doesn’t often produce a clear solution, so please do contact us if you need advice or assistance before choosing a host for your website.',
    ], [('Next service', 'PPC', 'ppc/'), ('Also', 'Web Design', 'web-design/')]) + cta_band(r)


# ------------------------------------------------------------------ PPC
def ppc(r):
    def f(i, lab, mn, mx, st, v, out):
        return f'<div class="field"><label for="ppc-{i}">{lab} <output id="ppc-{i}-out" for="ppc-{i}">{out}</output></label><input type="range" id="ppc-{i}" min="{mn}" max="{mx}" step="{st}" value="{v}"></div>'
    calc = f'''
<div class="tool" id="ppc-calc" data-reveal>
  <div>
    {f('budget', 'Monthly ad budget', 200, 10000, 100, 1500, '€1,500')}
    {f('cpc', 'Average cost per click', 0.2, 10, 0.1, 1.5, '€1.50')}
    {f('cr', 'Visitors who become customers', 0.5, 15, 0.5, 3, '3.0%')}
    {f('sale', 'Average value of a sale', 20, 5000, 10, 250, '€250')}
    <p class="fine">This simply does the maths on the numbers you enter – it isn’t a quote or a promise. We’ll give you realistic figures for your own market when we talk.</p>
  </div>
  <div class="tool-out" aria-live="polite">
    <div class="big-num"><span id="ppc-rev">€0</span><small>estimated monthly revenue from your ads</small></div>
    <div class="kpis">
      <div class="kpi"><b id="ppc-clicks">0</b><span>clicks to your site</span></div>
      <div class="kpi"><b id="ppc-conv">0</b><span>new customers</span></div>
      <div class="kpi"><b id="ppc-cpa">—</b><span>cost per customer</span></div>
      <div class="kpi"><b id="ppc-roas">—</b><span>return on ad spend</span></div>
    </div>
  </div>
</div>'''
    return page_hero(r, 'PPC', ['Pay Per', 'Click'], 'What’s the problem with traditional advertising? <em>It’s disposable.</em>', 'PPC management Cork') + prose_section([
        'Those flyers you delivered last week, the posters you tacked to your local noticeboards, the newspaper ads… every single one of them is going to end up in the bin at some point in the future. There’s no guarantee of how long you’ll stay within the public eye – a few weeks, if you’re lucky, but most likely less.',
        'That’s what makes PPC so desirable: <mark>it’s designed to last. And it does.</mark>',
        'PPC, also known as Pay Per Click advertising, is one of the best forms of online marketing. It enables you to focus on your precise target audience and tell them exactly what they want to hear. They might not have planned to visit your website – they might not have even heard of you – but a good PPC ad can give them an immediate need to click through to your site.',
        'At Pro SEO, our custom PPC packages allow you to achieve your goals faster. Whether you want to increase conversions, revenue, or both, our PPC expertise can help you get there. PPC is one of the most cost-effective digital marketing solutions for any business.',
    ], 'Seen at the right time, by the right people.') + f'''
<section class="section on-navy">
  <div class="wrap">
    <div class="section-head" data-reveal><span class="eyebrow">Run the numbers</span><h2>What could a PPC campaign return?</h2><p>Plug in your own figures to see how budget, click cost and conversion rate fit together.</p></div>
    {calc}
  </div>
</section>''' + feats('When you work with Pro SEO, we guarantee you:', [
        ('Advanced competitor analysis', 'To fully understand your business’ niche and determine exactly which of your local competitors you need to knock off the top search engine spots.'),
        ('Extensive campaign management', 'Including keyword alterations, adjustments to bidding, keeping a close eye on search engine results and adding in optimisations to improve campaigns.'),
        ('Monitoring of every ad', 'All aspects of your search engine ads, including click-through rates, trending or successful ads, and leads and sales.'),
    ]) + explain('How does PPC work?', [
        'As a business, in PPC terms, you’re known as the advertiser. The advertiser uses PPC to promote their business, or a niche product or service on their website that they want to drive traffic to. The most effective PPC campaigns can generate new leads in the background, without the need for exceptional effort on the business’ part.',
        'When you work with us at Pro SEO, we source the most trusted and relevant PPC networks to place your Pay Per Click adverts. When somebody clicks on your advert through the PPC network, you pay a small fee to the host. The fee can vary depending on the networks we’re placing your adverts on, the number of adverts, and other factors.',
    ]) + find_more(r, [
        'To learn more about our tailored PPC packages, get in touch with a member of our team. We can discuss your exact needs and decide on the best fit for you.',
        'Don’t hesitate to come forward even if you’re unsure of what you need. We can talk you through the process and help you decide what would fit your business best. Our goal is to produce the most successful and effective PPC conversions for you – it makes us look good – so please know that our advice comes from a place of genuine interest. We want to see you succeed.',
    ], [('Next', 'Digital Marketing', 'digital-marketing/'), ('Also', 'SEO', 'seo/')]) + cta_band(r)


# ------------------------------------------------------------------ DIGITAL MARKETING
def dm(r):
    return page_hero(r, 'Digital Marketing', ['Digital', 'Marketing', 'Agency'], 'Looking to increase your online presence? You’ve come to the <em>right place</em>.', 'PRO SEO Cork') + f'''
<section class="section on-navy" style="background:linear-gradient(var(--ink),var(--navy))">
  <div class="wrap split even" style="align-items:center">
    <div data-reveal>
      <p style="font-size:22px;color:#fff;font-weight:500">As one of the leading digital marketing agencies in Cork, our approach is simple. We know what works, and will use strategic techniques to constantly improve online marketing campaigns.</p>
      <p style="color:var(--muted)">We are a fully Irish owned agency and have worked with many successful clients in businesses both small and large, helping them to achieve real online success. We specialise in all areas of digital marketing, which include SEO, PPC, Web Design and Hosting.</p>
      <p style="color:var(--muted)">We can take your business campaign to another level by working hard, bringing a solid foundation, and proposing and implementing strategies that will work for your business and budget. A good online strategy is important to grow your online sales, increase online presence, achieve higher rankings on search engines, and profitable revenue all round.</p>
    </div>
    <div class="orbit" data-reveal style="--d:.15s">
      <i class="orbit-ring"></i><i class="orbit-ring in2"></i>
      <div class="orbit-core">Your<br>business</div>
      <a href="{r}seo/"><small>01</small>SEO</a><a href="{r}ppc/"><small>02</small>PPC</a><a href="{r}web-design/"><small>03</small>Web Design</a><a href="{r}hosting/"><small>04</small>Hosting</a>
    </div>
  </div>
</section>
<section class="section on-paper">
  <div class="wrap">
    <div class="section-head" data-reveal><span class="eyebrow">In-house</span><h2>Our in-house digital marketing services include:</h2></div>
    <article class="dm-block" data-reveal><span class="n">01</span><div><h2>Search Engine Optimisation</h2>
      <p>We understand how search engines work better than anyone else. We have many years of experience in SEO and have brought many companies to success. Our SEO services are extensive and varied, with the main objective of achieving maximum visibility for our clients’ online content in search engine results pages.</p>
      <p>There is no point in having a website if it is not seen on the internet. The Wikipedia founder Jimmy Wales once said, “if it isn’t on Google it doesn’t exist”. The first page of Google search results will get 95% of organic traffic. With a beautifully designed and SEO-friendly site, we can create effective campaigns and drive paid and quality organic traffic to your site. We will provide an SEO audit of your site, recommendations, and suggestions on going forward with your campaign.</p>
      <a class="link-arrow" href="{r}seo/">More about SEO {ARR}</a></div></article>
    <article class="dm-block" data-reveal><span class="n">02</span><div><h2>PPC (Pay Per Click) Google Ads</h2>
      <p>Maximise your revenue through paid advertising. PPC is a great way of getting your business to the top of Google straight away, just when your potential customers may need your products or services. We will work with you to create a PPC campaign suitable for your business and long-term goals that will result in a month-to-month return on investment.</p>
      <p>We will help you get seen at the right time. Google Analytics is essential to the implementation, tracking, and ongoing optimising of all our campaigns. We are confident in our ability to run successful Google ad campaigns so you can achieve the best return on investment.</p>
      <a class="link-arrow" href="{r}ppc/">More about PPC {ARR}</a></div></article>
    <article class="dm-block" data-reveal><span class="n">03</span><div><h2>Web Design</h2>
      <p>Your website is the centre of your online presence. It is the first encounter your potential customers will have with you, so first impressions do count. Our websites are developed and designed beautifully, but most important, they will deliver results through our expert SEO strategies.</p>
      <p>Our websites work across all devices, including mobile, desktop, tablet and laptop. We aim to create user-friendly, visually pleasing and unique websites that will showcase your business to the online world. Our web design team will create a website that is suitable for your business and budget.</p>
      <a class="link-arrow" href="{r}web-design/">More about web design {ARR}</a></div></article>
  </div>
</section>
<section class="section on-navy">
  <div class="wrap">
    <div class="section-head" data-reveal><span class="eyebrow">Through our main agency, SEO Solutions</span><h2>Need something more specialised?</h2><p>Our main site covers the full range of search and marketing services.</p></div>
    <div class="chips" data-reveal><a href="{MAIN}/seo-locations.html" target="_blank" rel="noopener">Local SEO</a><a href="{MAIN}/technical-seo.html" target="_blank" rel="noopener">Technical SEO</a><a href="{MAIN}/link-building-services.html" target="_blank" rel="noopener">Link Building</a><a href="{MAIN}/online-reputation-management.html" target="_blank" rel="noopener">Reputation Management</a><a href="{MAIN}/google-remarketing.html" target="_blank" rel="noopener">Google Remarketing</a><a href="{MAIN}/youtube-ads-management.html" target="_blank" rel="noopener">YouTube Ads Management</a><a href="{MAIN}/email-marketing.html" target="_blank" rel="noopener">Email Marketing</a><a href="{MAIN}/website-speed-improvement.html" target="_blank" rel="noopener">Website Speed Improvement</a><a href="{MAIN}/website-migration.html" target="_blank" rel="noopener">Website Migration</a><a href="{MAIN}/international-seo.html" target="_blank" rel="noopener">International SEO</a><a href="{MAIN}/white-label-seo.html" target="_blank" rel="noopener">White Label SEO</a><a href="{MAIN}/medical-healthcare-seo.html" target="_blank" rel="noopener">Medical / Healthcare SEO</a><a href="{MAIN}/construction-seo.html" target="_blank" rel="noopener">Construction SEO</a></div>
  </div>
</section>''' + cta_band(r, 'Digital marketing is fundamental to any business.', 'Talk to us today or request a free quote. We would love to hear from you.')


# ------------------------------------------------------------------ ABOUT
def about(r):
    tiles = ''.join(f'<a class="svc" style="grid-column:span 4;min-height:220px" href="{r}{u}" data-reveal><span class="num">0{i+1}</span><span class="go">{ARR}</span><h3>{t}</h3></a>' for i, (u, t) in enumerate([('web-design/', 'Web Design'), ('hosting/', 'Web Hosting'), ('ppc/', 'PPC')]))
    return page_hero(r, 'About', ['Welcome to', 'Pro SEO'], 'A leading provider of SEO services in Cork <em>and beyond</em>.', 'About us') + prose_section([
        'PRO SEO is a leading provider of SEO services in Cork and beyond. We offer intensive PPC, web design and hosting packages to help you succeed in your digital marketing campaigns, bring in new leads and communicate your brand across the internet.',
        'SEO is an essential tactic for online business growth. With so many consumers making purchasing decisions straight from a search engine, it has become increasingly important for businesses to be at the very forefront of these search results. PRO SEO is the Search Engine Optimisation provider you need to help achieve your business goals and beyond.',
        'Don’t settle for poor site management, shoddy website design and unsuccessful PPC campaigns when you could put the job in the hands of a team of experts. At PRO SEO, we’re here to offer you all the support you could require in the digital field.',
        'Since PRO SEO was established, our values have always been deep-rooted across the business: to <mark>put our clients first</mark>, helping them to boost traffic to their websites without the need for any gruelling work from their end. Our mission is simple enough: to help companies to maximise their online presence with the purpose of bringing in new customers and clients, enabling them to reach their full potential.',
    ], 'What we do.') + f'''
<section class="section on-navy">
  <div class="wrap">
    <div class="section-head" data-reveal><span class="eyebrow">Services</span><h2>Our focused and individually tailored services include the following:</h2></div>
    <div class="services">{tiles}</div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head" data-reveal><span class="eyebrow">How we think</span><h2>Only the full package gets results.</h2></div>
    <div class="values" data-reveal>
      <article class="value"><h3>Collaboration &amp; adaptability</h3><p>We believe that only the full package can help you to achieve success in digital marketing, and we understand the importance of collaboration and adaptability when it comes to helping a business meet its own individual goals. We’re keen to create meaningful, long-lasting relationships with the companies we work with.</p></article>
      <article class="value"><h3>Dedication</h3><p>No job would end in success without dedication. Our team of committed individuals are not only equipped with the knowledge and skills to carry a job forward, but with the determination and positive outlook to see it through. We’re very proud and passionate about the work that we do.</p></article>
      <article class="value"><h3>Over-delivering</h3><p>We believe that over-delivering is the only guaranteed way of meeting a client’s requirements, so we’re always willing to put in the hard work to go above and beyond our initial promises.</p></article>
      <article class="value"><h3>Transparency</h3><p>Communication is essential to getting the job done properly. It’s our priority to keep you updated throughout every stage of the process, and you can count on us to communicate with transparency and honesty throughout our relationship.</p></article>
    </div>
  </div>
</section>
<section class="section on-paper">
  <div class="wrap proof" data-reveal>
    <div class="award"><img src="{r}assets/award-2023.jpg" alt="2023 Winner – Best Rated SEO Agencies, Cork (SocialAppsHQ)" width="600" height="600" loading="lazy"></div>
    <div><span class="eyebrow">Why companies choose us</span><h2 class="h2" style="margin:16px 0 14px">Time and time again.</h2><p style="max-width:56ch;margin:0">Companies choose to work with us time and time again because we can offer them not only clear, impressive results, but our personal commitment to making every job our priority. With years of knowledge and experience behind us, and the drive to make your digital marketing a success, you can count on us to deliver exactly what you hoped for – and more.</p></div>
    <div></div>
  </div>
</section>''' + reviews(r) + cta_band(r)


# ------------------------------------------------------------------ CONTACT
def contact(r):
    return page_hero(r, 'Contact', ['Contact', 'us'], 'Request a <em>free consultation</em> – a member of our team will be in touch.', 'Get in touch') + f'''
<section class="section" style="padding-top:20px">
  <div class="wrap contact-grid">
    <div data-reveal>
      <ul class="info-list">
        <li><small>Phone</small><a href="{TEL_HREF}">{TEL}</a></li>
        <li><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><small>Cork office</small><address>Phoenix House, Monahan Road,<br>Cork, Co. Cork T12 H1XY</address></li>
        <li><small>Main agency · SEO Solutions, Dublin</small><a href="{MAIN}/" target="_blank" rel="noopener" style="font-size:20px">6a Trinity St, Dublin 2 · seosolutions.ie</a></li>
      </ul>
      <div class="map"><iframe title="Map showing PRO SEO Cork, Phoenix House, Monahan Road, Cork" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Phoenix+House,+Monahan+Road,+Cork,+T12+H1XY&amp;output=embed"></iframe></div>
      <p style="margin:14px 0 0"><a class="link-arrow" href="https://www.google.com/maps/search/?api=1&amp;query=Phoenix+House%2C+Monahan+Road%2C+Cork+T12+H1XY" target="_blank" rel="noopener">Open in Google Maps {ARR}</a></p>
    </div>
    <form class="form" id="enquiry" data-to="{EMAIL}" data-reveal style="--d:.1s" novalidate>
      <h2>Request a free consultation</h2>
      <p class="note" style="margin-top:-8px;font-size:15px">Please fill in your details below, including the purpose of your enquiry, and a member of our team will be in touch for a more in-depth chat.</p>
      <div class="f"><label for="f-name">Name <i>*</i></label><input id="f-name" name="name" autocomplete="name" required></div>
      <div class="f"><label for="f-email">Email <i>*</i></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="f"><label for="f-phone">Phone number <i>*</i></label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
      <div class="f"><label for="f-domain">Domain</label><input id="f-domain" name="domain" placeholder="yourbusiness.ie" inputmode="url"></div>
      <div class="f full"><label for="f-message">Comment or message <i>*</i></label><textarea id="f-message" name="message" required></textarea></div>
      <div class="actions"><button class="btn" type="submit">Submit {ARR}</button><span class="form-msg" role="status"></span></div>
    </form>
  </div>
</section>'''


# ------------------------------------------------------------------ LONG-FORM
def render_blocks(blocks, skip_h1=True):
    out, in_ul = [], False
    for tag, text in blocks:
        if tag == 'h1' and skip_h1:
            continue
        t = html.escape(text, quote=False)
        if tag == 'li':
            if not in_ul:
                out.append('<ul>'); in_ul = True
            out.append(f'<li>{t}</li>')
            continue
        if in_ul:
            out.append('</ul>'); in_ul = False
        out.append(f'<{tag}>{t}</{tag}>')
        if text.strip().endswith('is located at:'):
            out.append(f'<p><strong>{ADDR}</strong></p>')
    if in_ul:
        out.append('</ul>')
    return ''.join(out)


def longform(key, crumb, h1, lead, eyebrow, extra=''):
    def body(r):
        return page_hero(r, crumb, h1, lead, eyebrow) + f'''
<section class="section on-paper"><div class="wrap"><div class="prose narrow" data-reveal>{render_blocks(LONG[key])}{extra.replace("{r}", r)}</div></div></section>''' + cta_band(r)
    return body


def blog(r):
    return page_hero(r, 'Blog', ['Blog'], 'Straight-talking advice on <em>getting found</em> online.', 'News &amp; advice') + f'''
<section class="section" style="padding-top:20px">
  <div class="wrap">
    <a class="post-card" href="{r}how-seo-can-help-cork-businesses/" data-reveal>
      <div class="post-art"></div>
      <div class="post-body"><span class="eyebrow">Blog</span><h3>How SEO Can Help Cork Businesses</h3><p>Every business, whether it is small or big, needs some kind of internet exposure. If you own a website, it is hugely important that your site is ranking high in organic search results. The main purpose of your website is to attract people so that they can engage with you…</p><span class="link-arrow">Read more {ARR}</span></div>
    </a>
  </div>
</section>''' + cta_band(r)


page('', 'SEO Cork - Experienced SEO Company - PRO SEO Cork', 'PRO SEO Cork is the #1 SEO company in Cork. SEO, PPC, web design and hosting that bring real leads, real conversions and real business. Call 021 202 1092.', home, home=True, schema=HOME_SCHEMA)
page('seo/', 'SEO Services Cork - PRO SEO Cork', 'Search engine optimisation in Cork. SEO audits, strategy and consistent monitoring to get your business to the top of Google.', seo)
page('web-design/', 'Web Design Cork - PRO SEO Cork', 'Original, 100% unique website design in Cork from PRO SEO. Modern, professional websites that customers want to return to.', web)
page('hosting/', 'Web Hosting Cork - PRO SEO Cork', 'Fast, secure, simple web hosting from PRO SEO Cork. Site management, security, analytics and traffic monitoring all rolled into one.', hosting)
page('ppc/', 'PPC Management Cork - PRO SEO Cork', 'Pay Per Click advertising in Cork. Competitor analysis, campaign management and monitoring from PRO SEO.', ppc)
page('digital-marketing/', 'Digital Marketing Agency Cork - PRO SEO Cork', 'PRO SEO Cork is a fully Irish owned digital marketing agency specialising in SEO, PPC, web design and hosting.', dm)
page('about/', 'About - PRO SEO Cork', 'PRO SEO is a leading provider of SEO services in Cork and beyond, offering PPC, web design and hosting packages.', about)
page('contact/', 'Contact - PRO SEO Cork', 'Contact PRO SEO Cork: Phoenix House, Monahan Road, Cork. Phone 021 202 1092. Request a free consultation.', contact)
page('category/blog/', 'Blog - PRO SEO Cork', 'SEO advice and news from PRO SEO Cork.', blog)
page('how-seo-can-help-cork-businesses/', 'How SEO Can Help Cork Businesses - PRO SEO Cork', 'Every business, small or big, needs internet exposure. Here is how SEO can help Cork businesses grow.',
     longform('post', 'Blog', ['How SEO Can', 'Help Cork', 'Businesses'], 'Every business needs internet exposure. Here’s how SEO <em>delivers it</em>.', 'Blog',
              '<p style="margin-top:2em"><a class="link-arrow" href="{r}category/blog/">← Back to the blog</a></p>'))
page('privacy-policy/', 'Privacy Policy - PRO SEO Cork', 'Privacy policy for the PRO SEO Cork website.',
     longform('privacy-policy', 'Privacy Policy', ['Privacy', 'Policy'], 'Your privacy is <em>critically important</em> to us.', 'Legal'))
page('terms-and-conditions/', 'Terms and Conditions - PRO SEO Cork', 'Terms and conditions for use of the PRO SEO Cork website.',
     longform('terms-and-conditions', 'Terms', ['Terms and', 'Conditions'], 'The rules and regulations for the use of <em>our website</em>.', 'Legal'))
