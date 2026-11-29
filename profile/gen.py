import math, random
BG="#0b0f14"; CARD="#0d1319"; TEAL="#00e5c0"; TXT="#c9d1d9"; MUT="#7d8590"
FONT="'Courier New', Consolas, monospace"
def esc(s): return s.replace("&","&amp;").replace("<","&lt;")
def w(name, body, W, H, extra=""):
    open(f"assets/{name}.svg","w").write(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">
<defs><filter id="g" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#05080c"/><stop offset="1" stop-color="#0c1c24"/></linearGradient></defs>
<style>.blink{{animation:b 1s steps(2) infinite}}@keyframes b{{50%{{opacity:0}}}}.pulse{{animation:p 3s ease-in-out infinite}}@keyframes p{{50%{{opacity:.45}}}}
.draw{{stroke-dasharray:1200;stroke-dashoffset:1200;animation:d 3s ease forwards}}@keyframes d{{to{{stroke-dashoffset:0}}}}
.grow{{transform-origin:left;animation:gr 1.6s ease-out}}@keyframes gr{{from{{transform:scaleX(0)}}}}{extra}</style>
{body}</svg>''')

# ---------- BANNER ----------
random.seed(7)
sky=""; x=0
while x<520:
    bw=random.randint(22,48); bh=random.randint(50,150)
    sky+=f'<rect x="{x}" y="{240-bh}" width="{bw}" height="{bh}" fill="#07131a" stroke="{TEAL}" stroke-opacity=".25"/>'
    if random.random()<.6: sky+=f'<polygon points="{x},{240-bh} {x+bw/2},{240-bh-random.randint(25,70)} {x+bw},{240-bh}" fill="#07131a" stroke="{TEAL}" stroke-opacity=".35"/>'
    for _ in range(random.randint(0,3)):
        sky+=f'<rect class="pulse" x="{x+random.randint(4,bw-8)}" y="{240-bh+random.randint(10,bh-12)}" width="4" height="6" fill="{TEAL}" opacity=".8"/>'
    x+=bw+random.randint(0,6)
grid="".join(f'<line x1="{i}" y1="0" x2="{i}" y2="240" stroke="{TEAL}" stroke-opacity=".05"/>' for i in range(0,900,30))
grid+="".join(f'<line x1="0" y1="{i}" x2="900" y2="{i}" stroke="{TEAL}" stroke-opacity=".05"/>' for i in range(0,240,30))
body=f'''<rect width="900" height="240" rx="6" fill="url(#bg)"/>{grid}
<circle cx="250" cy="70" r="90" fill="{TEAL}" opacity=".06"/>{sky}
<rect x="1" y="1" width="898" height="238" rx="6" fill="none" stroke="{TEAL}" stroke-width="1.5"/>
<text x="470" y="95" font-size="46" font-weight="bold" fill="#fff" filter="url(#g)">Maha Aswin</text>
<text x="470" y="140" font-size="46" font-weight="bold" fill="{TEAL}" filter="url(#g)">S B<tspan class="blink" fill="#fff">_</tspan></text>
<text x="472" y="175" font-size="15" fill="{TEAL}">Full Stack · Java · Spring Boot</text>
<text x="472" y="198" font-size="15" fill="{MUT}">AI Builder · Hackathon Finalist · India</text>
<rect x="0" y="0" width="900" height="3" fill="{TEAL}" opacity=".35"><animate attributeName="y" from="0" to="240" dur="4s" repeatCount="indefinite"/></rect>'''
w("banner",body,900,240)

# ---------- OVERVIEW (radar + stack bars) ----------
skills=[("Java",92),("Spring Boot",90),("React",78),("Node.js",80),("DSA",90),("Databases",82)]
cx,cy,R=200,165,95
def pt(i,r):
    a=-math.pi/2+i*2*math.pi/len(skills); return cx+r*math.cos(a), cy+r*math.sin(a)
rings="".join('<polygon points="'+" ".join(f"{pt(i,R*k/4)[0]:.1f},{pt(i,R*k/4)[1]:.1f}" for i in range(6))+f'" fill="none" stroke="{TEAL}" stroke-opacity=".25"/>' for k in range(1,5))
axes="".join(f'<line x1="{cx}" y1="{cy}" x2="{pt(i,R)[0]:.1f}" y2="{pt(i,R)[1]:.1f}" stroke="{TEAL}" stroke-opacity=".25"/>' for i in range(6))
poly=" ".join(f"{pt(i,R*v/100)[0]:.1f},{pt(i,R*v/100)[1]:.1f}" for i,(n,v) in enumerate(skills))
dots="".join(f'<circle cx="{pt(i,R*v/100)[0]:.1f}" cy="{pt(i,R*v/100)[1]:.1f}" r="3.5" fill="{TEAL}" filter="url(#g)"/>' for i,(n,v) in enumerate(skills))
labels=""
for i,(n,v) in enumerate(skills):
    lx,ly=pt(i,R+22); anc="middle" if abs(lx-cx)<5 else ("start" if lx>cx else "end")
    labels+=f'<text x="{lx:.1f}" y="{ly+4:.1f}" font-size="12" fill="{TXT}" text-anchor="{anc}">{esc(n)}</text>'
stack=[("Java",40,"#ff5a3c"),("JavaScript",32,"#f7c948"),("HTML",16,"#4c8dff"),("CSS",12,"#b45cff")]
seg="";xx=0;rows=""
for i,(n,p,c) in enumerate(stack):
    sw=300*p/100; seg+=f'<rect x="{500+xx:.1f}" y="70" width="{sw:.1f}" height="8" fill="{c}"/>'; xx+=sw
    y=118+i*48
    rows+=f'''<circle cx="506" cy="{y-4}" r="5" fill="{c}"/><text x="520" y="{y}" font-size="13" fill="{TXT}">{n}</text>
<text x="800" y="{y}" font-size="13" fill="{TEAL}" text-anchor="end">{p}%</text>
<rect x="500" y="{y+10}" width="300" height="4" rx="2" fill="#1b2630"/><rect class="grow" x="500" y="{y+10}" width="{3*p}" height="4" rx="2" fill="{c}"/>'''
body=f'''<rect width="860" height="330" fill="{BG}"/>
<rect x="10" y="10" width="420" height="310" rx="6" fill="{CARD}" stroke="{TEAL}" stroke-width="1.5"/>
<text x="28" y="38" font-size="13" font-weight="bold" fill="{TEAL}">Skill Radar</text>
{rings}{axes}<polygon points="{poly}" fill="{TEAL}" fill-opacity=".25" stroke="{TEAL}" stroke-width="2" filter="url(#g)"/>{dots}{labels}
<text x="220" y="312" font-size="10" fill="{MUT}" text-anchor="middle">strength by area · self-assessed</text>
<rect x="450" y="10" width="400" height="310" rx="6" fill="{CARD}" stroke="{TEAL}" stroke-width="1.5" transform="translate(-0,0)"/>
<text x="468" y="38" font-size="13" font-weight="bold" fill="{TEAL}" >Main Languages</text>
<g transform="translate(-30,0)">{seg}{rows}</g>
<text x="650" y="312" font-size="10" fill="{MUT}" text-anchor="middle">focus split across projects</text>'''
# fix bars x offset: translate group so bars fit in right card (x 480..780)
w("overview",body,860,330)

# ---------- STATS ----------
items=[("LEETCODE SOLVED","560+"),("MAX RATING","1930"),("CONTESTS","72+"),("SKILLRACK SOLVED","900+")]
cols="";
for i,(l,v) in enumerate(items):
    x=30+i*210
    cols+=f'<text x="{x}" y="38" font-size="11" fill="{MUT}">{l}</text><text x="{x}" y="70" font-size="28" font-weight="bold" fill="{TEAL}" filter="url(#g)">{v}</text>'
    if i: cols+=f'<line x1="{x-20}" y1="20" x2="{x-20}" y2="75" stroke="{TEAL}" stroke-opacity=".3"/>'
w("stats",f'<rect width="860" height="95" fill="{BG}"/><rect x="10" y="5" width="840" height="85" rx="6" fill="{CARD}" stroke="{TEAL}" stroke-width="1.5"/><g transform="translate(0,5)">{cols}</g>',860,95)

# ---------- ACHIEVEMENTS ----------
ach=[("🏁","India Innovates 2026","Final Round"),("🏆","Origin · National","Top 10"),("🏆","CodeSprint 2026","Top 15"),("⚔️","LeetCode","Knight Rank")]
c=""
for i,(e,t,s) in enumerate(ach):
    x=20+i*210
    c+=f'<text x="{x}" y="45" font-size="24">{e}</text><text x="{x+38}" y="38" font-size="12" fill="{TXT}">{esc(t)}</text><text x="{x+38}" y="58" font-size="15" font-weight="bold" fill="{TEAL}">{s}</text>'
w("achievements",f'<rect width="860" height="95" fill="{BG}"/><rect x="10" y="5" width="840" height="85" rx="6" fill="{CARD}" stroke="{TEAL}" stroke-width="1.5"/><g transform="translate(0,12)">{c}</g>',860,95)

# ---------- PROJECT CARDS ----------
projects=[
 ("queueless","QueueLess","Smart Queue & Pickup Platform","COMPLETED","Nov 2026",
  ["Mobile + web ordering & pickup platform:","shop discovery, cart, pickup slots,","real-time order tracking, QR verification."],
  ["Spring Boot","JWT","Security","REST","QR"]),
 ("taskpilot","TaskPilot AI","Multi-Agent Productivity Platform","SHIPPED","Aug 2026",
  ["AI agents automating email, jobs, career,","learning, docs and skill analysis with","structured output + provider fallback."],
  ["Node.js","Gemini","MongoDB","OAuth"]),
 ("packngo","PackNgo","Multi-Vendor Tour Booking","DEPLOYED","Jun 2026",
  ["Travelers explore, compare and book from","verified partners. Partner approval","workflow, RBAC and secure REST APIs."],
  ["Spring Boot","PostgreSQL","React","JWT"]),
 ("quickbite","QuickBite","Full-Stack Food Ordering","INTERNSHIP","Jun 2026",
  ["User/admin modules, food management,","dashboards, order tracking built at","RAMPeX with a Git-based team workflow."],
  ["React","Spring Boot","PostgreSQL","JWT"]),
]
for fn,t,sub,st,dt,lines,tags in projects:
    ls="".join(f'<text x="24" y="{108+i*20}" font-size="12" fill="{TXT}">{esc(l)}</text>' for i,l in enumerate(lines))
    chips="";x=24
    for tg in tags:
        cw=len(tg)*7.4+16
        chips+=f'<rect x="{x:.0f}" y="178" width="{cw:.0f}" height="22" rx="11" fill="none" stroke="{TEAL}" stroke-opacity=".7"/><text x="{x+cw/2:.0f}" y="193" font-size="11" fill="{TEAL}" text-anchor="middle">{esc(tg)}</text>'; x+=cw+8
    body=f'''<rect width="430" height="220" fill="{BG}"/><rect x="5" y="5" width="420" height="210" rx="8" fill="{CARD}" stroke="{TEAL}" stroke-width="1.5"/>
<text x="24" y="42" font-size="20" font-weight="bold" fill="#fff">{esc(t)}</text>
<rect x="{425-24-len(st)*8-16}" y="26" width="{len(st)*8+16}" height="20" rx="4" fill="{TEAL}" fill-opacity=".15" stroke="{TEAL}"/><text x="{425-24-(len(st)*8+16)/2}" y="40" font-size="10" font-weight="bold" fill="{TEAL}" text-anchor="middle">{st}</text>
<text x="24" y="64" font-size="12" fill="{TEAL}">{esc(sub)}</text><text x="24" y="82" font-size="11" fill="{MUT}">{dt}</text>
<line x1="24" y1="92" x2="400" y2="92" stroke="{TEAL}" stroke-opacity=".25"/>{ls}{chips}'''
    w("proj_"+fn,body,430,220)

# ---------- FOOTER ----------
w("footer",f'''<rect width="860" height="130" rx="6" fill="url(#bg)"/><rect x="1" y="1" width="858" height="128" rx="6" fill="none" stroke="{TEAL}" stroke-width="1.5"/>
<text x="430" y="62" font-size="24" font-weight="bold" fill="{TEAL}" text-anchor="middle" filter="url(#g)">Code. Build. Learn. Improve. Repeat.<tspan class="blink" fill="#fff">_</tspan></text>
<text x="430" y="95" font-size="12" fill="{MUT}" text-anchor="middle">Open to internships · collaborations · hackathon teams</text>''',860,130)
