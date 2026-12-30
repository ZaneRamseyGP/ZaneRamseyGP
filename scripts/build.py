"""Draw linked editorial illustrations for the profile."""
from pathlib import Path
from html import escape
from math import pi, cos, sin
import re
import json

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"assets/studio"
GITHUB="https://github.com/"
ME=GITHUB+"ZaneRamseyGP/"
WEB="https://greaterpurposeweb.com/"
X="https://x.com/ZaneRamseyGP"
PAPER="#fff0d7"
BLUE="#083ed1"
RED="#ef361c"
MINT="#84d1b6"
GOLD="#ffdb22"
PINK="#d3b9ea"
BLACK="#202025"
TANGERINE="#ff874c"
MARK="M0 0H46L17 31H42L31 41H0V32L24 10H0ZM52 0H70Q86 0 86 14Q86 24 75 28L89 41H73L54 22H68Q75 22 75 16Q75 10 68 10H42ZM50 24L61 35V41H39Z"
LIGHT=("#181821","#0035ac","#9d2612","#343d48")
DARK=("#fff8e8","#9ecaff","#ffab81","#d3e4ec")
def rect(x,y,w,h,color,r=0,other=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}" {other}/>'


def path(d,color,w=3,fill="none",other=""):
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}" {other}/>'


def dot(x,y,r,color,extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" {extra}/>'


DEFS="""
<clipPath id="ball"><circle r="118"/></clipPath>
<linearGradient id="rim" x1="0" x2=".78" y2="1">
 <stop stop-color="white"/><stop offset=".34" stop-color="white" stop-opacity=".42"/>
 <stop offset=".55" stop-color="#383255" stop-opacity=".35"/>
 <stop offset=".78" stop-color="white" stop-opacity=".9"/>
 <stop offset="1" stop-color="#fff" stop-opacity=".22"/>
</linearGradient>
<linearGradient id="shine" x2=".6" y2="1">
 <stop stop-color="#fff" stop-opacity=".72"/><stop offset=".11" stop-color="#fff" stop-opacity=".04"/>
 <stop offset=".81" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".36"/>
</linearGradient>
<radialGradient id="lens" cx=".43" cy=".41" r=".62">
 <stop stop-color="#fff" stop-opacity=".38"/><stop offset=".68" stop-color="#fff" stop-opacity=".17"/>
 <stop offset=".81" stop-color="#1c1b35" stop-opacity=".2"/><stop offset=".91" stop-color="#fff" stop-opacity=".28"/>
 <stop offset="1" stop-color="white" stop-opacity=".95"/>
</radialGradient>
<pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">
 <path d="M2 2h5v5H2ZM10 10h5v5h-5Z" fill="#171724"/>
</pattern>
<filter id="blurry" x="-20%" y="-35%" width="140%" height="170%" color-interpolation-filters="sRGB">
 <feGaussianBlur stdDeviation="22"/>
</filter>
<filter id="soft"><feGaussianBlur stdDeviation="7"/></filter>
<filter id="noise" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency=".77" numOctaves="3" stitchTiles="stitch"/>
 <feColorMatrix type="saturate" values="0"/>
</filter>
<pattern id="grain" width="139" height="139" patternUnits="userSpaceOnUse">
 <rect width="139" height="139" filter="url(#noise)"/>
</pattern>
"""
CSS="""<style>
@media(prefers-reduced-motion:no-preference){
 .specular{animation:light 9s ease-in-out infinite alternate}
 .track{animation:track 12s linear infinite}
 .float{animation:dial 10s ease-in-out infinite alternate}
 @keyframes light{0%,10%{transform:translateX(-12px);opacity:.52}80%,100%{transform:translateX(13px);opacity:.98}}
 @keyframes track{to{stroke-dashoffset:-176}}
 @keyframes dial{from{transform:rotate(-6deg)}to{transform:rotate(9deg)}}
}
</style>"""


def emblem(i,ink):
    if i in (0,7):
        return f'<path d="{MARK}" transform="translate(-65 -31) scale(1.47)" fill="{ink}"/>'
    if i==1:
        return path("M-55 -43H55V43H-55ZM-12 -43V43M-12 0H55",ink,9)
    if i==2:
        return ''.join(path(f"M-50 {y}H50",ink,7)+dot(x,y,11,PAPER,f'stroke="{ink}" stroke-width="6"') for x,y in [(16,-38),(-23,0),(1,38)])
    if i==3:
        return path("M-65 3H-32L-14 -38L8 42L30 -10L41 3H65",ink,9,other='stroke-linejoin="round"')
    if i==4:
        return path("M-42 -33L0 44L42 -33Z",ink,6)+''.join(dot(x,y,16,ink) for x,y in [(-42,-33),(0,44),(42,-33)])
    if i==5:
        return path("M-23 -48H23M-12 -48V-8L-48 49H48L12 -8V-48M-26 19H26",ink,8)
    return path("M-43 -47V47M-43 -8Q36 6 36 -36",ink,7)+''.join(dot(x,y,14,ink) for x,y in [(-43,-40),(-43,43),(36,-37)])


def optic(i,x,y,r):
    s=f'<g transform="translate({x} {y}) scale({r/120})">'
    s+='<g class="float">'+''.join(path(f"M0 -135V{-151 if j%6==0 else -142}",BLACK,2 if j%6==0 else 1,other=f'transform="rotate({j*5})"') for j in range(0,72,2))+'</g>'
    s+=dot(0,8,118,"#131328",'opacity=".30" filter="url(#soft)"')
    s+=dot(0,0,118,PAPER,'opacity=".5"')
    s+=dot(0,0,119,"url(#lens)",'stroke="url(#rim)" stroke-width="4"')
    s+=dot(0,0,108,"#fffcf0",'opacity=".32"')
    s+='<g class="specular">'+path("M-103 -30A105 105 0 0 1 24 -106M33 104A109 109 0 0 0 107 12","white",4)+'</g>'
    s+=emblem(i,BLACK)+'</g>'
    return s


SITE="https://zaneramseygp.github.io/ZaneRamseyGP/"
PATCHES=[
    ("128 / 128","Omarchy MLX","Merged","After a restart, would the AI keep writing the same answer? I fixed how it saves its place. All 128 tests matched the uninterrupted run.","joshuaswarren/omarchy-mlx/pull/3116"),
    ("722 → 350","go-yaml","Proposed","Changing how the reader held 40,000 records cut peak memory use from 722 to 350 MiB. The output stayed identical.","yaml/go-yaml/pull/551"),
    ("180 → 0","Waybar","Proposed","A hidden window changed its title 180 times. My patch skipped all 180 updates and kept every one when the window was in view.","Alexays/Waybar/pull/5568"),
]
PROJECTS=[
    ("Omarchy Settings","Try a new look without changing your whole desktop. I built a preview that stays inside the app until you choose to apply it.","omarchy-settings"),
    ("Control Center","I wanted a sheet of paper that moved like liquid. Close the panel halfway through opening it and it changes direction right there.","omarchy-control-center"),
    ("System Health","A missing reading is different from zero. My desktop monitor leaves a gap in the graph when a sensor has nothing to report.","omarchy-health"),
]
BIO="I build tools for Linux and work on ways to run AI on your own computer."
QUESTION="What does a fix cost?"
RESEARCH="If an AI tool takes five tries to fix a bug, I count all five. I’m exploring whether a clearer error message can help it get the next edit right."
VALUES="A faster program is only useful if you can still trust the answer. Here’s how I checked three changes I sent to other open-source projects."
SIGNOFF="I’m a follower of Jesus and a husband. Through Greater Purpose Web, I build websites for churches, nonprofits and community organizations."
SHORT={
 "joshuaswarren/omarchy-mlx/pull/3100":"Kept the start of a conversation intact during replay.",
 "joshuaswarren/omarchy-mlx/pull/3098":"Included the memory needed to read a prompt on Apple Silicon.",
 "omacom/omarchy/pull/25676":"Told users when Wi-Fi timed out instead of blaming the password.",
 "ZaneRamseyGP/omarchy-control-center/commit/06de61c7d0567f6795579533c121b4508e47be07":"Kept the microphone controls in sync with live changes.",
 "ZaneRamseyGP/omarchy-settings/commit/1a7af72b7fb58e49b412bcdaff29d650e469ce11":"Updated the Settings guide with timed captions and narration."
}
MOVEMENT="""<style>
@media(prefers-reduced-motion:no-preference){
 .thread{animation:thread 15s linear infinite}
 @keyframes thread{to{stroke-dashoffset:-720}}
 .reveal{animation:unfold 8s ease-in-out infinite;transform-origin:top right;transform-box:fill-box}
 @keyframes unfold{0%,55%,100%{transform:scale(1)}76%{transform:scale(.72,.22)}}
 .beam{animation:sweep 7s ease-in-out infinite alternate}
 @keyframes sweep{to{transform:translateX(309px)}}
}
</style>"""


def measure(s):
    # Approximate Arial glyph advances in ems, with space for fallback renderers.
    return sum(.29 if c in " .,:;'’ijl!|" else .36 if c in "frt()/" else .85 if c in "MWmw@%" else .68 if c.isupper() else .55 for c in s)


def wrap(s,limit):
    lines=[]
    for token in s.split():
        if lines and measure(lines[-1]+' '+token)<=limit:
            lines[-1]+=' '+token
        else:
            lines.append(token)
    return lines


def text(x,y,s,size,color,weight=400,spacing=0,other=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-family="Arial,Helvetica,sans-serif" '
            f'letter-spacing="{spacing}" font-weight="{weight}" fill="{color}" {other}>{escape(s)}</text>')


def frosted(x,y,w,h,r,dark,opacity=.87):
    tone="#0d1626" if dark else "#fffaf0"
    return (rect(x,y+7,w,h,"#000526",r,'opacity=".19" filter="url(#soft)"')+
            rect(x,y,w,h,tone,r,f'opacity="{opacity}" stroke="url(#rim)" stroke-width="4"')+
            rect(x+3,y+3,w-6,h-6,"url(#shine)",r-3,'opacity=".46" stroke="white" stroke-opacity=".52" stroke-width="2"'))


class Story:
    def __init__(self,phone,dark,live,activity):
        self.phone,self.dark,self.live=phone,dark,live
        self.w=720 if phone else 1100
        self.margin=54 if phone else 82
        self.width=self.w-2*self.margin
        self.ink,self.blue,self.red,self.muted=DARK if dark else LIGHT
        self.paper="#151820" if dark else "#fff4df"
        self.size=33 if phone else 28
        self.y=0
        self.fg=[]
        self.bg=[]
        self.activity=activity
        self.nodes=[]
        self.left=self.margin

    def add(self,svg):
        self.fg.append(svg)

    def heading(self,title,x,y,w,size=61):
        n=min(size,w/max(1,(measure(title)*1.07-.047*len(title))))
        self.add(text(x,y,title,round(n,2),self.ink,750,round(-n*.049,2)))

    def label(self,s,x,y):
        self.add(text(x,y,s.upper(),23 if self.phone else 19,self.red,700,2))

    def prose(self,s,x,y,w):
        for line in wrap(s,w/self.size*.97):
            self.add(text(x,y,line,self.size,self.ink))
            y+=round(self.size*1.31)
        return y

    def control(self,x,y,w,label,action,primary=False,h=None,ident=""):
        h=h or (80 if self.phone else 65)
        size=28 if self.phone else 23
        fill=self.ink if primary else self.paper
        ink=self.paper if primary else self.ink
        size=min(size,(w-24)/(measure(label)*1.07))
        body=rect(x,y,w,h,fill,h/2,f'stroke="{self.ink}" stroke-width="2"')+text(x+w/2,y+h/2+size*.34,label,round(size,1),ink,650,-.4,'text-anchor="middle"')
        if ident:
            body=f'<g data-label="{ident}">{body}</g>'
        self.add(self.hit(body,action,label))

    def hit(self,art,action,label):
        if not self.live:
            return art
        attrs=f'class="hit" aria-label="{escape(label)}" tabindex="0"'
        if action.startswith(("https://","#")):
            return f'<a {attrs} href="{escape(action)}">{art}</a>'
        return f'<g {attrs} role="button" data-act="{action}">{art}</g>'

    def hero(self):
        w=self.w
        m=self.phone
        h=795 if m else 648
        # A print beneath a curved pane, with a clear edge fading into the reading surface.
        motif=(rect(-20,-15,w+40,h,PAPER)+rect(0,0,176,h*.77,PINK)+
            rect(106,0,94,h,RED)+rect(199,0,96,h*.77,BLUE)+rect(294,0,w,236,MINT)+
            rect(w-362,189,370,291,BLUE)+rect(w-164,376,190,210,GOLD)+
            rect(w-332,412,167,252,TANGERINE)+rect(w-280,0,110,h*.41,RED)+
            rect(0,0,108,71,BLACK)+rect(0,h*.59,109,195,GOLD)+
            rect(w-121,9,130,154,"url(#dots)")+
            path(f"M0 205H{w-73}V{h-18}",BLACK,4)+
            path(f"M24 0V{h-104}H{w}",BLUE,7))
        self.bg.append(f'<g mask="url(#fade)"><g id="poster">{motif}</g></g>')
        y=150 if m else 66
        width=w-70 if m else 757
        height=550 if m else 472
        self.add(f'<clipPath id="cover"><rect x="35" y="{y}" width="{width}" height="{height}" rx="49"/></clipPath><g clip-path="url(#cover)"><use href="#poster" filter="url(#blurry)"/></g>')
        self.add(frosted(35,y,width,height,49,self.dark,.83))
        x=75 if m else 84
        self.label("Cincinnati, Ohio",x,y+69)
        self.heading("Zane Ramsey",x,y+186,width-77,114)
        self.add(text(x,y+246,"Software & web developer",39 if m else 40,self.blue,600,-1.3))
        bottom=self.prose(BIO,x,y+310,width-90)
        if self.live:
            self.control(x,bottom+1,256 if m else 224,"Explore  ↓","explore",True)
            self.control(x+(275 if m else 240),bottom+1,254 if m else 185,"Pause motion","motion",ident="motion")
        else:
            self.control(x,bottom+1,452 if m else 365,"Open the interactive profile ↗",SITE,True)
        self.add('<g data-orbit="">'+optic(0,w-121 if m else w-163,120 if m else 287,87 if m else 127)+'</g>')
        self.y=h
        self.nodes.append((w-26,h-125))

    def project_art(self,index,x,y):
        # Three working illustrations. They are small models of the interaction, not screen captures.
        s=rect(8,11,422,269,"#140d24",31,'opacity=".17" filter="url(#soft)"')
        s+=rect(0,0,422,269,BLUE,29,'data-wall="true"')
        s+=path("M0 158Q68 50 197 141T422 98V240Q422 269 392 269H29Q0 269 0 240Z","none",0,MINT,'data-hill="true"')
        s+=dot(107,95,54,GOLD)+rect(0,0,422,36,BLACK,17)+rect(0,18,422,20,BLACK)
        s+=dot(23,19,6,RED)+dot(44,19,6,GOLD)+dot(65,19,6,MINT)
        s+=path("M352 19h34",PAPER,6)
        if index==0:
            s+=rect(35,63,352,173,"#ffffff",18,'opacity=".76"')
            s+=rect(48,77,130,145,BLACK,12)
            s+=rect(192,77,181,64,BLUE,11,'data-wall="true"')+rect(192,154,181,68,TANGERINE,11,'data-hill="true"')
            s+=path("M65 99h89M65 119h53M65 139h74",PAPER,6)
        elif index==1:
            s+='<g class="reveal">'+frosted(161,47,246,204,28,True,.82)
            for j,p in enumerate([.65,.24,.78]):
                top=93+j*55
                s+=path(f"M194 {top}h179",PAPER,5)+dot(194+179*p,top,14,MINT)
            s+='</g>'
        else:
            s+=frosted(23,54,376,193,22,True,.91)
            s+=path("M53 190H365M53 138H365M53 86H365","#6a7180",1)
            s+=path("M53 178L91 135 128 144 168 92M248 137L288 98 328 114 365 95",MINT,6)
            s+='<g class="meter" style="opacity:0">'+path("M168 92L208 110 248 137",GOLD,6)+dot(208,110,9,GOLD)+'</g>'
            s+='<g class="beam">'+path("M53 74v140",PAPER,2)+'</g>'
        scale=1.15 if self.phone else 1
        action=("theme","panel","sensor")[index]
        tap=f' data-tap="{action}"' if self.live else ""
        self.add(f'<g data-scene="{index}"{tap} transform="translate({x} {y}) scale({scale})">{s}</g>')

    def projects(self):
        w=self.w
        for i,(title,body,slug) in enumerate(PROJECTS):
            y=self.y
            mirror=i==1 and not self.phone
            x=self.margin if not mirror else 553
            aw=self.width if self.phone else 462
            self.label(("My Linux desktop","Motion on the desktop","Reading the signals")[i],x,y+16)
            self.heading(title,x,y+89,aw,69 if self.phone else 54)
            bottom=self.prose(body,x,y+150,aw)
            ix=(w-422*1.15)/2 if self.phone else 65 if mirror else 605
            iy=bottom+5 if self.phone else y+27
            self.project_art(i,ix,iy)
            self.nodes.append((w-26 if i!=1 else 26,iy+126))
            if self.phone:
                self.bg.append(dot(ix+(449 if i%2==0 else 10),iy+137,116,[GOLD,PINK,MINT][i]))
            else:
                self.bg.append(dot(ix+201,iy+138,209,[GOLD,PINK,MINT][i]))
            action_y=iy+342 if self.phone else max(bottom+10,iy+293)
            if self.live:
                self.control(x,action_y,286 if self.phone else 213,("Change theme","Toggle panel","Restore sample")[i],("theme","panel","sensor")[i],True,ident=("theme","panel","sensor")[i])
                self.control(x+(302 if self.phone else 226),action_y,269 if self.phone else 210,"View project ↗",ME+slug)
                self.y=action_y+(177 if self.phone else 142)
            else:
                self.y=action_y+82

    def topics(self):
        x=self.margin
        y=self.y+30
        self.label("Questions I keep coming back to",x,y)
        y+=67
        self.add(path(f"M{x+16} {y}h{self.width-32}",self.muted,2))
        for i in range(7):
            dx=x+16+(self.width-32)*i/6
            self.add(dot(dx,y,16 if not i else 7,self.blue,f'data-stop="{i}"'))
            self.add(dot(dx,y,36,"transparent",f'data-tap="topic-{i}"'))
        self.add(text(x,y+96,"Language design",52,self.ink,700,-2,'data-topic=""'))
        for j in range(4):
            self.add(text(x,y+154+43*j,"",self.size,self.ink,other=f'data-note="{j}"'))
        y+=317 if self.phone else 240
        self.control(x,y,189,"←  Previous","back")
        self.control(x+205,y,273,"Next question  →","next",True)
        self.y=y+174

    def lab(self):
        m=self.phone
        w=self.w
        x=self.margin
        y=self.y+18
        self.nodes.append((w-26,y+10))
        self.label("My research",x,y)
        self.heading(QUESTION,x,y+87,self.width,78)
        y=self.prose(RESEARCH,x,y+151,self.width)
        y=self.prose("I’d measure the whole job, including the time someone spends reviewing the answer.",x,y+16,self.width)
        y+=23
        h=416 if m else 335
        self.bg.append(dot(w*.76,y+h*.47,h*.55,TANGERINE)+rect(0,y+73,w,90,BLUE)+rect(38,y-13,115,h,PINK))
        self.add(frosted(x-6,y,self.width+12,h,38,self.dark,.91))
        a=x+35
        self.add(text(a,y+58,"Example at 25¢ per attempt",31,self.ink,650,-.8))
        self.add(text(a,y+137,"$1.00",68,self.ink,700,-3,'data-output="total"'))
        self.add(text(a+223,y+129,"4 attempts",31,self.ink,550,-.5,'data-output="tries"'))
        for i in range(12):
            bar=(self.width-72)/12
            self.add(rect(round(a+bar*i),y+166,round(bar-6),44,self.blue if i==3 else self.red if i<3 else self.muted,7,
                         f'data-bar="{i}" opacity="{1 if i<4 else .17}"'))
            if self.live:
                self.add(rect(a+bar*i,y+154,bar,70,"transparent",other=f'data-tap="try-{i+1}"'))
        if self.live:
            self.control(a,y+240,246 if m else 226,"−  One less","less")
            self.control(a+(265 if m else 242),y+240,252 if m else 224,"+  Try again","more",True)
            if m:
                self.add(text(a,y+377,"Last attempt accepted",29,self.muted))
            else:
                self.add(text(a+495,y+282,"Last attempt accepted",24,self.muted))
        else:
            self.add(text(a,y+272,"Three retries. One accepted fix.",30,self.ink))
            if m:
                self.add(text(a,y+332,"Change the number of tries online.",29,self.muted))
        y+=h+34
        if self.live:
            self.control(x,y,390,"Read my research notes ↗",X+"/status/2137884188728525225")
            y+=89
        self.y=y+62

    def results(self):
        x=self.margin
        y=self.y
        self.label("Open source",x,y)
        self.heading("Did the answer change?",x,y+85,self.width,77)
        y=self.prose(VALUES,x,y+147,self.width)+27
        self.nodes.append((25,y))
        for i,(n,project,status,words,link) in enumerate(PATCHES):
            self.bg.append(rect(x-31,y-4,9,93,[BLUE,RED,GOLD][i]))
            x2=x if self.phone else x+344
            self.heading(n,x,y+59,300,63)
            self.add(text(x if not self.phone else x+319,y+105 if not self.phone else y+49,project,31,self.ink,700,-1.1))
            base=y+117 if self.phone else y+34
            y=self.prose(words,x2,base,self.width-(x2-x))
            if self.live:
                self.control(x2,y+8,290 if self.phone else 251,status+" change ↗",GITHUB+link)
                y+=127 if self.phone else 117
            else:
                self.add(text(x2,y+5,status,25,self.blue,650))
                y+=66
        self.y=y+58

    def recent(self):
        x=self.margin
        y=self.y
        self.label("From my workbench",x,y)
        self.heading("Recent work",x,y+85,self.width,72)
        y+=156
        self.nodes.append((self.w-25,y-71))
        for row in self.activity[:(6 if self.live else 3)]:
            title=SHORT.get(row["path"],row["title"])
            from datetime import date
            stamp=date.fromisoformat(row["date"]).strftime("%b %d, %Y")
            sub=f'{stamp}   ·   {row["name"].split(" #")[0]}'
            iy=y
            self.add(text(x+5,iy,sub,27 if self.phone else 23,self.blue,600,-.35))
            y=self.prose(title,x+5,y+47,self.width-80)
            self.add(path(f"M{x+3} {y}h{self.width-3}",self.muted,1,other='opacity=".40"'))
            if self.live:
                self.add(self.hit(path(f"M{self.w-x-46} {iy+32}l29 -29m-27 0h27v27",self.blue,4)+
                              rect(x,iy-31,self.width,y-iy+31,"transparent",9),
                              GITHUB+row["path"],"Read the change. "+title))
            y+=52
        self.y=y+39

    def footer(self):
        m=self.phone
        x=self.margin
        y=self.y
        w=self.w
        self.nodes.append((24,y))
        self.label("Cincinnati, Ohio",x,y)
        self.heading("A little about me",x,y+80,self.width,68)
        y=self.prose(SIGNOFF,x,y+145,self.width)
        y=self.prose("If you’ve found a bug you can’t quite pin down, send me the smallest example that brings it out.",x,y+19,self.width)
        if self.live:
            self.control(x,y+10,234 if m else 220,"Find me on X ↗",X,True)
            self.control(x+(251 if m else 239),y+10,347 if m else 327,"Greater Purpose Web ↗",WEB)
            if m:
                y+=99
            self.control(x+(0 if m else 588),y+10,235,"GitHub ↗",ME)
            self.control(x+(251 if m else 836),y+10,244 if m else 99,"Top ↑","top")
            y+=117
        else:
            self.control(x,y+3,490 if m else 410,"Explore the full profile ↗",SITE,True)
            y+=105
        self.bg.append(rect(0,y+26,w,169,BLUE)+rect(0,y+26,w*.3,178,MINT)+rect(w*.29,y+26,148,169,RED)+
                       rect(w*.68,y+26,161,169,GOLD)+rect(w-101,y+26,113,169,"url(#dots)"))
        self.add(optic(7,w/2,y+100,65))
        self.y=y+187
        if self.live:
            self.control(x,self.y+20,360,"Text version & all links","#reader")
            self.y+=130

    def build(self):
        self.hero()
        start=self.y
        self.add(rect(0,self.y-24,1,1,"transparent",other='data-start=""'))
        self.projects()
        if self.live:
            self.topics()
        self.lab()
        self.results()
        self.recent()
        self.footer()
        h=int(self.y)
        w=self.w
        guide=""
        for j,(x,y) in enumerate(self.nodes):
            if j==0:
                guide=f"M{x} {y}"
            else:
                lastX,lastY=self.nodes[j-1]
                if lastX!=x:
                    # Let the line travel around the back of the page.
                    guide+=f"V{y-48}Q{lastX} {y-26} {lastX+(26 if lastX<50 else -26)} {y-26}"
                    guide+=f"M{0 if x<50 else w} {y-26}Q{x} {y-26} {x} {y}"
                else:
                    guide+=f"V{y}"
        guide+=f"V{h-123}"
        rail=path(guide,self.muted,2,other='opacity=".48"')+path(guide,self.blue,5,other='class="thread" stroke-dasharray="65 655"')
        rail+=''.join(dot(x,y,9,self.red) for x,y in self.nodes)
        defs=DEFS+f'<linearGradient id="mist" x2="0" y2="1"><stop offset=".72" stop-color="white"/><stop offset="1" stop-color="black"/></linearGradient><mask id="fade"><rect width="{w}" height="{start}" fill="url(#mist)"/></mask>'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="{"group" if self.live else "img"}" aria-label="Zane Ramsey’s open-source work and research">'
                f'<title>Zane Ramsey · Software and web developer</title><defs>{defs}</defs>{CSS}{MOVEMENT}'+
                rect(0,0,w,h,self.paper)+''.join(self.bg)+rail+''.join(self.fg)+
                rect(0,0,w,h,"url(#grain)",other='opacity=".15" pointer-events="none"')+"</svg>")

