#!/usr/bin/env python3
"""Builds claudesystem.html (Brand Systems): why brand consistency matters, in
the same look as the homepage.

  cd _tools && python3 build_brand.py

Styles: /brand.css on top of /home.css.
"""
from site_chrome import ROOT, SITE, E, head, header, tail

PATH = '/claudesystem.html'
CALENDLY = 'https://calendly.com/alexandra-alexandrastudio/30min'
SURVEY = ('https://prnewswire.com/news-releases/study-finds-companies-with-consistent-branding-can-see-up-to-'
          '33-increase-in-revenue-300967219.html')
CDN = 'https://res.cloudinary.com/dxhph3qls/image/upload/'

PILLARS = [
    ('Mission and values', 'What you do, how you do it and why. We write it down first, so every post, deck and episode points the same way.'),
    ('Visual identity', 'Logo, colour, type, imagery and layout, used the same way everywhere a buyer meets you.'),
    ('Brand voice', 'How you sound: the words you use, the ones you avoid and example sentences anyone can copy.'),
    ('Market positioning', 'Who you are for, what you do better and why a buyer should believe it. One claim, worded the same way each time.'),
]
FAQ = [
    ('What is brand consistency?', 'Showing up the same way everywhere: the same look, the same voice and the same claim on your website, in your emails, on social media, in your sales deck and in your videos.'),
    ('Why does brand consistency matter in B2B?', 'Several people take part in a buying decision, and they meet you at different times and in different places. When every piece looks and sounds like you, each meeting adds to the last one instead of starting again.'),
    ('Do you keep our brand consistent when you create material for us?', 'Yes. When we create material for a client, we use Claude Brand Systems to keep it consistent with their brand across channels.'),
    ('Do we need brand guidelines already?', 'No. If you have them, we work from them. If you do not, we start by writing down your values, voice, visual identity and positioning with you.'),
    ('Who have you designed for?', 'Ace Health, Sleep Cycle, OKQ8, PSA Solutions and Nordic Fintech Summit, among others.'),
]
CLIENTS = ['Ace Health', 'Sleep Cycle', 'OKQ8', 'PSA Solutions', 'Nordic Fintech Summit']
WIDE = [('v1788174799/Group_91_wea4q4.png', 'Brand and product design work by Alexandra Studio'),
        ('v1788174795/Group_92_cxfrfm.png', 'Campaign design work by Alexandra Studio')]
TALL = [('v1788174787/Group_93_pn7zio.png', 'Long-form report design by Alexandra Studio'),
        ('v1788174778/REELS_1_1_e6y278.png', 'Social and reels format design by Alexandra Studio')]


def img(i, cls):
    return f'<figure class="{cls}"><img src="{CDN}{i[0]}" alt="{E(i[1])}" loading="lazy" /></figure>'


