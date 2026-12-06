import { chromium } from "playwright-core";
const b = await chromium.launch({ executablePath: process.env.CHROME, args: ["--no-sandbox", "--allow-file-access-from-files"] });
const p = await b.newPage({ viewport: { width: 856, height: 600 }, deviceScaleFactor: 2 });
for (const n of ["b1-telegram-lapor", "b2-telegram-info", "b3-whatsapp-pribadi", "b4-whatsapp-grup"]) { await p.goto(`file://${process.cwd()}/${n}.html`); await p.waitForTimeout(300); await p.screenshot({ path: `/home/kim/simulasi-ujian-sigap/gambar/${n}.png`, fullPage: true }); console.log(n, await p.evaluate(() => document.documentElement.scrollHeight)); }
await b.close();
