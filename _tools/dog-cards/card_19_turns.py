from common import *
c = Card()
c.headline("Turn 1 was yours.", "Turns 2 and 3 weren't.", y=66, size=80)
# left: buyer asks, AI answers
b = c.dog("tech_lead", S(165), S(560), S(220), S(220))
c.label(S(165), S(576), "YOUR BUYER", GRAY, 22)
g = c.dog("golden", S(165), S(980), S(250)); c.antenna(g)
c.label(S(165), S(996), "AI", GOLD, 22)
# chat panel
X0, X1 = 330, 1030
c.d.rounded_rectangle((S(X0), S(300), S(X1), S(1080)), radius=S(22), fill=PANEL)
rows = [("Works with GitHub?", "Your docs", "ok", 330),
        ("Setup time?", "Competitor A", "no", 580),
        ("Pitch it to my VP?", "Competitor A", "no", 830)]
for i, (q, src, kind, y) in enumerate(rows):
    c.text_left(S(X0+30), S(y+10), f"TURN {i+1}", XBOLD(20), GRAY, kind="label")
    # buyer question: right-aligned light bubble
    f = BLACK(30); tw = c.d.textlength(q, font=f)
    qx1 = S(X1-30); qx0 = qx1 - tw - S(44)
    c.d.rounded_rectangle((qx0, S(y+44), qx1, S(y+104)), radius=S(18), fill=(236,236,236))
    c.text_left(qx0+S(22), S(y+56), q, f, INK, kind="bubble")
    # AI answer: left dark bubble with source chip
    col = (60,150,100) if kind=="ok" else (210,70,70)
    ax0 = S(X0+30)
    c.d.rounded_rectangle((ax0, S(y+124), ax0+S(370), S(y+190)), radius=S(18), fill=(48,48,56))
    c.d.ellipse((ax0+S(22), S(y+145), ax0+S(46), S(y+169)), fill=col)
    c.text_left(ax0+S(62), S(y+138), src, BLACK(30), WHITE if kind=="no" else (150,220,180), kind="card")
c.punchline("Buyers keep asking. AI keeps answering.", y=1160, size=34)
c.save("card_19_turns.png")
