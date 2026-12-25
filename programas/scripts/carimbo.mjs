// Impressão digital do código de um ensaio (e das peças que ele usa).
//   node scripts/carimbo.mjs <ensaio> "<ficha.md>"     sai com erro se o 3D mudou depois de a ficha ser medida
import { createHash } from "node:crypto";
import { readdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join, relative } from "node:path";
import { fileURLToPath } from "node:url";

const SRC = join(dirname(fileURLToPath(import.meta.url)), "../src");
const arquivos = (pasta) => readdirSync(pasta).sort().flatMap((n) => {
  const c = join(pasta, n);
  return statSync(c).isDirectory() ? arquivos(c) : /\.ts$/.test(n) && !/\.test\.ts$/.test(n) ? [c] : [];
});
export function carimbo(nome) {
  const h = createHash("sha256");
  for (const c of [...arquivos(join(SRC, "base")), ...arquivos(join(SRC, "ensaios", nome))]) h.update(relative(SRC, c).split("\\").join("/") + "\n" + readFileSync(c, "utf8") + "\n");
  return h.digest("hex").slice(0, 16);
}
if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [, , nome, ficha] = process.argv;
  if (!nome || !ficha) throw new Error('Uso: carimbo.mjs <ensaio> "<ficha.md>"');
  const antigo = readFileSync(ficha, "utf8").match(/carimbo: (\w+)/)?.[1];
  if (antigo !== carimbo(nome)) {
    console.error(`O ensaio "${nome}" mudou depois que a ficha foi medida. Meça de novo (medir-cameras.mjs) e atualize o pedido antes de gerar.`);
    process.exit(1);
  }
  console.log("ficha em dia com o ensaio");
}
