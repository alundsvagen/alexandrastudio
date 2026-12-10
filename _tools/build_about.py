"""Builds about.html. Run: python3 build_about.py"""
import site_chrome as sc

BOOK = 'https://calendly.com/alexandra-alexandrastudio/30min'
CDN = 'https://res.cloudinary.com/dxhph3qls/image/upload/'
NEW = 'target="_blank" rel="noopener"'
book = f'<a class="btn btn-black" href="{BOOK}" {NEW}>Book a meeting</a>'


def chapter(when, title, body, img=None, alt='', flip=False):
    cls = 'ab-chapter' + (' flip' if flip else '') + ('' if img else ' solo')
    pic = f'\n      <img src="{img}" alt="{alt}" loading="lazy" decoding="async" />' if img else ''
    return f'''    <article class="{cls}">
      <div class="ab-text">
        <span class="ab-when">{when}</span>
        <h3>{title}</h3>
        {body}
      </div>{pic}
    </article>'''


chapters = '\n'.join([
    chapter('Before 2021', 'I started by designing places.',
            '<p>I trained as a landscape architect and hold a Master of Architecture. The job is to understand how people move, where they stop and what makes them stay. In 2021 I moved from the United States to Sweden.</p>'),
    chapter('2022 to 2024', 'Then I designed fintech products.',
            '<p>At Zwapgrid I joined as a UX researcher and became lead designer for its B2B white-label product. I went on to service design at Djungo and Monitum. Interviewing users taught me how many people sit behind one buying decision.</p>'),
    chapter('2024 to 2026', 'Then I learned what makes people show up.',
            '<p>As an ad designer at Heijbel Growth I started the agency\'s CMO breakfast series: a small group of senior peers, one sharp question and brands they already trusted at the table.</p>',
            '/15-DSC00620.jpg', 'Guests gathering around a long table at a morning gathering', flip=False),
    chapter('2026 and 2027', 'On stage at Stockholm Fintech Week.',
            f'<p>In 2026 I was a panelist on <em>The Silent Takeover</em>, with speakers from Nordea and Enable Banking. For 2027 I am on the programme as a moderator. <a href="https://stockholmfintechweek.com/speakers/alexandra-grisanti/" {NEW}>See my speaker page</a>.</p>',
            '/theory-about-2.jpg', 'Alexandra Grisanti speaking on a conference panel', flip=True),
    chapter('2026', 'Writing and hosting across the Nordics.',
            '<p>Nordic Fintech Magazine featured my article <em>How Fintechs Can Copy Lovable\'s Viral GTM Strategy</em>. For Nordic Fintech Summit in Helsinki I relaunched the newsletter as Nordic Fintech Highlights, created content for the summit and hosted its Highlights Stage.</p>',
            '/alexandra10.JPG', 'Alexandra Grisanti holding a microphone on stage'),
    chapter('2026', 'Alexandra Studio.',
            '<p>I started the studio to do this properly. For Solvapay we ran builder nights, partner dinners and the <a href="/events/embedded-finance-build-day.html">Embedded Finance Build Day</a>: 26 companies, 44 builders and 15 working prototypes in one day. There were breakfasts with Heijbel Growth and Cardboard too: <a href="/alexandra-studio-track-record.html">eleven gatherings in all</a>.</p>',
            CDN + 'v1788174467/ANS00706_1_keiawi.png', 'Teams working together at the Embedded Finance Build Day in Stockholm', flip=True),
    chapter('Now', 'The room became a podcast.',
            '<p>The best part of every gathering was the conversation, and it ended when people went home. So I moved from in-person events to a video podcast. The same honest conversation can now introduce you to a fintech in another country, and keep working for you after it is recorded.</p>'),
])

beliefs = ''.join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in [
    ('Trust is local.', 'Business is global, but people buy from people they have met, heard and come to know.'),
    ('Attention is scarce.', 'Good attention helps people find their way. I would rather earn it with something useful than grab it with noise.'),
    ('Clarity beats volume.', 'More information is not the same as seeing clearly. Know what you stand for, then say it plainly.'),
    ('Keep the human part.', 'I use AI every day and I keep the thinking for myself. What is original, odd and honest in people is what inspires others.'),
])

body = f'''
<main id="main">
  <div class="ab">
    <section class="ab-hero" aria-labelledby="ab-title">
      <h1 id="ab-title">I help good conversations turn into business.</h1>
      <p>I am Alexandra Grisanti, founder of Alexandra Studio. We don't believe in ads for B2B. We believe in relationships and conversations, and they get results: 1,600 newsletter subscribers, and 14 warm leads from one Build Day with zero ad spend.</p>
      {book}
      <img class="ab-lead-photo" src="{CDN}v1788172083/ANS00201_1_o2lc5h.png" alt="Alexandra Grisanti hosting a fintech event in Stockholm" width="1600" height="900" />
    </section>

    <section class="ab-sec" aria-labelledby="story-title">
      <h2 id="story-title">How I got here.</h2>
{chapters}
    </section>

    <section class="ab-sec" aria-labelledby="beliefs-title">
      <h2 id="beliefs-title">What I believe.</h2>
      <ul class="ab-beliefs">{beliefs}</ul>
    </section>

    <section class="ab-sec" aria-labelledby="channels-title">
      <h2 id="channels-title">My two channels.</h2>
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

    <section class="ab-offer" aria-labelledby="offer-title">
      <h2 id="offer-title">Together we create your content channel.</h2>
      <p>B2B video content, lead generation and meetings, done for you.</p>
      <div class="ab-roles">
        <div><h3>You host</h3><p>You are the host of the video podcast, meeting and interviewing fintechs across Europe.</p></div>
        <div><h3>Alexandra Studio does the rest</h3><p>We book the meetings, build the audience and run the communications.</p></div>
      </div>
      <a class="btn btn-blue" href="{BOOK}" {NEW}>Book a meeting</a>
    </section>

    <section class="ab-sec ab-end ab-hero" aria-labelledby="end-title">
      <h2 id="end-title">Shall we start your channel?</h2>
      {book}
    </section>
  </div>
</main>
'''

title = 'About Alexandra Grisanti | Alexandra Studio'
desc = 'The story of Alexandra Grisanti: from landscape architecture to fintech product design, Stockholm Fintech Week and a done-for-you B2B video podcast.'
ld = {'@context': 'https://schema.org', '@type': 'AboutPage', 'url': sc.SITE + '/about.html', 'name': title,
      'about': {'@id': sc.SITE + '/#alexandra'}}
page = sc.head(title, desc, '/about.html', ld, css=('/about.css',))
page += sc.header('/about.html') + body + sc.tail()
(sc.ROOT / 'about.html').write_text(page, encoding='utf-8')
