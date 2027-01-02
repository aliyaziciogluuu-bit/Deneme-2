// Şeffaf koro: Chimera'nın (MIT) 3B kafası + CC0 gövde; kıyafet, renk, saç ve sahne bizim.
import * as THREE from "three";
import { EffectComposer } from "three/addons/postprocessing/EffectComposer.js";
import { RenderPass } from "three/addons/postprocessing/RenderPass.js";
import { UnrealBloomPass } from "three/addons/postprocessing/UnrealBloomPass.js";
import { initChimera } from "./wasm/chimera.ts";
import rigUrl from "./rig/body.rig.bin?url";
await initChimera();
const [{ Rig }, { pose }, { wearHead }, { RigView }, { VoiceModel }, { PRESETS: BD }, { REST_ARTIC }, { TeleTrack }] = await Promise.all([import("./rig/rig.ts"), import("./rig/pose.ts"), import("./rig/head.ts"), import("./rig/view.ts"), import("./ui/analysis.ts"), import("./ui/body.ts"), import("./ui/render/anatomy3d.ts"), import("./show/tele.ts")]);
const q = new URLSearchParams(location.search), W = +(q.get("w") ?? 540), H = Math.round(W * 16 / 9);
const r = new THREE.WebGLRenderer({ canvas: document.querySelector("canvas")!, antialias: true, preserveDrawingBuffer: true });
r.outputColorSpace = THREE.LinearSRGBColorSpace; r.setSize(W, H); r.sortObjects = true;
const sc = new THREE.Scene(), cam = new THREE.PerspectiveCamera(26, W / H, 20, 3000);
const comp = new EffectComposer(r, new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType })); comp.addPass(new RenderPass(sc, cam)); comp.addPass(new UnrealBloomPass(new THREE.Vector2(W, H), 0.22, 0.35, 0.80));
const C = (h: string) => { const c = new THREE.Color(); c.setStyle(h, THREE.LinearSRGBColorSpace); return new THREE.Vector3(c.r, c.g, c.b); };
const VERT = `attribute vec3 tint,dur; varying vec3 vN,vV,vD; varying float vB; void main(){ vec4 m=modelViewMatrix*vec4(position,1.); vN=normalMatrix*normal; vV=-m.xyz; vB=tint.r; vD=dur; gl_Position=projectionMatrix*m; }`;
// vB bölge: 0 baş, 1 gövde, 2 kol. vD: dinlenme duruşundaki yer (x ileri, y yukarı, z yana)
const FRAG = `uniform vec3 uTen,uKenar,uGom,uYel,uSus; uniform float uArka,uDesen; varying vec3 vN,vV,vD; varying float vB;
void main(){ vec3 n=normalize(vN),v=normalize(vV); if(dot(n,v)<0.) n=-n; float f=max(dot(n,v),0.), l=.5+.5*dot(n,normalize(vec3(-.45,.75,.55))); float az=abs(vD.z);
 bool kol=vB>1.5; float et=dot(vec3(vD.x,vD.y,az)-vec3(20.8,24.2,48.7),vec3(.717,-.486,.5)); float q=dot(vec3(vD.x,vD.y,az)-vec3(30.49,17.57,50.91),vec3(-.154,-.613,.775)); float cz=0.;
 if(kol&&et>9.&&q>-3.5){ float u=clamp((q+2.6-(et-10.)*.45)/7.4,0.,.999)*4., p=fract(u)-.5; float uc=u<1.?17.4:u<2.?18.9:u<3.?18.1:15.9; if(et>uc-1.3*pow(abs(2.*p),4.)) discard; float sn=.10*smoothstep(10.,12.5,et); if(et>10.&&u>.3&&u<3.7&&.5-abs(p)<sn) discard; if(u>.3&&u<3.7) cz=(1.-smoothstep(sn,sn+.16,.5-abs(p)))*smoothstep(9.,10.5,et); }
 bool ten=vB<.5||(!kol&&vD.y>65.2)||(kol&&et>-1.);
 if(ten){ float k=pow(1.-f,2.0); vec3 c=uTen*(.62+.5*l)+uKenar*(k*1.05+.05); c=min(c+uKenar*cz*.6,uKenar*1.05); float a=mix(.90,.98,k); if(vB>.5) a=mix(.9,1.,k); if(uArka>.5) a*=.35; gl_FragColor=vec4(c,a); return; }
 if(uArka>.5) discard;
 vec3 c=uGom;
 if(uDesen<1.5&&uDesen>.5){ float s=kol?fract((az+ (56.-vD.y))/9.5):fract(vD.y/6.2); c=mix(uGom,uSus,smoothstep(.0,.03,s)*(1.-smoothstep(.40,.43,s))); }
 if(uDesen>1.5&&uDesen<2.5){ vec2 p=kol?vec2(vD.x,(az+56.-vD.y)*.7):vec2(vD.z,vD.y); p/=5.2; p.x+=.5*mod(floor(p.y),2.); vec2 q=fract(p)-.5; float an=atan(q.y,q.x), r=length(q); c=mix(uGom,uSus,1.-smoothstep(.0,.05,r-.20-.06*cos(5.*an))); c=mix(c,uGom,1.-smoothstep(.0,.04,r-.07)); }
 if(uDesen>2.5){ float V=max(0.,(vD.y-28.)*.27); bool on=vD.x>-1.; float ic=on?smoothstep(V-.15,V+.15,az):1.; float yk=1.-smoothstep(15.2,15.6,az-max(0.,46.-vD.y)*.25); if(!kol){ c=mix(uGom,uYel,ic*yk*step(vD.y,62.)); float d=on?min(abs(az-V),9.):9.; if(vD.y<62.) c=mix(c,uSus,(1.-smoothstep(.25,.5,d))*step(28.,vD.y)); if(on&&vD.y<28.) c=mix(c,uSus,1.-smoothstep(.55,.75,length(vec2(vD.z,mod(vD.y,6.)-3.)))); } }
 if(!kol&&vD.y<-1.) c=uYel*.45+vec3(.03);
 if(kol&&et>-4.5) c=mix(c,uSus,.85);
 c=c*(.34+.50*l)+(c*.5+.22)*pow(1.-f,2.8)*.75; gl_FragColor=vec4(c,1.); }`;
