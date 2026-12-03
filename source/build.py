"""Build the bilingual-ready navigation and approved English IIH pages as static HTML."""
from pathlib import Path
from html import escape as e
import json
import re
from inner import render_inner
ROOT=Path(__file__).resolve().parent.parent
DIST=ROOT/'docs'
PUBLIC_URL='https://salahassi.github.io/iih-innovation-house'
data=json.loads((ROOT/'source/content.json').read_text())
art_filters=(ROOT/'source/partials/art-filters.html').read_text()
assets=json.loads((ROOT/'source/assets.json').read_text())
pages=data['pages']
footer=data['footer']
email=footer['Email']
nav=[('Home','/'),('AI Transformation','/ai-transformation/'),('Services','/services/'),('Platforms','/platforms/'),('Sectors And Proof','/sectors-and-proof/'),('Partners','/partners/'),('About','/about/'),('IIH In The News','/iih-in-the-news/'),('Contact','/contact/')]
EMAIL='mailto:'+email
LINKEDIN='https://www.linkedin.com/company/iih-ai/'
qual=data['header']['Primary Call To Action']
def link(name,url,css='',extra=''):
    return f'<a href="{e(url, quote=True)}" class="{css}" {extra}>{e(name)}</a>'
def button(name,url,alt=False):
    return link(name,url,'btn btn-ghost' if alt else 'btn btn-primary')
def icon(name):
    path={
       'down':'<path d="m6 9 6 6 6-6"/>','menu':'<path d="M3 7h18M3 12h18M3 17h18"/>','close':'<path d="m5 5 14 14M19 5 5 19"/>',
       'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
       'phone':'<path d="M5 3h3l2 5-2 2a14 14 0 0 0 6 6l2-2 5 2v3a2 2 0 0 1-2 2C10 21 3 14 3 5a2 2 0 0 1 2-2Z"/>',
       'message':'<path d="M21 12a9 9 0 0 1-13 8l-5 1 1-5a9 9 0 1 1 17-4Z"/>',
       'check':'<path d="m5 12 4 4L19 6"/>','plus':'<path d="M12 5v14M5 12h14"/>',
       'linkedin':'<path fill="currentColor" stroke="none" d="M20.45 2H3.55C2.7 2 2 2.68 2 3.52v16.96c0 .84.7 1.52 1.55 1.52h16.9c.86 0 1.55-.68 1.55-1.52V3.52c0-.84-.69-1.52-1.55-1.52ZM8.05 18.75H5.08V9.21h2.97v9.54ZM6.57 7.9a1.72 1.72 0 1 1 0-3.44 1.72 1.72 0 0 1 0 3.44Zm12.18 10.85h-2.97v-4.64c0-1.1-.02-2.53-1.54-2.53-1.55 0-1.79 1.21-1.79 2.45v4.72H9.49V9.21h2.84v1.3h.04c.4-.75 1.36-1.55 2.8-1.55 2.99 0 3.55 1.98 3.55 4.55v5.24Z"/>',
    }[name]
    return f'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'
def header(slug):
    route='/' if slug=='home' else '/'+slug+'/'
    def active(n,u): return link(n,u,'nav-link','aria-current="page"' if u==route else '')
    top=''.join(active(*x) for x in nav[1:5])
    sub=''.join(active(*x) for x in nav[5:])
    mobile=''.join(active(*x) for x in nav)
    return f'''<a class="skip" href="#main">Skip To Content</a><header class="site-header"><div class="wrap nav-wrap"><a href="/" class="wordmark" aria-label="Ideal Innovation House home"><img src="{assets['brand']['IIH Color']}" width="150" height="46" alt="Ideal Innovation House"></a><nav class="desktop-nav" aria-label="Main navigation">{top}<details class="menu-disclosure"><summary>Company {icon('down')}</summary><div class="dropdown">{sub}</div></details></nav><div class="nav-end">{link(qual,'/contact/#inquiry','btn header-cta')}<button class="menu-toggle" aria-controls="mobile-nav" aria-expanded="false" aria-label="Open navigation">{icon('menu')}</button></div></div><nav id="mobile-nav" class="mobile-nav" aria-label="Mobile navigation" hidden>{mobile}</nav></header>'''
