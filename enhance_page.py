import re
from pathlib import Path

LT = chr(60)
GT = chr(62)


def el(name, inner, attrs=""):
    return LT + name + attrs + GT + inner + LT + "/" + name + GT


p = Path("index.html")
s = p.read_text(encoding="utf-8")

css = (
    "body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Arial,sans-serif;"
    "max-width:880px;padding:0 18px 48px;font-size:16px;line-height:1.55}"
    ".edition-note{background:#eef4ff;border:1px solid #c7d7f2;border-radius:10px;"
    "padding:12px 16px;margin:18px 0;color:#17365d}"
    ".edition-note p{margin:4px 0}"
    "table{display:block;overflow-x:auto;border-collapse:collapse;font-size:14px;margin:14px 0}"
    "th,td{border:1px solid #cfd8e3;padding:6px 8px;text-align:left;vertical-align:top;min-width:110px}"
    "h1{font-size:28px;line-height:1.25}h2{margin-top:34px;font-size:22px}h3{margin-top:24px;font-size:17px}"
    "footer{margin-top:40px;border-top:1px solid #d9e1ea;padding-top:12px;color:#52606d;font-size:14px}"
    "@media (prefers-color-scheme: dark){body{background:#111418;color:#e8edf2}"
    ".edition-note{background:#16283f;border-color:#2c4a73;color:#dbe9ff}"
    "th,td{border-color:#3a4656}footer{border-color:#2c3947;color:#9fb0c0}}"
)
style_block = el("style", css)
meta_desc = LT + 'meta name="description" content="Daily WhatsApp deals and trends summary report, evening edition, 31 Dec 2026. Source-only; seller phone numbers omitted." /' + GT
s = s.replace(LT + "/head" + GT, meta_desc + "\n" + style_block + "\n" + LT + "/head" + GT, 1)

note_text = (
    "Coverage about 07:00 IST to about 18:59 IST, 31 Dec 2026. Sources: connected WhatsApp trade, voucher, "
    "points and card groups, plus public X posts labelled separately. Seller resale rates are as "
    "stated in chat, not bank-published offers unless the post itself is from the bank or merchant. "
    "Seller phone numbers are omitted. [Not specified in chat] means the detail was missing from the source posts."
)
banner = el("div", el("p", note_text), ' class="edition-note"')
m = re.search(LT + "body[^" + GT + "]*" + GT, s)
if m:
    s = s[: m.end()] + "\n" + banner + "\n" + s[m.end():]

footer_text = (
    "Static edition page. This same page is updated for each new morning and evening edition. "
    "Confirm current stock and rates with the seller before paying. Group-post claims are not bank or merchant offers unless stated."
)
footer = el("footer", el("p", footer_text))
s = s.replace(LT + "/body" + GT, footer + "\n" + LT + "/body" + GT, 1)

p.write_text(s, encoding="utf-8")
print("enhanced bytes:", len(s.encode("utf-8")))