type Sek = { f: string; t: number; r: number };
type Kisi = { ad: string; bd: "male" | "female"; ten: string; kenar: string; p: [number, number, number]; don: number; b: number; gom: string; yel: string; sus: string; desen: number; sac: (g: THREE.Group, k: number, m: any) => void };
// saç ve şapka: parlak kenarlı yumuşak malzeme
const mat = (h: string, kn = .55) => new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { c: { value: C(h) }, kn: { value: kn } }, vertexShader: `varying vec3 vN,vV; void main(){ vec4 m=modelViewMatrix*vec4(position,1.); vN=normalMatrix*normal; vV=-m.xyz; gl_Position=projectionMatrix*m; }`, fragmentShader: `uniform vec3 c; uniform float kn; varying vec3 vN,vV; void main(){ vec3 n=normalize(vN),v=normalize(vV); if(dot(n,v)<0.) n=-n; float f=max(dot(n,v),0.),l=.5+.5*dot(n,normalize(vec3(-.45,.75,.55))); gl_FragColor=vec4(c*(.36+.68*l)+(c*.6+.4)*pow(1.-f,2.6)*kn,1.); }` });
const kure = (g: THREE.Object3D, h: string, x: number, y: number, z: number, a: number, b = a, c = a) => { const m = new THREE.Mesh(new THREE.SphereGeometry(1, 36, 24), mat(h)); m.position.set(x, y, z); m.scale.set(a, b, c); g.add(m); return m; };
const boru = (g: THREE.Object3D, h: string, P: number[][], R: number) => { const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P.map((p) => new THREE.Vector3(...(p as [number, number, number])))), 40, R, 12), mat(h)); g.add(m); return m; };
const torna = (g: THREE.Object3D, h: string, P: number[][], sz = 1) => { const m = new THREE.Mesh(new THREE.LatheGeometry(P.map((p) => new THREE.Vector2(p[0], p[1])), 56), mat(h)); m.scale.z = sz; g.add(m); return m; };
const kabukYap = (head: any, model: any, y1: number) => (g: THREE.Object3D, h: string, sinir: (a: number) => number, kal = .9, dalga = 0) => { // a: önden açı (0..pi), sinir: saçın indiği yükseklik (kafanın kendi cm'i)
  const P: number[] = [], I: number[] = [], nA = 120, nR = 34; for (let i = 0; i <= nR; i++) for (let j = 0; j <= nA; j++) { const a = -Math.PI + 2 * Math.PI * j / nA, yb = sinir(Math.abs(a)), u = i / nR, y = yb + (y1 - .02 - yb) * (1 - Math.pow(1 - u, 2)); const p = u > .999 ? { x: .3, z: 0 } : (head.head.skinAt(model, y, a) ?? { x: .3, z: 0 });
    const d = new THREE.Vector3(p.x + .5, (y - y1 * .6) * .9, p.z).normalize(), kk = kal * (1 - .8 * Math.pow(1 - u, 9)) + dalga * Math.sin(a * 13 + 2.2 * Math.sin(u * 5)) * Math.min(1, u * 5) * (1 - u); P.push(p.x + d.x * kk, y + d.y * kk, p.z + d.z * kk); }
  for (let i = 0; i < nR; i++) for (let j = 0; j < nA; j++) { const p = i * (nA + 1) + j; I.push(p, p + nA + 1, p + 1, p + 1, p + nA + 1, p + nA + 2); }
  const q = new THREE.BufferGeometry(); q.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); q.setIndex(I); q.computeVertexNormals(); const m = new THREE.Mesh(q, mat(h)); g.add(m); return m; };
