// Exemplo: duas pessoas se encontram. Copie esta pasta para começar um ensaio novo e troque planos, bonecos e cenário.
import * as THREE from "three";
import type { Ensaio } from "../../base/ensaio";
import { criarManequim } from "../../base/manequim";
import { misturarPoses, somarPoses, type Pose } from "../../base/poses";
import { onda, um } from "../../base/trilha";
import { PLANOS } from "./planos";

const PARADA: Pose = { cotoveloE: [14, 0, 0], cotoveloD: [14, 0, 0] };
const ACENO: Pose = { ombroD: [20, 0, 128], cotoveloD: [52, 0, 0], cotoveloE: [14, 0, 0], cabeca: [0, 0, 5] };
const CUMPRIMENTO: Pose = { ombroD: [48, 0, 0], cotoveloD: [34, 0, 0], cotoveloE: [14, 0, 0], peito: [5, 0, 0] };

export function montar(cena: THREE.Scene): Ensaio {
  cena.background = new THREE.Color("#b9c7cc");
  cena.fog = new THREE.Fog("#b9c7cc", 9, 26);
  const chao = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshStandardMaterial({ color: "#7f8a86", roughness: 0.95 }));
  chao.rotation.x = -Math.PI / 2;
  chao.receiveShadow = true;
  const parede = new THREE.Mesh(new THREE.BoxGeometry(12, 3.4, 0.2), new THREE.MeshStandardMaterial({ color: "#d8cfbd", roughness: 0.9 }));
  parede.position.set(0, 1.7, -3.2);
  parede.receiveShadow = true;
  const sol = new THREE.DirectionalLight("#ffe2b8", 3.2);
  sol.position.set(4, 6, 5);
  sol.castShadow = true;
  sol.shadow.mapSize.set(2048, 2048);
  Object.assign(sol.shadow.camera, { left: -6, right: 6, top: 6, bottom: -6 });
  cena.add(chao, parede, sol, new THREE.HemisphereLight("#dfeaf0", "#6f675a", 1.4));

  const ana = criarManequim("ana", { cor: "#c8553d", altura: 1.65 });
  const beto = criarManequim("beto", { cor: "#2f5d73", altura: 1.8 });
  ana.grupo.rotation.y = Math.PI / 2; // olha para a direita da tela
  beto.grupo.rotation.y = -Math.PI / 2;
  cena.add(ana.grupo, beto.grupo);

  const encenar = (t: number) => {
    // Beto chega andando até 3 s; os dois param frente a frente.
    const passo = um([[0, 1], [2.6, 1], [3, 0]], t);
    ana.grupo.position.x = -0.42;
    beto.grupo.position.x = um([[0, 3.2], [3, 0.42]], t);
    const andar = (fase: number): Pose => ({
      coxaE: [26 * passo * onda(t, 1, fase), 0, 0], coxaD: [-26 * passo * onda(t, 1, fase), 0, 0],
      joelhoE: [-22 * passo * Math.max(0, onda(t, 1, fase + 1.6)), 0, 0], joelhoD: [-22 * passo * Math.max(0, -onda(t, 1, fase + 1.6)), 0, 0],
      ombroE: [-20 * passo * onda(t, 1, fase), 0, 0], ombroD: [20 * passo * onda(t, 1, fase), 0, 0],
    });
    const respira: Pose = { peito: [1.2 * onda(t, 3.4), 0, 0] };
    const aceno = um([[0.4, 0], [1, 1], [2.4, 1], [3, 0]], t);
    const aperto = um([[6.2, 0], [6.9, 1], [8.4, 1], [9, 0.8]], t);
    const sacode: Pose = { cotoveloD: [6 * aperto * onda(t, 0.5), 0, 0] };
    ana.pose(somarPoses(misturarPoses(misturarPoses(PARADA, ACENO, aceno), CUMPRIMENTO, aperto), somarPoses(respira, sacode)));
    beto.pose(somarPoses(misturarPoses(PARADA, CUMPRIMENTO, aperto), somarPoses(andar(0), somarPoses(respira, sacode))));
    // As duas mãos vão para o mesmo ponto. O alvo é o punho, por isso cada um para um pouco antes.
    const maos = 1.02 + 0.02 * onda(t, 0.5);
    ana.esqueleto.alcancar("D", new THREE.Vector3(-0.09, maos, 0.04), new THREE.Vector3(0, -1, 0.3), aperto);
    beto.esqueleto.alcancar("D", new THREE.Vector3(0.09, maos, -0.02), new THREE.Vector3(0, -1, -0.3), aperto);
  };
  return { proporcao: 16 / 9, planos: PLANOS, encenar };
}
