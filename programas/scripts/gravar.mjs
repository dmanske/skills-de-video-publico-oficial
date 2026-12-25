// Grava o ensaio em MP4 ou faz uma folha de fotos (começo, meio e fim de cada plano).
//   node scripts/gravar.mjs video <ensaio> "<saida.mp4>" ["<som.wav>"]
//   node scripts/gravar.mjs folha <ensaio> "<folha.jpg>"
import { spawn } from "node:child_process";
import { once } from "node:events";
import { existsSync, writeFileSync } from "node:fs";
import { abrir } from "./navegador.mjs";

const [, , modo, nome, saida, som] = process.argv;
if (!["video", "folha"].includes(modo) || !nome || !saida) throw new Error('Uso: gravar.mjs video|folha <ensaio> "<saida>" ["<som.wav>"]');
if (existsSync(saida)) throw new Error(`Já existe: ${saida}. Dê outro número de versão.`);
const FPS = 24;
const { navegador, p } = await abrir(nome, modo === "video" ? { largura: 1920, altura: 1080 } : { largura: 640, altura: 640 });

if (modo === "folha") {
  const foto = await p.evaluate(() => {
    const { planos, renderer } = window.ensaio;
    const c = renderer.domElement;
    const folha = Object.assign(document.createElement("canvas"), { width: c.width * 3, height: (c.height + 34) * planos.length });
    const f = folha.getContext("2d");
    const um = Object.assign(document.createElement("canvas"), { width: c.width, height: c.height });
    f.fillStyle = "#10181b";
    f.fillRect(0, 0, folha.width, folha.height);
    f.font = "20px sans-serif";
    planos.forEach((q, i) => [0.04, 0.5, 0.96].forEach((k, j) => {
      const t = q.de + (q.ate - q.de) * k;
      window.borrar(t, um.getContext("2d"), 4);
      f.drawImage(um, j * c.width, i * (c.height + 34) + 34);
      f.fillStyle = "#f2d08a";
      f.fillText(`${j ? "" : q.nome + "  "}${t.toFixed(2)} s`, j * c.width + 8, i * (c.height + 34) + 24);
    }));
    return folha.toDataURL("image/jpeg", 0.9).split(",")[1];
  });
  writeFileSync(saida, Buffer.from(foto, "base64"));
} else {
  const total = await p.evaluate((fps) => Math.round(window.ensaio.duracao * fps), FPS);
  const audio = som ? ["-i", som, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k", "-t", String(total / FPS)] : [];
  const ff = spawn("ffmpeg", ["-v", "error", "-n", "-f", "h264", "-framerate", String(FPS), "-i", "pipe:0", ...audio, "-c:v", "copy", "-bsf:v", `setts=pts=N/${FPS}/TB:dts=N/${FPS}/TB:duration=1/${FPS}/TB`, "-movflags", "+faststart", saida], { stdio: ["pipe", "inherit", "inherit"] });
  await p.exposeFunction("entregar", async (b) => {
    if (!ff.stdin.write(Buffer.from(b, "base64"))) await once(ff.stdin, "drain");
  });
  await p.evaluate(async ([total, fps]) => {
    const c = window.ensaio.renderer.domElement;
    const um = Object.assign(document.createElement("canvas"), { width: c.width, height: c.height });
    const x = um.getContext("2d");
    let [falha, pedacos] = [null, []];
    const cod = new VideoEncoder({ output: (k) => { const b = new Uint8Array(k.byteLength); k.copyTo(b); pedacos.push(b); }, error: (e) => (falha = e) });
    cod.configure({ codec: "avc1.640032", width: c.width, height: c.height, bitrate: 12e6, framerate: fps, avc: { format: "annexb" }, latencyMode: "quality" });
    const enviar = async () => {
      const junto = new Blob(pedacos);
      pedacos = [];
      if (!junto.size) return;
      const url = await new Promise((r) => Object.assign(new FileReader(), { onload: (e) => r(e.target.result) }).readAsDataURL(junto));
      await window.entregar(url.split(",")[1]);
    };
    for (let i = 0; i < total; i++) {
      if (falha) throw falha;
      window.borrar(i / fps, x, 6);
      const q = new VideoFrame(um, { timestamp: (i * 1e6) / fps, duration: 1e6 / fps });
      cod.encode(q, { keyFrame: i % (fps * 2) === 0 });
      q.close();
      while (cod.encodeQueueSize > 4) await new Promise((r) => setTimeout(r, 2));
      if (i % 48 === 47) await enviar();
    }
    await cod.flush();
    await enviar();
  }, [total, FPS]);
  ff.stdin.end();
  if ((await once(ff, "close"))[0] !== 0) throw new Error("O ffmpeg não conseguiu montar o vídeo.");
}
await navegador.close();
console.log("pronto:", saida);
