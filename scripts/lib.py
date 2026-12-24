OUT='out/assets'
import math,os,sys,json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from xml.sax.saxutils import escape as e
def load(f): x=TTFont(f);return x,x.getGlyphSet(),x.getBestCmap()
N='node_modules/@fontsource/'
S=load(N+'newsreader/files/newsreader-latin-400-normal.woff');I=load(N+'newsreader/files/newsreader-latin-400-italic.woff');M=load(N+'ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff')
def width(s,F,z,sp=0): f,g,c=F;u=f['head'].unitsPerEm;return sum(g[c[ord(ch)]].width*z/u+sp for ch in s)
def T(x,y,s,F,z,col,sp=0):
    f,g,c=F;k=z/f['head'].unitsPerEm;o=''
    for ch in s:
        n=c[ord(ch)];p=SVGPathPen(g);g[n].draw(p)
        if p.getCommands(): o+=f'<path transform="translate({x:.1f} {y}) scale({k:.5f} {-k:.5f})" d="{p.getCommands()}"/>'
        x+=g[n].width*k+sp
    return f'<g fill="{col}">{o}</g>'
BG,PN,LN,TX,MU,AC='#0d1117','#121411','#2a2e28','#efeee6','#99998e','#b8f35a'
def mono(x,y,s,col=MU,z=11): return T(x,y,s.upper(),M,z,col,1.5)
def line(x1,y1,x2,y2,c=LN,w=1): return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="{w}"/>'
def panel(w,h): return f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="14" fill="{PN}" stroke="{LN}"/>'
def save(n,w,h,b,label): open(f'{OUT}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{e(label).replace(chr(34),'&quot;')}">{b}</svg>')
