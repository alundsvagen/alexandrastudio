#!/usr/bin/env python3
"""Builds fintech-go-to-market.html: breaking into new markets. Headline, stats
for the Nordics and DACH, an animated map of the connected cities, one CTA,
and the packages (from packages.py) at the bottom.

  cd _tools && python3 build_gtm.py

Styles: /gtm.css on top of /home.css.
"""
from site_chrome import ROOT, SITE, E, head, header, tail
from packages import PACKAGES, SINGLE_ITEMS

PATH = '/fintech-go-to-market.html'
CALENDLY = 'https://calendly.com/alexandra-alexandrastudio/30min'
ARROW = ('<svg viewBox="0 0 8 8" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" '
         'aria-hidden="true"><path d="M1.5 6.5l5-5M2.5 1.5h4v4"/></svg>')

# icons for the single items, in the order of packages.SINGLE_ITEMS
ICONS = [
    '<path d="M12 2.5a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0v-6a3 3 0 0 0-3-3z"/><path d="M5.5 10.5a6.5 6.5 0 0 0 13 0M12 17v4.5M8.5 21.5h7"/>',
    '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',
    '<path d="M12 19.5l7-7 2.5 2.5-7 7z"/><path d="M18 13.5l-1.5-7.5L2.5 2.5l3.5 14 7.5 1.5z"/><path d="M2.5 2.5l7.6 7.6"/><circle cx="11.5" cy="11.5" r="2"/>',
]

# market -> (big number, caption), then rows of (number, caption)
MARKETS = [
    ('The Nordics',
     ('1,568', 'newsletter subscribers to Stockholm Growth & Fintech, from 740 organisations, 96% on a work email.'),
     [('80+', 'meetings in the last 3 months'),
      ('41', 'matches in our network'),
      ('+600', 'subscribers in marketing and sales thought leadership'),
      ('376', 'people reached organically for one Build Day'),
      ('142', 'companies engaged, with no ad spend'),
      ('15', 'working prototypes built on the day'),
      ('14', 'warm leads from that day'),
      ('650,000', 'SEK in revenue earned')]),
    ('The DACH Region',
     ('510', 'fintech companies mapped in Germany, ready for your first conversations.'),
     [('261', 'in Berlin'),
      ('98', 'in Munich'),
      ('84', 'in Frankfurt'),
      ('67', 'in Hamburg')]),
]

# name: (x, y, label dx, label dy, anchor). Placed by longitude and latitude.
CITIES = {
    'Stockholm': (408, 79, 0, -22, 'middle'),
    'Helsinki': (589, 40, 0, 42, 'middle'),
    'Copenhagen': (262, 246, 20, 8, 'start'),
    'Hamburg': (194, 345, 20, 12, 'start'),
    'Amsterdam': (80, 399, 0, -22, 'middle'),
    'Frankfurt': (160, 503, 20, 8, 'start'),
}
LINKS = [('Stockholm', 'Helsinki'), ('Stockholm', 'Copenhagen'), ('Copenhagen', 'Hamburg'),
         ('Hamburg', 'Amsterdam'), ('Hamburg', 'Frankfurt'), ('Amsterdam', 'Frankfurt'),
         ('Stockholm', 'Hamburg'), ('Copenhagen', 'Amsterdam')]


def market(name, lead, rows):
    li = lambda part: '\n'.join(f'            <li><b>{E(n)}</b><span>{E(c)}</span></li>' for n, c in part)
    top, rest = rows[:4], rows[4:]
    more = (f'\n          <details class="gt-more"><summary>All figures</summary>\n          <ul>\n{li(rest)}\n          </ul></details>'
            if rest else '')
    return f'''        <article class="gt-market{' pop-card' if 'DACH' in name else ''}">
          <h3>{E(name)}</h3>
          <p class="gt-big">{E(lead[0])}</p>
          <p class="gt-big-copy">{E(lead[1])}</p>
          <ul>
{li(top)}
          </ul>{more}
        </article>'''


def package(p):
    items = ''.join(f'<li>{E(i)}</li>' for i in p['items'])
    items = f'\n          <ul class="gt-list">{items}</ul>' if items else ''
    lead = f'\n          <p class="gt-plan-lead">{E(p["lead"])}</p>' if p['lead'] else ''
    return f'''      <article class="gt-plan gt-plan-{p['id']}" id="{p['id']}" aria-labelledby="{p['id']}-title">
        <div class="gt-plan-top">
          <p class="gt-kicker">{E(p['name'])}</p>
          <h3 class="gt-plan-title" id="{p['id']}-title">{E(p['title'])}</h3>{lead}{items}
        </div>
        <div class="gt-plan-foot">
          <a class="btn btn-black" href="{CALENDLY}" target="_blank" rel="noopener">Book a meeting {ARROW}</a>
        </div>
      </article>'''