(window as any).THREE = THREE;
const { KISILER } = await import("./kisiler.ts");
const ekip = await Promise.all((KISILER as Kisi[]).map(async (k) => {
  const rig = await Rig.load(rigUrl), model = new VoiceModel(BD[k.bd], 48000), head = wearHead(rig, model, { look: { inner: 1.7, bone: 1, outline: .7, skin: 0, features: 2.2 } }), view = new RigView(rig), v: any = view;
  const un = (b: number) => ({ uTen: { value: C(k.ten) }, uKenar: { value: C(k.kenar) }, uGom: { value: C(k.gom) }, uYel: { value: C(k.yel) }, uSus: { value: C(k.sus) }, uDesen: { value: k.desen }, uArka: { value: b } });
  v.front.material = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, uniforms: un(0), transparent: true, side: THREE.FrontSide });
  v.back.material = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, uniforms: un(1), transparent: true, side: THREE.BackSide, depthWrite: false });
  // her dörtgen: ten mi, kumaş mı?
  const T = v.geo.getAttribute("tint"), A = T.array as Float32Array, D = new Float32Array(18 * rig.nq);
  for (let f = 0; f < rig.nq; f++) {
    let bas = false; const say: Record<string, number> = {};
    for (let j = 0; j < 4; j++) { const i = rig.quads[4 * f + j]; if (i >= rig.bodyVertices) bas = true; for (let m = 0; m < rig.INF; m++) { const n = rig.bones[rig.skinIndex[rig.INF * i + m]].name; say[n] = (say[n] ?? 0) + rig.skinWeight[rig.INF * i + m]; } }
    const b = Object.entries(say).sort((p, q) => q[1] - p[1])[0][0], R = bas ? 0 : /arm|hand|elbow/.test(b) ? 2 : 1;
    for (let j = 0; j < 6; j++) { A[3 * (6 * f + j)] = R; const i = v.corner[6 * f + j]; D.set(rig.rest.subarray(3 * i, 3 * i + 3), 3 * (6 * f + j)); }
  }
  T.needsUpdate = true; v.geo.setAttribute("dur", new THREE.BufferAttribute(D, 3));
  const g = new THREE.Group(); g.add(view.group, head.mount); g.position.set(...k.p); g.rotation.y = -Math.PI / 2 + k.don; g.scale.setScalar(k.b); sc.add(g); head.resize(W, H); head.head.gazeAtCamera = true;
  const sac = new THREE.Group(); sac.renderOrder = 1; head.mount.add(sac); k.sac(sac, model.tract.scale, { kure, boru, torna, kabuk: kabukYap(head, model, head.head.headShape(model).y1), mat, THREE, model, head });
  return { k, rig, model, head, view, g, sac, tmp: new Float32Array(3 * rig.n), tr: [] as { s: Sek; t: any }[] };
}));
[...ekip].sort((a, b) => a.k.p[2] - b.k.p[2]).forEach((e, i) => { const o = 10 + 20 * i, v: any = e.view; v.back.renderOrder = o; v.front.renderOrder = o + 1; v.front.material.transparent = true;
  e.head.mount.traverse((m: any) => { if (m.isMesh || m.isLineSegments2) { m.renderOrder = o + 2; m.frustumCulled = false; } }); e.sac.traverse((m: any) => { if (m.isMesh) { m.material.transparent = true; m.renderOrder = o + 3; } }); });