def build():
    title = 'Visual Clarity Matters: Brand Consistency | Alexandra Studio'
    desc = ('Why brand consistency matters, and how Alexandra Studio keeps your content consistent across '
            'every channel with Claude Brand Systems.')
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": SITE + PATH + '#webpage', "url": SITE + PATH, "name": title,
         "description": desc, "isPartOf": {"@id": f"{SITE}/#website"}, "inLanguage": "en"},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + '/'},
            {"@type": "ListItem", "position": 2, "name": "Brand Systems", "item": SITE + PATH}]}]}

    pillars = '\n'.join(f'        <li class="br-card"><h3>{E(h)}</h3><p>{E(t)}</p></li>' for h, t in PILLARS)
    faq = '\n'.join(f'        <details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
    clients = ''.join(f'<li>{E(c)}</li>' for c in CLIENTS)

    page = head(title, desc, PATH, ld, css=('/brand.css?v=own', 'https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&display=swap', '/accent.css?v=type')) + header() + f'''
<main id="main" class="br-page pop">

  <section class="br-hero" aria-labelledby="br-title">
    <div class="wrap">
      <p class="eyebrow">Brand</p>
      <h1 class="br-title" id="br-title">Visual Clarity matters.</h1>
      <p class="br-sub">One brand across every channel.</p>
    </div>
  </section>

  <section class="br-sec">
    <div class="wrap br-split">
      <h2 class="br-h2">Why brand consistency is important. <span class="h-sub">Your buyer meets you in pieces.</span></h2>
      <div class="br-copy">
        <p>Your buyer meets you in pieces: a post, an email, a podcast episode, a sales deck, your website. If each one looks and sounds different, they are hard to connect. If they match, people recognise you sooner, remember you and trust what you say.</p>
        <p>It affects revenue too. In <a href="{SURVEY}" target="_blank" rel="noopener">Lucidpress’s 2019 survey</a> of more than 200 organisations, respondents estimated that a consistently presented brand would lift revenue by 33% on average.</p>
      </div>
    </div>
  </section>

  <section class="br-sec">
    <div class="wrap">
      <div class="br-two">
        <figure class="br-shot br-logo" style="background-image:url(/img/home/hero-gradient.webp)"><img src="/img/logo.svg" alt="Alexandra Studio logo" width="320" height="64" loading="lazy" /></figure>
        <figure class="br-shot br-spec" aria-label="Alexandra Studio type and colours">
          <p class="br-spec-serif">Aa</p>
          <p class="br-spec-sans">Hedvig Letters Serif and DM Sans</p>
          <ul class="br-swatches" aria-hidden="true"><li style="background:#000"></li><li style="background:#548BF7"></li><li style="background:#E8A9C4"></li><li style="background:#FAFAF8"></li></ul>
        </figure>
      </div>
    </div>
  </section>

  <section class="br-sec">
    <div class="wrap br-split">
      <h2 class="br-h2">We keep your brand consistent. <span class="h-sub">On everything we create for you.</span></h2>
      <div class="br-copy">
        <p>When we create material for our clients, we keep it consistent with their brand. We use Claude Brand Systems to hold your colours, type, voice and claims in one place, so your content matches across your channels.</p>
      </div>
    </div>
    <div class="wrap">
      <ul class="br-pillars">
{pillars}
      </ul>
    </div>
  </section>

  <section class="br-sec">
    <div class="wrap br-three">
      <figure class="br-photo"><img src="/img/home/card-1.webp" alt="Alexandra Studio brand artwork" width="556" height="668" loading="lazy" /></figure>
      <div class="br-clients pop-card">
        <p>Brands we have designed and companies we have worked with</p>
        <ul>{clients}</ul>
      </div>
      <figure class="br-photo"><img src="/img/home/card-3.webp" alt="Alexandra Studio brand artwork" width="554" height="668" loading="lazy" /></figure>
    </div>
  </section>

  <section class="br-sec">
    <div class="wrap br-split">
      <h2 class="br-h2">Consistency beats perfection. <span class="h-sub">A simple brand, used the same way.</span></h2>
      <div class="br-copy">
        <p>A simple brand used the same way everywhere is easier to recognise than a clever one used now and then. You need a few clear decisions and the habit of using them.</p>
        <p>Keep the guidelines short enough to use: logo rules, colour codes, fonts and a few sample sentences that show your tone.</p>
      </div>
    </div>
  </section>

  <section class="br-sec">
    <div class="wrap br-faq">
      <h2 class="br-h2">Questions.</h2>
      <div>
{faq}
      </div>
    </div>
  </section>

  <section class="br-sec br-end">
    <div class="wrap">
      <a class="btn btn-black" href="{CALENDLY}" target="_blank" rel="noopener">Book a meeting</a>
    </div>
  </section>

</main>
''' + tail()
    (ROOT / 'claudesystem.html').write_text(page, encoding='utf-8')
    print('built claudesystem.html')


if __name__ == '__main__':
    build()