def network():
    lines, pulses, dots = [], [], []
    for i, (a, b) in enumerate(LINKS):
        x1, y1 = CITIES[a][:2]
        x2, y2 = CITIES[b][:2]
        # bend each line a little to one side
        cx, cy = (x1 + x2) / 2 + (y2 - y1) * .12, (y1 + y2) / 2 - (x2 - x1) * .12
        d = f'M{x1} {y1} Q{cx:.0f} {cy:.0f} {x2} {y2}'
        lines.append(f'<path class="gt-line" style="--i:{i}" pathLength="100" d="{d}"/>')
        pulses.append(f'<path class="gt-pulse" style="--i:{i}" pathLength="100" d="{d}"/>')
    for i, (name, (x, y, dx, dy, anchor)) in enumerate(CITIES.items()):
        dots.append(f'<g style="--i:{i}"><circle class="gt-ring" cx="{x}" cy="{y}" r="9"/>'
                    f'<circle class="gt-dot" cx="{x}" cy="{y}" r="9"/>'
                    f'<text x="{x + dx}" y="{y + dy}" text-anchor="{anchor}">{name}</text></g>')
    return ('<svg class="gt-net" viewBox="0 0 650 540" role="img" aria-label="Stockholm, Copenhagen, Helsinki, '
            'Amsterdam, Hamburg and Frankfurt connected to each other">\n          '
            + '\n          '.join(lines + pulses + dots) + '\n        </svg>')


def build():
    title = 'Break Into New Markets: The Nordics and DACH | Alexandra Studio'
    desc = ('Alexandra Studio helps you break into new markets in the Nordics and the DACH region, '
            'connecting Stockholm, Copenhagen, Helsinki, Amsterdam, Hamburg and Frankfurt.')
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": SITE + PATH + '#webpage', "url": SITE + PATH, "name": title,
         "description": desc, "isPartOf": {"@id": f"{SITE}/#website"}, "about": {"@id": SITE + PATH + '#service'},
         "inLanguage": "en"},
        {"@type": "Service", "@id": SITE + PATH + '#service', "name": "New Market Entry",
         "serviceType": "B2B market entry", "url": SITE + PATH,
         "provider": {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "Alexandra Studio",
                      "url": SITE + '/'},
         "areaServed": [{"@type": "City", "name": "Stockholm"}, {"@type": "Place", "name": "Europe"}]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Alexandra Studio", "item": SITE + '/'},
            {"@type": "ListItem", "position": 2, "name": "New Market Entry", "item": SITE + PATH}]}]}

    plans = '\n'.join(package(p) for p in PACKAGES)
    items = '\n'.join(
        f'        <li class="gt-item"><span class="gt-circle"><svg viewBox="0 0 24 24" fill="none" '
        f'stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" '
        f'aria-hidden="true">{icon}</svg></span><p>{E(text)}</p></li>' for text, icon in zip(SINGLE_ITEMS, ICONS))

    markets = '\n'.join(market(*m) for m in MARKETS)
    page = head(title, desc, PATH, ld, css=('/gtm.css?v=calm', 'https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&display=swap', '/accent.css?v=type')) + header() + f'''
<main id="main" class="gt-page pop">

  <section class="gt-hero" aria-labelledby="gt-title">
    <div class="wrap">
      <p class="eyebrow">Go-to-Market</p>
      <h1 class="gt-title" id="gt-title">Helping you Break Into New Markets</h1>
      <p class="gt-sub">The Nordics and The DACH Region</p>
    </div>
  </section>

  <section class="gt-cities" aria-labelledby="cities-title">
    <div class="wrap">
      <h2 class="gt-h2" id="cities-title">Connecting your cities.</h2>
      <div class="gt-map">
        {network()}
      </div>
    </div>
  </section>

  <section class="gt-stats" aria-label="Our numbers by market">
    <div class="wrap">
      <h2 class="gt-h2">Two markets. <span class="h-sub">Where we can take you today.</span></h2>
      <div class="gt-markets">
{markets}
      </div>
      <p class="gt-note">Figures as of December 2026. Run by our team and 12 agentic employees.</p>
    </div>
  </section>

  <section class="gt-end">
    <div class="wrap">
      <a class="btn btn-black gt-cta" href="{CALENDLY}" target="_blank" rel="noopener">Land and Expand with Alexandra Studio</a>
    </div>
  </section>

  <section class="gt-packages" id="packages" aria-labelledby="packages-title">
    <div class="wrap">
      <h2 class="gt-h2" id="packages-title">Build Your Audience Packages. <span class="h-sub">Start with a pilot or go premium.</span></h2>
      <div class="gt-plans">
{plans}
      </div>
    </div>
  </section>

  <section class="gt-pick" id="items" aria-labelledby="items-title">
    <div class="wrap">
      <div class="gt-pick-box">
        <h2 class="gt-pick-title" id="items-title">Or just the items you need.</h2>
        <ul class="gt-items">
{items}
        </ul>
        <a class="btn gt-btn-white" href="/contact.html">Contact us {ARROW}</a>
      </div>
    </div>
  </section>

</main>
''' + tail()
    (ROOT / 'fintech-go-to-market.html').write_text(page, encoding='utf-8')
    print('built fintech-go-to-market.html')


if __name__ == '__main__':
    build()
