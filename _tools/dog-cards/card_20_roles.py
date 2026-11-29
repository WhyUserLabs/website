from common import *
c = Card()
c.headline("Five roles. Five questions.", "Your page stocks one.", y=66, size=78)
# vending machine
MX0, MX1, MY0, MY1 = 270, 640, 300, 1040
c.d.rounded_rectangle((S(MX0), S(MY0), S(MX1), S(MY1)), radius=S(26), fill=(46, 46, 54))
c.d.rounded_rectangle((S(MX0+24), S(MY0+70), S(MX1-24), S(MY1-130)), radius=S(14), fill=(22, 22, 28))
c.text(S(MY0+18), "YOUR PAGE", XBOLD(26), GOLD, S((MX0+MX1)/2), kind="label")
# shelves: row 1 stocked, others empty
rows_y = [MY0+110, MY0+290, MY0+470]
for i, y in enumerate(rows_y):
    c.d.line((S(MX0+40), S(y+135), S(MX1-40), S(y+135)), fill=(80, 80, 90), width=S(4))
    for j in range(3):
        x = MX0+45 + j*100
        if i == 0:
            continue
        else:
            c.d.rounded_rectangle((S(x), S(y+20), S(x+80), S(y+115)), radius=S(10), outline=(70, 70, 80), width=S(3))
c.d.rounded_rectangle((S(MX0+45), S(rows_y[0]+20), S(MX1-45), S(rows_y[0]+115)), radius=S(12), fill=GOLD)
c.text(S(rows_y[0]+46), "Features", BLACK(34), INK, S((MX0+MX1)/2), kind="card")
# coin slot / tray
c.d.rounded_rectangle((S(MX0+60), S(MY1-100), S(MX1-60), S(MY1-40)), radius=S(10), fill=(22, 22, 28))
# golden on the left, buying features
g = c.dog("golden", S(135), S(760), S(220))
c.bubble(S(140), S(440), "Features!", 30, (S(150), S(540)), fill=GOLD)
c.label(S(135), S(776), "CHAMPION", GOLD, 22)
# buyers on the right, stacked
buyers = [("economic_buyer", 470, "Price?"), ("tech_lead", 650, "API docs?"), ("end_user", 830, "Training?"), ("security", 1010, "SOC 2?")]
for k, bot, q in buyers:
    d = c.dog(k, S(975), S(bot), S(140), S(150))
    c.bubble(S(790), S(bot-75), q, 26, (S(905), S(bot-80)))
c.punchline("Each role came for a different answer.", y=1150, size=34)
c.save("card_20_roles.png")
