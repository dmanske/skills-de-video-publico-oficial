// Esqueleto do manequim: hierarquia de articulações, pose e mão que alcança um ponto.
// A malha é criada com os braços abertos (ABERTO graus), para não grudar no corpo; as contas aqui
// desfazem isso, então as poses partem sempre dos braços caídos.
import * as THREE from "three";
import type { Medidas } from "./manequim";
import { JUNTAS, type Junta, type Pose } from "./poses";

export const ABERTO = THREE.MathUtils.degToRad(38);
type Lado = "E" | "D";
const sinal = (j: string) => (j.endsWith("E") ? 1 : j.endsWith("D") ? -1 : 0);

export interface Esqueleto {
  raiz: THREE.Bone;
  ossos: Record<Junta, THREE.Bone>;
  lista: THREE.Bone[];
  /** Posição de cada articulação na criação da malha. */
  nascimento: Record<Junta, THREE.Vector3>;
  aplicar: (pose: Pose) => void;
  /** Leva o punho até `alvo` (coordenadas do mundo); `cotovelo` diz para que lado ele aponta. */
  alcancar: (lado: Lado, alvo: THREE.Vector3, cotovelo: THREE.Vector3, peso?: number) => void;
}

/** Ponto do braço, a `dist` metros do ombro, na posição de criação da malha. */
export function noBraco(m: Medidas, lado: number, dist: number) {
  const [ox, oy] = m.corpo.ombro;
  return new THREE.Vector3(lado * (ox + Math.sin(ABERTO) * dist), oy - Math.cos(ABERTO) * dist, -0.012);
}

export function criarEsqueleto(m: Medidas): Esqueleto {
  const c = m.corpo;
  const v = (x: number, y: number, z = 0) => new THREE.Vector3(x, y, z);
  const [l1, l2] = c.braco;
  const [px] = c.perna;
  const nascimento = {
    quadril: v(0, c.quadril + 0.04), coluna: v(0, c.coluna), peito: v(0, c.peito),
    pescoco: v(0, c.pescoco, -0.012), cabeca: v(0, c.nuca, -0.012),
  } as Record<Junta, THREE.Vector3>;
  for (const [s, k] of [["E", 1], ["D", -1]] as const) {
    nascimento[`ombro${s}`] = noBraco(m, k, 0);
    nascimento[`cotovelo${s}`] = noBraco(m, k, l1);
    nascimento[`punho${s}`] = noBraco(m, k, l1 + l2);
    nascimento[`coxa${s}`] = v(k * px, c.quadril);
    nascimento[`joelho${s}`] = v(k * (px + 0.008), c.quadril * 0.53);
    nascimento[`tornozelo${s}`] = v(k * (px + 0.012), 0.085);
  }

  const pai: Partial<Record<Junta, Junta>> = {
    coluna: "quadril", peito: "coluna", pescoco: "peito", cabeca: "pescoco",
    ombroE: "peito", cotoveloE: "ombroE", punhoE: "cotoveloE",
    ombroD: "peito", cotoveloD: "ombroD", punhoD: "cotoveloD",
    coxaE: "quadril", joelhoE: "coxaE", tornozeloE: "joelhoE",
    coxaD: "quadril", joelhoD: "coxaD", tornozeloD: "joelhoD",
  };
  const ossos = {} as Record<Junta, THREE.Bone>;
  const lista = JUNTAS.map((j) => {
    const o = new THREE.Bone();
    o.name = j;
    ossos[j] = o;
    const p = pai[j];
    o.position.copy(nascimento[j]);
    if (p) {
      o.position.sub(nascimento[p]);
      ossos[p].add(o);
    }
    return o;
  });

  const eixoZ = v(0, 0, 1);
  const abre = (s: number) => new THREE.Quaternion().setFromAxisAngle(eixoZ, s * ABERTO);
  const e = new THREE.Euler();
  const rad = THREE.MathUtils.degToRad;

  const aplicar = (pose: Pose) => {
    for (const j of JUNTAS) {
      const [frente, torcao, lado] = pose[j] ?? [0, 0, 0];
      const s = sinal(j);
      const braco = /ombro|cotovelo|punho/.test(j);
      const paraCima = s === 0;
      const extra = j.startsWith("ombro") ? s * c.abre : 0;
      // Nos membros (apontam para baixo), "frente" é giro negativo em x.
      e.set(rad(paraCima ? frente : -frente), rad(torcao * (s || 1)), rad(lado * (s || -1) + extra), "ZXY");
      const q = ossos[j].quaternion.setFromEuler(e);
      if (!braco) continue;
      if (j.startsWith("ombro")) q.multiply(abre(s).invert());
      else q.premultiply(abre(s)).multiply(abre(s).invert());
    }
    const [dx, dy, dz] = pose.desloca ?? [0, 0, 0];
    ossos.quadril.position.copy(nascimento.quadril).add(v(dx, dy, dz));
  };

  const alcancar = (lado: Lado, alvo: THREE.Vector3, cotovelo: THREE.Vector3, peso = 1) => {
    if (peso <= 0) return;
    const s = lado === "E" ? 1 : -1;
    const ombro = ossos[`ombro${lado}`];
    const dobra = ossos[`cotovelo${lado}`];
    ombro.parent!.updateWorldMatrix(true, false);
    ombro.updateWorldMatrix(false, false);
    const escala = ombro.getWorldScale(v(0, 0, 0)).x;
    const ate = alvo.clone().sub(ombro.getWorldPosition(v(0, 0, 0))).divideScalar(escala);
    const d = THREE.MathUtils.clamp(ate.length(), Math.abs(l1 - l2) + 0.02, (l1 + l2) * 0.998);
    ate.normalize();
    const noOmbro = Math.acos(THREE.MathUtils.clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1));
    const noCotovelo = Math.PI - Math.acos(THREE.MathUtils.clamp((l1 * l1 + l2 * l2 - d * d) / (2 * l1 * l2), -1, 1));
    const normal = v(0, 0, 0).crossVectors(cotovelo, ate).normalize();
    const braco = ate.clone().applyAxisAngle(normal, -noOmbro);
    const ante = ate.clone().multiplyScalar(d).addScaledVector(braco, -l1).normalize();
    const x = v(0, 0, 0).crossVectors(ante, braco).normalize();
    const y = braco.clone().negate();
    const z = v(0, 0, 0).crossVectors(x, y);
    const mundo = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z));
    const doPai = ombro.parent!.getWorldQuaternion(new THREE.Quaternion()).invert();
    ombro.quaternion.slerp(doPai.multiply(mundo).multiply(abre(s).invert()), peso);
    const flexao = new THREE.Quaternion().setFromAxisAngle(v(1, 0, 0), -noCotovelo);
    dobra.quaternion.slerp(abre(s).multiply(flexao).multiply(abre(s).invert()), peso);
  };

  return { raiz: ossos.quadril, ossos, lista, nascimento, aplicar, alcancar };
}