def foot():
    footlinks=''.join(link(n,u) for n,u in nav)
    return f'''<footer class="site-footer"><div class="wrap"><div class="footer-grid"><div class="footer-brand"><a href="/"><img src="{assets['brand']['IIH White']}" width="178" height="50" alt="Ideal Innovation House"></a><p>{e(footer['Brand Promise'])}</p><p class="foot-line">{e(footer['Short Positioning Line'])}</p></div><nav class="foot-nav" aria-label="Footer navigation">{footlinks}</nav><div class="foot-contact"><p>{e(footer['Footprint'])}</p>{link(email,EMAIL)}<a class="linkedin" href="{LINKEDIN}" aria-label="IIH on LinkedIn">{icon('linkedin')}</a></div></div><div class="foot-bottom"><span>© 2026 Ideal Innovation House</span><a href="#top">Back To Top</a></div></div></footer>'''
def eyebrow(t):
    return f'<p class="eyebrow"><i aria-hidden="true"></i>{e(t)}</p>'
def closing(s):
    return f'''<section class="home-close"><div class="wrap close-layout"><div><h2>{e(s['Headline'])}</h2><p>{e(s['Body Copy'])}</p></div>{button(qual,'/contact/#inquiry')}</div></section>'''
def home():
    overview, entry, offerings, proof, reasons, end = pages['home']
    explorer = (ROOT/'source/partials/hero-explorer.html').read_text()
    title, separator, outcome = overview['Headline'].partition(' — ')
    hero = f'''<section class="mission-hero" aria-labelledby="hero-title">
      <div class="wrap hero-deck">
        <div class="hero-editorial">
          {eyebrow(overview['Eyebrow'])}
          <h1 id="hero-title">{e(title)}{f'<span>{e(separator)}{e(outcome)}</span>' if outcome else ''}</h1>
          <p class="hero-summary">{e(overview['Body Copy'])}</p>
          <p class="home-audience">{e(overview['Audience Line'])}</p>
          <div class="hero-actions">{button(qual,'/contact/#inquiry')}{button(overview['Secondary Call To Action'],'/ai-transformation/',True)}</div>
        </div>
        <div class="hero-model">{explorer}</div>
      </div>
    </section>'''
    partner_names = ['Microsoft','Elm','KPMG','NourNet','NHC Innovation']
    marks = ''.join(f'<img loading="lazy" width="125" height="38" src="{assets["partners"][name]}" alt="{e(name)}">' for name in partner_names)
    network = f'''<section class="network-strip" aria-label="Partners and relationships">
      <div class="wrap network-row"><a href="/partners/" class="network-name">Partners &amp;<br> Relationships</a><div class="network-marks">{marks}</div></div></section>'''

    entry_links = ['/services/#strategy', '/services/#solutions', '/services/#solutions', '/platforms/']
    routes = ''
    for i, url in enumerate(entry_links, 1):
        routes += f'''<a class="home-route" href="{url}">
          <h3>{e(entry[f'Card {i} Title'])}</h3><p>{e(entry[f'Card {i} Copy'])}</p>
          <span>{e(entry[f'Card {i} Link'])}</span></a>'''
    start = f'''<section class="home-start" aria-labelledby="start-heading"><div class="wrap">
      <div class="section-head"><div><h2 id="start-heading">{e(entry['Headline'])}</h2><p class="home-section-summary">{e(entry['Intro Copy'])}</p></div></div>
      <div class="home-routes">{routes}</div></div></section>'''

    services_cards = ''
    for i, (anchor, art) in enumerate([('strategy', 'strategy'), ('solutions', 'engineering'), ('products', 'platforms')], 1):
        services_cards += f'''<a class="path-card" href="/services/#{anchor}">
          <div class="path-art"><img src="/assets/{art}.webp" width="885" height="585" alt="" loading="lazy"></div>
          <div class="path-copy"><h3>{e(offerings[f'Card {i} Title'])}</h3><p>{e(offerings[f'Card {i} Copy'])}</p></div></a>'''
    services = f'''<section id="capabilities" class="capabilities"><div class="wrap">
      <div class="section-head"><h2>{e(offerings['Headline'])}</h2>{link(offerings['Call To Action'],'/services/','quiet-link')}</div>
      <div class="path-grid">{services_cards}</div></div></section>'''

    case_data = [
        ('AI Portfolio Design', proof['Proof Item 1'], 'Ministry Of Municipalities And Housing'),
        ('AI Strategy & Readiness', proof['Proof Item 2'], 'Ministry Of Culture'),
        ('Technical Training', pages['sectors-and-proof'][7]['Proof Item 1'], 'DigiSkills')
    ]
    entries = ''
    for scope, statement, logo in case_data:
        org, _, work = statement.partition(' — ')
        entries += f'''<article class="case-row"><div class="case-org"><img src="{assets['clients'][logo]}" alt="" loading="lazy"><div><p>{e(scope)}</p><h3>{e(org)}</h3></div></div><p class="case-work">{e(work)}</p></article>'''
    cases = f'''<section class="cases"><div class="wrap"><div class="section-head"><h2>{e(proof['Headline'])}</h2>{link(proof['Call To Action'],'/sectors-and-proof/','quiet-link')}</div><div class="case-table">{entries}</div></div></section>'''

    pillars = ''.join(f'<li>{e(pillar)}</li>' for pillar in reasons['Pillar List'].splitlines())
    why = f'''<section class="home-reasons"><div class="wrap">
      <div class="home-reasons-intro"><div>{eyebrow('Why IIH')}<h2>{e(reasons['Headline'])}</h2></div><p>{e(reasons['Body Copy'])}</p></div>
      <ul class="home-pillars">{pillars}</ul></div></section>'''

    feed = pages['iih-in-the-news'][1]
    stories = ''
    for key in ('2','3','4'):
        item = feed['Selected Item '+key]
        headline = item.split(' — ')[0]
        url = item.partition(' Link: ')[2]
        month = feed.get(f'Selected Item {key} Publication Month')
        published = f'<p class="news-date">Published {e(month)}</p>' if month else ''
        stories += f'''<a href="{e(url)}" class="news-link"><div class="news-img"><img src="{assets['news'][key]}" alt="{e(assets['newsAlt'][key])}" loading="lazy"></div><div>{published}<h3>{e(headline)}</h3></div></a>'''
    news = f'''<section class="news-section"><div class="wrap"><div class="section-head"><h2>News &amp; Perspectives</h2>{link('Visit the Newsroom','/iih-in-the-news/','quiet-link')}</div><div class="news-home-grid">{stories}</div></div></section>'''
    return hero + network + start + services + cases + why + news + closing(end)

