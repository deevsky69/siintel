import json, html, re
d = json.load(open("bot.json"))
def fmt(t):
    t = html.escape(t); t = re.sub(r"\*([^*\n]+)\*", r"<b>\1</b>", t)
    t = re.sub(r"(?m)^_([^_\n]+)_$", r"<i style='display:inline;font-style:italic;font-size:inherit;opacity:1'>\1</i>", t)
    t = re.sub(r"(https://[^\s<]+)", r'<span class="lnk">\1</span>', t)
    t = re.sub(r"(^|\s)(/[a-z]+)", r'\1<span class="lnk">\2</span>', t)
    return t.replace("\n", "<br>")
def trim(t, n=620):
    return t if len(t) <= n else t[:n].rsplit("\n", 1)[0] + "\n…"
def phone(kind, title, sub, rows, group=False, jam=9):
    out = [f'<div class="phone {kind}"><div class="bar"><div class="av">{"S" if not group else "RT"}</div><div><b>{title}</b><small>{sub}</small></div></div><div class="body">']
    m = 2
    for r in rows:
        m += 1; t = f"{jam:02d}.{m:02d}"
        if "me" in r:
            who = f'<em>{r["who"]}</em>' if group else ""
            out.append(f'<div class="msg me">{who}{fmt(r["me"])}<i>{t}</i></div>')
        else:
            text = r["bot"] if kind == "tg" else r["wa"]
            who = "<em class='b'>SIGAP (bot)</em>" if group else ""
            out.append(f'<div class="msg bot">{who}{fmt(trim(text))}<i>{t}</i></div>')
            if kind == "tg" and (r["choices"] or r["loc"]):
                ks = (["📍 Bagikan lokasi"] if r["loc"] else []) + r["choices"][:6] + (["…"] if len(r["choices"]) > 6 else [])
                out.append('<div class="kb">' + "".join(f"<span>{html.escape(k)}</span>" for k in ks) + "</div>")
    out.append("</div></div>"); return "".join(out)
CSS = """<style>*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,sans-serif;background:#fff;display:flex;gap:24px;padding:16px;align-items:flex-start}
.phone{width:400px;border:1px solid #c3cbdb;border-radius:14px;overflow:hidden;font-size:13.5px;line-height:1.4}
.bar{display:flex;gap:10px;align-items:center;padding:10px 12px;color:#fff}.bar b{display:block;font-size:14.5px}.bar small{opacity:.85;font-size:11.5px}
.av{width:34px;height:34px;border-radius:50%;background:#fff3;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:12px}
.body{padding:10px 10px 14px;display:flex;flex-direction:column;gap:6px}
.msg{max-width:86%;padding:6px 9px 4px;border-radius:9px;word-wrap:break-word;box-shadow:0 1px 1px #0002}
.msg i{display:block;text-align:right;font-style:normal;font-size:10px;opacity:.55;margin-top:1px}
.msg em{display:block;font-style:normal;font-weight:700;font-size:11.5px;color:#b3541e}.msg em.b{color:#1a6b8a}
.me{align-self:flex-end}.bot{align-self:flex-start;background:#fff}.lnk{color:#1a73c8}
.tg .bar{background:#527da3}.tg .body{background:#c9d8e6}.tg .me{background:#effdde}
.wa .bar{background:#075e54}.wa .body{background:#e5ddd5}.wa .me{background:#dcf8c6}
.kb{display:grid;grid-template-columns:1fr 1fr;gap:4px;margin:2px 0 4px}.kb span{background:#ffffffb0;border-radius:6px;text-align:center;padding:5px 4px;font-size:12px;color:#234}
</style>"""
pages = {
 "b1-telegram-lapor": phone("tg", "SIGAP Polres Metro Jaksel", "bot", d["lapor"][:8]) + phone("tg", "SIGAP Polres Metro Jaksel", "bot", d["lapor"][8:], jam=9),
 "b2-telegram-info": phone("tg", "SIGAP Polres Metro Jaksel", "bot", d["info"][:4]) + phone("tg", "SIGAP Polres Metro Jaksel", "bot", d["info"][4:]),
 "b3-whatsapp-pribadi": phone("wa", "SIGAP (nomor peragaan)", "daring", d["wa"][:4]) + phone("wa", "SIGAP (nomor peragaan)", "daring", d["wa"][4:]),
 "b4-whatsapp-grup": phone("wa", "Warga Kel. Tebet Timur (peragaan)", "Ketua RT 05, Warga, SIGAP (bot), …", d["grup"][:4], group=True) + phone("wa", "Warga Kel. Tebet Timur (peragaan)", "Ketua RT 05, Warga, SIGAP (bot), …", d["grup"][4:], group=True),
}
for k, v in pages.items(): open(k + ".html", "w").write("<!doctype html><meta charset=utf-8>" + CSS + v)
