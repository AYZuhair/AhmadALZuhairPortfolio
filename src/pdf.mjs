// Renders src/print.html to the PDF with Chrome. Needs: npm i playwright (and Google Chrome).
import { chromium } from "playwright";
import { fileURLToPath } from "node:url";
const here = new URL(".", import.meta.url);
const b = await chromium.launch({ channel: "chrome" });
const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
await p.goto(new URL("print.html", here).href);
await p.evaluate(() => Promise.all([document.fonts.ready, ...[...document.images].map(i => i.decode().catch(() => {}))]));
await p.pdf({ path: fileURLToPath(new URL("../Ahmad-AL-Zuhair-Portfolio.pdf", here)), width: "1280px", height: "720px", printBackground: true });
await p.goto(new URL("cv.html", here).href);
await p.evaluate(() => document.fonts.ready);
await p.pdf({ path: fileURLToPath(new URL("../Ahmad-Al-Zuhair-CV.pdf", here)), preferCSSPageSize: true, printBackground: true });
await b.close();
