// Tira a foto do primeiro quadro de cada plano: o molde de câmera para o gerador de imagens.
//   node scripts/quadros.mjs <ensaio> "<pasta>"        (pasta do pedido, em Chegando/)
import { existsSync, mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { abrir } from "./navegador.mjs";

const [, , nome, pasta] = process.argv;
if (!nome || !pasta) throw new Error('Uso: quadros.mjs <ensaio> "<pasta>"');
mkdirSync(pasta, { recursive: true });
const { navegador, p } = await abrir(nome, { largura: 1920, altura: 1080 });
const fotos = await p.evaluate(() => window.ensaio.planos.map((q) => {
  window.ensaio.desenhar(q.de);
  return [q.nome, window.ensaio.renderer.domElement.toDataURL("image/jpeg", 0.92).split(",")[1]];
}));
await navegador.close();
for (const [n, foto] of fotos) {
  const arquivo = join(pasta, `molde-${n}.jpg`);
  if (existsSync(arquivo)) console.log("já existe, ficou como estava:", arquivo);
  else writeFileSync(arquivo, Buffer.from(foto, "base64"));
}
console.log(`${fotos.length} moldes em ${pasta}`);
