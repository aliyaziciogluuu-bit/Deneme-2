import { createRequire } from "module"; import fs from "fs"; const require = createRequire("/opt/node22/lib/node_modules/"); const pw = require("playwright");
const o = process.argv[2]; fs.mkdirSync(o, { recursive: true }); const T = { solist: 7.0, bas: 28.2, kadin: 14.4, genc: 19.2, davulcu: 24.5, k1: 3.1, k2: 30.2, k3: 27.0, k4: 26.2 };
const b = await pw.chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] }), p = await b.newPage({ viewport: { width: 540, height: 960 } });
await p.goto("http://127.0.0.1:5199/koro.html?w=540"); await p.waitForFunction("window.hazir", null, { timeout: 40000 });
for (const [ad, t] of Object.entries(T)) { await p.evaluate(([ad, t]) => { const e = ekip.find((x) => x.k.ad === ad), q = e.k.p; for (const x of ekip) x.g.visible = x === e; globalThis.KAM = { p: [q[0] * .55 + 4, q[1] + 84, q[2] + 190], h: [q[0], q[1] + 72, q[2]], rol: 0 }; for (let j = 30; j >= 0; j--) ciz(t - j / 30, 1 / 30, j === 0); }, [ad, t]);
  const d = await p.evaluate("document.querySelector('canvas').toDataURL('image/png')"); fs.writeFileSync(`${o}/${ad}.png`, Buffer.from(d.split(",")[1], "base64")); }
await b.close(); console.log("TAMAM");
