import sys
d=sys.argv[1]
t=open(d+'/template.html').read()
for key,f in [('DOTW','dotw'),('DOTSM','dotsm'),('FAV32','fav32'),('FAV180','fav180'),('MOVE','move'),('SMILE','smile'),('RED','red'),('WHITE','white'),('HERO','hero'),('OAX','oax'),('STORY','story'),('FLOW','flow'),('UCPS','ucps'),('CEI','cei'),('CEC','cec'),('PG','pg'),('PK','pk'),('PC','pc'),('PS','ps'),('VANIM','vanim'),('VFOLLOW','vfollow')]:
    t=t.replace('__%s__'%key,open('%s/%s.b64'%(d,f)).read().strip())
t=t.replace('__STRIPE__','https://buy.stripe.com/5kQ14m5MfenX4rm6540sU00')
# Set these when Guy gives them:
STRIPE_ANY=''   # Stripe payment link where the donor picks the amount
FORM_INBOX=''   # inbox that gets form messages, e.g. name@domain
EMAIL='giant@giantorganization.org'
t=t.replace('__STRIPE_ANY__',STRIPE_ANY or '#')
t=t.replace('__FORMTO__','https://formsubmit.co/ajax/'+FORM_INBOX if FORM_INBOX else '')
t=t.replace('__EMAIL__',EMAIL)
import re
left=re.findall(r'__[A-Z]+__',t)
assert not left, left
open(d+'/index.html','w').write(t)
print(len(t))
