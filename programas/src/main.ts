import { ligar, planoEm } from "./base/ensaio";
import { criarPalco } from "./base/palco";
import { ensaios } from "./ensaios/lista";

const nomes = Object.keys(ensaios);
const pedido = new URLSearchParams(location.search).get("ensaio") ?? nomes[0];
const barra = document.querySelector<HTMLInputElement>("#tempo")!;
const botao = document.querySelector<HTMLButtonElement>("#tocar")!;
const texto = document.querySelector<HTMLElement>("#plano")!;
if (!ensaios[pedido]) {
  texto.textContent = `Não existe o ensaio "${pedido}". Os que existem: ${nomes.join(", ")}.`;
  throw new Error(texto.textContent);
}
const palco = criarPalco(document.querySelector<HTMLCanvasElement>("#palco")!);
const ensaio = (await ensaios[pedido]()).montar(palco.cena);
const { duracao, desenhar } = ligar(palco, ensaio);
barra.max = String(duracao);

let [t, tocando, antes] = [0, true, performance.now()];
const mostrar = () => {
  const p = planoEm(ensaio.planos, t);
  desenhar(t);
  barra.value = String(t);
  texto.textContent = `${t.toFixed(1)} s · ${p.nome} · ${Math.round(p.camera(0).mm)} mm · ${p.acao}`;
};
botao.onclick = () => {
  tocando = !tocando;
  botao.textContent = tocando ? "Pausar" : "Tocar";
};
barra.oninput = () => {
  tocando = false;
  botao.textContent = "Tocar";
  t = Number(barra.value);
};
palco.renderer.setAnimationLoop(() => {
  // Durante a gravação quem manda no tempo é o programa.
  if (document.body.classList.contains("so-imagem")) return;
  const agora = performance.now();
  if (tocando) t = (t + (agora - antes) / 1000) % duracao;
  antes = agora;
  mostrar();
});
