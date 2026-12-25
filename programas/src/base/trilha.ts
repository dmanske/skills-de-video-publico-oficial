// Animação por marcas no tempo: passa de uma à outra começando e terminando devagar.
import * as THREE from "three";
import { suavizar } from "./poses";

export type Trilha = [number, number[]][];

export function trilha(marcas: Trilha, t: number): number[] {
  let i = 0;
  while (i < marcas.length - 1 && t >= marcas[i + 1][0]) i++;
  const [ta, a] = marcas[i];
  const [tb, b] = marcas[Math.min(i + 1, marcas.length - 1)];
  const k = tb > ta ? suavizar((t - ta) / (tb - ta)) : 0;
  return a.map((v, j) => v + (b[j] - v) * k);
}
export const um = (marcas: [number, number][], t: number) => trilha(marcas.map(([s, v]) => [s, [v]]), t)[0];
export const vetor = (marcas: Trilha, t: number) => new THREE.Vector3(...(trilha(marcas, t) as [number, number, number]));
export const onda = (t: number, periodo: number, fase = 0) => Math.sin((t / periodo) * Math.PI * 2 + fase);
