"""Builds about.html. Run: python3 build_about.py"""
import site_chrome as sc

BOOK = 'https://calendly.com/alexandra-alexandrastudio/30min'
CDN = 'https://res.cloudinary.com/dxhph3qls/image/upload/'
NEW = 'target="_blank" rel="noopener"'
book = f'<a class="btn btn-black" href="{BOOK}" {NEW}>Book a meeting</a>'


beliefs = ''.join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in [
    ('Trust is local.', 'Business is global, but people buy from people they have met, heard and come to know.'),
    ('Attention is scarce.', 'Good attention helps people find their way. I would rather earn it with something useful than grab it with noise.'),
    ('Clarity beats volume.', 'More information is not the same as seeing clearly. Know what you stand for, then say it plainly.'),
    ('Keep the human part.', 'I use AI every day and I keep the thinking for myself. What is original, odd and honest in people is what inspires others.'),
])

work = ''.join(f'<li><b>{n}</b><span>{d}</span></li>' for n, d in [
    ('Nordic Fintech Magazine', 'Featured article, 2026'),
    (f'<a href="https://stockholmfintechweek.com/speakers/alexandra-grisanti/" {NEW}>Stockholm Fintech Week</a>', 'Panelist 2026, moderator 2027'),
    ('Solvapay', 'Fractional CMO'),
    ('Nordic Fintech Summit', 'Fractional CMO'),
    ('Heijbel Growth', 'Performance agency, 2024–2026'),
    ('<a href="/events/embedded-finance-build-day.html">Embedded Finance Build Day</a>', 'Stockholm, August 2026'),
])

body = f'''
<main id="main" class="pop">
  <div class="ab">
    <section class="ab-hero" aria-labelledby="ab-title">
      <p class="eyebrow">About</p>
      <h1 id="ab-title">We turn cold email into real customer conversations.</h1>
      <p>I am Alexandra Grisanti, founder of Alexandra Studio. We don't believe in ads for B2B companies who want to grow. Ads waste money but Relationship Building, that grows businesses. The results: 1,600 newsletter subscribers, and 14 warm leads from one Build Day with zero ad spend.</p>
      {book}
      <img class="ab-lead-photo" src="{CDN}v1788172083/ANS00201_1_o2lc5h.png" alt="Alexandra Grisanti hosting a fintech event in Stockholm" width="1600" height="900" />
    </section>

    <section class="ab-sec" aria-labelledby="beliefs-title">
      <h2 id="beliefs-title">How do Companies Grow? <span class="h-sub">Four things we believe.</span></h2>
      <ul class="ab-beliefs">{beliefs}</ul>
      <div class="ab-short"><iframe src="https://www.youtube-nocookie.com/embed/74WeKarBzIM?rel=0" title="A Hands-on Method for B2B SaaS marketing" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
    </section>

    <section class="ab-sec" aria-labelledby="channels-title">
      <h2 id="channels-title">Warm Conversation Channels. <span class="h-sub">They bring me 5-15 leads every week.</span></h2>
      <div class="ab-cards">
        <a class="ab-card" href="https://stockholmgrowthfintech.substack.com/" {NEW}>
          <h3>Stockholm Growth &amp; Fintech</h3>
          <p>What is shifting in Nordic fintech, and the go-to-market plays that work. 1,600 subscribers.</p>
          <p class="ab-go">Read and subscribe &#8599;</p>
        </a>
        <a class="ab-card" href="https://belongingeconomy.substack.com/" {NEW}>
          <h3>The Belonging Economy</h3>
          <p>A podcast and newsletter on growth after AI, community and meeting in real life. 470 subscribers on 24 November 2026.</p>
          <p class="ab-go">Listen and subscribe &#8599;</p>
        </a>
      </div>
    </section>

    <section class="ab-sec" aria-labelledby="work-title">
      <h2 id="work-title">Previous Work.</h2>
      <ul class="ab-work">{work}</ul>
    </section>

    <section class="ab-offer pop-card" aria-labelledby="offer-title">
      <h2 id="offer-title">Stop waiting. <span class="h-sub">Get More Warm Conversations.</span></h2>
      <p>B2B video content, lead generation and meetings, done for you.</p>
      <div class="ab-roles">
        <div><h3>You host</h3><p>You are the host of the video podcast, meeting and interviewing fintechs across Europe.</p></div>
        <div><h3>Alexandra Studio does the rest</h3><p>We book the meetings, build the audience and run the communications.</p></div>
      </div>
      <a class="btn btn-black" href="{BOOK}" {NEW}>Book a meeting</a>
    </section>

    <section class="ab-sec ab-end ab-hero" aria-labelledby="end-title">
      <h2 id="end-title">Warm Conversations in your ICP.</h2>
      {book}
    </section>
  </div>
</main>
'''

title = 'About Alexandra Grisanti | Alexandra Studio'
desc = 'Alexandra Grisanti on how companies grow without B2B ads: warm conversation channels, previous fintech work and a done-for-you video podcast.'
ld = {'@context': 'https://schema.org', '@type': 'AboutPage', 'url': sc.SITE + '/about.html', 'name': title,
      'about': {'@id': sc.SITE + '/#alexandra'}}
page = sc.head(title, desc, '/about.html', ld, css=('/about.css?v=4', 'https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&display=swap', '/accent.css?v=type'))
page += sc.header('/about.html') + body + sc.tail()
(sc.ROOT / 'about.html').write_text(page, encoding='utf-8')
