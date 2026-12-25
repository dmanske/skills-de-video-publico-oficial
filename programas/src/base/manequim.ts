// Manequim do ensaio: cápsulas presas a um esqueleto de 17 articulações. Não precisa parecer com ninguém:
// serve para acertar câmera, lente, posição, gesto e tempo antes de gastar crédito.
//
//   const ana = criarManequim("ana", { cor: "#d9583b", altura: 1.65 });
//   cena.add(ana.grupo);                       // pés em y = 0, olhando para +z
//   ana.pose({ ombroD: [90, 0, 0] });          // sinais em poses.ts
import * as THREE from "three";
import { criarEsqueleto, noBraco, type Esqueleto } from "./esqueleto";
import type { Junta, Pose } from "./poses";

export interface Medidas {
  corpo: {
    quadril: number;
    coluna: number;
    peito: number;
    pescoco: number;
    nuca: number;
    ombro: [number, number];
    braco: [number, number];
    perna: [number];
    abre: number;
  };
}

/** Pessoa de 1,70 m, em metros. A altura pedida só aumenta ou diminui o conjunto. */
const PADRAO: Medidas = { corpo: { quadril: 0.88, coluna: 1.03, peito: 1.18, pescoco: 1.4, nuca: 1.5, ombro: [0.18, 1.36], braco: [0.28, 0.25], perna: [0.1], abre: 10 } };

export interface Manequim {
  grupo: THREE.Group;
  esqueleto: Esqueleto;
  pose: (p: Pose) => void;
}

export function criarManequim(nome: string, { cor = "#8aa0a8", altura = 1.7 } = {}): Manequim {
  const m = PADRAO;
  const esqueleto = criarEsqueleto(m);
  const { ossos, nascimento: n } = esqueleto;
  const grupo = new THREE.Group();
  grupo.name = nome;
  grupo.scale.setScalar(altura / 1.7);
  grupo.add(esqueleto.raiz);
  const roupa = new THREE.MeshStandardMaterial({ color: cor, roughness: 0.75 });
  const pele = new THREE.MeshStandardMaterial({ color: "#c9a58c", roughness: 0.7 });
  const escuro = new THREE.MeshStandardMaterial({ color: "#26211f", roughness: 0.6 });

  /** Uma cápsula de `a` até `b`, presa na articulação `osso`. */
  const membro = (osso: Junta, a: THREE.Vector3, b: THREE.Vector3, raio: number, material: THREE.Material) => {
    const eixo = b.clone().sub(a);
    const peca = new THREE.Mesh(new THREE.CapsuleGeometry(raio, eixo.length(), 6, 16), material);
    peca.position.copy(a).add(b).multiplyScalar(0.5).sub(n[osso]);
    peca.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), eixo.normalize());
    peca.castShadow = peca.receiveShadow = true;
    ossos[osso].add(peca);
  };
  const forma = (osso: Junta, centro: THREE.Vector3, escala: [number, number, number], material: THREE.Material) => {
    const peca = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 20), material);
    peca.scale.set(...escala);
    peca.position.copy(centro).sub(n[osso]);
    peca.castShadow = peca.receiveShadow = true;
    ossos[osso].add(peca);
  };
  const v = (x: number, y: number, z = 0) => new THREE.Vector3(x, y, z);

  forma("quadril", v(0, 0.93), [0.165, 0.12, 0.11], roupa);
  forma("coluna", v(0, 1.09), [0.15, 0.15, 0.1], roupa);
  forma("peito", v(0, 1.27), [0.19, 0.17, 0.12], roupa);
  membro("pescoco", v(0, 1.4), v(0, 1.48), 0.05, pele);
  forma("cabeca", v(0, 1.595, 0.01), [0.082, 0.112, 0.098], pele);
  forma("cabeca", v(0, 1.632, -0.018), [0.088, 0.092, 0.095], escuro); // cabelo: diz onde é a nuca
  forma("cabeca", v(0, 1.585, 0.112), [0.012, 0.018, 0.014], pele); // nariz: diz para onde a cabeça olha
  for (const x of [0.031, -0.031]) forma("cabeca", v(x, 1.61, 0.094), [0.0095, 0.0095, 0.007], escuro);
  const [l1, l2] = m.corpo.braco;
  for (const [s, k] of [["E", 1], ["D", -1]] as const) {
    membro(`ombro${s}`, noBraco(m, k, 0), noBraco(m, k, l1), 0.047, roupa);
    membro(`cotovelo${s}`, noBraco(m, k, l1), noBraco(m, k, l1 + l2), 0.037, pele);
    forma(`punho${s}`, noBraco(m, k, l1 + l2 + 0.07), [0.042, 0.07, 0.03], pele);
    membro(`coxa${s}`, n[`coxa${s}`], n[`joelho${s}`], 0.072, roupa);
    membro(`joelho${s}`, n[`joelho${s}`], n[`tornozelo${s}`], 0.052, roupa);
    forma(`tornozelo${s}`, n[`tornozelo${s}`].clone().add(v(0, -0.045, 0.055)), [0.047, 0.04, 0.125], escuro);
  }
  esqueleto.aplicar({});
  return { grupo, esqueleto, pose: esqueleto.aplicar };
}
