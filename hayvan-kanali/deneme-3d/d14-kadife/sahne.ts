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
// çekim planı: [başlangıç ölçüsü, kamera1, bakış1, kamera2, bakış2, yatıklık]. Ölçü 13 = video başı, 1 ölçü 1,034 sn
const PL: any[] = [
  [13, [-14, 118, 590], [0, 106, 0], [-4, 108, 400], [0, 96, 0], 0],
  [15, [-104, 112, 126], [-55, 103, -16], [-92, 111, 108], [-55, 104, -16], .05],
  [17, [20, 84, 214], [0, 74, 46], [12, 82, 184], [0, 75, 46], .02],
  [19, [-60, 92, 226], [-4, 78, 40], [-34, 88, 214], [-2, 78, 40], -.03],
  [21, [50, 108, 250], [8, 88, 15], [28, 104, 236], [6, 88, 15], .03],
  [23.5, [6, 82, 190], [0, 74, 46], [0, 80, 172], [0, 75, 46], 0],
  [25.25, [70, 84, 200], [40, 75, 34], [58, 82, 168], [41, 75, 34], .03],
  [28, [-88, 118, 128], [-54, 104, -16], [-82, 116, 110], [-54, 104, -16], .05],
  [29, [-50, 100, 236], [-10, 88, 20], [-34, 97, 222], [-9, 88, 20], -.03],
  [31, [40, 94, 276], [20, 80, 40], [28, 91, 256], [20, 80, 40], .02],
  [33, [-10, 82, 180], [0, 75, 46], [-2, 81, 166], [0, 75, 46], 0],
  [34.5, [-112, 108, 116], [-54, 104, -16], [-98, 108, 104], [-54, 104, -16], -.04],
  [35.5, [-120, 124, 480], [0, 98, 0], [-50, 120, 470], [0, 99, 0], -.02],
  [38, [62, 166, 190], [30, 110, -25], [40, 162, 178], [28, 111, -25], .03],
  [39.5, [-74, 92, 196], [-41, 80, 34], [-60, 90, 172], [-41, 80, 34], -.03],
  [41.5, [110, 118, 246], [46, 79, 10], [88, 112, 234], [46, 79, 10], .03],
  [43, [40, 60, 420], [0, 112, 0], [20, 58, 400], [0, 114, 0], .03],
  [45, [6, 92, 300], [0, 86, 20], [-14, 118, 590], [0, 106, 0], 0], [99]];
function kam(t: number, B: number) { if ((globalThis as any).KAM) return (globalThis as any).KAM; const b = 13 + (t - .02) / (2 * B); let i = 0; while (i < PL.length - 2 && PL[i + 1][0] <= b + 1e-6) i++; const s = PL[i], e = i === PL.length - 2 ? 47 : PL[i + 1][0]; let u = Math.max(0, Math.min(1, (b - s[0]) / (e - s[0]))); if (i === PL.length - 2) u = u * u * (3 - 2 * u); const K = (p: number[], q: number[]) => p.map((x, j) => x + (q[j] - x) * u); return { p: K(s[1], s[3]), h: K(s[2], s[4]), rol: s[5] }; }
export function poz(ad: string, t: number, B: number): any {
  if (ad === "kamera") return kam(t, B);
  if ((globalThis as any).POZ) return (globalThis as any).POZ(ad, t);
  // doğal salınım: 4 vuruşluk yavaş yaylanma + düzensiz küçük kaymalar + yumuşak vuruş; herkesin zamanı ve ölçüsü ayrı, hiçbir yerde sıçrama yok
  const v = t / B, i = ["solist", "bas", "kadin", "genc", "davulcu", "k1", "k2", "k3", "k4"].indexOf(ad), T = 2 * Math.PI;
  const f = [0, .9, 2.6, 4.1, 1.7, 3.3, 5.2, .4, 2.1][i], g = [1, .75, 1, 1.2, 1.1, .9, .85, .8, .9][i], sn = Math.sin;
  const S = (d = 0) => sn(T * (v - d) / 4 + f) * g, n = (k: number) => .6 * sn(t * (.83 + .07 * i) + k * 2.1 + i * 1.7) + .4 * sn(t * (1.31 + .05 * i) + k * 3.7 + i * .9);
  const Z = Math.pow(.5 + .5 * Math.cos(T * (v - .08 - .03 * (i % 4))), 1.5), w = sn(T * v / 8 + f);
  // gövde önce, boyun biraz sonra gelir
  const k: any = { spine: { bend: 2.0 * S() + .6 * n(1) }, neck: { bend: 2.6 * S(.35) + 1.4 * n(2), flex: -2 + 1.5 * Z * g + 1.8 * n(3), twist: 4.0 * n(4) + 1.6 * S(.6) } };
  const as = (q: number) => ({ raise: 11 + 1.5 * q, plane: 15 + 9 * q, elbow: 21 + 5 * q, rotate: 0, turn: 10, wrist: 8 });
  if (ad === "solist") return { ...k, arms: { R: { raise: 21 + 4 * w, plane: 45 + 4 * n(5), elbow: 99 + 7 * S(.2), rotate: -20 + 10 * w, turn: -50, wrist: -6 + 4 * n(6) }, L: as(S(.5)) } };
  if (ad === "bas") return { ...k, arms: { R: as(S(.5)), L: { raise: 26, plane: 22, elbow: 123 + 1.5 * S(.3), rotate: -66, turn: 10, wrist: 14 } } };
  if (ad === "kadin" || ad === "k2") return { ...k, bothArms: { raise: 21 + S(.3), plane: 58, elbow: 80 + 2 * S(.4), rotate: -42, turn: 25, wrist: 8 } };
  if (ad === "k1") return { ...k, neck: { ...k.neck, flex: -4 + 3.5 * w + 1.2 * n(3) }, bothArms: { raise: 25 + S(.3), plane: 46, elbow: 122 + 3 * w, rotate: -40, turn: 20, wrist: 4 } }; // klarnet tutar gibi
  return { ...k, arms: { R: as(S(.4)), L: as(-S(.5)) } };
}
