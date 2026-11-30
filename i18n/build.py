# Baut die Übersetzungstabellen in index.html ein: python3 i18n/build.py
import sys,json,re,os
here=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,here)
import en
p=os.path.join(here,'..','index.html');s=open(p).read()
ex={k.replace('&amp;','&'):v for k,v in en.EXACT.items()}
ph=dict(en.PHRASE)
for k,v in ex.items():
    if '#' in k or '@' in k or len(k)<4 or len(k)>60 or k in ph: continue
    ph[k]=v
js='/*I18N-BEGIN*/Object.assign(I18N,'+json.dumps(ex,ensure_ascii=False)+');Object.assign(I18P,'+json.dumps(ph,ensure_ascii=False)+');/*I18N-END*/'
s=re.sub(r'/\*I18N-BEGIN\*/.*?/\*I18N-END\*/',lambda m:js,s,flags=re.S)
open(p,'w').write(s);print(len(ex),len(ph))
