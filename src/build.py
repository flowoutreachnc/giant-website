# Build GiANT site.
#   python3 -I build.py <b64dir>                -> <b64dir>/index.html, one file, images inlined (Claude preview)
#   python3 -I build.py <b64dir> --site <out>   -> <out>/index.html + <out>/assets/* (live site, GitHub Pages)
import sys, re, json, base64, os
d=sys.argv[1]
SITE = sys.argv[3] if len(sys.argv)>3 and sys.argv[2]=='--site' else None
t=open(d+'/template.html').read()
KEYS=[('PH10','ph10'),('PH02','ph02'),('CEI636','cei636'),('CEI653','cei653'),('DOTW','dotw'),('DOTSM','dotsm'),('FAV32','fav32'),('FAV180','fav180'),('MOVE','move'),('SMILE','smile'),('RED','red'),('WHITE','white'),('HERO','hero'),('OAX','oax'),('STORY','story'),('FLOW','flow'),('UCPS','ucps'),('CEI','cei'),('CEC','cec'),('PG','pg'),('PK','pk'),('PC','pc'),('PS','ps'),('VANIM','vanim'),('VFOLLOW','vfollow')]
EXT={'image/jpeg':'jpg','image/png':'png','video/mp4':'mp4'}

# ---- settings (fill in when Guy sends them) ----
STRIPE='https://donate.stripe.com/28E7sKb6zfs18HC7980sU01'
STRIPE_ANY=''   # Stripe payment link where the donor picks the amount
FORM_INBOX=''   # inbox that gets form messages, e.g. name@domain
EMAIL='giant@giantorganization.org'
LINKS={}        # exact-amount Stripe links: once-25 ... once-500, monthly-25 ... monthly-500, monthly-any
QUOTES=[]       # {'text':'...', 'who':'Name, GiANT member'}
SOCIALS={'instagram':'https://www.instagram.com/giantmindset/','tiktok':'https://www.tiktok.com/@giantmindsetorg','linkedin':'https://www.linkedin.com/in/giant-mindset-0a25882b6','x':'https://x.com/GIANTMINDSETORG'}
YOUTUBE=''      # 11-character YouTube id for the impact video
SITE_URL='https://giantorganization.org/'
DESC='GiANT Mindset helps young adults ages 18 to 25 discover and unlock their inner GiANT through workshops, community and service.'

# ---- video or photo ----
if YOUTUBE:
    t=re.sub(r'<!--NOVIDEO-->.*?<!--/NOVIDEO-->\n','',t,flags=re.S)
    t=t.replace('__STORYHREF__','#about').replace('__STORYLABEL__','Watch our story')
else:
    t=re.sub(r'<!--VIDEO-->.*?<!--/VIDEO-->\n','',t,flags=re.S)
    t=t.replace('__STORYHREF__','#projects').replace('__STORYLABEL__','See our work')
t=t.replace('<!--NOVIDEO-->\n','').replace('<!--/NOVIDEO-->\n','').replace('<!--VIDEO-->\n','').replace('<!--/VIDEO-->\n','')

# ---- assets ----
if SITE:
    os.makedirs(SITE+'/assets',exist_ok=True)
    def asset(m):
        mime,key=m.group(1),m.group(2)
        f=dict(KEYS)[key]; name='%s.%s'%(f,EXT[mime])
        open('%s/assets/%s'%(SITE,name),'wb').write(base64.b64decode(open('%s/%s.b64'%(d,f)).read().strip()))
        return 'assets/'+name
    t=re.sub(r'data:(image/jpeg|image/png|video/mp4);base64,__([A-Z0-9]+)__',asset,t)
    # real page head for browsers and link previews
    og='assets/ph10.jpg'
    head=('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
          '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
          '<meta name="theme-color" content="#000000">\n'
          '<meta name="description" content="%s">\n'
          '<link rel="canonical" href="%s">\n'
          '<meta property="og:type" content="website">\n<meta property="og:site_name" content="GiANT Mindset">\n'
          '<meta property="og:title" content="GiANT Mindset | Think bigger.">\n<meta property="og:description" content="%s">\n'
          '<meta property="og:url" content="%s">\n<meta property="og:image" content="%s%s">\n'
          '<meta property="og:image:alt" content="The GiANT team standing together on campus">\n'
          '<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:site" content="@GIANTMINDSETORG">\n'
          '<meta name="twitter:title" content="GiANT Mindset | Think bigger.">\n<meta name="twitter:description" content="%s">\n'
          '<meta name="twitter:image" content="%s%s">\n') % (DESC,SITE_URL,DESC,SITE_URL,SITE_URL,og,DESC,SITE_URL,og)
    t=re.sub(r'<meta name="claude:[^>]*>\n','',t)
    t=head+t
    t=t.replace('<style>','</head>\n<body>\n<style>',1) if '<body' not in t else t
    t=t.replace('<style>\n/* Layout','<style>\n/* Layout',1)
    t=t.rstrip()+'\n</body>\n</html>\n'
    # move <style> into head
    s0=t.index('</head>\n<body>\n<style>'); s1=t.index('</style>',s0)+len('</style>')
    style=t[s0+len('</head>\n<body>\n'):s1]
    t=t[:s0]+style+'\n</head>\n<body>'+t[s1:]
    # lazy-load and no early download of hidden or below-the-fold video
    t=t.replace('preload="auto" aria-label="GiANT Mindset moving logo"','preload="metadata" aria-label="GiANT Mindset moving logo"')
else:
    for key,f in KEYS:
        if '__%s__'%key in t:
            t=t.replace('__%s__'%key,open('%s/%s.b64'%(d,f)).read().strip())

t=t.replace('__STRIPE__',STRIPE)
L={k:v for k,v in LINKS.items() if v.startswith('https://')}
if STRIPE_ANY: L['any']=STRIPE_ANY
t=t.replace('__LINKS__',json.dumps(L))
t=t.replace('__QUOTES__',json.dumps(QUOTES).replace('</','<\\/'))
t=t.replace('__SOCIALS__',json.dumps(SOCIALS))
t=t.replace('__IG__',SOCIALS['instagram'])
t=t.replace('__YOUTUBE__',YOUTUBE)
t=t.replace('__FORMTO__','https://formsubmit.co/ajax/'+FORM_INBOX if FORM_INBOX else '')
t=t.replace('__EMAIL__',EMAIL)
left=re.findall(r'__[A-Z0-9]+__',t)
assert not left, left
out=(SITE or d)+'/index.html'
open(out,'w').write(t)
print(out,len(t))
