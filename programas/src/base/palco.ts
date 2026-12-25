// O que toda cena precisa: desenho na tela, câmera, controle do mouse, relógio e ajuste de tamanho.
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

export interface Palco {
  renderer: THREE.WebGLRenderer;
  cena: THREE.Scene;
  camera: THREE.PerspectiveCamera;
  controles: OrbitControls;
  /** Prende o desenho numa proporção (ex.: 9/16, no meio da tela). Sem valor, volta à tela inteira. */
  enquadrar: (proporcao?: number) => void;
}

/** Monta um experimento no palco e devolve o que fazer a cada quadro (dt em segundos). */
export type Montar = (palco: Palco) => (dt: number) => void;

export function criarPalco(canvas: HTMLCanvasElement): Palco {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.5));
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;

  const cena = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(45, 1, 0.1, 100);
  const controles = new OrbitControls(camera, canvas);
  controles.enableDamping = true;

  let proporcao: number | undefined;
  const ajustar = () => {
    let [l, a] = [window.innerWidth, window.innerHeight];
    if (proporcao) [l, a] = l / a > proporcao ? [Math.round(a * proporcao), a] : [l, Math.round(l / proporcao)];
    camera.aspect = l / a;
    camera.updateProjectionMatrix();
    renderer.setSize(l, a);
    canvas.style.marginLeft = `${(window.innerWidth - l) / 2}px`;
    canvas.style.marginTop = `${(window.innerHeight - a) / 2}px`;
  };
  ajustar();
  window.addEventListener("resize", ajustar);

  const enquadrar = (p?: number) => {
    proporcao = p;
    ajustar();
  };
  return { renderer, cena, camera, controles, enquadrar };
}

export function rodar(palco: Palco, aCadaQuadro: (dt: number) => void) {
  const { renderer, cena, camera, controles } = palco;
  const relogio = new THREE.Timer();
  relogio.connect(document);
  renderer.setAnimationLoop(() => {
    relogio.update();
    const dt = Math.min(Math.max(relogio.getDelta(), 0), 0.1);
    aCadaQuadro(dt);
    controles.update();
    renderer.render(cena, camera);
  });
}
