// Gece Galata: kule, ışıklı evler, yıldızlar, ay, su. Hepsi elle kuruldu.
let D: any = {};
export function sahne(sc: any, o: any) {
  const T = o.THREE, rnd = ((s) => () => (s = (s * 16807) % 2147483647) / 2147483647)(7);
  const gok = new T.Mesh(new T.PlaneGeometry(2400, 1500), new T.ShaderMaterial({ depthWrite: false, vertexShader: `varying vec2 u; void main(){u=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
    fragmentShader: `varying vec2 u; float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);} void main(){ float y=clamp((u.y-.38)/.5,0.,1.); vec3 c=mix(vec3(.62,.24,.40),vec3(.26,.12,.42),smoothstep(0.,.28,y)); c=mix(c,vec3(.045,.05,.20),smoothstep(.2,.95,y)); vec2 g=u*vec2(230.,144.),f=fract(g)-.5; float r=h(floor(g)); float s=step(.94,r)*smoothstep(.14,.0,length(f-vec2(h(floor(g)+3.)-.5,h(floor(g)+9.)-.5)*.6)); c+=s*smoothstep(.25,.6,y)*(.35+.6*h(floor(g)+5.)); vec2 m=(u-vec2(.575,.735))*vec2(1.6,1.); float d=length(m); c+=vec3(1.,.92,.70)*(smoothstep(.026,.0245,d)*.85+.10*exp(-d*22.)); gl_FragColor=vec4(c,1.);}` }));
  gok.position.set(0, 190, -620); gok.renderOrder = -20; sc.add(gok);
  const B = new T.Group(); sc.add(B); const kutu = new T.BoxGeometry(1, 1, 1);
  const ev = (x: number, y: number, z: number, w: number, h: number, renk: string, cati: string, kat: number, sut: number) => { const m = new T.Mesh(kutu, o.mat(renk, .12)); m.position.set(x, y + h / 2, z); m.scale.set(w, h, 24); B.add(m); const c = new T.Mesh(new T.ConeGeometry(w * .78, w * .34, 4), o.mat(cati, .2)); c.position.set(x, y + h + w * .17, z); c.rotation.y = Math.PI / 4; c.scale.z = .6; B.add(c);
    for (let i = 0; i < kat; i++) for (let j = 0; j < sut; j++) { const yan = rnd() < .68, p = new T.Mesh(new T.PlaneGeometry(w / sut * .46, h / kat * .52), new T.MeshBasicMaterial({ color: yan ? new T.Color(1, .66 + .16 * rnd(), .26 + .14 * rnd()) : new T.Color(.10, .07, .16) })); p.position.set(x + (j - (sut - 1) / 2) * w / sut * .92, y + h * (i + .5) / kat, z + 12.4); B.add(p); } };
  const R = ["#5a3350", "#6b3d3f", "#4a3763", "#734a3a", "#3f3a63"], Ç = ["#7a2f2f", "#5d2740", "#8a3c2c"];
  for (let s = 0; s < 3; s++) for (let i = 0; i < 15; i++) { const w = 30 + 12 * rnd(), x = -270 + i * 38 + 12 * rnd() + s * 9; if (Math.abs(x + 4) < 24 && s === 0) continue; ev(x, -40 + 52 * (2 - s) - Math.abs(x + 60) * .12, -330 + s * 62 - 40, w, 52 + 34 * rnd(), R[(i * 3 + s) % 5], Ç[(i + s) % 3], 3 + (i % 2), 3); }
  // Galata Kulesi
  const K = new T.Group(); K.position.set(-4, 28, -330); K.scale.setScalar(1.06); sc.add(K); const sil = (r1: number, r2: number, h: number, y: number, c: string) => { const m = new T.Mesh(new T.CylinderGeometry(r1, r2, h, 40), o.mat(c, .25)); m.position.y = y; K.add(m); };
  sil(24, 27, 150, 75, "#86604f"); sil(28, 26, 7, 152, "#a67a5c"); sil(22, 23, 24, 167, "#936a55"); sil(27, 25, 5, 181, "#a67a5c"); const kon = new T.Mesh(new T.ConeGeometry(25, 56, 40), o.mat("#3c4a78", .5)); kon.position.y = 211; K.add(kon); sil(.9, .9, 20, 246, "#f0c14b");
  const pen = (r: number, y: number, n: number, w: number, h: number, hep = false) => { for (let i = 0; i < n; i++) { const a = -1.2 + 2.4 * i / (n - 1); if (!hep && rnd() < .2) continue; const p = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ color: new T.Color(1, .74, .34) })); p.position.set(r * Math.sin(a), y, r * Math.cos(a)); p.rotation.y = a; K.add(p); } };
  pen(23.2, 167, 8, 4.4, 12, true); pen(25.3, 128, 5, 4, 9); pen(25.9, 98, 5, 4, 9); pen(26.4, 68, 5, 4, 9);
  // sahne basamakları + ışık şeridi
  for (const [y, z, w] of [[-84, 46, 190], [-53, -12, 210], [-24, -54, 210]]) { const m = new T.Mesh(new T.CylinderGeometry(w * .62, w * .64, 10, 90, 1, false), o.mat("#2a1e3e", .5)); m.scale.z = .30; m.position.set(0, y - 2, z); sc.add(m); const h = new T.Mesh(new T.TorusGeometry(w * .635, .9, 8, 120), new T.MeshBasicMaterial({ color: new T.Color(1, .76, .36) })); h.rotation.x = Math.PI / 2; h.scale.y = .30; h.position.set(0, y + 3, z); sc.add(h); }
  const zem = new T.Mesh(new T.PlaneGeometry(1600, 700), new T.MeshBasicMaterial({ color: new T.Color(.055, .035, .11) })); zem.rotation.x = -Math.PI / 2; zem.position.set(0, -92, 0); sc.add(zem);
}
export function poz(ad: string, t: number, B: number): any {
  const v = Math.max(0, t) / B, s = Math.cos(Math.PI * v), z = Math.exp(-5 * (v % 1)), w = Math.sin(Math.PI * v * .5);
  if (ad === "kamera") return (globalThis as any).KAM?.(t) ?? { p: [-14, 118, 520], h: [0, 106, 0], rol: 0 };
  const i = ["solist", "bas", "kadin", "genc", "davulcu", "k1", "k2", "k3", "k4"].indexOf(ad), y = i % 2 ? -s : s;
  const k: any = { neck: { bend: 6 * y, flex: -3 + 5 * z, twist: 4 * y }, spine: { bend: 3 * y } };
  const as = (q: number) => ({ raise: 11 + 2 * q, plane: 15 + 14 * q, elbow: 20 + 7 * q, rotate: 0, turn: 10, wrist: 8 });
  if (ad === "solist") return { ...k, arms: { R: { raise: 20 + 5 * w, plane: 45, elbow: 96 + 10 * z, rotate: -20 + 12 * w, turn: -50, wrist: -6 }, L: as(s) } };
  if (ad === "bas") return { ...k, arms: { R: as(-s), L: { raise: 26, plane: 22, elbow: 122 + 3 * z, rotate: -66, turn: 10, wrist: 14 } } };
  if (ad === "kadin" || ad === "k2") return { ...k, bothArms: { raise: 20 + 2 * z, plane: 58, elbow: 78 + 4 * z, rotate: -42, turn: 25, wrist: 8 } };
  if (ad === "davulcu") return { ...k, arms: { R: { raise: 30, plane: 62, elbow: 112 + 8 * z, rotate: -8, turn: -20, wrist: -10 }, L: as(s) } };
  return { ...k, arms: { R: as(s), L: as(-s) } };
}
