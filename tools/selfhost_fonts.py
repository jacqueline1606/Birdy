#!/usr/bin/env python3
"""Lädt die Google-Schriften beim Build herunter und bindet sie lokal ein,
damit die App zur Laufzeit keine Verbindung zu Google Fonts aufbaut (Datenschutz).
Aufruf: selfhost_fonts.py <html-datei> [<html-datei> ...]  (Schriften landen in fonts/ neben der Datei)"""
import os, re, sys, urllib.request
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=60).read()
for html in sys.argv[1:]:
    s = open(html, encoding='utf-8').read()
    m = re.search(r'<link[^>]+href="(https://fonts\.googleapis\.com/css2[^"]+)"[^>]*>', s)
    if not m:
        print('keine Google-Schrift in', html); continue
    css = get(m.group(1).replace('&amp;', '&')).decode()
    d = os.path.join(os.path.dirname(html) or '.', 'fonts'); os.makedirs(d, exist_ok=True)
    for i, u in enumerate(dict.fromkeys(re.findall(r'url\((https://fonts\.gstatic\.com/[^)]+)\)', css))):
        n = f'f{i}.' + u.rsplit('.', 1)[-1]
        open(os.path.join(d, n), 'wb').write(get(u)); css = css.replace(u, n)
    open(os.path.join(d, 'fonts.css'), 'w', encoding='utf-8').write(css)
    s = s.replace(m.group(0), '<link rel="stylesheet" href="fonts/fonts.css">')
    s = re.sub(r'<link[^>]+rel="preconnect"[^>]+fonts\.(googleapis|gstatic)\.com[^>]*>\s*', '', s)
    open(html, 'w', encoding='utf-8').write(s)
    print('Schriften lokal eingebunden:', html, len(os.listdir(d)) - 1, 'Dateien')
