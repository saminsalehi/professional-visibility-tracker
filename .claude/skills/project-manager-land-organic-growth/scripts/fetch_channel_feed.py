#!/usr/bin/env python3
"""List Project Manager Land videos (id, date, title, description) from the public YouTube RSS feed.
Usage: python3 -I fetch_channel_feed.py [--new-only LEDGER.md] [--json]
The feed holds the 15 most recent uploads. Needs no API key or vidIQ credits."""
import sys, json, re, urllib.request, xml.etree.ElementTree as ET
CH = "UCYvrKyS3qh8A0xY3yD5rUVA"
URL = f"https://www.youtube.com/feeds/videos.xml?channel_id={CH}"
ns = {'a': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015', 'media': 'http://search.yahoo.com/mrss/'}
root = ET.fromstring(urllib.request.urlopen(URL, timeout=30).read())
items = []
for e in root.findall('a:entry', ns):
    items.append({'id': e.find('yt:videoId', ns).text, 'published': e.find('a:published', ns).text[:10],
                  'title': e.find('a:title', ns).text,
                  'is_short': '/shorts/' in (e.find('a:link', ns).get('href') or ''),
                  'description': e.find('media:group', ns).find('media:description', ns).text or ''})
if '--new-only' in sys.argv:
    ledger = open(sys.argv[sys.argv.index('--new-only') + 1]).read()
    items = [i for i in items if i['id'] not in ledger]
items.sort(key=lambda i: i['published'])
if '--json' in sys.argv:
    print(json.dumps(items, indent=2))
else:
    for i in items:
        print(f"=== {i['id']} {i['published']} {'SHORT' if i['is_short'] else 'LONG'} | {i['title']}\n{i['description']}\n")
