"""Render the IIH reference pages from the current editorial content."""
from html import escape
from urllib.parse import quote
import re

LINKEDIN = 'https://www.linkedin.com/company/iih-ai/'
ART = {
    'ai-transformation': '/assets/strategy.webp',
    'services': '/assets/engineering.webp',
    'platforms': '/assets/platforms.webp',
}
SERVICE_ART = ['/assets/strategy.webp', '/assets/engineering.webp', '/assets/platforms.webp']


def e(value):
    return escape(str(value or ''), quote=True)


def lines(value):
    values = value if isinstance(value, list) else str(value or '').splitlines()
    return [str(v).strip() for v in values if str(v).strip()]


def slugify(value):
    return re.sub(r'[^a-z0-9]+', '-', str(value).lower()).strip('-')


def image(src, alt='', css='', eager=False):
    if not src:
        return ''
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="{e(src)}" alt="{e(alt)}" class="{e(css)}" {loading} decoding="async">'


def cta(label, href='/contact/#inquiry', secondary=False):
    if not label:
        return ''
    return f'<a class="ix-cta{" ix-cta-line" if secondary else ""}" href="{e(href)}">{e(label)}</a>'


def contact(interest):
    return '/contact/?interest=' + quote(interest) + '#inquiry'


def h2(s):
    return f'<h2>{e(s.get("Headline"))}</h2>' if s.get("Headline") else ''


def body(s):
    return f'<p class="ix-lead">{e(s.get("Body Copy"))}</p>' if s.get("Body Copy") else ''


def section(content, css='', anchor=''):
    if not content:
        return ''
    ident = f' id="{e(anchor)}"' if anchor else ''
    return f'<section class="ix-section {e(css)}"{ident}><div class="wrap">{content}</div></section>'


def asset(mapping, name):
    key = slugify(name)
    return next((v for k, v in (mapping or {}).items() if slugify(k) == key), '')


def glyph(index):
    paths = [
        '<circle cx="12" cy="12" r="9"/><path d="m15.8 8.2-2.2 5.4-5.4 2.2 2.2-5.4z"/>',
        '<path d="m2 8 10-5 10 5-10 5zM2 12l10 5 10-5M2 16l10 5 10-5"/>',
        '<circle cx="9" cy="8" r="3"/><path d="M2 20v-2a7 7 0 0 1 14 0v2m1-16a4 4 0 0 1 0 8m1 2a7 7 0 0 1 4 6"/>',
        '<path d="M12 2 21 6v6c0 5-3.5 8-9 11-5.5-3-9-6-9-11V6zM8 12l2.5 2.5 5-5"/>',
        '<path d="M3 21h18M5 17v-3m5 3v-5m5 5v-8M3 11l6-5 4 2 7-6"/>',
    ]
    return f'<span class="ix-glyph" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">{paths[index % len(paths)]}</svg></span>'


def keyed(s, pattern):
    return [(k, v) for k, v in s.items() if re.fullmatch(pattern, k) and v]


def title_pairs(s, name):
    for k, title in keyed(s, rf'{name} \d+ Title'):
        yield title, s.get(k.removesuffix('Title')+'Copy', '')


def navlinks(items, css=''):
    anchors = ''.join(f'<a href="{e(href)}">{e(text)}</a>' for text, href in items if text and href)
    return f'<nav class="ix-links {e(css)}" aria-label="On this page">{anchors}</nav>' if anchors else ''


