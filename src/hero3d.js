// Живая 3D-сцена первого экрана: глянцевый щит, орбиты, «микробы», частицы.
// Если WebGL недоступен или CDN не загрузился, остаётся SVG-иллюстрация.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const host = document.querySelector('.hero-art');
const canvas = document.getElementById('hero3d');
if (host && canvas) start();

function start() {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const small = innerWidth < 700;
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  } catch (e) { return; }
  renderer.setPixelRatio(Math.min(devicePixelRatio, small ? 1.5 : 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.1;
  renderer.outputColorSpace = THREE.SRGBColorSpace;

  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), .04).texture;
  const cam = new THREE.PerspectiveCamera(34, 1, .1, 100);
  cam.position.set(0, .2, 9);

  const phys = (color, o = {}) => new THREE.MeshPhysicalMaterial({ color, roughness: .28, metalness: .05, clearcoat: 1, clearcoatRoughness: .15, ...o });
  const TEAL = 0x3CC6BC, PURPLE = 0x5B45B8, LAV = 0x9C8BFF;

  const root = new THREE.Group(); scene.add(root);

  // щит
  const shape = (k = 1) => {
    const s = new THREE.Shape();
    s.moveTo(0, 1.25 * k); s.lineTo(1.0 * k, .9 * k); s.lineTo(1.0 * k, .1 * k);
    s.quadraticCurveTo(.95 * k, -.9 * k, 0, -1.32 * k);
    s.quadraticCurveTo(-.95 * k, -.9 * k, -1.0 * k, .1 * k); s.lineTo(-1.0 * k, .9 * k); s.closePath();
    return s;
  };
  const ext = (k, depth, bevel) => {
    const g = new THREE.ExtrudeGeometry(shape(k), { depth, bevelEnabled: true, bevelThickness: bevel, bevelSize: bevel, bevelSegments: 10, curveSegments: 48 });
    g.center(); return g;
  };
  const shield = new THREE.Group();
  shield.add(new THREE.Mesh(ext(1, .32, .14), phys(TEAL, { iridescence: .35, iridescenceIOR: 1.3 })));
  const inner = new THREE.Mesh(ext(.76, .1, .06), phys(PURPLE, { roughness: .22 }));
  inner.position.z = .3; shield.add(inner);
  const cm = phys(0xffffff, { emissive: 0xffffff, emissiveIntensity: .15 });
  const tube = (a, b) => {
    const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.LineCurve3(a, b), 8, .1, 20), cm);
    shield.add(m);
  };
  const p1 = new THREE.Vector3(-.4, .0, .45), p2 = new THREE.Vector3(-.1, -.32, .45), p3 = new THREE.Vector3(.45, .32, .45);
  tube(p1, p2); tube(p2, p3);
  for (const p of [p1, p2, p3]) { const b = new THREE.Mesh(new THREE.SphereGeometry(.1, 24, 16), cm); b.position.copy(p); shield.add(b); }
  root.add(shield);

  // орбиты
  const rings = [];
  const ringDefs = [[2.05, .018, LAV, [1.25, .25, 0]], [2.5, .014, TEAL, [1.45, -.5, .2]], [2.95, .01, 0xffffff, [1.1, .6, -.1]]];
  for (const [R, r, c, rot] of ringDefs) {
    const g = new THREE.Group(); g.rotation.set(...rot);
    g.add(new THREE.Mesh(new THREE.TorusGeometry(R, r, 16, 200), phys(c, { emissive: c, emissiveIntensity: .25, transparent: true, opacity: .85 })));
    const bead = new THREE.Mesh(new THREE.SphereGeometry(r * 5.5, 24, 16), phys(c, { emissive: c, emissiveIntensity: .4 }));
    bead.position.x = R; g.add(bead);
    root.add(g); rings.push(g);
  }

  // «микробы»
  const microbe = (r, body, tip) => {
    const g = new THREE.Group();
    g.add(new THREE.Mesh(new THREE.SphereGeometry(r, 32, 24), phys(body, { roughness: .35 })));
    const n = 12;
    for (let i = 0; i < n; i++) {
      const y = 1 - (i + .5) / n * 2, rr = Math.sqrt(1 - y * y), a = i * 2.39996;
      const d = new THREE.Vector3(Math.cos(a) * rr, y, Math.sin(a) * rr);
      const t = new THREE.Mesh(new THREE.SphereGeometry(r * .2, 16, 12), phys(tip));
      t.position.copy(d.multiplyScalar(r * 1.3)); g.add(t);
    }
    return g;
  };
  const microbes = [];
  const mDefs = [[-3.1, 1.5, -.5, .22], [3.2, 1.9, -1, .17], [-2.6, -1.8, .3, .19], [3.0, -1.4, .5, .25], [-.6, 2.7, -1.5, .13], [1.4, -2.6, -.8, .15], [-3.6, .1, -2, .12]];
  mDefs.forEach(([x, y, z, r], i) => {
    const m = microbe(r, i % 2 ? LAV : PURPLE, i % 2 ? PURPLE : LAV);
    m.position.set(x, y, z); m.userData = { base: m.position.clone(), ph: i * 1.3 };
    root.add(m); microbes.push(m);
  });

  // глянцевые капли
  const drops = [];
  for (const [x, y, z, r] of [[2.3, .4, 1.2, .1], [-2.1, .9, 1.4, .08], [-1.5, -1.1, 1.6, .07], [1.7, 1.6, 1.0, .06]]) {
    const d = new THREE.Mesh(new THREE.SphereGeometry(r, 24, 16), phys(TEAL, { emissive: TEAL, emissiveIntensity: .3 }));
    d.position.set(x, y, z); d.userData = { base: d.position.clone(), ph: x * 2 }; root.add(d); drops.push(d);
  }

  // фоновые частицы
  const N = small ? 220 : 420, pos = new Float32Array(N * 3);
  for (let i = 0; i < N; i++) {
    const r = 3.2 + Math.random() * 3.5, a = Math.random() * Math.PI * 2, b = Math.acos(2 * Math.random() - 1);
    pos.set([r * Math.sin(b) * Math.cos(a), r * Math.cos(b) * .7, r * Math.sin(b) * Math.sin(a) - 1.5], i * 3);
  }
  const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const dot = document.createElement('canvas'); dot.width = dot.height = 64;
  const cx = dot.getContext('2d'), gr = cx.createRadialGradient(32, 32, 0, 32, 32, 32);
  gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.4, 'rgba(160,240,232,.6)'); gr.addColorStop(1, 'rgba(160,240,232,0)');
  cx.fillStyle = gr; cx.fillRect(0, 0, 64, 64);
  const points = new THREE.Points(pg, new THREE.PointsMaterial({ size: .09, map: new THREE.CanvasTexture(dot), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: .8 }));
  scene.add(points);

  // свет
  const key = new THREE.DirectionalLight(0xffffff, 2.2); key.position.set(3, 4, 6); scene.add(key);
  const rim = new THREE.PointLight(LAV, 30, 20); rim.position.set(-3, 2, -3); scene.add(rim);
  const fill = new THREE.PointLight(TEAL, 18, 20); fill.position.set(3, -2, 2); scene.add(fill);

  // размер
  const resize = () => {
    const w = host.clientWidth, h = host.clientHeight;
    renderer.setSize(w, h, false); cam.aspect = w / h;
    cam.position.z = w / h < .8 ? 11 : 9; cam.updateProjectionMatrix();
  };
  new ResizeObserver(resize).observe(host); resize();

  // мышь
  let tx = 0, ty = 0, mx = 0, my = 0;
  addEventListener('pointermove', e => { tx = e.clientX / innerWidth - .5; ty = e.clientY / innerHeight - .5; }, { passive: true });

  // пауза вне экрана
  let visible = true;
  new IntersectionObserver(es => { visible = es[0].isIntersecting; if (visible && !reduce) loop(); }).observe(host);

  const clock = new THREE.Clock(); let raf = 0;
  function frame() {
    const t = clock.getElapsedTime();
    mx += (tx - mx) * .05; my += (ty - my) * .05;
    root.rotation.y = mx * .6; root.rotation.x = my * .35;
    shield.rotation.y = Math.sin(t * .6) * .35; shield.position.y = Math.sin(t * .9) * .12;
    rings.forEach((r, i) => { r.rotation.z += (i % 2 ? -1 : 1) * .0035 * (i + 1); });
    microbes.forEach(m => {
      const { base, ph } = m.userData;
      m.position.set(base.x + Math.sin(t * .5 + ph) * .25, base.y + Math.cos(t * .7 + ph) * .22, base.z);
      m.rotation.x = t * .3 + ph; m.rotation.y = t * .4;
    });
    drops.forEach(d => { d.position.y = d.userData.base.y + Math.sin(t * 1.2 + d.userData.ph) * .15; });
    points.rotation.y = t * .03;
    renderer.render(scene, cam);
  }
  function loop() {
    cancelAnimationFrame(raf);
    const tick = () => { if (!visible || document.hidden) return; frame(); raf = requestAnimationFrame(tick); };
    tick();
  }
  document.addEventListener('visibilitychange', () => { if (!document.hidden && !reduce) loop(); });
  frame();
  host.classList.add('webgl-on');
  if (!reduce) loop();
}