const S: any = await fetch("/koro/ses.json").then((x) => x.ok ? x.json() : null).catch(() => null);
if (S) for (const e of ekip) for (const s of (S.sek[e.k.ad] ?? []) as Sek[]) e.tr.push({ s, t: new TeleTrack(await (await fetch("/koro/" + s.f)).arrayBuffer()) });
const { sahne, poz } = await import("./sahne.ts"); sahne(sc, { mat, kure, boru, torna, THREE, C });
(window as any).bilgi = () => ekip.map((e) => ({ ad: e.k.ad, n: e.rig.n, k: e.model.tract.scale, s: e.head.s, kemik: e.rig.bones.map((b) => b.name) }));
ekip.forEach((e, i) => { const f: any = e.head.head.face, u0 = f.update.bind(f); f.update = (tele: any, dt: number) => { u0(tele, dt); const t = (globalThis as any).SIMDI, T = tele?.t, ses = !!T && T.outRms > .004 && T.f0 > 30; // kaş ve göz: zamana bağlı, her çizimde aynı
  const p = ((t + i * .83 + 1.3) % (2.7 + .23 * i)) / .17; f.lid = p < 1 ? Math.sin(Math.PI * p) : 0; { const h = ses ? .55 + .40 * Math.sin(t * 1.9 + i) : .30 + .25 * Math.sin(t * 1.3 + i * 1.9); f.kas = (f.kas ?? h) + (h - (f.kas ?? h)) * (1 - Math.exp(-dt / .16)); f.brow = f.kas; } f.lookUp *= .3; }; });
(window as any).ciz = (t: number, dt = 1 / 30, yaz = true) => { (globalThis as any).SIMDI = t;
  const K = (poz as any)("kamera", t, S?.B ?? .65); cam.position.set(...(K.p as [number, number, number])); cam.lookAt(...(K.h as [number, number, number])); cam.rotateZ(K.rol ?? 0); cam.updateMatrixWorld(); for (const e of ekip) e.g.updateMatrixWorld(true);
  for (const e of ekip) {
    let a: any = { ...REST_ARTIC }, tele: any = null, son = null as any;
    for (const { s, t: tr } of e.tr) { const u = (t - s.t) * s.r; if (u >= 0 && u <= tr.duration && (!son || s.t > son)) { tele = tr.message(tr.indexAt(u)); a = VoiceModel.articFromArray(tele.t.artic); son = s.t; } }
    if (tele) { a = { ...a, jaw: Math.min(1, a.jaw * 1.45 + .03), lipAp: Math.min(1, a.lipAp * 1.35 + .02), lipWidth: Math.min(1, a.lipWidth + .1) }; }
    else a = { ...a, lipWidth: 1, lipAp: .10 + .05 * Math.sin(t * 2.1 + e.k.p[0]), jaw: .06 }; // susan gülümser
    { // ses başlarken ve susarken ağız bir anda değişmez, yumuşak geçer
      const E = e as any, yeni = son !== E.sonKay; if (yeni) { E.sonKay = son; E.gec = .16; } E.gec = Math.max(0, (E.gec ?? 0) - dt); const c = 1 - Math.exp(-dt / (E.gec > 0 ? .055 : .012)), o = E.agiz ?? a, s: any = { ...a };
      for (const q of Object.keys(a)) if (typeof a[q] === "number" && typeof o[q] === "number") s[q] = o[q] + (a[q] - o[q]) * c; E.agiz = s; a = s; }
    if (!S && t >= 0) a = { ...REST_ARTIC, jaw: .55, lipAp: .6 };
    { const d = cam.position.distanceTo(new THREE.Vector3(e.k.p[0], 78, e.k.p[2])), f = Math.max(.42, Math.min(1, 190 / d)); e.head.setLook({ inner: 1.15 * f, bone: Math.min(.8, 1.0 * f), outline: .7 * f, shell: 0, skin: 0, features: 2.2 * Math.max(.62, f) }); }
    e.rig.pose(pose(poz(e.k.ad, t, S?.B ?? .65) as any)); e.rig.skin(e.tmp); e.head.update(cam, a, tele, dt); e.head.face(e.tmp, e.view.posed); e.view.update();
  }
  if (yaz) comp.render(); return true;
};
(window as any).ekip = ekip;
(window as any).hazir = true;
