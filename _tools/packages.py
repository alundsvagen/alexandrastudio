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
    id='feature', name='Audience Pilot',
    title='Meet your buyers through your own podcast and newsletter.',
    lead='A 3-month pilot. We do the hard parts, you show up and host.',
    items=['A target list of the buyers you want to meet',
           'Your podcast and newsletter set up',
           'Guest invitations and booking',
           'Two recorded conversations a month, edited and published',
           'Marketing consulting alongside',
           'A follow-up plan for every guest'])

PACKAGES = [FEATURE, PREMIUM]

SINGLE_ITEMS = ['You’re featured on our podcast.', 'We match you with an ICP.', 'Brand work or Design Help.']

# one sentence for FAQs, guides and llms.txt
SUMMARY = ('We offer the Audience Pilot (a 3-month pilot of your own podcast '
           'and newsletter, with marketing consulting), the Premium Package (IRL brand association visibility), and single items such as a feature on our podcast, ICP '
           'matching or brand and design help.')
