"""Render the captured agent message log as a Sniffer-style sequence diagram.

Mirrors the JADE Sniffer Agent view: agent lifelines across the top as labelled
boxes, time flowing downward with row numbers down the left margin, and each
captured message drawn as a coloured horizontal arrow between sender and
receiver lifelines. Colour encodes the performative.

This is generated from the REAL message log of a run, the way the JADE Sniffer
generates its diagram from the live agents - not drawn by hand.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import warnings; warnings.filterwarnings("ignore")
from PIL import Image, ImageDraw, ImageFont
from hclsskm.Model import HCLSSKMModel

# capture a real run
N_ROWS = 40   # show the first N messages (one screenful, like the Sniffer window)
model = HCLSSKMModel(compliance=0.85, seed=7).run()
msgs = model.messages[:N_ROWS]

# lifelines, in the order they first appear (Sniffer orders columns by appearance)
order = []
for m in model.messages:
    for who in (m["from"], m["to"]):
        if who not in order:
            order.append(who)
# keep it to the principal agents as columns; map roles to their agent column
COLMAP = {"LSS Lead":"LeadAgent","Team":"LeadAgent","Engineer":"EngineerAgent","Operator":"OperatorAgent"}
def col_of(name): return COLMAP.get(name, name)
cols = []
for who in order:
    c = col_of(who)
    if c not in cols: cols.append(c)
# ensure a stable, readable column set
preferred = ["OperatorAgent","EngineerAgent","LeadAgent","RepositoryAgent","KnowledgeStoreAgent",
             "AccessLayerAgent","ReasoningJournalAgent","LearningLoopAgent","AuditLoopAgent"]
cols = [c for c in preferred if c in cols] + [c for c in cols if c not in preferred]

# performative colours (Sniffer uses distinct colours per message)
PCOL = {"REQUEST":(40,90,200), "CAPTURE":(0,150,120), "INFORM":(200,120,30),
        "ROUTE":(190,40,40)}

def F(s,b=False): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"%("-Bold" if b else ""),s)
f9,f10,f11b=F(9),F(10),F(11,True)

n=len(cols); left=70; right=30; top=70; row_h=20
W=max(1100, left+right+n*150); H=top+60+len(msgs)*row_h+40
img=Image.new("RGB",(W,H),(245,245,245)); d=ImageDraw.Draw(img)

# toolbar strip (sniffer-like)
d.rectangle([0,0,W,40],fill=(225,225,225)); d.line([0,40,W,40],fill=(160,160,160))
d.text((12,6),"Actions   About",font=f10,fill=(40,40,40))
d.text((W-60,8),"JADE",font=f11b,fill=(180,90,30))

span=(W-left-right)/n
xs=[int(left+span*(i+0.5)) for i in range(n)]
head_y=46; head_h=20
COLBOX={"OperatorAgent":(210,60,60),"EngineerAgent":(210,60,60),"LeadAgent":(210,60,60),
        "RepositoryAgent":(210,60,60),"KnowledgeStoreAgent":(210,60,60),"AccessLayerAgent":(210,60,60),
        "ReasoningJournalAgent":(210,60,60),"LearningLoopAgent":(210,60,60),"AuditLoopAgent":(210,60,60)}
# lifeline header boxes (Sniffer draws red agent boxes)
for x,c in zip(xs,cols):
    label=c.replace("Agent","")
    bw=min(120, span-10)
    d.rectangle([x-bw/2,head_y,x+bw/2,head_y+head_h],fill=(210,70,70),outline=(150,30,30))
    bb=d.textbbox((0,0),label,font=f9)
    d.text((x-(bb[2]-bb[0])/2,head_y+4),label,font=f9,fill=(255,255,255))
    d.line([x,head_y+head_h,x,H-30],fill=(150,150,150),width=1)

# "Other" column on far left like the Sniffer
d.rectangle([8,head_y,58,head_y+head_h],fill=(120,120,120))
d.text((18,head_y+4),"Other",font=f9,fill=(255,255,255))

# messages as arrows
def cx(name): return xs[cols.index(col_of(name))]
y=top+30
for i,m in enumerate(msgs):
    d.text((40,y-6),str(i),font=f9,fill=(90,90,90))   # row number left margin
    x1,x2=cx(m["from"]),cx(m["to"])
    col=PCOL.get(m["performative"],(80,80,80))
    if x1==x2:
        # self/loop message: small loop to the right
        d.line([x1,y,x1+26,y],fill=col,width=2)
        d.line([x1+26,y,x1+26,y+8],fill=col,width=2)
        d.line([x1+26,y+8,x1,y+8],fill=col,width=2)
        d.polygon([(x1,y+8),(x1+7,y+4),(x1+7,y+12)],fill=col)
    else:
        d.line([x1,y,x2,y],fill=col,width=2)
        ad=1 if x2>x1 else -1
        d.polygon([(x2,y),(x2-ad*8,y-4),(x2-ad*8,y+4)],fill=col)
        lbl=f"{m['performative']}:{m['n']} ({m['content'][:22]})"
        mid=(x1+x2)/2; bb=d.textbbox((0,0),lbl,font=f9)
        tx=mid-(bb[2]-bb[0])/2
        d.rectangle([tx-2,y-12,tx+(bb[2]-bb[0])+2,y-1],fill=(245,245,245))
        d.text((tx,y-12),lbl,font=f9,fill=col)
    y+=row_h

img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","sniffer_sequence.png"))
print("sniffer-style sequence diagram rendered from", len(model.messages), "captured messages (showing", len(msgs), "rows)")
