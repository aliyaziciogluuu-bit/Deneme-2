// Kendi sahnemiz: gece moru perde, sıcak ampuller, altın mikrofon
export function sahne(sc: any, o: any) {
  const T = o.THREE, p = new T.Mesh(new T.PlaneGeometry(460, 460), new T.ShaderMaterial({ vertexShader: `varying vec2 u; void main(){u=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
    fragmentShader: `varying vec2 u; void main(){ float x=u.x*58.+.35*sin(u.y*7.+u.x*40.); float k=.5+.5*sin(x)*.8+.1*sin(x*2.7+1.); vec3 a=vec3(.105,.055,.20),b=vec3(.30,.13,.44); vec3 c=mix(a,b,k*k); float d=length((u-vec2(.5,.56))*vec2(1.5,1.)); c*=1.25-2.1*d; gl_FragColor=vec4(max(c,vec3(.02,.01,.05)),1.);} ` }));
  p.position.set(0, 70, -110); p.renderOrder = -10; sc.add(p);
  const g = new T.Group(); sc.add(g); const N = 15, Q: any[] = []; for (let i = 0; i <= 40; i++) { const t = i / 40; Q.push([-75 + 150 * t, 152 - 15 * Math.sin(Math.PI * ((t * 2) % 1.0001)), -70]); } o.boru(g, "#2a1c3c", Q, .35);
  for (let i = 0; i < N; i++) { const t = (i + .5) / N, m = new T.Mesh(new T.SphereGeometry(1.9, 20, 14), new T.MeshBasicMaterial({ color: new T.Color(1, .80, .42) })); m.position.set(-75 + 150 * t, 148.6 - 15 * Math.sin(Math.PI * ((t * 2) % 1.0001)), -70); g.add(m); }
  const M = new T.Group(); sc.add(M); M.position.set(0, 59.5, 72); o.boru(M, "#8a6a2a", [[0, -130, 0], [0, -60, 0], [0, -3, 0]], .55); const b = o.kure(M, "#d8a53a", 0, 0, 0, 2.7, 3.7, 2.5); b.rotation.x = .35;
  for (let i = -2; i <= 2; i++) { const h = new T.Mesh(new T.TorusGeometry(2.72 * Math.cos(i * .42), .17, 10, 40), o.mat("#6b4d17")); h.rotation.x = Math.PI / 2 + .35; h.position.set(0, i * 1.25, i * .45); M.add(h); }
}
export function poz(ad: string, t: number, B: number): any {
  const v = Math.max(0, t) / B, s = Math.cos(Math.PI * v), z = Math.exp(-5 * (v % 1));
  if (ad === "kamera") { // 4 çekim: geniş, kadın yakın, solist yakın, geniş
    const P = [0, 1.304, 2.609, 4.40, 99], i = P.findIndex((x, j) => t < P[j + 1]), u = Math.max(0, t - P[i]);
    if (i === 1) return { p: [43 - 4 * u, 94, 106 - 7 * u], h: [23, 85, -4], rol: .06 };
    if (i === 2) return { p: [-16 + 7 * u, 84, 164 - 5 * u], h: [0, 79, 46], rol: -.06 };
    return { p: [i ? 6 - 5 * u : -5 + 5 * u, 90, (i ? 300 : 316) - 9 * u], h: [0, 79, 0], rol: 0 }; }
  const S: any = { solist: [0, 7], bas: [1, 4], kadin: [1, 5], genc: [0, 6] }[ad], y = S[0] ? -s : s;
  const k: any = { neck: { bend: S[1] * y, flex: -3 + 5 * z, twist: 4 * y }, spine: { bend: 2.5 * y } };
  // eller serbest: herkesin kendi hareketi, kollar çoğunlukla aşağıda
  const w = Math.sin(Math.PI * v * .5), asagi = (q: number) => ({ raise: 11 + 2 * q, plane: 15 + 14 * q, elbow: 20 + 7 * q, rotate: 0, turn: 10, wrist: 8 });
  if (ad === "solist") return { ...k, arms: { R: { raise: 20 + 5 * w, plane: 45, elbow: 96 + 10 * z, rotate: -20 + 12 * w, turn: -50, wrist: -6 }, L: asagi(s) } }; // bir eli anlatır, öbürü yanda
  if (ad === "bas") return { ...k, arms: { R: asagi(-s), L: { raise: 26, plane: 22, elbow: 122 + 3 * z, rotate: -66, turn: 10, wrist: 14 } } }; // eli göğsünde
  if (ad === "kadin") return { ...k, bothArms: { raise: 20 + 2 * z, plane: 58, elbow: 78 + 4 * z, rotate: -42, turn: 25, wrist: 8 } }; // eller önde birleşik
  return { ...k, arms: { R: asagi(s), L: asagi(-s) } }; // genç kollarını sallar
}
