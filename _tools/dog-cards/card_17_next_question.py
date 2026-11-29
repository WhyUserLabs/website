from common import *
c = Card()
c.headline("You answered one.", "They asked three.", y=66, size=86)
RT, RB = 790, 1000
c.overlay(lambda o: o.rectangle((0, S(RT), S(1080), S(RB)), fill=(40, 60, 110, 95)))
for (x, y) in [(70, 820), (420, 975), (700, 815), (980, 968), (330, 830)]:
    c.d.arc((S(x), S(y), S(x+90), S(y+16)), 200, 340, fill=(80, 105, 160), width=S(3))
stones = [(200, "GitHub?", GOLD, INK), (540, "Setup time?", (110, 110, 118), WHITE), (880, "Pitch my VP?", (110, 110, 118), WHITE)]
for x, t, col, fg in stones:
    c.d.ellipse((S(x-150), S(855), S(x+150), S(945)), fill=col)
    f = BLACK(30); bb = c.d.textbbox((0, 0), t, font=f)
    c.text(S(900) - (bb[1]+bb[3])/2, t, f, fg, S(x), kind="card")
c.label(S(200), S(1016), "YOU", GOLD, 22)
c.label(S(540), S(1016), "COMPETITOR", GRAY, 22)
c.label(S(880), S(1016), "COMPETITOR", GRAY, 22)
def hop(x0, x1, top):
    for i in range(1, 16):
        t = i/15; x = x0 + (x1-x0)*t; y = 850 - math.sin(t*math.pi)*top
        r = S(4); c.d.ellipse((S(x)-r, S(y)-r, S(x)+r, S(y)+r), fill=(200, 200, 208))
hop(260, 480, 95); hop(600, 820, 95)
g = c.dog("golden", S(215), S(690), S(310), S(310))
c.label(S(215), S(706), "YOUR PAGE", GOLD, 22)
b = c.dog("tech_lead", S(865), S(690), S(285), S(285))
c.label(S(865), S(706), "YOUR BUYER", GRAY, 22)
c.bubble(S(500), S(345), "Answered!", 32, (S(350), S(450)), fill=GOLD)
c.punchline("The next question goes", "to whoever answers it.", y=1110, size=36)
c.save("card_17_next_question.png")