def hero(slug, s, assets):
    first = s[0]
    title = first['Headline']
    eyebrow = first.get('Eyebrow', '')
    if not eyebrow or title.lower() == eyebrow.lower():
        eyebrow = ''
    label = f'<p class="ix-kicker">{e(eyebrow)}</p>' if eyebrow else ''
    href = {'partners':contact('Partnership'), 'platforms':'#platform-options', 'iih-in-the-news':LINKEDIN}.get(slug, '/contact/#inquiry')
    visual = ''
    visual_class = 'ix-sculpture'
    if slug in ART:
        visual = image(ART[slug], eager=True)
    elif slug == 'about':
        visual_class = 'ix-brand-plate'
        visual = f'<div class="ix-brand-graphic">{image(assets.get("brand", {}).get("IIH White"), eager=True)}</div>'
    elif slug == 'sectors-and-proof':
        visual_class = 'ix-directory'
        groups = (d for d in s[1:] if keyed(d, r'Proof Item \d+'))
        visual = navlinks([(d['Headline'], '#'+slugify(d['Headline'])) for d in groups])
    elif slug in ('partners', 'iih-in-the-news'):
        key = '3' if slug == 'partners' else '5'
        photo = assets.get('news', {}).get(key)
        alt = assets.get('newsAlt', {}).get(key,'')
        if photo:
            visual_class = 'ix-photo-plate' + (' ix-news-poster' if key == '5' else '')
            visual = image(photo, alt, eager=True)
    return f'''<section class="ix-hero ix-hero-{e(slug)}"><div class="wrap ix-hero-grid">
      <div class="ix-hero-copy">{label}<h1>{e(title)}</h1>{body(first)}{cta(first.get('Call To Action'), href)}</div>
      <div class="ix-hero-visual {visual_class}">{visual}</div></div></section>'''


def close(s, href='/contact/#inquiry'):
    primary = s.get('Primary Call To Action', s.get('Call To Action'))
    secondary = s.get('Secondary Call To Action')
    if not primary and not secondary:
        return ''
    return section(f'<div class="ix-close-inner"><div>{h2(s)}{body(s)}</div><div class="ix-actions">{cta(primary, href)}{cta(secondary, secondary=True)}</div></div>', 'ix-close')


def rulelist(items, css=''):
    rows = ''.join(f'<li>{e(value)}</li>' for value in items)
    return f'<ul class="ix-rulelist {e(css)}">{rows}</ul>' if rows else ''


def pillar_section(s):
    items = lines(s.get('Pillar List'))
    return section(f'<div class="ix-columns"><div>{h2(s)}{body(s)}</div>{rulelist(items)}</div>', 'ix-wash')


def steps(items, css=''):
    rows = ''.join(f'<li><span>{e(value)}</span></li>' for value in items)
    return f'<ol class="ix-sequence {e(css)}">{rows}</ol>' if rows else ''


def transformation(s, assets):
    result = []
    for part in s[1:-1]:
        if list(title_pairs(part, 'Pillar')):
            rows = ''.join(f'<article class="ix-pillar">{glyph(i)}<h3>{e(t)}</h3><p>{e(d)}</p></article>' for i,(t,d) in enumerate(title_pairs(part,'Pillar')))
            result.append(section(h2(part)+'<div class="ix-pillars">'+rows+'</div>'))
        elif part.get('Journey Steps'):
            result.append(section(h2(part)+steps(lines(part['Journey Steps'])), 'ix-night'))
        elif part.get('Method Steps'):
            result.append(section(f'<div class="ix-columns"><div>{h2(part)}{body(part)}</div>{steps(lines(part["Method Steps"]),"ix-sequence-stack")}</div>'))
        elif part.get('Pillar List'):
            result.append(pillar_section(part))
    return ''.join(result)+close(s[-1])


def services(s, assets):
    groups = [d for d in s[1:] if 'Includes' in d]
    anchors = ['strategy','solutions','products']
    hrefs = [contact('AI Strategy And Transformation'),contact('AI Solutions And Delivery'),'/platforms/']
    result = [section(navlinks([(d['Headline'], '#'+a) for d,a in zip(groups, anchors)]), 'ix-index')]
    for i, (item, anchor, href) in enumerate(zip(groups, anchors, hrefs)):
        listing = rulelist(lines(item.get('Includes')), 'ix-compact')
        source = image(SERVICE_ART[i])
        result.append(section(f'''
            <article class="ix-service"><div class="ix-service-heading"><div class="ix-service-photo">{source}</div>{h2(item)}{cta(item.get('Call To Action'), href)}</div>
            <dl class="ix-specs"><div><dt>When To Use It</dt><dd>{e(item.get('Use This When'))}</dd></div>
            <div><dt>What's Included</dt><dd>{listing}</dd></div><div><dt>Typical Buyer</dt><dd>{e(item.get('Typical Buyer'))}</dd></div></dl></article>''', 'ix-wash' if i%2 else '', anchor))
    return ''.join(result)+close(s[-1])


