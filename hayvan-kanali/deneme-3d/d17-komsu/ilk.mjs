// ilk kare: Şükran Teyze'nin penceresinden; node ilk.mjs çıktı.png genişlik
import { createRequire } from "module"; import fs from "fs"; const require = createRequire("/opt/node22/lib/node_modules/"); const pw = require("playwright");
const [, , o, w = "540"] = process.argv, b = await pw.chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] }), p = await b.newPage({ viewport: { width: +w, height: Math.round(w * 16 / 9) } });
p.on("pageerror", (e) => console.log("HATA", e.message)); await p.goto(`http://127.0.0.1:5199/koro.html?w=${w}`); await p.waitForFunction("window.hazir", null, { timeout: 40000 });
const d = await p.evaluate(() => { const T = THREE, by = (a) => ekip.find((e) => e.k.ad === a), Y = { k1: [0, -4, 62, 1.12], solist: [-35, -4, 20, 1], kadin: [36, -4, 20, 1], davulcu: [-46, -4, -30, 1], bas: [1, -4, -18, 1], k2: [47, -4, -32, 1], genc: [-24, -4, -72, 1], k3: [25, -4, -74, 1], k4: [64, -4, -92, 1] };
  for (const [a, [x, y, z, s]] of Object.entries(Y)) { const e = by(a); e.g.position.set(x, y, z); e.g.scale.multiplyScalar(s); e.k.p = [x, y, z]; }
  const sc = by("k1").g.parent, g = new T.Group(); sc.add(g); // terlik
  const V = `varying vec3 vN,vV; void main(){ vec4 m=modelViewMatrix*vec4(position,1.); vN=normalMatrix*normal; vV=-m.xyz; gl_Position=projectionMatrix*m; }`, F = `uniform vec3 c; varying vec3 vN,vV; void main(){ vec3 n=normalize(vN),v=normalize(vV); if(dot(n,v)<0.) n=-n; float l=.5+.5*dot(n,normalize(vec3(-.45,.75,.55))); gl_FragColor=vec4(c*(.30+.55*l)+.12*pow(1.-max(dot(n,v),0.),2.5),1.); }`;
  const M = (h) => { const c = new T.Color(); c.setStyle(h, T.LinearSRGBColorSpace); return new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { c: { value: c } }, vertexShader: V, fragmentShader: F }); }, ek = (q, h) => { const m = new T.Mesh(q, M(h)); m.renderOrder = 400; g.add(m); return m; };
  const s = new T.Shape(); s.moveTo(0, -13); s.bezierCurveTo(6, -13, 5.5, -5, 5, -1); s.bezierCurveTo(7.5, 6, 6, 13, 0, 13); s.bezierCurveTo(-6, 13, -7.5, 6, -5, -1); s.bezierCurveTo(-5.5, -5, -6, -13, 0, -13);
  ek(new T.ExtrudeGeometry(s, { depth: 2, bevelSize: .6, bevelThickness: .6, bevelSegments: 4, curveSegments: 30 }), "#f4d9a8"); const t = ek(new T.ExtrudeGeometry(s, { depth: .5, bevelEnabled: false, curveSegments: 30 }), "#d8466e"); t.scale.set(.86, .9, 1); t.position.z = 2.5;
  const b = ek(new T.CylinderGeometry(6.6, 6.9, 10, 40, 1, true, -Math.PI / 2, Math.PI), "#e0245e"); b.position.set(0, 5.5, 2.2); b.scale.z = .95; const pn = ek(new T.SphereGeometry(2.6, 24, 18), "#fff1c9"); pn.position.set(0, 5, 9.4);
   globalThis.TER = g;
  globalThis.KAM = { p: [6, 268, 300], h: [1, 80, 12], rol: -.04 };
  { const c = new T.PerspectiveCamera(26, 9 / 16, 20, 3000); c.position.set(...KAM.p); c.lookAt(...KAM.h); c.rotateZ(KAM.rol); c.updateMatrixWorld(); c.updateProjectionMatrix(); const e = new T.Vector3(.02, .74, .5).unproject(c).sub(c.position).normalize(); g.position.copy(c.position).addScaledVector(e, 150); g.scale.setScalar(.66); } g.lookAt(...KAM.p); g.rotateZ(1.05); g.rotateX(-.35); g.rotateY(.3);
  const pz = (a) => { const i = Object.keys(Y).indexOf(a), k = { neck: { flex: -24 + 2 * (i % 3), bend: [6, -7, 8, -9, 4, 9, -5, 6, 14][i], twist: [0, 8, -8, 12, 0, -12, 6, -6, -8][i] }, spine: { flex: -5, bend: 0 } };
    if (a === "k1") return { ...k, neck: { flex: -26, bend: 5, twist: 0 }, bothArms: { shrug: 10, raise: 40, plane: 30, elbow: 126, rotate: 48, turn: -30, wrist: -12 } };
    if (a === "solist" || a === "k2" || a === "genc") return { ...k, bothArms: { shrug: 14, raise: 38, plane: 30, elbow: 128, rotate: 58, turn: -30, wrist: -12 } };
    if (a === "kadin") return { ...k, bothArms: { raise: 34, plane: 70, elbow: 128, rotate: -30, turn: 10, wrist: 8 } };
    return { ...k, bothArms: { shrug: 8, raise: 26, plane: 25, elbow: 105, rotate: 50, turn: -20, wrist: -10 } }; };
  globalThis.POZ = pz; for (let j = 30; j >= 0; j--) ciz(3.6 - j / 30, 1 / 30, j === 0); return document.querySelector("canvas").toDataURL("image/png"); });
fs.writeFileSync(o, Buffer.from(d.split(",")[1], "base64")); await b.close(); console.log("TAMAM");
