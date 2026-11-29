from common import *
from PIL import Image, ImageDraw
c = Card()
c.headline("Same gap. Ten pages.", "You patched all ten.", y=66, size=80)
def bandaid(cx, cy, w=70, h=24, ang=30):
    im = Image.new("RGBA", (S(w)+S(8), S(h)+S(8)), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((S(4), S(4), S(w)+S(4), S(h)+S(4)), radius=S(h/2), fill=(232, 182, 60))
    d.rounded_rectangle((S(w*0.35)+S(4), S(6), S(w*0.65)+S(4), S(h)+S(2)), radius=S(4), fill=(250, 220, 150))
    for k in range(3):
        d.ellipse((S(w*0.12+k*5)+S(4)-S(1.5), S(h/2)+S(4)-S(1.5), S(w*0.12+k*5)+S(4)+S(1.5), S(h/2)+S(4)+S(1.5)), fill=(190, 140, 40))
    im = im.rotate(ang, expand=True, resample=Image.BICUBIC)
    c.img.alpha_composite(im, (int(S(cx) - im.width/2), int(S(cy) - im.height/2)))
def mini_page(x0, y0, w=118, h=92, glow=False):
    c.d.rounded_rectangle((S(x0), S(y0), S(x0+w), S(y0+h)), radius=S(10), fill=PANEL, outline=GOLD if glow else None, width=S(3) if glow else 0)
    for i, wf in enumerate([0.55, 0.8, 0.7]):
        c.d.rounded_rectangle((S(x0+14), S(y0+16+i*22), S(x0+14+(w-28)*wf), S(y0+16+i*22+(10 if i==0 else 7))), radius=S(3), fill=(80,80,90))
# TODAY
c.tag(S(60), S(285), "TODAY", GRAY)
xs = [60, 190, 320, 450, 580]
for r, y in enumerate([330, 440]):
    for i, x in enumerate(xs):
        mini_page(x, y)
        bandaid(x+60, y+62, ang=25 if (i+r)%2 else -20)
g = c.dog("golden", S(865), S(560), S(250))
c.bubble(S(860), S(300), "Patch #10!", 30, (S(860), S(330)), fill=GOLD)
c.rule(S(600), 60, 1020)
# FIX ONCE
c.tag(S(60), S(630), "FIX ONCE", GOLD)
# trust page
TX0, TY0, TX1, TY1 = 60, 690, 470, 1010
c.d.rounded_rectangle((S(TX0), S(TY0), S(TX1), S(TY1)), radius=S(16), fill=PANEL, outline=GOLD, width=S(3))
c.text(S(TY0+26), "TRUST PAGE", XBOLD(22), GOLD, S((TX0+TX1)/2), kind="label")
for i, wf in enumerate([0.8, 0.65]):
    c.d.rounded_rectangle((S(TX0+34), S(TY0+80+i*26), S(TX0+34+(TX1-TX0-68)*wf), S(TY0+90+i*26)), radius=S(4), fill=(80,80,90))
c.d.rounded_rectangle((S(TX0+34), S(TY0+150), S(TX1-34), S(TY0+210)), radius=S(10), fill=GOLD)
c.text(S(TY0+163), "Audit date + report", BLACK(28), INK, S((TX0+TX1)/2), kind="card")
for i, wf in enumerate([0.75, 0.5]):
    c.d.rounded_rectangle((S(TX0+34), S(TY0+240+i*26), S(TX0+34+(TX1-TX0-68)*wf), S(TY0+250+i*26)), radius=S(4), fill=(80,80,90))
# ten small pages, each with a gold link line, plus one arrow
for i in range(10):
    col, row = i % 5, i // 5
    px, py = 560 + col*94, 700 + row*70
    c.d.rounded_rectangle((S(px), S(py), S(px+80), S(py+56)), radius=S(8), fill=PANEL)
    c.d.rounded_rectangle((S(px+10), S(py+12), S(px+52), S(py+19)), radius=S(3), fill=(80,80,90))
    c.d.rounded_rectangle((S(px+10), S(py+32), S(px+68), S(py+40)), radius=S(3), fill=GOLD)
c.d.line((S(478), S(TY0+73), S(548), S(TY0+73)), fill=GOLD, width=S(5))
c.d.polygon([(S(478), S(TY0+73)), (S(496), S(TY0+61)), (S(496), S(TY0+85))], fill=GOLD)
sd = c.dog("security", S(700), S(1050), S(180), S(190))
c.bubble(S(905), S(930), "Found it.", 32, (S(785), S(960)))
c.punchline("Fix it once. Every page links to it.", y=1160, size=34)
c.save("card_21_fix_once.png")
