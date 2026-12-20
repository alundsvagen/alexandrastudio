#!/usr/bin/env python3
"""Builds newsletter.html: our two channels, why they connect clients with
buyers, and each one's media kit and guest list.

  cd _tools && python3 build_newsletter.py

Figures match the media kits on theoperatornetwork.se.
"""
from site_chrome import ROOT, SITE, E, head, header, tail

PATH = '/newsletter.html'
FORM = 'https://form.fillout.com/t/7T2cPRHJoZus'
TON = 'https://theoperatornetwork.se/'
NEW = 'target="_blank" rel="noopener"'

CHANNELS = [
    dict(name='Stockholm Growth & Fintech',
         purpose='For companies that sell into financial services. We cover what is shifting in Nordic fintech and the go-to-market plays that work.',
         number='1,568', unit='subscribers, 96% on a work email',
         readers='Readers work at banks, payments companies, fintechs and investors. Figures from 7 December 2026.',
         read='https://stockholmgrowthfintech.substack.com/', kit=TON + 'stockholm-growth-fintech-newsletter.html',
         guests='https://theoperatornetwork.se/guests/stockholm-growth-fintech.html'),
    dict(name='The Belonging Economy',
         purpose='For companies whose buyers are founders and operators. We talk about growth after AI, community and why people meet in real life again.',
         number='470', unit='subscribers, 96% on a work email',
         readers='Readers include banks, payments companies, investors and Swedish growth companies. Figures from 24 November 2026.',
         read='https://belongingeconomy.substack.com/', kit=TON + 'belonging-economy-podcast.html',
         guests='https://theoperatornetwork.se/guests/belonging-economy.html'),
]

WHY = [
    ('Your buyers already read them.', 'Nearly every subscriber signs up with a work email, so we know which organisations we are reaching.'),
    ('An invitation opens the door.', 'Asking a buyer to be your guest is an easier first step than asking them to buy.'),
    ('One conversation keeps working.', 'We publish it to the newsletter and share it on, so your buyers meet your name more than once.'),
]


def channel(c):
    return f'''        <article class="nl-channel">
          <h3>{E(c['name'])}</h3>
          <p>{E(c['purpose'])}</p>
          <p class="nl-num">{c['number']}</p>
          <p class="nl-unit">{E(c['unit'])}</p>
          <p class="nl-readers">{E(c['readers'])}</p>
          <div class="nl-links">
            <a class="btn btn-black" href="{c['kit']}" {NEW}>Media kit</a>
            <a class="btn nl-line" href="{c['guests']}">Guest list</a>
            <a class="nl-read" href="{c['read']}" {NEW}>Read and subscribe</a>
          </div>
        </article>'''


def build():
    title = 'Our Newsletters and Podcasts: Media Kits and Guest Lists | Alexandra Studio'
    desc = ('Stockholm Growth & Fintech and The Belonging Economy: how our two channels connect clients with their buyers, '
            'with media kits and guest lists.')
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": SITE + PATH, "url": SITE + PATH, "name": title, "description": desc,
         "isPartOf": {"@id": f"{SITE}/#website"}, "inLanguage": "en"}]}
    why = '\n'.join(f'        <li><h3>{E(h)}</h3><p>{E(t)}</p></li>' for h, t in WHY)
    channels = '\n'.join(channel(c) for c in CHANNELS)
    page = head(title, desc, PATH, ld, css=('/newsletter.css', '/accent.css?v=type')) + header() + f'''
<main id="main" class="nl-page pop">

  <section class="nl-hero" aria-labelledby="nl-title">
    <div class="wrap">
      <p class="eyebrow">Newsletters and Podcasts</p>
      <h1 class="nl-title" id="nl-title">We connect you with your buyers.</h1>
      <p class="nl-intro">Through two channels of our own, where you are the guest or the host and your buyers are the audience.</p>
      <a class="btn btn-black nl-cta" href="{FORM}" {NEW}>Join our Podcast</a>
    </div>
  </section>

  <section class="nl-sec" aria-labelledby="why-title">
    <div class="wrap">
      <h2 class="nl-h2" id="why-title">Why it works. <span class="h-sub">How these channels connect you with buyers.</span></h2>
      <ul class="nl-why">
{why}
      </ul>
    </div>
  </section>

  <section class="nl-sec" aria-labelledby="channels-title">
    <div class="wrap">
      <h2 class="nl-h2" id="channels-title">Our two channels. <span class="h-sub">Each with its own media kit and guest list.</span></h2>
      <div class="nl-channels">
{channels}
      </div>
    </div>
  </section>

  <section class="nl-sec nl-end">
    <div class="wrap"><div class="nl-box pop-card">
      <h2>Be our next guest.</h2>
      <a class="btn nl-white" href="{FORM}" {NEW}>Join our Podcast</a>
    </div></div>
  </section>

</main>
''' + tail()
    (ROOT / 'newsletter.html').write_text(page, encoding='utf-8')
    print('built newsletter.html')


if __name__ == '__main__':
    build()
