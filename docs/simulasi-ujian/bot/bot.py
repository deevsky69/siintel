"""Merekam balasan bot yang sebenarnya untuk gambar b1-b4 pada simulasi.

Butuh API lokal di 127.0.0.1:8011 dengan MESSAGING_API_KEY=kunci-simulasi-lokal, dan ringkasan
wilayah periode berjalan sudah disetujui Humas (kalau belum, /wilayah menjawab "belum ditayangkan").
Menulis ke basis data yang dipakai API itu (satu laporan, pendaftaran grup) - jangan ke produksi.

    uv run --project apps/bot python bot.py bot.json   lalu   python3 chat.py   lalu
    CHROME=/jalur/chrome-headless-shell node chat.mjs  (menulis gambar/b*.png; butuh playwright-core)
"""
import json, sys
from lapor_bot.backend import ApiBackend
from lapor_bot.core import Conversation, Incoming, group_command
from lapor_bot import waha
b = ApiBackend("http://127.0.0.1:8011", "kunci-simulasi-lokal")
out = {}
def chat(name, channel, chat_id, msgs):
    c = Conversation(b, channel, chat_id); rows = []
    for m in msgs:
        r = c.handle(Incoming(text=m))
        rows.append({"me": m}); rows.append({"bot": r.text, "choices": list(r.choices), "loc": r.request_location, "wa": waha.outgoing(r)})
    out[name] = rows
def group(name, channel, chat_id, msgs):
    rows = []
    for who, m in msgs:
        rows.append({"me": m, "who": who}); r = group_command(b, channel, chat_id, m, who)
        if r: rows.append({"bot": r.text, "choices": [], "loc": False, "wa": waha.outgoing(r)})
    out[name] = rows
chat("lapor", "telegram", "simulasi-ujian-tg-3", ["/mulai", "Pencurian Kendaraan", "Tebet", "Tebet Timur", "Sepeda motor hilang saat diparkir sekitar 15 menit di parkiran minimarket. SIMULASI UJIAN.", "Lanjut", "Kirim", "/status"])
chat("info", "telegram", "simulasi-ujian-tg-2", ["/bantuan", "/wilayah Tebet Timur", "/info Tebet Timur", "/langganan Tebet Timur", "/berhenti"])
chat("wa", "whatsapp", "simulasi-ujian-wa-1", ["/panduan", "/panduan kos", "/babin", "Tebet", "Tebet Timur", "/dasbor"])
group("grup", "whatsapp", "simulasi-ujian-grup-tebet-timur@g.us", [("Ketua RT 05", "/mulai"), ("Ketua RT 05", "/daftar Tebet Timur"), ("Warga", "/wilayah"), ("Warga", "/babin")])
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
for k, rows in out.items():
    print("=====", k)
    for r in rows: print(("> " + r["me"]) if "me" in r else ("< " + r["bot"][:300].replace("\n", " ⏎ ") + (f"  [{', '.join(r['choices'][:6])}]" if r["choices"] else "")))
