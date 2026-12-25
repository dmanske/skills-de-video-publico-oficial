// Mede a câmera de cada plano no ensaio e escreve a tabela da ficha: lente, distância, altura, ângulo, velocidade e tamanho no quadro.
//   node scripts/medir-cameras.mjs <ensaio> "<ficha.md>"
// Grava também o carimbo do ensaio: se o 3D mudar depois, o gerar.sh avisa e não gasta crédito.
import { writeFileSync } from "node:fs";
import { carimbo } from "./carimbo.mjs";
import { abrir } from "./navegador.mjs";

const [, , nome, saida] = process.argv;
if (!nome || !saida) throw new Error('Uso: medir-cameras.mjs <ensaio> "<ficha.md>"');
const { navegador, p } = await abrir(nome);
const planos = await p.evaluate(() => {
  const { planos, desenhar, cena, camera, proporcao } = window.ensaio;
  const V = camera.position.constructor;
  const g = 180 / Math.PI;
  return planos.map((q) => {
    const alvo = cena.getObjectByName(q.alvo);
    if (!alvo) throw new Error(`O plano ${q.nome} acompanha "${q.alvo}", que não existe na cena.`);
    const ossos = [];
    alvo.traverse((o) => o.isBone && ossos.push(o));
    const n = Math.max(6, Math.round((q.ate - q.de) * 12));
    const amostras = Array.from({ length: n + 1 }, (_, i) => {
      desenhar(q.de + ((q.ate - q.de - 0.01) * i) / n);
      const ponto = (o) => new V().setFromMatrixPosition(o.matrixWorld);
      const peito = ponto(ossos.find((o) => o.name === "peito"));
      const cabeca = ponto(ossos.find((o) => o.name === "cabeca"));
      const e = camera.matrixWorld.elements;
      const tela = ossos.map((o) => ponto(o)).filter((w) => w.clone().applyMatrix4(camera.matrixWorldInverse).z < 0).map((w) => w.project(camera));
      const ys = tela.map((w) => w.y);
      return { mm: 18 / (Math.tan(camera.fov / 2 / g) * proporcao), cam: camera.position.toArray(), peito: peito.toArray(), dist: camera.position.distanceTo(cabeca), altura: camera.position.y - cabeca.y, angulo: Math.asin(-e[9]) * g, x: tela.length ? (tela.reduce((s, w) => s + w.x, 0) / tela.length + 1) * 50 : null, tamanho: tela.length ? ((Math.max(...ys) - Math.min(...ys)) / 2) * 100 : 0 };
    });
    return { ...q, amostras };
  });
});
await navegador.close();
const anda = (l, k) => l.slice(1).reduce((s, x, i) => s + Math.hypot(...x[k].map((v, j) => v - l[i][k][j])), 0);
const dois = (l, f) => { const [a, z] = [f(l[0]), f(l.at(-1))]; return a === z ? a : `${a} → ${z}`; };
const linhas = planos.map(({ nome: n, de, ate, alvo, acao, amostras: l }) => `| ${n} | ${de.toFixed(2)} a ${ate.toFixed(2)} | ${dois(l, (x) => `${Math.round(x.mm)} mm`)} | ${dois(l, (x) => `${x.dist.toFixed(1)} m`)} | ${dois(l, (x) => `${x.altura >= 0 ? "+" : "−"}${Math.abs(x.altura).toFixed(1)} m`)} | ${dois(l, (x) => `${Math.round(x.angulo)}°`)} | ${(anda(l, "cam") / (ate - de)).toFixed(2)} | ${(anda(l, "peito") / (ate - de)).toFixed(2)} | ${dois(l, (x) => (x.x === null ? "fora" : `${Math.round(x.x)}%`))} | ${dois(l, (x) => `${Math.round(x.tamanho)}%`)} | ${alvo}: ${acao} |`);
writeFileSync(saida, `# Câmeras medidas no ensaio "${nome}"

<!-- carimbo: ${carimbo(nome)} -->

Tirado do 3D. Mudou o ensaio, medir de novo. Altura: da câmera em relação à cabeça. Ângulo: negativo olha para baixo. Tamanho: da cabeça aos pés, em % da altura do quadro (mais de 100% passa da tela).

| Plano | Segundos | Lente | Distância | Altura | Ângulo | Câmera, m/s | Pessoa, m/s | Lugar na tela, da esquerda | Tamanho | O que acontece |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
${linhas.join("\n")}

Falta preencher à mão: tremor da câmera, corpo, sentimento, vento, luz, som e emenda (ficha-de-plano.md).
`);
console.log(linhas.join("\n"));
console.log("ficha:", saida);