def platforms(s, assets):
    product_assets = assets.get('products',{})
    orbit = next((d for d in s if d.get('Flow Steps')), None)
    qiyas = next((d for d in s[1:] if d['Headline'].lower().startswith('qiyas')), None)
    modules = next((d for d in s if list(title_pairs(d, 'Module'))), {})
    portfolio = next((d for d in s if d.get('Portfolio Names')), {})
    sections=[]
    for item, key, anchor in [(orbit,'Orbit HR','orbit-hr'),(qiyas,'Qiyas AI','qiyas-ai')]:
        if not item: continue
        mark = image(asset(product_assets,key), key, 'ix-product-logo')
        title = item['Headline'].split(' — ', 1)[-1]
        detail = item.get('Audience Line',item.get('Guidance Line',''))
        profile = f'<div class="ix-product-copy">{mark}<h2>{e(title)}</h2>{body(item)}<p>{e(detail)}</p>{cta(item.get("Call To Action"), contact(key))}</div>'
        if key == 'Orbit HR':
            frames=[]
            previews = [
                ('Orbit HR Platform', 'Candidate screening with résumé evidence and AI interview results'),
                ('Orbit HR Hiring Flow', 'Recruiter dashboard with open jobs, the hiring pipeline, and employee records'),
            ]
            for name, description in previews:
                url=asset(product_assets,name)
                if url:
                    frames.append(f'<a href="{e(url)}" aria-label="Open screenshot: {e(description)}">{image(url,description)}</a>')
            visual = '<div class="ix-screens">'+''.join(frames)+'</div>'
            detail_block=steps(lines(item.get('Flow Steps')),'ix-product-steps')
        else:
            rows=[]
            for name, desc in title_pairs(modules, 'Module'):
                mark = image(asset(product_assets,name),name,'ix-module-logo')
                rows.append(f'<article><h3>{mark or e(name)}</h3><p>{e(desc)}</p></article>')
            visual = '<div class="ix-module-matrix"><h3>'+e(modules.get('Headline'))+'</h3>'+''.join(rows)+'</div>'
            detail_block = ''
        sections.append(section(f'<div class="ix-product-layout">{profile}{visual}</div>'+detail_block,'ix-wash' if key=='Qiyas AI' else '',anchor))
    if portfolio:
        sections.append(section('<div class="ix-columns">'+h2(portfolio)+rulelist(lines(portfolio['Portfolio Names']))+'</div>'))
    return section(navlinks([(key,'#'+a) for d,key,a in [(orbit,'Orbit HR','orbit-hr'),(qiyas,'Qiyas AI','qiyas-ai')] if d]),'ix-index','platform-options')+''.join(sections)+close(s[-1])


def wall(names, mapping):
    cells=[]
    for name in names:
        if slugify(name) == 'unconfirmed-mark': continue
        mark=image(asset(mapping,name),name)
        tile=' class="ix-dark-mark"' if mark and slugify(name)=='quay-acceleration' else ''
        cells.append(f'<li{tile}>{mark or e(name)}</li>')
    return f'<ul class="ix-wall">{"".join(cells)}</ul>' if cells else ''


def proofrows(pairs, assets=None):
    clients = (assets or {}).get('clients',{})
    rows=[]
    for value, reference in pairs:
        name, _, detail=value.partition(' — ')
        logo_key='Ministry Of Municipalities And Housing' if name.strip().lower() in ['momah','momra','momrah'] else name
        regionless_name = re.sub(r'^Saudi Ministry ', 'Ministry ', logo_key, flags=re.I)
        brand = asset(clients, logo_key) or asset(clients, regionless_name)
        mark = f'<div class="ix-client-mark">{image(brand,"")}</div>' if brand else ''
        source = f'<a class="ix-case-link" href="{e(reference)}">Program details</a>' if reference else ''
        rows.append(f'<article class="ix-case">{mark}<div><h3>{e(name)}</h3><p>{e(detail)}</p>{source}</div></article>')
    return f'<div class="ix-case-list">{"".join(rows)}</div>'


