#!/usr/bin/env python3
"""Turn retired pages into redirect stubs. Run after build_site.py.

The site was simplified in December 2026 to two offers. Old pages point to the
closest of the five core pages, so links and search results keep working.
Their old content is in git history.
"""
import html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://alexandrastudio.se'
OPN = 'https://theoperatornetwork.se'
GTM, TL, AB, CT = '/nordic-gtm-sprint.html', '/thought-leadership.html', '/about.html', '/contact.html'
MAP = {
    # go-to-market
    'fintech-go-to-market.html': GTM, 'nordic-fintech-partner-led-go-to-market.html': GTM,
    'selling-to-nordic-banks.html': GTM, 'roi.html': GTM, 'fintech-conferences-2027.html': GTM,
    'fintech-hackathon-stockholm.html': GTM, 'co-marketing-vs-partner-led-growth-fintech.html': GTM,
    # thought leadership
    'b2bleadership.html': TL, 'reach-senior-fintech-buyers-without-paid-ads.html': TL,
    'executive-roundtables-b2b-pipeline.html': TL, 'fintech-marketing-trends.html': TL,
    'insights.html': TL, 'whatis.html': TL,
    # studio
    'mission.html': AB, 'who-is-alexandra-grisanti.html': AB, 'alexandra-studio-track-record.html': AB,
    'how-alexandra-studio-works.html': AB, 'how-to.html': AB, 'agenticmarketing.html': AB,
    'claudesystem.html': AB, 'fintech-marketing-agencies.html': AB,
    # moved to The Operator Network
    'newsletter.html': OPN + '/', 'insider-events.html': OPN + '/events.html',
    'fintech-list.html': OPN + '/trending.html',
}
for f in (ROOT / 'events').glob('*.html'):
    MAP[f'events/{f.name}'] = OPN + '/events.html'

def stub(target):
    url = target if target.startswith('http') else SITE + target
    moved = 'The Operator Network' if target.startswith(OPN) else 'Alexandra Studio'
    u = html.escape(url)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>This page has moved | {moved}</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{u}">
<meta http-equiv="refresh" content="0; url={u}">
<script>location.replace("{u}");</script>
<style>body{{font-family:system-ui,sans-serif;max-width:40rem;margin:4rem auto;padding:0 1.5rem;color:#000;line-height:1.6}}a{{color:#000}}</style>
</head>
<body>
<h1>This page has moved.</h1>
<p>It now lives at <a href="{u}">{u}</a>.</p>
</body>
</html>
'''

if __name__ == '__main__':
    for name, target in MAP.items():
        (ROOT / name).write_text(stub(target))
    print(len(MAP), 'redirects written')
