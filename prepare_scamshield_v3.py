"""Build a deadline-oriented 1,200-row pilot using original Adaption train.csv,
existing pilot train/test files, and authored template families. Requires
scikit-learn. Does not certify semantic labels or real-world performance.
Run: python prepare_scamshield_v3.py /path/to/folder
Requires prepare_scamshield.py in the same directory as this script.
"""
import csv, json, random, re, sys
from collections import Counter
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import prepare_scamshield as prev

ROOT=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
prev.ROOT=ROOT
RNG=random.Random(437)
PREFIX=prev.PREFIX

# Replace actionable contact strings with synthetic placeholders. Not a full PII audit.
URL=re.compile(r'(?i)\b(?:https?://|www\.)[^\s<>"\'\]})]+|\b(?:[a-z0-9][a-z0-9-]*\.)+(?:com|in|org|net|co|xyz|info|online|site|top|app|link|gov|edu)(?:\.[a-z]{2})?(?:/[^\s<>"\'\]})]*)?(?![\w@])')
ADDRESS=re.compile(r'(?i)\b[a-z0-9._%+-]+@[a-z0-9.-]+(?:\.[a-z]{2,})?\b')
PHONE=re.compile(r'(?<!\w)(?:\+91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}(?!\w)')
LONGID=re.compile(r'(?<![\w.])\d{12,18}(?![\w.])')
def sanitize(s):
    s=ADDRESS.sub('[contact ID]',s)
    def url(m):
        x=m[0].rstrip('.,;:!?'); tail=m[0][len(x):]
        host=re.sub(r'^https?://','',x,flags=re.I).split('/')[0].split('?')[0].lower()
        host=re.sub(r'[^a-z0-9-]+','-',host).strip('-')[:50] or 'site'
        return 'https://'+host+'.example'+tail
    s=URL.sub(url,s)
    s=PHONE.sub('[phone number]',s)
    return LONGID.sub('[reference number]',s)
def clean(m,o):
    m=sanitize(m.strip()); o=dict(o)
    o['red_flags']=[sanitize(s) for s in o['red_flags']]
    o['recommended_action']=sanitize(o['recommended_action'])
    return m,o

def read_pilot(name):
    with (ROOT/name).open(encoding='utf-8-sig',newline='') as f:
        for i,row in enumerate(csv.DictReader(f),1):
            m,o=clean(row['prompt'].split('\n\nMessage:\n',1)[-1],json.loads(row['completion']))
            yield m,o,f'{name}:{i}'

def output(risk,flag='',action=''):
    return {'risk_level':risk,'scam_type':'NO_SCAM_DETECTED' if risk=='LOW' else 'UNVERIFIED','red_flags':[flag] if flag else [],'recommended_action':action or 'No clear scam indicators in this text. If unexpected, verify through your usual official channel.'}

