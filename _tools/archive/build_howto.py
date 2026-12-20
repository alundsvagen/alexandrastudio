#!/usr/bin/env python3
"""Builds how-to.html (Figma "How to Hyper Grow."), the page behind "How-to" in the nav:
the video box, Start Now, the three growth packages, and how growth is measured.

  cd _tools && python3 build_howto.py

Reuses the homepage's dark box (.growth), without the video, and numbered-list section (.calls) from home.css.
"""
from packages import PREMIUM, FEATURE, SINGLE_ITEMS
from site_chrome import ROOT, SITE, E, head, header, tail

PATH = '/how-to.html'
CALENDLY = 'https://calendly.com/alexandra-alexandrastudio/30min'

ICONS = {  # 24px line icons: cable, earth, chart
    'cable': '<path d="M7 3v4M11 3v4M5 7h8v3a4 4 0 0 1-8 0V7ZM9 14v2a4 4 0 0 0 4 4h2a4 4 0 0 0 4-4V4"/>',
    'earth': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    'chart': '<path d="M2 18l6-6 4 4 9-9"/><path d="M15 7h6v6"/>',
}

# The three cards: the two packages and the single items. They come from packages.py.
PACKAGES = [
    dict(key=FEATURE['id'], icon='cable', img='/img/home/card-2.webp', w=544, h=668,
         title=FEATURE['name'], text=FEATURE['title'] + ' ' + FEATURE['lead'], get_label='You get:', get=FEATURE['items']),
    dict(key=PREMIUM['id'], icon='chart', img='/img/home/card-1.webp', w=556, h=668,
         title=PREMIUM['name'], text=PREMIUM['title'] + '.', get_label='You get:', get=PREMIUM['items']),
    dict(key='items', icon='earth', img='/img/home/card-3.webp', w=554, h=668,
         title='Just the Items You Need', text='Pick only what you need.', get_label='Choose from:',
         get=[i.rstrip('.') for i in SINGLE_ITEMS]),
]

def svg(name):
    return (f'<svg class="ht-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')

def numbered(items):
    return '<ol class="calls-list">' + ''.join(
        f'<li><span class="n">{i:02d}</span><p>{t}</p></li>' for i, t in enumerate(items, 1)) + '</ol>'

def build():
    title = 'How to Meet Your Buyers: Podcast and Newsletter | Alexandra Studio'
    desc = ('Meet your buyers through your own podcast and newsletter. Start with a 3-month Audience Pilot from '
            'Alexandra Studio.')
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": SITE + PATH, "url": SITE + PATH, "name": title, "description": desc,
         "isPartOf": {"@id": f"{SITE}/#website"}, "about": {"@id": f"{SITE}/#organization"}, "inLanguage": "en"},
        {"@type": "Service", "name": "Growth packages", "provider": {"@id": f"{SITE}/#organization"},
         "areaServed": "Nordics", "audience": {"@type": "BusinessAudience", "audienceType": "B2B fintech companies"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Alexandra Studio", "item": SITE + '/'},
            {"@type": "ListItem", "position": 2, "name": "How to Meet Your Buyers", "item": SITE + PATH}]}]}

    pkgs = ''.join(f'''
          <article class="ht-pkg pop-card" id="{p['key']}">
            <img class="ht-card" src="{p['img']}" alt="" width="{p['w']}" height="{p['h']}" loading="lazy" decoding="async" />
            <div class="ht-pkg-body">
              {svg(p['icon'])}
              <h3>{E(p['title'])}</h3>
              <p>{E(p['text'])}</p>
              {f'<p class="ht-get">{E(p["get_label"])}</p>' if p['get'] else ''}
              {('<ul>' + ''.join(f'<li>{E(x)}</li>' for x in p['get']) + '</ul>') if p['get'] else ''}
            </div>
          </article>''' for p in PACKAGES)

    page = head(title, desc, PATH, ld, css=('/howto.css?v=video', 'https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&display=swap', '/accent.css?v=type')) + header('/how-to.html') + f'''
<main id="main" class="ht-page pop">

  <section class="ht-hero" aria-labelledby="ht-title">
    <div class="wrap">
      <p class="eyebrow">How to Grow</p>
      <h1 class="ht-title" id="ht-title">How to Meet Your Buyers.</h1>
      <p class="ht-intro">It’s easier to start a conversation with an invitation than with a pitch.</p>
      <a class="btn btn-black ht-cta" href="{CALENDLY}" target="_blank" rel="noopener">Book a Call</a>
    </div>
  </section>

  <section class="ht-band" aria-labelledby="growth-title">
    <div class="wrap">
      <div class="ht-video"><iframe src="https://www.youtube-nocookie.com/embed/xnpyxfT6xAY?rel=0" title="How to meet your buyers" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
      <h2 class="ht-caption" id="growth-title">Your own show, with your buyers as guests.</h2>
    </div>
  </section>

  <section class="ht-start" aria-labelledby="start-title">
    <div class="wrap"><h2 class="ht-h2 ht-center" id="start-title">How it works. <span class="h-sub">From stranger to sales conversation.</span></h2></div>
  </section>

  <section class="calls ht-calls" aria-labelledby="start-title">
    <div class="wrap calls-grid">
      <div class="calls-text">
        <p class="calls-lead">It’s how we meet people ourselves, through our own newsletter and podcast. Now we build it for you.</p>
        {numbered(['You name the people you want to meet', 'We set up your show and invite them as guests', 'You host the conversation, we record, edit and publish it', 'You follow up with a relationship already started'])}
        <a class="btn btn-green" href="{CALENDLY}" target="_blank" rel="noopener">Book a Call</a>
      </div>
      <figure class="calls-media">
        <img src="/img/home/podium.webp" alt="" width="1180" height="1422" loading="lazy" decoding="async" />
      </figure>
    </div>
  </section>

  <section class="ht-packages" aria-labelledby="packages-title">
    <div class="wrap">
      <h2 class="ht-h2" id="packages-title">Start with a 3-month pilot. <span class="h-sub">Then add only what you need.</span></h2>
      <p class="ht-sub">Or choose another package, or just the items you need.</p>
      <p class="ht-lead">Every package starts with who you want to reach, so the time you spend is with potential customers.</p>
      <div class="ht-pkgs">{pkgs}
      </div>
    </div>
  </section>

  <section class="calls ht-calls" aria-labelledby="measure-title">
    <div class="wrap calls-grid">
      <div class="calls-text">
        <h2 class="calls-title" id="measure-title">What you can measure. <span class="h-sub">Marketing should make you money.</span></h2>
        <p class="calls-lead">Marketing should make you money, not only cost it. These are the numbers we follow:</p>
        {numbered(['Conversations recorded with potential customers', 'Follow-up meetings booked', 'Newsletter subscribers from your target companies', 'Companies and decision makers reached on LinkedIn'])}
        <a class="btn btn-green" href="/roi.html">See How We Measure</a>
      </div>
      <figure class="calls-media ht-cutout">
        <img src="/img/home/people-4.webp" alt="" loading="lazy" decoding="async" />
      </figure>
    </div>
  </section>

</main>
''' + tail()
    (ROOT / 'how-to.html').write_text(page, encoding='utf-8')
    print('built how-to.html')

if __name__ == '__main__':
    build()