def reader(rows):
    def link(url,label):
        return f'<a href="{escape(url)}">{escape(label)}</a>'

    words=['<h1 tabindex="-1">Zane Ramsey</h1>',
           link("#story","Return to the illustrated profile"),
           f'<p>Software and web developer in Cincinnati, Ohio. {BIO}</p>',
           '<h2>Independent desktop projects</h2>']
    for title,body,slug in PROJECTS:
        words.append(f'<p><strong>{link(ME+slug,title)}</strong><br>{body}</p>')
    words.extend([
        link("https://zaneramseygp.github.io/omarchy-settings/","Watch the Settings tutorials")+" · "+
        link(GITHUB+"user-attachments/assets/c8aa8817-2920-4459-9a6b-e4dd9fd15eab","Watch Control Center in use"),
        '<p>My '+link(ME+"opensky/tree/opensky-local","unofficial Opensky fork")+' adds on-device speech and a Wayland panel.</p>',
        '<h2>Research interests</h2><p>I’m interested in how language design and compilers affect developer tools, how AI agents use those tools, and how operating systems support AI running on one computer or across several.</p>',
        f'<h2>{QUESTION}</h2><p>{RESEARCH} Four tries at 25 cents each cost a dollar. That’s an illustrative example. I’d also count what it costs to test and review the result.</p>',
        link(X+"/status/2137884188728525225","Read my notes on evaluating AI tools"),
        f'<h2>Open source</h2><p>{VALUES}</p>'
    ])
    checks=[
        "In a CPU fixture with generated weights, the next nine tokens and their log probabilities matched the live cache after all 128 Q4 and Q8 restores.",
        "The median of five alternating runs on a single line of JSON fell from 722 to 350 MiB. The output hashes matched.",
        "The median count across five paired runs fell to zero for the background window. All 180 foreground updates remained."
    ]
    for (_,title,status,body,slug),check in zip(PATCHES,checks):
        words.append('<p>'+link(GITHUB+slug,title+' · '+status)+'<br>'+body+" "+check+'</p>')
    words.append('<h2>Recent work</h2><ul>')
    for row in rows:
        words.append('<li>'+link(GITHUB+row['path'],row['date']+" · "+row['kind']+" · "+row['name'])+'<br>'+escape(SHORT.get(row['path'],row['title']))+'</li>')
    words.append('</ul><h2>About me</h2><p>'+SIGNOFF+'</p>')
    words.append(link(X,'Find me on X')+' · '+link(WEB,'Greater Purpose Web')+' · '+link(ME,'GitHub'))
    return "\n\n".join(words)


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    rows=json.loads((ROOT/'activity.json').read_text())
    template=(ROOT/"content/reader.html").read_text()
    art=[]
    for phone,label in [(False,"desktop"),(True,"mobile")]:
        for dark,theme in [(False,"light"),(True,"dark")]:
            key=label+"-"+theme
            preview=Story(phone,dark,False,rows).build()
            (OUT/(key+".svg")).write_text(preview+"\n")
            live=Story(phone,dark,True,rows).build()
            art.append(f'<template id="{key}">{live}</template>')
    prose=reader(rows)
    page=template.replace("<!-- READER -->",prose).replace("<!-- ART -->","\n".join(art))
    (ROOT/"docs/index.html").write_text(page)
    (ROOT/"TEXT.md").write_text(prose.replace('href="#story"',f'href="{SITE}"').replace(' tabindex="-1"','')+"\n")
    (ROOT/"README.md").write_text(f'''<a href="{SITE}" aria-label="Explore Zane Ramsey’s interactive portfolio">
<picture>
  <source media="(max-width: 580px) and (prefers-color-scheme: dark)" srcset="assets/studio/mobile-dark.svg">
  <source media="(max-width: 580px)" srcset="assets/studio/mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/studio/desktop-dark.svg">
  <img src="assets/studio/desktop-light.svg" width="100%" alt="Zane Ramsey, Cincinnati software and web developer. Explore Linux desktop tools, AI research and open-source results. Open the interactive profile for working demos, a text version and links.">
</picture>
</a>
''')


if __name__=="__main__":
    main()
