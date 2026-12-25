// Poses: para cada articulação, três ângulos em graus [frente, torção, lado].
//   frente  > 0  a ponta do pedaço vai para a frente (braço sobe à frente, tronco inclina)
//   torção  > 0  gira em volta do próprio eixo, para fora (na cabeça e tronco: vira à esquerda)
//   lado    > 0  nos braços e pernas, afasta do corpo; no meio do corpo, tomba para a esquerda
// O joelho dobra com frente negativa; o cotovelo, com frente positiva. Vale igual nos dois lados.
// Aqui não entra three.js: são só contas, para dar para testar.
export const JUNTAS = [
  "quadril", "coluna", "peito", "pescoco", "cabeca",
  "ombroE", "cotoveloE", "punhoE", "ombroD", "cotoveloD", "punhoD",
  "coxaE", "joelhoE", "tornozeloE", "coxaD", "joelhoD", "tornozeloD",
] as const;

export type Junta = (typeof JUNTAS)[number];
export type Angulos = [number, number, number];

export type Pose = Partial<Record<Junta, Angulos>> & {
  /** Quanto o quadril sai do lugar, em metros [x, y, z]. */
  desloca?: Angulos;
};

const ZERO: Angulos = [0, 0, 0];
const interpolar = (a: Angulos = ZERO, b: Angulos = ZERO, t: number): Angulos => [
  a[0] + (b[0] - a[0]) * t,
  a[1] + (b[1] - a[1]) * t,
  a[2] + (b[2] - a[2]) * t,
];

/** Começa e termina devagar. */
export const suavizar = (t: number) => {
  const x = Math.min(1, Math.max(0, t));
  return x * x * (3 - 2 * x);
};

/** Mistura duas poses: t = 0 dá `a`, t = 1 dá `b`. Junta que falta vale zero. */
export function misturarPoses(a: Pose, b: Pose, t: number): Pose {
  const saida: Pose = {};
  const x = Math.min(1, Math.max(0, t));
  for (const j of JUNTAS) if (a[j] || b[j]) saida[j] = interpolar(a[j], b[j], x);
  if (a.desloca || b.desloca) saida.desloca = interpolar(a.desloca, b.desloca, x);
  return saida;
}

/** Soma poses (ex.: a respiração por cima de qualquer outra). */
export function somarPoses(a: Pose, b: Pose): Pose {
  const saida: Pose = { ...a };
  for (const j of [...JUNTAS, "desloca" as const]) {
    const v = b[j];
    if (!v) continue;
    const u = a[j] ?? ZERO;
    saida[j] = [u[0] + v[0], u[1] + v[1], u[2] + v[2]];
  }
  return saida;
}
