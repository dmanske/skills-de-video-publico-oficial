// Pé plantado: leva o tornozelo até um ponto do mundo e o joelho resolve o resto.
import * as THREE from "three";
import type { Esqueleto } from "./esqueleto";

/** `giro` é para onde o pé aponta, no mundo (0 = +z). O joelho aponta para o mesmo lado. */
export function plantar(esq: Esqueleto, lado: "E" | "D", alvo: THREE.Vector3, giro: number) {
  const [coxa, joelho, pe] = [esq.ossos[`coxa${lado}`], esq.ossos[`joelho${lado}`], esq.ossos[`tornozelo${lado}`]];
  coxa.parent!.updateWorldMatrix(true, false);
  coxa.updateWorldMatrix(false, false);
  const a = esq.nascimento[`joelho${lado}`].clone().sub(esq.nascimento[`coxa${lado}`]);
  const b = esq.nascimento[`tornozelo${lado}`].clone().sub(esq.nascimento[`joelho${lado}`]);
  const [l1, l2] = [a.length(), b.length()];
  const origem = coxa.getWorldPosition(new THREE.Vector3());
  const ate = alvo.clone().sub(origem);
  const d = THREE.MathUtils.clamp(ate.length(), 0.3, (l1 + l2) * 0.9995);
  ate.normalize();
  const angulo = Math.acos(THREE.MathUtils.clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1));
  const frente = new THREE.Vector3(Math.sin(giro), 0, Math.cos(giro));
  const eixo = new THREE.Vector3().crossVectors(ate, frente).normalize();
  const cima = ate.clone().applyAxisAngle(eixo, angulo);
  const baixo = ate.clone().multiplyScalar(d).addScaledVector(cima, -l1).normalize();
  const doPai = coxa.parent!.getWorldQuaternion(new THREE.Quaternion()).invert();
  const q1 = new THREE.Quaternion().setFromUnitVectors(a.normalize(), cima);
  coxa.quaternion.copy(doPai.multiply(q1));
  const q2 = new THREE.Quaternion().setFromUnitVectors(b.normalize(), baixo);
  joelho.quaternion.copy(q1.clone().invert().multiply(q2));
  const chao = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), giro);
  pe.quaternion.copy(q2.invert().multiply(chao));
}