def contact():
    h,c,off,frm,last=pages['contact']
    links=''.join(f'<a href="{url}">{icon(ic)}<span>{e(label)}</span></a>' for ic,label,url in [('mail',email,EMAIL),('phone','+962 77 100 1414','tel:+962771001414'),('message','WhatsApp','https://wa.me/962771001414')])
    cities=''.join(f'<li><b>{e(x.split(" — ")[0])}</b><span>{e(x.split(" — ")[1])}</span></li>' for x in off['Office List'].splitlines())
    return f'''<section class="contact-intro"><img src="/assets/strategy.webp" alt="" class="contact-art"><div class="wrap">{eyebrow(h['Eyebrow'])}<h1>{e(h['Headline'])}</h1><p>{e(h['Body Copy'])}</p></div></section>
    <section class="contact-body" id="inquiry"><div class="wrap contact-split"><div class="contact-aside"><h2>{e(c['Headline'])}</h2><div class="contact-links">{links}</div><h3>{e(off['Headline'])}</h3><ul class="city-list">{cities}</ul><p>{e(c['Footprint'])}</p></div>
    <section class="form-panel" aria-labelledby="inquiry-title"><h2 id="inquiry-title">{e(frm['Headline'])}</h2><form id="lead-form"><label for="need">Business Need Or Challenge</label><textarea name="need" id="need" rows="3" maxlength="1200" required></textarea><label for="owner">Priority Owner</label><input id="owner" name="owner" maxlength="120" required><div class="form-two"><fieldset><legend>Budget Allocated?</legend><div class="radio-opts"><label><input type="radio" name="budget" value="Yes" required> Yes</label><label><input type="radio" name="budget" value="Not Yet"> Not Yet</label></div></fieldset><div><label for="horizon">Purchasing Horizon</label><select name="horizon" id="horizon" required><option value="">Select A Timeframe</option><option>Within 3 Months</option><option>3–6 Months</option><option>6–12 Months</option><option>More Than 12 Months</option><option>To Be Determined</option></select></div></div><label for="success">How Success Will Be Measured</label><textarea name="success" id="success" rows="2" maxlength="900" required></textarea><p class="form-help">Request a qualification call by email or WhatsApp. Our team will confirm a time with you.</p><button type="submit" class="btn btn-primary">{e(frm['Submit Button'])}</button></form></section></div></section>
    <dialog id="inquiry-dialog" aria-labelledby="inquiry-preview"><div class="dialog-head"><h2 id="inquiry-preview">Review Your Call Request</h2><button type="button" aria-label="Close inquiry preview" class="dialog-x">{icon('close')}</button></div><p>Send your request to IIH by email or WhatsApp so the team can arrange your call.</p><pre id="inquiry-message"></pre><div class="dialog-actions"><a class="btn btn-primary" id="send-email">Send By Email</a><a class="btn btn-secondary" id="send-message" target="_blank" rel="noopener noreferrer">Send By WhatsApp</a><button type="button" class="plain-btn" id="copy-inquiry">Copy Inquiry</button></div><p id="copy-result" role="status"></p></dialog>
    <section class="home-close contact-close"><div class="wrap"><h2>{e(last['Headline'])}</h2><p>{e(last['Body Copy'])}</p></div></section>'''
