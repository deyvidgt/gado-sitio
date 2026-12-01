import urllib.request
import urllib.parse
import re

data = urllib.parse.urlencode({'q': 'FieldData pecuaria gestao rural'}).encode('utf-8')
req = urllib.request.Request('https://lite.duckduckgo.com/lite/', data=data, headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req).read().decode('utf-8')
for m in re.finditer(r'class=\"result-link\" href=\"([^\"]+)\"[^>]*>(.*?)</a>', html):
    print(m.group(1), "-->", m.group(2))
