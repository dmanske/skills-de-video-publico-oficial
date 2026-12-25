// O contrato de todo ensaio: a lista de planos e uma função que desenha qualquer instante.
// Os programas de gravar, fotografar e medir a câmera só usam isto.
import * as THREE from "three";
import type { Palco } from "./palco";

export interface Plano {
  /** Nome curto, sem repetir: vira nome de arquivo. */
  nome: string;
  /** Segundo em que começa e em que termina. */
  de: number;
  ate: number;
  /** Quem a câmera acompanha (nome do manequim). */
  alvo: string;
  /** O que acontece, em uma frase. */
  acao: string;
  /** Lente em milímetros e a câmera, para k de 0 (começo do plano) a 1 (fim). */
  camera: (k: number) => { mm: number; de: THREE.Vector3; para: THREE.Vector3 };
}

export interface Ensaio {
  proporcao: number;
  planos: Plano[];
  /** Põe bonecos e cenário no instante t, em segundos do vídeo. */
  encenar: (t: number) => void;
}

/** Abertura vertical da câmera para uma lente de quadro de 36 mm de largura. */
export const abertura = (mm: number, proporcao: number) => THREE.MathUtils.radToDeg(2 * Math.atan(18 / (mm * proporcao)));
export const lente = (fov: number, proporcao: number) => 18 / (Math.tan(THREE.MathUtils.degToRad(fov) / 2) * proporcao);
export const planoEm = (planos: Plano[], t: number) => planos.find((p) => t < p.ate - 1e-6) ?? planos[planos.length - 1];

/** Diz o que está errado na lista de planos; vazio quando fecha. */
export function conferirPlanos(planos: Plano[]): string[] {
  const erros: string[] = [];
  let fim = 0;
  for (const p of planos) {
    if (Math.abs(p.de - fim) > 1e-6) erros.push(`${p.nome}: começa em ${p.de} e o anterior termina em ${fim}`);
    if (p.ate <= p.de) erros.push(`${p.nome}: termina antes de começar`);
    fim = p.ate;
  }
  if (new Set(planos.map((p) => p.nome)).size !== planos.length) erros.push("há planos com o mesmo nome");
  return erros;
}

export function ligar(palco: Palco, e: Ensaio) {
  const { camera, renderer, cena } = palco;
  const erros = conferirPlanos(e.planos);
  if (erros.length) throw new Error(erros.join("\n"));
  palco.enquadrar(e.proporcao);
  palco.controles.enabled = false;
  const duracao = e.planos[e.planos.length - 1].ate;
  const desenhar = (t: number) => {
    const p = planoEm(e.planos, t);
    e.encenar(t);
    const c = p.camera(Math.min(1, Math.max(0, (t - p.de) / (p.ate - p.de))));
    camera.fov = abertura(c.mm, e.proporcao);
    camera.updateProjectionMatrix();
    camera.position.copy(c.de);
    camera.lookAt(c.para);
    cena.updateMatrixWorld(true);
    camera.updateMatrixWorld(true);
    renderer.render(cena, camera);
  };
  const planos = e.planos.map(({ nome, de, ate, alvo, acao }) => ({ nome, de, ate, alvo, acao }));
  Object.assign(window, { ensaio: { planos, duracao, proporcao: e.proporcao, desenhar, renderer, cena, camera } });
  return { duracao, desenhar };
}
