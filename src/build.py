import sys
d=sys.argv[1]
t=open(d+'/template.html').read()
for key,f in [('PH10','ph10'),('PH02','ph02'),('CEI636','cei636'),('CEI653','cei653'),('DOTW','dotw'),('DOTSM','dotsm'),('FAV32','fav32'),('FAV180','fav180'),('MOVE','move'),('SMILE','smile'),('RED','red'),('WHITE','white'),('HERO','hero'),('OAX','oax'),('STORY','story'),('FLOW','flow'),('UCPS','ucps'),('CEI','cei'),('CEC','cec'),('PG','pg'),('PK','pk'),('PC','pc'),('PS','ps'),('VANIM','vanim'),('VFOLLOW','vfollow')]:
    t=t.replace('__%s__'%key,open('%s/%s.b64'%(d,f)).read().strip())
t=t.replace('__STRIPE__','https://buy.stripe.com/5kQ14m5MfenX4rm6540sU00')
# Set these when Guy gives them:
STRIPE_ANY=''   # Stripe payment link where the donor picks the amount
FORM_INBOX=''   # inbox that gets form messages, e.g. name@domain
EMAIL='giant@giantorganization.org'
# Stripe links for the give options. Fill in what Guy makes; empty ones fall back
# to the choose-your-amount link (STRIPE_ANY). Keys: once-25 once-50 once-100
# once-250 once-500 monthly-25 ... monthly-500, monthly-any (monthly, donor picks).
LINKS={}
import json
L={k:v for k,v in LINKS.items() if v.startswith('https://')}
if STRIPE_ANY: L['any']=STRIPE_ANY
t=t.replace('__LINKS__',json.dumps(L))
# Real quotes from members, in their own words. Leave empty until Guy sends them.
QUOTES=[]   # e.g. {'text':'...', 'who':'Name, GiANT member'}
t=t.replace('__QUOTES__',json.dumps(QUOTES).replace('</','<\\/'))
# Social links. Empty string = shows as "coming soon". Remove a key to hide it.
SOCIALS={'instagram':'https://www.instagram.com/giantmindset/','tiktok':'','linkedin':'','x':''}
t=t.replace('__SOCIALS__',json.dumps(SOCIALS))
t=t.replace('__IG__',SOCIALS['instagram'])
YOUTUBE=''  # 11-character YouTube video id for the impact video
t=t.replace('__YOUTUBE__',YOUTUBE)
t=t.replace('__FORMTO__','https://formsubmit.co/ajax/'+FORM_INBOX if FORM_INBOX else '')
t=t.replace('__EMAIL__',EMAIL)
import re
left=re.findall(r'__[A-Z]+__',t)
assert not left, left
open(d+'/index.html','w').write(t)
print(len(t))
