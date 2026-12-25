#!/usr/bin/env python3
"""Build the five core pages of alexandrastudio.se.

The site does two things: the Nordic GTM Sprint and Industry Thought
Leadership. Every page ends with the free 20-minute consultation.

    python3 _tools/build_site.py

Writes index.html, nordic-gtm-sprint.html, thought-leadership.html,
about.html and contact.html. Shared pieces (hero people, logo marquee,
city map, channel cards) live in _tools/partials/. Diagrams live in
img/diagrams/ and are shown exactly as Alexandra made them.
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PART = ROOT / '_tools' / 'partials'
SITE = 'https://alexandrastudio.se'
EMAIL = 'alexandra@alexandrastudio.se'
# Swap for a 20-minute Calendly event when it exists.
CALENDAR = 'https://calendly.com/alexandra-alexandrastudio/30min'
LINKEDIN = 'https://www.linkedin.com/in/alexandragrisanti/'
OPERATOR = 'https://theoperatornetwork.se/'
NEWSLETTER = 'https://stockholmgrowthfintech.substack.com/'
OG_IMAGE = 'https://res.cloudinary.com/dxhph3qls/image/upload/v1784193454/Thumbnail_Image_zmvex6.png'
CONSULT = '/contact.html'
CONSULT_LABEL = 'Book a free 20-minute consultation'

NAV = [
    ('/nordic-gtm-sprint.html', 'Nordic GTM Sprint'),
    ('/thought-leadership.html', 'Thought Leadership'),
    ('/about.html', 'About'),
    ('/contact.html', 'Contact'),
]


def part(name):
    return (PART / f'{name}.html').read_text()


def head(title, desc, path, extra='', ld=()):
    url = SITE + path
    org = {
        '@context': 'https://schema.org',
        '@type': 'ProfessionalService',
        '@id': SITE + '/#organization',
        'name': 'Alexandra Studio',
        'url': SITE + '/',
        'description': 'Fintech growth and go-to-market studio in Stockholm. The Nordic GTM Sprint for fintech and B2B companies entering the Nordic market, and Industry Thought Leadership.',
        'founder': {'@type': 'Person', 'name': 'Alexandra Grisanti', 'sameAs': [LINKEDIN]},
        'email': EMAIL,
        'address': {'@type': 'PostalAddress', 'addressLocality': 'Stockholm', 'addressCountry': 'SE'},
        'areaServed': ['Sweden', 'Finland', 'Denmark', 'Norway', 'Nordics'],
        'knowsAbout': ['Fintech marketing', 'Fintech go-to-market', 'Go-to-market in the Nordics', 'Nordic market entry',
                       'Selling to Nordic banks', 'Thought leadership', 'B2B growth', 'Warm introductions', 'Customer acquisition cost'],
        'sameAs': ['https://www.linkedin.com/company/alexandrastudio', LINKEDIN, OPERATOR],
    }
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta name="theme-color" content="#FFFFFF" />
<script>document.documentElement.classList.add('js')</script>
<title>{title}</title>
<meta name="description" content="{desc}" />
<meta name="author" content="Alexandra Grisanti" />
<meta name="robots" content="index, follow" />
<meta name="msvalidate.01" content="A9D7E73BC57EE1C8F8CB5A7A620C577E" />
<link rel="canonical" href="{url}" />
<meta name="geo.region" content="SE-AB" />
<meta name="geo.placename" content="Stockholm" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Alexandra Studio" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{OG_IMAGE}" />
<meta property="og:locale" content="en_SE" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{title}" />
<meta name="twitter:description" content="{desc}" />
<meta name="twitter:image" content="{OG_IMAGE}" />
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": [{k: v for k, v in org.items() if k != "@context"}, *ld]} if ld else org, ensure_ascii=False)}</script>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='64' height='64' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%23438BFF'/%3E%3Ctext x='50%25' y='58%25' text-anchor='middle' font-family='ui-sans-serif,system-ui' font-size='36' font-weight='800' fill='white'%3EA%3C/text%3E%3C/svg%3E" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Crimson+Text&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&family=Hedvig+Letters+Serif&family=Rethink+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
{extra}<link rel="stylesheet" href="/home.css?v=say" />
<link rel="stylesheet" href="/nav.css?v=focus" />
<link rel="stylesheet" href="/studio.css?v=15" />
<script defer src="/analytics.js"></script>
</head>
'''


def header(current):
    links = ''.join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in NAV[:2])
    menu = '\n      '.join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in [('/', 'Home')] + NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hd">
  <div class="wrap hd-in">
    <div class="hd-left">
      <button class="hd-toggle" type="button" aria-expanded="false" aria-controls="nav" aria-label="Open menu">
        <span class="bars" aria-hidden="true"><span></span><span></span><span></span></span>
      </button>
      <nav class="hd-links" aria-label="Offers">{links}</nav>
    </div>
    <a class="logo" href="/" aria-label="Alexandra Studio, home">Alexandra Studio.</a>
    <a class="btn btn-black hd-join" href="{CONSULT}"><span class="hd-m">Book a call</span><span class="hd-d">Free 20-min consultation</span></a>
    <nav class="hd-nav" id="nav" aria-label="Main">
      {menu}
    </nav>
  </div>
</header>
'''


FOOTER = f'''<footer class="ft">
  <div class="wrap">
    <div class="ft-cols">
      <div class="ft-about">
        <h3>Alexandra Studio</h3>
        <p class="ft-legal">Growth and go-to-market, Stockholm, Sweden. A. Grisanti Ventures · VAT SE930825284101 · Approved for F-skatt. © 2026 Alexandra Studio. All rights reserved.</p>
        <p class="ft-legal">We also run <a href="{OPERATOR}" target="_blank" rel="noopener">The Operator Network</a>, Stockholm's executive tech network.</p>
      </div>
      <div>
        <h3>Work with us</h3>
        <ul>
          <li><a href="/nordic-gtm-sprint.html">Nordic GTM Sprint</a></li>
          <li><a href="/thought-leadership.html">Thought Leadership</a></li>
          <li><a href="/contact.html">Free consultation</a></li>
        </ul>
      </div>
      <div>
        <h3>Studio</h3>
        <ul>
          <li><a href="/about.html">About</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></li>
          <li><a href="{NEWSLETTER}" target="_blank" rel="noopener">Stockholm Growth &amp; Fintech newsletter</a></li>
        </ul>
      </div>
    </div>
  </div>
</footer>
'''


def cta(title='Twenty minutes. On us.',
        lead='Tell us where you want to grow. We’ll tell you, honestly, whether we can help.', label=CONSULT_LABEL):
    return f'''
  <section class="cta" aria-labelledby="cta-title">
    <div class="wrap">
      <div class="cta-box">
        <h2 id="cta-title">{title}</h2>
        <p>{lead}</p>
        <a class="btn" href="{CONSULT}">{label}</a>
      </div>
    </div>
  </section>
'''


def page(path, title, desc, body, current=None, scripts=(), body_class='', extra_head='', ld=()):
    out = head(title, desc, path, extra_head, ld)
    out += f'<body{f" class=\"{body_class}\"" if body_class else ""}>\n'
    out += header(current or path)
    out += f'<main id="main">\n{body}\n</main>\n'
    out += FOOTER
    for s in ('/nav.js',) + tuple(scripts):
        out += f'<script src="{s}" defer></script>\n'
    out += '</body>\n</html>\n'
    name = 'index.html' if path == '/' else path.lstrip('/')
    (ROOT / name).write_text(out)
    print('wrote', name)


def part_svg(name):
    return (PART / f'{name}.svg').read_text()


ORG_REF = {'@id': SITE + '/#organization'}
AREA = ['Sweden', 'Finland', 'Denmark', 'Norway', 'Nordics']

SPRINT_FAQ = [
    ('What is the Nordic GTM Sprint?',
     'A 90-day go-to-market program for B2B fintech and tech companies entering Sweden and the Nordic market. We map your ideal customers, make warm introductions to them, and create organic content with your potential customers.'),
    ('Who is it for?',
     'B2B fintech and SaaS companies that sell to banks, finance teams and other businesses, and want customers in Stockholm, Helsinki or Copenhagen. Hamburg, Amsterdam and Frankfurt are one introduction away.'),
    ('Why warm introductions instead of ads or cold email?',
     'Nordic buyers buy from people they have met. The average cold email reply rate is 3.4%. Our outreach reached 7.8% in 2026, and we held 81 meetings with 54 companies in 11 countries.'),
    ('How do I start?',
     'Book a free 20-minute consultation. Tell us which market you want to enter, and we will tell you honestly what 90 days can do.'),
]
TL_FAQ = [
    ('What is industry thought leadership?',
     'Turning the expertise inside your company into a clear point of view, and publishing it where your buyers already pay attention: LinkedIn, newsletters, panels and rooms.'),
    ('Why does thought leadership matter for fintech companies?',
     'Ads and cold outreach get lost in channels full of AI content. Buyers in complex, regulated markets trust people they know, saying something worth hearing.'),
    ('How does Alexandra Studio build it?',
     'In four steps: find the point of view, choose the stage, build organic content with your customers, and measure the return in leads, closing rate and price.'),
    ('How do I start?',
     'Book a free 20-minute consultation. Tell us what your company knows, and we will show you how to make it heard.'),
]


def faq_html(items, title_id):
    rows = ''.join(f'<details class="faq-q"><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    return f"""
  <section class="s-sec" aria-labelledby="{title_id}">
    <div class="wrap">
      <span class="s-eyebrow">Questions</span>
      <h2 class="s-h2" id="{title_id}">Good to know.</h2>
      <div class="faq">{rows}</div>
    </div>
  </section>
