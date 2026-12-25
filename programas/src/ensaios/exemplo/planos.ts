// Os planos do exemplo: mudar tempo, lente ou câmera é aqui.
import * as THREE from "three";
import type { Plano } from "../../base/ensaio";

const v = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);

export const PLANOS: Plano[] = [
  { nome: "01-encontro", de: 0, ate: 3, alvo: "beto", acao: "Beto chega andando; Ana acena.", camera: (k) => ({ mm: 32, de: v(0.4, 1.5, 5.2 - 0.5 * k), para: v(0.4, 1.05, 0) }) },
  { nome: "02-rosto-da-ana", de: 3, ate: 6, alvo: "ana", acao: "Ana olha para ele, de perto.", camera: (k) => ({ mm: 85, de: v(1.5, 1.56, 1.15 - 0.08 * k), para: v(-0.4, 1.5, 0) }) },
  { nome: "03-aperto-de-mao", de: 6, ate: 9, alvo: "ana", acao: "Os dois apertam as mãos.", camera: (k) => ({ mm: 50, de: v(-0.35 + 0.7 * k, 1.35, 3.1), para: v(0, 1.18, 0) }) },
];
