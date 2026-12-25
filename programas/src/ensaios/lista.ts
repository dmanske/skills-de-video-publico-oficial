// Ensaio novo: copiar a pasta exemplo e acrescentar uma linha aqui. O nome é o que vai em ?ensaio=<nome>.
import type * as THREE from "three";
import type { Ensaio } from "../base/ensaio";

export const ensaios: Record<string, () => Promise<{ montar: (cena: THREE.Scene) => Ensaio }>> = {
  exemplo: () => import("./exemplo"),
};