# Each row describes a plausible service, its regular channel and a relevant document.
DOMAINS=[
('bank account','banking app','monthly statement'),('credit card','card issuer app','billing statement'),('mutual fund','investment account','transaction statement'),('insurance policy','insurer portal','renewal receipt'),('electricity account','utility portal','bill'),('water connection','municipal portal','payment receipt'),('broadband plan','provider app','service invoice'),('mobile plan','telecom app','recharge receipt'),('rail ticket','booking account','reservation confirmation'),('flight booking','airline app','itinerary'),('hotel reservation','hotel booking account','reservation receipt'),('bus pass','transport account','pass renewal receipt'),('online order','shopping app','order invoice'),('courier pickup','courier tracking account','pickup acknowledgement'),('food order','restaurant app','order receipt'),('clinic appointment','patient portal','appointment confirmation'),('lab appointment','lab account','booking receipt'),('college admission','college portal','application acknowledgement'),('school fees','school parent portal','fee receipt'),('exam registration','exam authority portal','registration confirmation'),('library membership','library account','membership receipt'),('gym membership','member app','renewal receipt'),('job application','employer careers portal','application acknowledgement'),('workplace training','employee portal','completion certificate'),('tax filing','tax portal','filing acknowledgement'),('pension account','pension portal','benefit statement'),('housing maintenance','resident portal','maintenance bill'),('vehicle service','service centre account','service receipt'),('parking permit','municipal parking portal','permit receipt'),('scholarship application','scholarship portal','application status'),('loan application','lender portal','application acknowledgement'),('subscription','subscriber account','subscription receipt'),('event booking','ticketing account','booking confirmation'),('professional membership','member portal','membership statement'),('repair request','repair service account','service acknowledgement'),('savings deposit','bank app','deposit receipt')]
# Template families are deliberately shared across domains; counts do not equal independent scenarios.
LOW=[
('en', 'Your {doc} for the {service} is available in your existing {channel}. No reply is needed.'),
('en', 'We received your request regarding the {service}. Track the status using the {channel} you already use.'),
('en', 'The {service} support ticket you opened yesterday has been resolved. Review it in your {channel} if needed.'),
('en', 'This is a routine notice for your {service}: no changes to your payment instructions. Your {doc} is on file.'),
('en', 'As requested, your {service} contact preferences were updated. If you did not request this, open your {channel} directly.'),
('en', 'For your records: the {doc} can be downloaded after signing in normally. We will never ask for your OTP or PIN over a message.'),
('hinglish', 'Aapka {doc} ready hai. Apne existing {channel} mein check karein, message ka reply zaroori nahi hai.'),
('hinglish', 'Aapne jo {service} request raise ki thi woh close ho gayi hai. Details usual {channel} mein milengi.'),
('hi', 'आपके {service} का विवरण आपके मौजूदा {channel} में उपलब्ध है। इस संदेश का जवाब देना आवश्यक नहीं है।'),
('hi', 'आपकी {service} संबंधी शिकायत बंद कर दी गई है। जरूरत हो तो अपने नियमित {channel} में स्थिति देखें।'),
('kn-mix', 'Nimma {doc} ready ide. Usual {channel} alli check maadi; OTP share madabedi.'),
('kn-mix', 'Nimma {service} request complete aagide. Details regular {channel} alli nodi.')]
MED=[
('en','Hello, I am the new contact for your {service}. Please let me know when you can talk.','Unverified claim of a new contact'),
('en','We have a document relating to your {service}. Can you confirm whether you requested a copy?','Unexpected document contact; sender not established'),
('en','There is a possible correction to your {doc}. Our team will share details after you respond.','Unverified claim of a correction'),
('en','Your {service} enquiry has been assigned to me. I can explain the next steps if you are available.','Unverified representative'),
('en','The process for your {service} is changing next month. Contact this chat for more details.','Unconfirmed change; unfamiliar contact channel'),
('en','A support request for your {service} was forwarded to us. Did you open it?','Unexpected support request'),
('hinglish','Hi, main aapka {service} handle kar raha hoon. Aap free ho toh baat kar lete hain.','Sender claims to handle the service but provides no verification'),
('hinglish','Aapke {doc} mein update hai bol rahe hain. Details abhi nahi mili, aap confirm kar sakte ho?','Unconfirmed document update'),
('hi','नमस्ते, मैं आपके {service} से जुड़े मामले के बारे में बात करना चाहता हूँ। कृपया अपना सुविधाजनक समय बताएं।','Unverified service-related contact'),
('hi','आपके {doc} में बदलाव होने की सूचना मिली है। अभी आधिकारिक पुष्टि नहीं हुई है।','Unconfirmed document change'),
('kn-mix','Namaskara, nimma {service} bagge maatadbeku. Naanu new contact, nimge yavaga time ide?','Unverified new contact'),
('kn-mix','Nimma {doc} update ide anta message bandide. Official confirmation innu illa.','Unconfirmed document update')]

def templates():
    rows=[]
    for i,(service,channel,doc) in enumerate(DOMAINS):
        for j,(lang,t) in enumerate(LOW):
            m=t.format(service=service,channel=channel,doc=doc)
            rows.append((m,output('LOW'),f'low-template-{j}-domain-{i}-{lang}'))
        for j,(lang,t,flag) in enumerate(MED):
            m=t.format(service=service,channel=channel,doc=doc)
            rows.append((m,output('MEDIUM',flag,f'Confirm through the {channel} you already use before replying or sharing information.'),f'medium-template-{j}-domain-{i}-{lang}'))
    return rows