def proofs(s, assets):
    client_part = next((d for d in s if d.get('Logo Wall Names')), None)
    groups=[d for d in s[1:] if keyed(d,r'Proof Item \d+')]
    blocks=[]
    for i, item in enumerate(groups):
        data=[(v, item.get(k+' URL')) for k,v in keyed(item,r'Proof Item \d+')]
        blocks.append(section(f'<div class="ix-columns"><div>{h2(item)}{body(item)}</div>{proofrows(data,assets if i==0 else None)}</div>', 'ix-wash' if i%2 else '',slugify(item['Headline'])))
    if client_part:
        names=lines(client_part['Logo Wall Names'])
        gallery=wall(names[:12],assets.get('clients'))
        if len(names)>12:
            gallery+=f'<details class="ix-disclosure"><summary>View All Organizations</summary>{wall(names[12:],assets.get("clients"))}</details>'
        blocks.insert(0, section(h2(client_part)+f'<p class="ix-lead">{e(client_part.get("Sector Line"))}</p>'+gallery,'ix-wash'))
    return ''.join(blocks)+close(s[-1])


def partners(s, assets):
    blocks=[]
    for part in s[1:-1]:
        if part.get('Partner Logo Names'):
            collaborations=lines(part.get('Project Collaborations'))
            extras='<div class="ix-collabs"><h3>Project Collaborations</h3>'+rulelist(collaborations,'ix-inline')+'</div>' if collaborations else ''
            blocks.append(section(h2(part)+body(part)+wall(lines(part.get('Partner Logo Names')),assets.get('partners'))+extras))
        elif list(title_pairs(part,'Use Case')):
            rows=''.join(f'<article><h3>{e(name)}</h3><p>{e(desc)}</p></article>' for name,desc in title_pairs(part,'Use Case'))
            blocks.append(section(f'<div class="ix-columns"><div>{h2(part)}</div><div class="ix-collab-list">{rows}</div></div>','ix-wash'))
        elif list(title_pairs(part,'Route')):
            rows=''.join(f'<article>{glyph(i)}<h3>{e(name)}</h3><p>{e(desc)}</p></article>' for i,(name,desc) in enumerate(title_pairs(part,'Route')))
            blocks.append(section(h2(part)+'<div class="ix-routes">'+rows+'</div>','ix-night'))
    return ''.join(blocks)+close(s[-1],contact('Partnership'))


def about(s,assets):
    blocks=[]
    philosophy=[d for d in s[1:] if d['Headline'].lower() in ['vision','mission','our vision','our mission']]
    if philosophy:
        pieces=''.join(f'<article>{h2(d)}{body(d)}</article>' for d in philosophy)
        blocks.append(section('<div class="ix-philosophy">'+pieces+'</div>'))
    for part in s[1:-1]:
        if part in philosophy: continue
        if part.get('Pillar List'):
            blocks.append(pillar_section(part))
        elif part.get('Hub Descriptors'):
            hubs=[]
            for line in lines(part['Hub Descriptors']):
                city, _, role=line.partition(' — ')
                hubs.append(f'<li><strong>{e(city)}</strong><span>{e(role)}</span></li>')
            blocks.append(section(h2(part)+body(part)+'<ul class="ix-hubs">'+''.join(hubs)+'</ul>','ix-night'))
        elif keyed(part,r'Leader \d+ Name'):
            leaders=[]
            for k,name in keyed(part,r'Leader \d+ Name'):
                pre=k.removesuffix('Name')
                img=image(asset(assets.get('leaders'),name),name)
                bios=lines(part.get(pre+'Bio'))
                more=(f'<details class="ix-disclosure"><summary>Read Biography</summary>{"".join(f"<p>{e(v)}</p>" for v in bios)}</details>') if bios else ''
                lines_html=''.join(f'<p>{e(t)}</p>' for t in [part.get(pre+'Credential'),part.get(pre+'Descriptor')] if t)
                leaders.append(f'<article>{img}<div><p class="ix-sub">{e(part.get(pre+"Title"))}</p><h3>{e(name)}</h3>{lines_html}{more}</div></article>')
            blocks.append(section(h2(part)+'<div class="ix-leaders">'+''.join(leaders)+'</div>'))
        elif part.get('Body Copy'):
            blocks.append(section('<div class="ix-columns">'+h2(part)+body(part)+'</div>','ix-wash'))
    return ''.join(blocks)+close(s[-1])


