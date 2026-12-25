// Desenha cada legenda num PNG transparente do tamanho do vídeo. Usado pelo legendar.py.
//   node desenhar-legendas.mjs <pedido.json> <pasta>
import { readFileSync } from "node:fs";
import { join } from "node:path";
import { abrirChrome } from "../../chrome.mjs";

const [, , pedido, pasta] = process.argv;
const { largura, altura, pe, textos } = JSON.parse(readFileSync(pedido, "utf8"));
const letra = Math.round(Math.min(largura, altura) * 0.05);
const navegador = await abrirChrome();
const p = await navegador.newPage({ viewport: { width: largura, height: altura } });
await p.setContent(`<style>
  body{margin:0;width:${largura}px;height:${altura}px;position:relative;font-family:system-ui,-apple-system,"Segoe UI",sans-serif}
  div{position:absolute;left:7%;right:7%;bottom:${100 - pe}%;text-align:center}
  span{display:inline-block;background:rgba(0,0,0,.78);color:#fff;font-weight:800;font-size:${letra}px;line-height:1.25;
    border-radius:${letra / 3}px;padding:${letra / 5}px ${letra / 2}px;white-space:pre-line;overflow-wrap:anywhere}
</style><div><span></span></div>`);
await p.screenshot({ path: join(pasta, "vazio.png"), omitBackground: true, style: "div{visibility:hidden}" });
for (const [i, texto] of textos.entries()) {
  await p.evaluate((t) => (document.querySelector("span").textContent = t.replace(/<[^>]+>/g, "")), texto);
  await p.screenshot({ path: join(pasta, `${i}.png`), omitBackground: true });
}
await navegador.close();