"""


def faq_ld(items, path):
    return {'@type': 'FAQPage', '@id': SITE + path + '#faq', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}


def service_ld(name, path, desc, stype):
    return {'@type': 'Service', '@id': SITE + path + '#service', 'name': name, 'url': SITE + path,
            'description': desc, 'serviceType': stype, 'provider': ORG_REF, 'areaServed': AREA,
            'audience': {'@type': 'BusinessAudience', 'audienceType': 'B2B fintech and SaaS companies'},
            'offers': {'@type': 'Offer', 'name': 'Free 20-minute consultation', 'price': '0', 'priceCurrency': 'SEK',
                       'url': SITE + '/contact.html'}}


SPRINT_SVC = service_ld('Nordic GTM Sprint', '/nordic-gtm-sprint.html',
    'A 90-day go-to-market sprint for B2B fintech and tech companies entering the Nordic market, built on warm introductions and organic content with potential customers.',
    'Go-to-market and Nordic market entry')
TL_SVC = service_ld('Industry Thought Leadership', '/thought-leadership.html',
    'Thought leadership for fintech and B2B companies: finding the point of view, choosing the stage, and building organic content with customers.',
    'B2B thought leadership and content')


def diagram(name, alt, caption='', src='', w=1786, h=776):
    from PIL import Image  # read real size so the layout never jumps
    with Image.open(ROOT / 'img' / 'diagrams' / f'{name}.webp') as im:
        w, h = im.size
    cap = '<figcaption></figcaption>'
    if caption or src:
        cap = f'<figcaption>{caption}{f"<span class=\"dg-src\">{src}</span>" if src else ""}</figcaption>'
    return (f'<figure class="dg"><a class="dg-img" href="/img/diagrams/{name}.webp" target="_blank" rel="noopener" '
            f'aria-label="Open the diagram full size"><img src="/img/diagrams/{name}.webp" width="{w}" height="{h}" '
            f'alt="{alt}" loading="lazy" decoding="async" /></a>{cap}</figure>')


# ---------------------------------------------------------------- home
def home():
    people = part('hero-people').replace('src="img/', 'src="/img/')
    marquee = part('marquee')
    body = f'''
  <section class="hero" aria-labelledby="hero-title">
    <div class="wrap">
      <h1 class="hero-title" id="hero-title">Grow with clarity.</h1>
      <p class="hero-sub">We help B2B companies do two things well. Enter the Nordic market in 90 days. And become the voice their industry listens to.</p>
      <a class="btn btn-black hero-cta" href="{CONSULT}">{CONSULT_LABEL}</a>
      <div class="s-tags" aria-label="Our two offers">
        <a href="/nordic-gtm-sprint.html">Nordic GTM Sprint</a>
        <a href="/thought-leadership.html">Thought Leadership</a>
      </div>
    </div>
    {people}
  </section>

  <section class="network" aria-labelledby="network-label">
    <div class="wrap">
      <p class="eyebrow" id="network-label">People in our network have worked at</p>
    </div>
    {marquee}
  </section>

  <section class="statement" aria-labelledby="statement-text">
    <div class="wrap statement-inner">
      <span class="statement-glow" aria-hidden="true"></span>
      <p class="statement-text" id="statement-text">Budgets are flat. Every channel is full of AI. Teams are small and always on. Most companies answer by doing more. We think growth starts with doing less, better.</p>
      <a class="btn btn-black statement-cta" href="#why-now">See why <span aria-hidden="true">&darr;</span></a>
    </div>
  </section>

  <section class="s-sec s-center" id="why-now" aria-labelledby="why-now-title">
    <div class="wrap">
      <span class="s-eyebrow">Why now</span>
      <h2 class="sr-only" id="why-now-title">Why a crisis now?</h2>
      {diagram('why-a-crisis-now', 'Why a crisis now? CAC has never been higher. Channels are saturated with AI. Outbound campaigns are at an all-time low.',
               'Acquisition costs are at record levels. AI has flooded every channel. Cold outreach gets fewer replies than ever. <b>All three, at the same time.</b>',
               'Sources: CAC benchmarks, Gartner, Regie.ai')}
    </div>
  </section>

  <section class="s-sec s-center" aria-labelledby="loop-title">
    <div class="wrap">
      <span class="s-eyebrow">The trap</span>
      <h2 class="sr-only" id="loop-title">A Loop of Doom</h2>
      {diagram('loop-of-doom', 'A Loop of Doom. Across industries: tighter marketing budgets, more AI content. 1. Small Team: available all the time, interrupted a lot, crisis mode. 2. Lack of Focus: outsource your thinking to Claude. 3. Clarity: not sure what results should be. 4. Attention: cash flow gets pinched, everything is a priority, nothing is working. 5. Narrow sight: I will do more myself with Claude, it is cheaper.',
               'Under pressure, small teams try to do everything. Each step makes the next one worse. <b>More effort. Less progress.</b>',
               'Sources: Gartner, MarTech')}
    </div>
  </section>

  <section class="hurt-sec" aria-labelledby="hurt-title">
    <div class="wrap">
      <h2 class="sr-only" id="hurt-title">Ad Spend Hurts.</h2>
      <div class="hurt" aria-hidden="true">
        <div class="hurt-roll"><div class="hurt-track"><span>Ad Spend</span><span>Ad Spend</span></div></div>
        <div class="hurt-red">Hurts</div>
      </div>
    </div>
  </section>

  <section class="pains-sec s-center" aria-labelledby="pains-title">
    <div class="wrap">
      <h2 class="sr-only" id="pains-title">Why ad spend hurts</h2>
      <ul class="pains">
        <li class="pain pain-blue"><img src="/img/diagrams/icons/trust.webp" width="351" height="296" alt="" loading="lazy" /><h3>No Trust</h3></li>
        <li class="pain pain-cream"><img src="/img/diagrams/icons/attention.webp" width="352" height="420" alt="" loading="lazy" /><h3>Poor Attention Spans</h3></li>
        <li class="pain pain-lilac"><img src="/img/diagrams/icons/bots.webp" width="420" height="308" alt="" loading="lazy" /><h3>Bot Clicks</h3></li>
      </ul>
      <p class="pains-line">B2B businesses are built on relationships.</p>
      <p class="s-lead">Build trust with real people by creating organic, collaborative content with us. <b>That’s what we do: authentic, organic material.</b></p>
      <p class="s-lead">Book 20 minutes with me to find out how we do it, and why it works.</p>
      <a class="btn btn-black pains-cta" href="{CONSULT}">{CONSULT_LABEL}</a>
    </div>
  </section>

  <section class="s-sec s-center" id="equation" aria-labelledby="eq-title">
    <div class="wrap">
      <span class="s-eyebrow">The math</span>
      <h2 class="s-h2" id="eq-title">Growth is an equation.</h2>
      <p class="s-lead">When it costs more to win a customer than the customer brings in, more effort only makes it worse.</p>
      {diagram('negative-equation', 'A Negative Equation: number of leads times closing rate times price, divided by cost to acquire customers, is less than 1. Financial growth goes down.')}
      <p class="s-lead">Healthy growth changes the ratio. <b>More of the right leads. More of them say yes. At a better price. For less.</b></p>
      <figure class="heq" id="heq" aria-label="The Healthy Growth Equation. Number of leads, times closing rate, times price, divided by the total cost to acquire customers, is greater than 1. Financial growth.">
        <svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
          <filter id="boil1" primitiveUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".014" numOctaves="2" seed="2"/><feDisplacementMap in="SourceGraphic" scale="12"/></filter>
          <filter id="boil2" primitiveUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".014" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="12"/></filter>
          <filter id="boil3" primitiveUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".014" numOctaves="2" seed="13"/><feDisplacementMap in="SourceGraphic" scale="12"/></filter>
        </defs></svg>
        <div class="heq-title" aria-hidden="true">{part_svg('eq-title')}</div>
        <div class="heq-body" aria-hidden="true">
          <div class="heq-frac">
            <div class="heq-top">
              <div class="heq-card heq-leads"><div class="heq-water"><svg class="heq-wave" viewBox="0 0 400 40" preserveAspectRatio="none" aria-hidden="true"><path class="w2" d="M0 22 Q50 6 100 22 T200 22 T300 22 T400 22 V40 H0Z"/><path class="w1" d="M0 26 Q50 40 100 26 T200 26 T300 26 T400 26 V40 H0Z" transform="translate(0,-4)"/></svg></div><img src="/img/diagrams/icons/eq-leads.webp" width="360" height="304" alt="" loading="lazy" decoding="async" /><span>Number of leads</span></div>
              <span class="heq-x">&times;</span>
              <div class="heq-card heq-closing"><div class="heq-water"><svg class="heq-wave" viewBox="0 0 400 40" preserveAspectRatio="none" aria-hidden="true"><path class="w2" d="M0 22 Q50 6 100 22 T200 22 T300 22 T400 22 V40 H0Z"/><path class="w1" d="M0 26 Q50 40 100 26 T200 26 T300 26 T400 26 V40 H0Z" transform="translate(0,-4)"/></svg></div><img src="/img/diagrams/icons/eq-closing.webp" width="360" height="303" alt="" loading="lazy" decoding="async" /><span>Closing rate</span></div>
              <span class="heq-x">&times;</span>
              <div class="heq-card heq-price"><div class="heq-water"><svg class="heq-wave" viewBox="0 0 400 40" preserveAspectRatio="none" aria-hidden="true"><path class="w2" d="M0 22 Q50 6 100 22 T200 22 T300 22 T400 22 V40 H0Z"/><path class="w1" d="M0 26 Q50 40 100 26 T200 26 T300 26 T400 26 V40 H0Z" transform="translate(0,-4)"/></svg></div><img src="/img/diagrams/icons/eq-price.webp" width="360" height="331" alt="" loading="lazy" decoding="async" /><span>Price</span></div>
            </div>
            <div class="heq-line"></div>
            <div class="heq-cost"><div class="heq-pour"><span class="heq-fill"></span><svg class="heq-edge" viewBox="0 0 40 400" preserveAspectRatio="none" aria-hidden="true"><path class="w2" d="M18 0 Q34 50 18 100 T18 200 T18 300 T18 400 H0 V0Z"/><path class="w1" d="M14 0 Q0 50 14 100 T14 200 T14 300 T14 400 H0 V0Z"/></svg></div><img src="/img/diagrams/icons/eq-cost.webp" width="360" height="283" alt="" loading="lazy" decoding="async" /><span>Total cost to acquire customers</span></div>
          </div>
          <div class="heq-gt">&gt;&thinsp;1</div>
          <div class="heq-growth"><span class="heq-plant"><img src="/img/diagrams/icons/eq-growth.webp" width="252" height="360" alt="" loading="lazy" decoding="async" /></span><span>Financial growth</span></div>
        </div>
      </figure>
    </div>
  </section>

  <section class="s-sec" id="offers" aria-labelledby="offers-title">
    <div class="wrap">
      <div class="s-center">
        <span class="s-eyebrow">What we do</span>
        <h2 class="s-h2" id="offers-title">Two offers. Nothing else.</h2>
        <p class="s-lead">Clarity is kind of our thing, because we figured out what works in the AI era <em>the hard way</em>. We know ads don’t work, so we designed a better solution.</p>
      </div>
      <div class="offers">
        <a class="offer offer-gtm" href="/nordic-gtm-sprint.html"><span class="s-eyebrow">Go-to-market · 90 days</span><h3>Nordic GTM Sprint</h3><span class="more">Explore the Sprint <span aria-hidden="true">&rarr;</span></span></a>
        <a class="offer offer-tl" href="/thought-leadership.html"><span class="s-eyebrow">Visibility</span><h3>Industry Thought Leadership</h3><span class="more">Explore Thought Leadership <span aria-hidden="true">&rarr;</span></span></a>
      </div>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="team-title">
    <div class="wrap">
      <span class="s-eyebrow">What we believe</span>
      <h2 class="s-h2" id="team-title">The 2027 marketing team.</h2>
      <p class="s-lead">Smaller. Sharper. Measured on return. Marketing headcount growth has more than halved in a year, and budgets sit at 7.8% of revenue, effectively flat.</p>
      <ol class="pts pts-3">
        <li><span class="n">01</span><h3>A coordinator, not a crowd.</h3><p>One person owns the plan and the return. The CFO of marketing.</p></li>
        <li><span class="n">02</span><h3>Specialists, in deep focus.</h3><p>Specialists and special projects. Each with a clear scope. Each measured on ROI.</p></li>
        <li><span class="n">03</span><h3>Local by design.</h3><p>Community builders and audience sharers in the markets you want to win.</p></li>
      </ol>
      <p class="s-note">Sources: AMA, The CMO Survey 2026. Gartner, CMO Spend Survey 2026.</p>
      <p class="s-lead"><b>Specialist marketing agencies are the future.</b> We built Alexandra Studio to be one. <a href="/about.html" style="text-decoration:underline;text-underline-offset:4px;color:#000">Read our philosophy</a></p>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="results-title">
    <div class="wrap">
      <span class="s-eyebrow">Results</span>
      <h2 class="s-h2" id="results-title">2026, in numbers.</h2>
      <ul class="nums nums-3">
        <li><b>81</b><span>meetings with 54 companies in 11 countries.</span></li>
        <li><b>2.3&times;</b><span>the average cold email reply rate. 7.8% against 3.4%.</span></li>
        <li><b>85,000 SEK</b><span>of organic reach on LinkedIn. For free.</span></li>
      </ul>
      <p class="s-note">Figures from Alexandra Studio’s own channels and clients, 2026. Reply-rate benchmark: Instantly 2026 Benchmark Report.</p>
    </div>
  </section>
{cta()}'''
    page('/', 'Alexandra Studio | Fintech Growth and Go-to-Market in the Nordics, Stockholm',
         'Fintech growth without the ad spend. Alexandra Studio helps B2B fintech and tech companies enter the Nordic market in 90 days and build industry thought leadership. Free 20-minute consultation.',
         body, current='/', scripts=('/home.js', '/heq.js?v=3'), body_class='home', ld=(SPRINT_SVC, TL_SVC),
         extra_head='<link rel="preload" as="image" href="/img/home/hero-gradient.webp" type="image/webp" />\n')


# ---------------------------------------------------------------- sprint
def sprint():
    body = f'''
  <section class="s-hero" aria-labelledby="sp-title">
    <div class="wrap">
      <span class="s-eyebrow">Nordic market entry for fintechs · 90 days</span>
      <h1 id="sp-title">The Nordic GTM Sprint.</h1>
      <p class="s-lead">Ninety days to enter the Nordic market as a known name. Not a cold email.</p>
      <a class="btn btn-black" href="{CONSULT}">{CONSULT_LABEL}</a>
    </div>
  </section>

  <section class="pains-sec sp-why s-center" aria-labelledby="sp-why-title">
    <div class="wrap">
      <h2 class="sr-only" id="sp-why-title">What the Sprint gives you</h2>
      <ul class="pains">
        <li class="pain pain-pink"><img src="/img/diagrams/icons/cac-up-green.webp" width="380" height="332" alt="" loading="lazy" decoding="async" /><h3>Low CAC in a new Geography</h3></li>
        <li class="pain pain-lilac"><img src="/img/diagrams/icons/bots.webp" width="420" height="308" alt="" loading="lazy" decoding="async" /><h3>Organic Content with Potential Customers</h3></li>
        <li class="pain pain-blue"><img src="/img/diagrams/icons/eq-closing.webp" width="360" height="303" alt="" loading="lazy" decoding="async" /><h3>We do the Beginning Outreach</h3></li>
      </ul>
    </div>
  </section>

  <section class="s-sec s-center" aria-labelledby="map-title">
    <div class="wrap">
      <h2 class="s-h2" id="map-title">Your key cities. Connected.</h2>
      <p class="s-lead">Stockholm, Helsinki and Copenhagen. With Hamburg, Amsterdam and Frankfurt one introduction away.</p>
      <div class="gt-map">
        {part('map')}
      </div>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="trust-title">
    <div class="wrap">
      <span class="s-eyebrow">Why warm</span>
      <h2 class="s-h2" id="trust-title">Business is global. Trust is local.</h2>
      <p class="s-lead">People buy from people they have met, heard and come to know. A cold email asks a stranger for their time. A warm introduction arrives with a reason to say yes.</p>
      <ul class="nums nums-3">
        <li><b>3.4%</b><span>average reply rate for cold email.</span></li>
        <li><b>7.8%</b><span>reply rate for our outreach. 2.3 times better.</span></li>
        <li><b>81</b><span>meetings with 54 companies in 11 countries.</span></li>
      </ul>
      <p class="s-note">Benchmark: Instantly 2026 Benchmark Report. Our figures: Alexandra Studio, 2026.</p>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="proof-title">
    <div class="wrap">
      <span class="s-eyebrow">Proof</span>
      <h2 class="s-h2" id="proof-title">Introductions that move.</h2>
      <div class="cases cases-2">
        <div class="case"><span class="s-eyebrow">Our network</span><b>81</b><p>Meetings with 54 companies in 11 countries in 2026.</p></div>
        <a class="case case-link" href="https://theoperatornetwork.se/build-day.html" target="_blank" rel="noopener"><span class="s-eyebrow">Embedded Finance Build Day</span><b>14</b><p>Warm leads from one day in Stockholm. 142 companies engaged. No ad spend.</p><span class="more">See the Build Day <span aria-hidden="true">&nearr;</span></span></a>
      </div>
      <p class="s-note">Figures from Alexandra Studio’s own channels and clients, 2026.</p>
    </div>
  </section>
  <section class="s-sec" aria-labelledby="plug-title">
    <div class="wrap">
      <span class="s-eyebrow">The Operator Network</span>
      <h2 class="s-h2" id="plug-title">Plug into our network.</h2>
      <p class="s-lead">The rooms where your future customers already meet. In Stockholm, in person.</p>
      <a class="plug-wall" href="https://theoperatornetwork.se/" target="_blank" rel="noopener" aria-label="Open The Operator Network in a new tab"><img src="/img/network/room-talk.webp" width="999" height="1400" alt="A speaker addressing a seated audience" loading="lazy" decoding="async" /><img src="/img/network/build-day-6.webp" width="754" height="1232" alt="A builder presenting at the Build Day" loading="lazy" decoding="async" /><img src="/img/network/gathering-3.webp" width="774" height="588" alt="Guests listening at a gathering" loading="lazy" decoding="async" /><img src="/img/network/talk-anessa.webp" width="1800" height="1350" alt="A talk at the End of Year Town Hall" loading="lazy" decoding="async" /><img src="/img/network/room-crowd.webp" width="1400" height="999" alt="A full room of guests mingling" loading="lazy" decoding="async" /><img src="/img/network/build-day-5.webp" width="852" height="596" alt="Teams presenting prototypes to the jury" loading="lazy" decoding="async" /><img src="/img/network/bdo-arches.webp" width="1800" height="1350" alt="Conversations at an Operator Network evening" loading="lazy" decoding="async" /><img src="/img/network/gathering-1.webp" width="774" height="588" alt="Guests talking at a gathering" loading="lazy" decoding="async" /></a>
      <a class="btn btn-black plug-btn" href="https://theoperatornetwork.se/" target="_blank" rel="noopener">Visit The Operator Network <span aria-hidden="true">&nearr;</span></a>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="buckets-title">
    <div class="wrap">
      <h2 class="sr-only" id="buckets-title">What you get</h2>
      <div class="buckets" id="buckets">
        <div class="bucket bucket-sky"><div class="heq-water"><svg class="heq-wave" viewBox="0 0 400 40" preserveAspectRatio="none" aria-hidden="true"><path class="w2" d="M0 22 Q50 6 100 22 T200 22 T300 22 T400 22 V40 H0Z"/><path class="w1" d="M0 26 Q50 40 100 26 T200 26 T300 26 T400 26 V40 H0Z" transform="translate(0,-4)"/></svg></div><h3>Meetings In Real Life</h3></div>
        <div class="bucket bucket-green"><div class="heq-water"><svg class="heq-wave" viewBox="0 0 400 40" preserveAspectRatio="none" aria-hidden="true"><path class="w2" d="M0 22 Q50 6 100 22 T200 22 T300 22 T400 22 V40 H0Z"/><path class="w1" d="M0 26 Q50 40 100 26 T200 26 T300 26 T400 26 V40 H0Z" transform="translate(0,-4)"/></svg></div><h3>Organic Content with Your Customer</h3></div>
      </div>
    </div>
  </section>
{faq_html(SPRINT_FAQ, 'sp-faq-title')}{cta('Book a meeting.', 'Tell us which market you want to enter. We’ll tell you, honestly, what 90 days can do.', 'Book a meeting')}'''
    page('/nordic-gtm-sprint.html', 'Nordic Market Entry for Fintechs: The 90-Day GTM Sprint | Alexandra Studio',
         'Enter the Swedish and Nordic market in 90 days. A go-to-market sprint for B2B fintech and tech companies: warm introductions to your ideal customers in Stockholm, Helsinki and Copenhagen.',
         body, scripts=('/buckets.js',), ld=(SPRINT_SVC, faq_ld(SPRINT_FAQ, '/nordic-gtm-sprint.html')))


# ---------------------------------------------------------------- thought leadership
def thought_leadership():
    lockups = part('lockups').replace('src="img/', 'src="/img/')
    for a, b in [('Channels are Saturated.', 'Channels are saturated.'),
                 ('Ads are Lost in the Noise.', 'Ads get lost in the noise.'),
                 ("Cold Outreach doesn't Land.", 'Cold outreach doesn’t land.'),
                 ('People still Trust People.', 'People still trust people.')]:
        lockups = lockups.replace(a, b)
    body = f'''
  <section class="s-hero" aria-labelledby="tl-title">
    <div class="wrap">
      <span class="s-eyebrow">Thought leadership for fintech and B2B</span>
      <h1 id="tl-title">Be known for what you know.</h1>
      <p class="s-lead">Your best marketing is already inside your company. In the heads of the people who do the work.</p>
      <a class="btn btn-black" href="{CONSULT}">{CONSULT_LABEL}</a>
    </div>
  </section>

  <section class="s-sec seen" aria-labelledby="seen-title">
    <div class="wrap">
      <span class="s-eyebrow">The problem</span>
      <h2 class="s-h2" id="seen-title">The channels stopped working.</h2>
      <p class="s-lead">When anyone can produce a thousand posts, none of them stand out. What still cuts through is what always did. People your buyers know, saying something worth hearing.</p>
      {lockups}
    </div>
  </section>

  <section class="s-sec" aria-labelledby="era-title">
    <div class="wrap split">
      <div>
        <span class="s-eyebrow">Why now</span>
        <h2 class="s-h2" id="era-title">The era of the unique point of view.</h2>
        <p class="s-body">AI can write anything. It can’t have lived your work. The people in your company who solve hard problems every day know things no model can generate.</p>
        <p class="s-body">When companies let those people speak, everyone gains. Experts get credit. The company shows who it really is. And the whole industry can learn in this time of mass disruption.</p>
      </div>
      <figure class="split-media"><img src="/img/home/podium.webp" width="1180" height="1422" alt="A speaker on stage at an industry event in Stockholm" loading="lazy" decoding="async" /></figure>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="how-title">
    <div class="wrap">
      <span class="s-eyebrow">How we build it</span>
      <h2 class="s-h2" id="how-title">Clarity first. Then the stage.</h2>
      <ol class="pts pts-4">
        <li><span class="n">01</span><h3>Find the point of view.</h3><p>What does your company know that others don’t? We find it, sharpen it and say it plainly.</p></li>
        <li><span class="n">02</span><h3>Choose the stage.</h3><p>LinkedIn, newsletters, panels and rooms. Wherever your buyers already pay attention.</p></li>
        <li><span class="n">03</span><h3>Build it with your customers.</h3><p>Organic, collaborative content between you and the people you want to win. Conversation, not broadcast.</p></li>
        <li><span class="n">04</span><h3>Measure the return.</h3><p>Every piece of work tied to leads, closing rate or price. Not to likes.</p></li>
      </ol>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="why-title">
    <div class="wrap">
      <span class="s-eyebrow">Why it works</span>
      <h2 class="s-h2" id="why-title">It moves every part of the equation.</h2>
      <ol class="pts pts-4">
        <li><span class="n">Leads</span><h3>More of the right ones.</h3><p>Buyers find the expert before they find the vendor.</p></li>
        <li><span class="n">Closing rate</span><h3>Trust, earned early.</h3><p>Buyers who know your thinking already believe it.</p></li>
        <li><span class="n">Price</span><h3>Not a commodity.</h3><p>A point of view can’t be compared line by line.</p></li>
        <li><span class="n">Cost to acquire</span><h3>Work that keeps working.</h3><p>One clear idea, used in every conversation, for months.</p></li>
      </ol>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="tl-proof-title">
    <div class="wrap">
      <span class="s-eyebrow">Proof</span>
      <h2 class="s-h2" id="tl-proof-title">We practise what we preach.</h2>
      <ul class="nums nums-3">
        <li><b>85,000 SEK</b><span>of organic reach on LinkedIn. For free. No ad spend.</span></li>
        <li><b>1,568</b><span>newsletter subscribers from 740 organisations.</span></li>
        <li><b>96%</b><span>of those subscribers read on a work email.</span></li>
      </ul>
      <ul class="chips">
        <li>Speaker, Stockholm Fintech Week</li>
        <li>Stage host, Helsinki Fintech Highlights</li>
        <li>Featured in Nordic Fintech Magazine</li>
      </ul>
      <p class="s-note">Figures from Alexandra Studio’s own channels, 2026. Subscribers as of 7 December.</p>
    </div>
  </section>
{faq_html(TL_FAQ, 'tl-faq-title')}{cta('Start with twenty minutes.', 'Tell us what your company knows. We’ll show you how to make it heard.')}'''
    page('/thought-leadership.html', 'Fintech Thought Leadership for B2B Executives | Alexandra Studio',
         'Thought leadership for fintech and B2B companies. Turn the expertise inside your company into a point of view your buyers seek out, on LinkedIn, in newsletters and on stage. Stockholm.',
         body, ld=(TL_SVC, faq_ld(TL_FAQ, '/thought-leadership.html')))


# ---------------------------------------------------------------- about
def about():
    body = f'''
  <section class="s-hero" aria-labelledby="ab-title">
    <div class="wrap">
      <span class="s-eyebrow">About</span>
      <h1 id="ab-title">Clarity. Attention. Focus.</h1>
      <p class="s-lead">The three scarcest resources in business. Alexandra Studio is built to protect them. Yours and ours.</p>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="hi-title">
    <div class="wrap">
      <h2 class="s-h2" id="hi-title">Hi, I’m Alexandra.</h2>
      <p class="s-lead">I founded Alexandra Studio in Stockholm in March 2026. Before that, I worked at a performance marketing agency in Stockholm. Before that, I designed white-label products for B2B fintech.</p>
      <p class="s-lead">One thing became clear. Digital channels are exhausted, and AI makes them noisier every day. <b>Growth comes from trust. Trust comes from people.</b></p>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="believe-title">
    <div class="wrap">
      <span class="s-eyebrow">Philosophy</span>
      <h2 class="s-h2" id="believe-title">What we believe.</h2>
      <ol class="pts pts-2">
        <li><span class="n">01</span><h3>Trust is local.</h3><p>Business is global. But people buy from people they have met, heard and come to know.</p></li>
        <li><span class="n">02</span><h3>Attention is scarce.</h3><p>Earn it with something useful. Never grab it with noise.</p></li>
        <li><span class="n">03</span><h3>Clarity beats volume.</h3><p>More information is not the same as seeing clearly. Know what you stand for. Then say it plainly.</p></li>
        <li><span class="n">04</span><h3>Simple sells.</h3><p>Two strong offers. Easy to understand, easy to buy, easy to start.</p></li>
        <li><span class="n">05</span><h3>Growth is a ratio.</h3><p>What you win from customers has to be worth more than what it costs to find them. Everything else is noise.</p></li>
        <li><span class="n">06</span><h3>Keep the human part.</h3><p>We use AI every day. We keep the thinking for ourselves. What is original, odd and honest in people is what inspires others.</p></li>
      </ol>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="week-title">
    <div class="wrap">
      <span class="s-eyebrow">How we work</span>
      <h2 class="s-h2" id="week-title">Attention days. Focus days.</h2>
      <p class="s-lead">We split the week. Some days are for conversations: client meetings and introductions. Others are for production, in deep focus. <b>No always-on. Better work.</b></p>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="year-title">
    <div class="wrap">
      <span class="s-eyebrow">2026</span>
      <h2 class="s-h2" id="year-title">Ten months of Alexandra Studio.</h2>
      <ul class="nums nums-4">
        <li><b>2</b><span>stages. Speaker at Stockholm Fintech Week. Stage host at Helsinki Fintech Highlights.</span></li>
        <li><b>15</b><span>working prototypes at the Embedded Finance Build Day, with Froda, Danske Bank and Worldline.</span></li>
        <li><b>4</b><span>executive breakfasts. One for CFOs, three for CMOs.</span></li>
        <li><b>1,568</b><span>subscribers to the Stockholm Growth &amp; Fintech newsletter.</span></li>
      </ul>
      <p class="s-note">Subscribers as of 7 December 2026.</p>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="clients-title">
    <div class="wrap">
      <span class="s-eyebrow">Clients</span>
      <h2 class="s-h2" id="clients-title">Who we’ve worked with.</h2>
      <ul class="chips">
        <li>Heijbel Growth</li><li>Helsinki Fintech Farm</li><li>Solvapay</li><li>Open Payments</li>
        <li>Pingwire</li><li>Zwapgrid</li><li>Cardboard</li>
      </ul>
      <p class="s-lead">Before the studio: fractional CMO for Solvapay and Nordic Fintech Summit, and performance marketing at Heijbel Growth, 2024–2026. Featured in Nordic Fintech Magazine.</p>
    </div>
  </section>
{cta()}'''
    page('/about.html', 'About Alexandra Studio: a Fintech Growth Studio in Stockholm',
         'Alexandra Grisanti founded Alexandra Studio in Stockholm in 2026. Our philosophy on growth, go-to-market and thought leadership. Book a free 20-minute consultation.',
         body)


# ---------------------------------------------------------------- contact
def contact():
    subject = 'Free%2020-minute%20consultation'
    body = f'''
  <section class="s-hero" aria-labelledby="ct-title">
    <div class="wrap">
      <span class="s-eyebrow">Free consultation</span>
      <h1 id="ct-title">Twenty minutes. On us.</h1>
      <p class="s-lead">Tell us where you want to grow. We’ll tell you, honestly, whether we can help.</p>
      <div class="ct-actions" id="book">
        <a class="btn btn-black" href="{CALENDAR}" target="_blank" rel="noopener">Pick a time</a>
        <a class="btn btn-line" href="mailto:{EMAIL}?subject={subject}">Email us instead</a>
      </div>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="cover-title">
    <div class="wrap">
      <span class="s-eyebrow">What we’ll cover</span>
      <h2 class="s-h2" id="cover-title">Three questions. Clear answers.</h2>
      <ol class="pts pts-3">
        <li><span class="n">01</span><h3>Where are you now?</h3><p>Your market, your buyers and how you win customers today.</p></li>
        <li><span class="n">02</span><h3>Where do you want to be?</h3><p>The market you want to enter. Or the voice you want to build.</p></li>
        <li><span class="n">03</span><h3>Are we the right fit?</h3><p>If the Sprint or Thought Leadership is right for you, we’ll say so. If not, we’ll say that too.</p></li>
      </ol>
    </div>
  </section>

  <section class="s-sec" aria-labelledby="details-title">
    <div class="wrap">
      <h2 class="s-h2" id="details-title">Or reach out directly.</h2>
      <ul class="ct-details">
        <li><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><span>LinkedIn</span><a href="{LINKEDIN}" target="_blank" rel="noopener">Alexandra Grisanti</a></li>
        <li><span>Studio</span><p>Stockholm, Sweden</p></li>
        <li><span>Company</span><p>A. Grisanti Ventures</p></li>
      </ul>
    </div>
  </section>
'''
    page('/contact.html', 'Book a Free 20-Minute Consultation | Alexandra Studio, Stockholm',
         'Book a free 20-minute consultation with Alexandra Studio. Talk about entering the Nordic market or building industry thought leadership.',
         body)


def not_found():
    body = f'''
  <section class="s-hero" aria-labelledby="nf-title">
    <div class="wrap">
      <span class="s-eyebrow">404</span>
      <h1 id="nf-title">This page isn’t here.</h1>
      <p class="s-lead">The site is simpler now. Two offers, and a free 20-minute consultation.</p>
      <div class="ct-actions">
        <a class="btn btn-black" href="/nordic-gtm-sprint.html">Nordic GTM Sprint</a>
        <a class="btn btn-line" href="/thought-leadership.html">Thought Leadership</a>
      </div>
    </div>
  </section>
{cta()}'''
    page('/404.html', 'Page not found | Alexandra Studio', 'This page has moved. Alexandra Studio: the Nordic GTM Sprint and Industry Thought Leadership.',
         body, current='')
    p = ROOT / '404.html'
    p.write_text(p.read_text().replace('content="index, follow"', 'content="noindex, follow"'))


if __name__ == '__main__':
    not_found()
    home()
    sprint()
    thought_leadership()
    about()
    contact()
