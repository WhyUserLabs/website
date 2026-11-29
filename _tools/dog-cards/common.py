import sys; sys.path.insert(0, "/root/.claude/plugins/synced/fa7d6fc6-b720-4631-afbd-9b7f89429012_1929800d-2595-4dcf-860d-10fa01b880b3/whyuser-dog-cards/skills/whyuser-dog-cards/scripts")
from dogkit import *
import dogkit
NEW_TAG = "Buyer-question gaps for AI search"
Card.wordmark.__defaults__ = (("Why", "User"), NEW_TAG)
def page_box(c, x0, y0, x1, y1, title, title_col, lines):
    """Simple mock page: title tag above, then rows. lines: list of (width_frac, kind, text)"""
    d = c.d
    d.rounded_rectangle((S(x0), S(y0), S(x1), S(y1)), radius=S(18), fill=PANEL)
    c.text(S(y0) - S(40), title, XBOLD(22), title_col, S((x0 + x1) / 2), kind="label")
    pad = 34; y = y0 + 36; lw = x1 - x0 - 2 * pad
    for wf, kind, t in lines:
        if kind == "bar":
            h = 24 if y == y0 + 36 else 12
            d.rounded_rectangle((S(x0 + pad), S(y), S(x0 + pad + lw * wf), S(y + h)), radius=S(5), fill=(64, 64, 72) if h == 12 else (110, 110, 118))
            y += h + 20
        elif kind in ("gold", "gray"):
            col = GOLD if kind == "gold" else (64, 64, 72)
            fg = INK if kind == "gold" else (175, 175, 182)
            f = BLACK(30); tw = d.textlength(t, font=f)
            bx0, by0 = S(x0 + pad), S(y)
            d.rounded_rectangle((bx0 - S(4), by0, bx0 + tw + S(28), by0 + S(52)), radius=S(10), fill=col)
            c.text_left(bx0 + S(10), by0 + S(9), t, f, fg, kind="card")
            y += 52 + 20