def postparts(raw):
    content,_,url=raw.partition(' Link: ')
    content=content.split(' Media:')[0].strip()
    title,_,desc=content.partition(' — ')
    return title.strip(),desc.strip(),url.strip()


def news(s, assets):
    feed=next((d for d in s if keyed(d,r'Selected Item \d+')), None)
    if not feed:
        return close(s[-1],LINKEDIN)
    posts=[]
    original_posts={}
    for k,raw in keyed(feed,r'Selected Item \d+'):
        idx=k.rsplit(' ',1)[-1]
        title,desc,url=postparts(raw)
        if not url: continue
        pic=assets.get('news',{}).get(idx)
        alt=assets.get('newsAlt',{}).get(idx,'')
        month=feed.get(k+' Publication Month')
        author=feed.get(k+' Source')
        attribution=' · '.join(filter(None,[f'{author} on LinkedIn' if author else '',f'Published {month}' if month else '']))
        credit=f'<p class="ix-sub">{e(attribution)}</p>' if attribution else ''
        original_posts[int(idx)]=(title,url,pic,alt,credit)
        posts.append(f'<article class="ix-news-item"><a class="ix-news-image" href="{e(url)}" aria-label="{e(title)}">{image(pic,alt)}</a><div>{credit}<h3><a href="{e(url)}">{e(title)}</a></h3><p>{e(desc)}</p><a class="ix-text-link" href="{e(url)}">Read On LinkedIn</a></div></article>')
    story_index=[]
    for part in s[1:-1]:
        if part is feed: continue
        items=[]
        for pattern,post_ids in [(r'Event Item (\d+)',[5,4,3]), (r'News Item (\d+)',[2,3,1])]:
            for key, raw in keyed(part, pattern):
                group_index=int(key.rsplit(' ',1)[-1])-1
                if not 0 <= group_index < len(post_ids): continue
                original = original_posts.get(post_ids[group_index])
                if not original: continue
                title, detail, _ = postparts(raw)
                _,url,pic,alt,credit=original
                link=e(url)
                photo=''
                organizer=''
                if key.startswith('Event'):
                    photo=f'<a class="ix-news-image" href="{link}" aria-label="{e(title)}">{image(pic,alt)}</a>' if pic else ''
                    date=part.get(key+' Date')
                    location=part.get(key+' Location')
                    event_info=' · '.join(filter(None,[date,location]))
                    if event_info:
                        credit=f'<p class="ix-sub">{e(event_info)}</p>'
                    organizer_url=part.get(key+' Organizer Link')
                    if organizer_url:
                        organizer=f' · <a class="ix-text-link" href="{e(organizer_url)}">Official Event</a>'
                items.append(f'<article>{photo}{credit}<h3><a href="{link}">{e(title)}</a></h3><p>{e(detail)}</p><a class="ix-text-link" href="{link}">Read On LinkedIn</a>{organizer}</article>')
        if part.get('Media Availability'):
            images = (f'<a href="{e(url)}">{image(src,alt)}<span>{e(title)}</span></a>' for title,url,src,alt,_ in original_posts.values() if src)
            contents = '<div class="ix-gallery">' + ''.join(images) + '</div>'
        elif items:
            contents = '<div class="ix-index-stories">' + ''.join(items) + '</div>'
        else:
            continue
        story_index.append(f'<details class="ix-disclosure ix-news-disclosure"><summary>{e(part["Headline"])}</summary>{body(part)}{contents}</details>')
    feed_link=cta(feed.get('Call To Action'),LINKEDIN,secondary=True)
    return (section(h2(feed)+body(feed)+'<div class="ix-news-grid">'+''.join(posts)+'</div>'+feed_link)
            +section(''.join(story_index),'ix-wash ix-story-index')+close(s[-1],LINKEDIN))


RENDERERS={'ai-transformation':transformation,'services':services,'platforms':platforms,'partners':partners,'sectors-and-proof':proofs,'about':about,'iih-in-the-news':news}


def render_inner(slug, sections, assets=None):
    slug=slug.strip('/')
    s=[part for part in sections if part.get('Headline')]
    return f'<div class="ix-page ix-page-{e(slug)}">'+hero(slug,s,assets or {})+RENDERERS[slug](s,assets or {})+'</div>'