for slug,sections in pages.items():
    clean='/' if slug=='home' else '/'+slug+'/'
    page_title='Ideal Innovation House | AI Transformation' if slug=='home' else f"{sections[0]['Eyebrow']} | Ideal Innovation House"
    meta=e(sections[0]['Body Copy'],quote=True)
    content=home() if slug=='home' else contact() if slug=='contact' else render_inner(slug,sections,assets)
    pre='<link rel="preload" as="image" href="/assets/neural-poster.webp"><link rel="stylesheet" href="/neural.css"><script src="/neural.js" defer></script>' if slug=='home' else ''
    # These local SVG filter references belong to the HTML document.
    uses_art = slug in ('home','ai-transformation','services','platforms','contact')
    art_style = '<style>img[src="/assets/strategy.webp"]{filter:url(#iih-art-topography)}img[src="/assets/engineering.webp"]{filter:url(#iih-art-silicon)}img[src="/assets/platforms.webp"]{filter:url(#iih-art-glass)}</style>' if uses_art else ''
    content_html=f'''<!doctype html><html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#070f29"><title>{e(page_title)}</title><meta name="description" content="{meta}"><meta property="og:title" content="{e(page_title)}"><meta property="og:description" content="{meta}"><meta property="og:type" content="website"><meta property="og:image" content="{PUBLIC_URL}/assets/neural-poster.webp"><link rel="canonical" href="{PUBLIC_URL}{clean}"><link rel="icon" href="/assets/favicon.png">{pre}<link rel="stylesheet" href="/style.css">''' + ('' if slug in ('home','contact') else '<link rel="stylesheet" href="/inner.css">') + f'''{art_style}<script src="/site.js" defer></script></head><body id="top" class="page-{slug}">{art_filters if uses_art else ''}{header(slug)}<main id="main">{content}</main>{foot()}</body></html>'''
    target=DIST/clean.strip('/')/'index.html'
    target.parent.mkdir(parents=True,exist_ok=True)
    # Templates and asset mappings use site-root URLs. Write paths relative to
    # each page so pages, anchors and filter selectors also work under a subpath.
    parent_depth = len(target.parent.relative_to(DIST).parts)
    base = '../' * parent_depth if parent_depth else './'
    content_html = re.sub(r'\b(href|src)="/(?!/)', lambda m: f'{m[1]}="{base}', content_html)
    target.write_text(content_html, encoding='utf-8')
