from common import *
c = Card()
c.headline("You published it.", "Did AI notice?", y=66, size=88)
# top: golden with megaphone shouting; AI dog unmoved
g = c.dog("golden", S(190), S(620), S(260))
c.label(S(190), S(636), "YOUR TEAM", GOLD, 22)
c.megaphone(S(325), S(500), length=110, waves=2)
c.bubble(S(200), S(330), "Published!", 32, (S(205), S(380)), fill=GOLD)
a = c.dog("golden", S(860), S(620), S(250)); c.antenna(a)
c.label(S(860), S(636), "AI", GOLD, 22)
c.bubble(S(640), S(360), "Competitor A says…", 30, (S(760), S(450)))
c.rule(S(700), 60, 1020)
# bottom: the track
c.tag(S(60), S(730), "TRACK IT", GOLD)
xs = [S(x) for x in (200, 540, 880)]; ty = S(840)
c.timeline(ty, xs, ["Week 0", "Week 2", "Week 4"], {"Week 4"}, GOLD)
chips = [("Competitor A", (210, 70, 70)), ("Competitor A", (210, 70, 70)), ("Your docs", GOLD)]
for x, (t, col) in zip((200, 540, 880), chips):
    c.chip(S(x), S(955), t, w=230, col=col, fg=col if col != GOLD else GOLD, size=24)
c.text(S(1000), "WHAT AI CITES", BOLD(20), GRAY, S(540), kind="label")
c.punchline("Shipping isn't proof. Check what AI says.", y=1150, size=34)
c.save("card_23_track.png")
