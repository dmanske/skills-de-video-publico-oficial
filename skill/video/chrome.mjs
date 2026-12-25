// Abre o Google Chrome do computador, sem janela, para fotografar páginas (carrossel, legendas).
// Usa o playwright-core de programas/ (npm ci lá). Chrome em outro lugar: CHROME="/caminho/do/chrome".
import { existsSync } from "node:fs";
import { createRequire } from "node:module";

const PADRAO = { darwin: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", linux: "/usr/bin/google-chrome", win32: "C:/Program Files/Google/Chrome/Application/chrome.exe" };

export async function abrirChrome() {
  const exigir = createRequire(new URL("../../programas/package.json", import.meta.url));
  let chromium;
  try {
    ({ chromium } = exigir("playwright-core"));
  } catch {
    throw new Error('Falta o playwright-core. Rode "npm ci" dentro da pasta programas/ do repositório.');
  }
  const caminho = process.env.CHROME ?? PADRAO[process.platform];
  if (!existsSync(caminho)) throw new Error(`Não achei o Google Chrome em "${caminho}". Instale ou passe CHROME="/caminho/do/chrome".`);
  return chromium.launch({ executablePath: caminho, headless: true });
}
