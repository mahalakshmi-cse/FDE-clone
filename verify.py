import re, os
html = open('fde-clone/index.html', encoding='utf-8').read()
missing = []
for m in re.findall(r'(?:src|href)="([^"]+)"', html):
    if m.startswith(('http', '#', 'tel:', 'mailto:', '//')) or ' ' in m or ',' in m:
        continue
    p = m.split('?')[0]
    if p and not os.path.exists(os.path.join('fde-clone', p)):
        missing.append(p)
print('missing:', missing if missing else 'NONE')
