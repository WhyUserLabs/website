from common import *
c = Card()
c.headline("Champion: answered.", "Security: not yet.", y=66, size=84)
# top-left: golden + the page sentence
g = c.dog("golden", S(220), S(620), S(290))
c.label(S(220), S(636), "CHAMPION", GOLD, 22)
c.bubble(S(220), S(300), "Answered!", 32, (S(230), S(345)), fill=GOLD)
PX0, PY0, PX1, PY1 = 430, 330, 1020, 600
c.d.rounded_rectangle((S(PX0), S(PY0), S(PX1), S(PY1)), radius=S(18), fill=PANEL)
c.text_left(S(PX0+34), S(PY0+30), "YOUR PAGE", XBOLD(20), GRAY, kind="label")
for i, wf in enumerate([0.8, 0.6]):
    c.d.rounded_rectangle((S(PX0+34), S(PY0+80+i*26), S(PX0+34+(PX1-PX0-68)*wf), S(PY0+90+i*26)), radius=S(4), fill=(80,80,90))
c.d.rounded_rectangle((S(PX0+34), S(PY0+150), S(PX1-34), S(PY0+220)), radius=S(12), fill=(48,48,56))
c.text_left(S(PX0+60), S(PY0+166), "“SOC 2 compliant.”", BLACK(32), WHITE, kind="card")
c.check(S(PX1-70), S(PY0+185), GOLD, 1.4)
# bottom-right: security with a clipboard of open questions
c.clipboard(S(90), S(780), S(560), S(975), [("x", "Audit date?"), ("x", "Get the report?"), ("x", "Which products?")])
sd = c.dog("security", S(800), S(1040), S(250), S(270))
c.label(S(800), S(1056), "SECURITY", GRAY, 22)
c.bubble(S(760), S(705), "Not done.", 32, (S(790), S(770)))
c.punchline("One answer can pass one role and fail another.", y=1150, size=32)
c.save("card_22_soc2.png")
