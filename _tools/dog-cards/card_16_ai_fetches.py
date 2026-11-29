from common import *
c = Card()
c.headline("Buyers ask AI first.", "AI fetches your rival.", y=66, size=82)
# buyer top-left
eb = c.dog("economic_buyer", S(215), S(560), S(270), S(240))
c.label(S(215), S(576), "YOUR BUYER", GRAY, 22)
# AI golden top-right
g = c.dog("golden", S(800), S(600), S(290)); c.antenna(g)
c.label(S(800), S(616), "AI", GOLD, 22)
# pages
page_box(c, 60, 760, 500, 1040, "YOUR PAGE", GRAY, [(0.55,"bar",""),(0.9,"bar",""),(0.8,"bar",""),(0,"gray","Talk to sales"),(0.7,"bar","")])
page_box(c, 580, 760, 1020, 1040, "COMPETITOR", WHITE, [(0.55,"bar",""),(0.9,"bar",""),(0,"gold","$40 a seat"),(0.85,"bar",""),(0.6,"bar","")])
# fetch arc from competitor gold line to golden
def arc(p0, p1, lift, col):
    (x0,y0),(x1,y1)=p0,p1
    for i in range(1,26):
        t=i/26; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t-math.sin(t*math.pi)*S(lift)
        r=S(5); c.d.ellipse((x-r,y-r,x+r,y+r),fill=col)
def bez(p0,cp,p1,col,n=24):
    for i in range(1,n):
        t=i/n; x=(1-t)**2*p0[0]+2*(1-t)*t*cp[0]+t*t*p1[0]; y=(1-t)**2*p0[1]+2*(1-t)*t*cp[1]+t*t*p1[1]
        r=S(5); c.d.ellipse((S(x)-r,S(y)-r,S(x)+r,S(y)+r),fill=col)
bez((812,898),(1030,850),(930,598),GOLD)
# bubbles
c.bubble(S(455), S(355), "Price per seat?", 32, (S(330), S(440)))
c.bubble(S(560), S(470), "Fetched it!", 32, (S(680), S(500)), fill=GOLD)
c.punchline("AI quotes the page that answers.", y=1180, size=36)
c.save("card_16_ai_fetches.png")
