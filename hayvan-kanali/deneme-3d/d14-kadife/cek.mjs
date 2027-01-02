// node cek.mjs ÇIKTI kareler(json) genişlik [port]
import { createRequire } from "module"; import fs from "fs"; const require = createRequire("/opt/node22/lib/node_modules/"); let pw; try { pw = require("playwright"); } catch { pw = (await import("playwright")).default; }
const [, , cikti, kr, w, port = "5199"] = process.argv; fs.mkdirSync(cikti, { recursive: true });
const b = await pw.chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] }); const p = await b.newPage({ viewport: { width: +w, height: Math.round(w * 16 / 9) } });
p.on("pageerror", (e) => console.log("HATA", e.message)); p.on("console", (m) => { if (m.type() === "error") console.log("KONSOL", m.text()); });
await p.goto(`http://127.0.0.1:${port}/koro.html?w=${w}`); await p.waitForFunction("window.hazir", null, { timeout: 40000 });
if (process.env.BILGI) console.log(JSON.stringify(await p.evaluate("bilgi()")));
const K = eval(kr); for (let j = 40; j > 0; j--) await p.evaluate(`ciz(${(K[0] - j) / 30},1/30,false)`);
let once = null; for (const i of K) { if (once !== null && i !== once + 1) for (let j = 12; j > 0; j--) await p.evaluate(`ciz(${(i - j) / 30},1/30,false)`); once = i; await p.evaluate(`ciz(${i}/30)`); const d = await p.evaluate("document.querySelector('canvas').toDataURL('image/png')"); fs.writeFileSync(`${cikti}/k${String(i).padStart(4, "0")}.png`, Buffer.from(d.split(",")[1], "base64")); }
await b.close(); console.log("TAMAM", K.length);
