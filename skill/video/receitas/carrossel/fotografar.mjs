// Fotografa cada tela do carrossel em 1080x1350 e avisa o que não coube.
//   node fotografar.mjs "<pasta>/carrossel.html" "<pasta de saída>"
import { existsSync, mkdirSync, readdirSync } from "node:fs";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { abrirChrome } from "../../chrome.mjs";

const [, , arquivo, saida] = process.argv;
if (!arquivo || !saida || !existsSync(arquivo)) {
  console.error('Uso: node fotografar.mjs "<carrossel.html>" "<pasta de saída>"');
  process.exit(2);
}
if (existsSync(saida) && readdirSync(saida).some((n) => n.endsWith(".jpg"))) {
  console.error(`A pasta "${saida}" já tem fotos. Dê outro número de versão.`);
  process.exit(2);
}
mkdirSync(saida, { recursive: true });
const navegador = await abrirChrome();
const p = await navegador.newPage({ viewport: { width: 1080, height: 1350 } });
const erros = [];
p.on("pageerror", (e) => erros.push("erro na página: " + e.message));
let total = 1;
for (let s = 1; s <= total; s++) {
  await p.goto(pathToFileURL(resolve(arquivo)).href + "?s=" + s);
  await p.waitForSelector('body[data-pronto="1"]', { timeout: 15000 });
  total = Number(await p.getAttribute("body", "data-total"));
  const achados = await p.evaluate(() => {
    const fora = [];
    const falta = document.body.dataset.falta;
    if (falta) fora.push("imagem que não abriu: " + falta);
    const meio = document.querySelector(".meio").getBoundingClientRect();
    for (const e of document.querySelectorAll(".meio *")) {
      const r = e.getBoundingClientRect();
      if (!r.width) continue;
      if (r.right > 1081 || r.bottom > meio.bottom + 1 || r.top < meio.top - 1 || (e.clientWidth && e.scrollWidth > e.clientWidth + 1))
        fora.push("não coube: " + (e.textContent || e.tagName).trim().slice(0, 40));
    }
    return [...new Set(fora)];
  });
  erros.push(...achados.map((a) => `tela ${s}: ${a}`));
  await p.screenshot({ path: join(saida, String(s).padStart(2, "0") + ".jpg"), type: "jpeg", quality: 92 });
}
await navegador.close();
console.log(erros.length ? erros.join("\n") : "tudo coube");
console.log(`${total} telas em ${saida}`);
process.exit(erros.length ? 1 : 0);
