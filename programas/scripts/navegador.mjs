// Abre o ensaio no Google Chrome do computador, sem janela, e espera ficar pronto. Usado pelos outros programas.
// Precisa do `npm run dev` ligado. Outra porta: PORTA=5174. Chrome em outro lugar: CHROME="/caminho/do/chrome".
import { chromium } from "playwright-core";

const PADRAO = { darwin: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", linux: "/usr/bin/google-chrome", win32: "C:/Program Files/Google/Chrome/Application/chrome.exe" };

export async function abrir(nome, { largura = 1280, altura = 720 } = {}) {
  const porta = process.env.PORTA ?? "5173";
  const navegador = await chromium.launch({
    executablePath: process.env.CHROME ?? PADRAO[process.platform],
    headless: true,
    args: [process.platform === "darwin" ? "--use-angle=metal" : "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"],
  });
  const p = await navegador.newPage({ viewport: { width: largura, height: altura }, deviceScaleFactor: 1 });
  p.on("pageerror", (e) => console.error("erro na página:", e.message));
  try {
    await p.goto(`http://localhost:${porta}/?ensaio=${encodeURIComponent(nome)}`);
    await p.waitForFunction(() => window.ensaio?.desenhar, null, { timeout: 30000 });
  } catch (e) {
    await navegador.close();
    throw new Error(`Não abri o ensaio "${nome}" na porta ${porta}. O "npm run dev" está ligado? O nome está em src/ensaios/lista.ts?\n${e.message}`);
  }
  await p.evaluate(({ l, a }) => {
    document.body.classList.add("so-imagem");
    // O quadro inteiro na proporção do ensaio, sem depender da janela.
    const { renderer, proporcao, camera } = window.ensaio;
    const [x, y] = l / a > proporcao ? [Math.round(a * proporcao), a] : [l, Math.round(l / proporcao)];
    renderer.setPixelRatio(1);
    renderer.setSize(x - (x % 2), y - (y % 2));
    camera.aspect = proporcao;
    // Média de vários instantes seguidos, como o obturador de uma câmera; nunca passa do corte.
    window.borrar = (t, x2, partes) => {
      const corte = window.ensaio.planos.find((q) => t < q.ate - 1e-6)?.ate ?? Infinity;
      for (let k = 0; k < partes; k++) {
        window.ensaio.desenhar(Math.min(t + (k / partes) * (0.5 / 24), corte - 1e-4));
        x2.globalAlpha = 1 / (k + 1);
        x2.drawImage(renderer.domElement, 0, 0);
      }
      x2.globalAlpha = 1;
    };
  }, { l: largura, a: altura });
  return { navegador, p };
}