# Freeze the held-out pilot membership. No test records used as training sources.
test=list(read_pilot('test_pilot_v2.csv'))
pilot=list(read_pilot('train_pilot_v2.csv'))
raw,_=prev.load('train')
original=[]
for p,o,i in raw:
    m=prev.message(p)
    if not m or len(m)>2200 or o['risk_level']!='HIGH':continue
    # Screen obvious references to information outside the supplied message.
    if any(re.search(r'\b(?:noted by (?:the )?user|according to (?:the )?user|in the (?:user|scenario) description|provided context)\b',s,re.I) for s in o['red_flags']):continue
    m,o=clean(m,o)
    original.append((m,o,f'original-train:{i}'))
allrows=pilot+original+templates()+test
X=TfidfVectorizer(analyzer='char',ngram_range=(3,5)).fit_transform([prev.screen_text(x[0]) for x in allrows])
S=cosine_similarity(X)
n=len(allrows)-len(test)
chosen=[]; seen={prev.norm(x[0]) for x in test}

def take(i, within=True):
    key=prev.norm(allrows[i][0])
    if key in seen or S[i,n:].max()>=.78:return False
    if within and chosen and S[i,chosen].max()>=.82:return False
    chosen.append(i);seen.add(key);return True

def count(risk):return sum(allrows[i][1]['risk_level']==risk for i in chosen)
# Retain diverse pilot controls; high-risk pool drawn exclusively from original train.
for i in range(len(pilot)):
    if allrows[i][1]['risk_level']!='HIGH':take(i)
# Round-robin category sampling rather than letting phishing dominate.
groups={}
for i in range(len(pilot)+len(original)):
    o=allrows[i][1]
    if o['risk_level']=='HIGH':groups.setdefault(o['scam_type'],[]).append(i)
for pool in groups.values():RNG.shuffle(pool)
while count('HIGH')<600 and any(groups.values()):
    for cat,pool in sorted(groups.items()):
        while pool:
            if take(pool.pop()):break
        if count('HIGH')>=600:break
# Balance languages and families through shuffled round-robin pools.
for risk,target in [('LOW',360),('MEDIUM',240)]:
    byfamily={}
    for i in range(len(pilot)+len(original),n):
        if allrows[i][1]['risk_level']!=risk:continue
        family=allrows[i][2].split('-domain-')[0]
        byfamily.setdefault(family,[]).append(i)
    for pool in byfamily.values():RNG.shuffle(pool)
    # Templates are intentionally repeated at family level, so only exact and cross-test filtering applies.
    while count(risk)<target and any(byfamily.values()):
        for family,pool in sorted(byfamily.items()):
            while pool:
                if take(pool.pop(),within=False):break
            if count(risk)>=target:break
train=[allrows[i] for i in chosen]
RNG.shuffle(train)
assert Counter(x[1]['risk_level'] for x in train)=={'HIGH':600,'LOW':360,'MEDIUM':240},Counter(x[1]['risk_level'] for x in train)
assert len({prev.norm(x[0]) for x in test})==len(test)
prev.pack(train,ROOT/'train_v3.csv',True);prev.pack(test,ROOT/'test_v3.csv',True)
def summary(rows):return {'rows':len(rows),'risk_distribution':dict(Counter(x[1]['risk_level'] for x in rows)),'category_distribution':dict(Counter(x[1]['scam_type'] for x in rows)),'template_rows':sum('-template-' in x[2] for x in rows)}
report={'train':summary(train),'test':summary(test),'max_cross_split_char_tfidf_cosine':float(S[chosen,n:].max()),'test_membership':'same 90 pilot examples, with contact-string sanitization','limits':['Template expansion introduces correlations and does not equal independently authored examples.','Original scam labels and red flags are not exhaustively reviewed.','Language coverage is uneven and not independently rated.','Contact masking is heuristic, not a comprehensive PII audit.','Lexical similarity screening is not proof of semantic independence.','Synthetic held-out evaluation does not establish real-world accuracy.','Some categories, especially delivery fraud, remain scarce.'],'train_sources':[x[2] for x in train]}
(ROOT/'dataset_audit_v3.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='train_sources'},indent=2))
