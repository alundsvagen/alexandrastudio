"""Alexandra Studio packages: the one place they are described. Every page
generator reads from here (build_gtm, build_howto, build_events, build_guides)."""

PACKAGES_URL = '/fintech-go-to-market.html#packages'

PREMIUM = dict(
    id='premium', name='Premium Package', title='IRL Brand Association Visibility',
    lead='',
    items=['Special invites to exclusive network events',
           'VC magazine feature',
           'Three hosted podcasts with stars in your industry per month',
           'Hosting parties with other brands, plus a waitlist',
           'Team photoshoots and process documentation'])

FEATURE = dict(
    id='feature', name='Feature Package',
    title='Get hands-on help to start your own Newsletter, Podcast and Grow your Audience.',
    lead='We do the hard parts, you show up and be the host.', items=[])

PACKAGES = [PREMIUM, FEATURE]

SINGLE_ITEMS = ['You’re featured on our podcast.', 'We match you with an ICP.', 'Brand work or Design Help.']

# one sentence for FAQs, guides and llms.txt
SUMMARY = ('We offer the Premium Package (IRL brand association visibility), the Feature Package (hands-on help '
           'to start your own newsletter and podcast), and single items such as a feature on our podcast, ICP '
           'matching or brand and design help.')
