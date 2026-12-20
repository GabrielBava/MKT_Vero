#!/usr/bin/env node
/*
  render.js · Renderiza o reel.html quadro a quadro no Chromium (Playwright) e entrega:
    --saida video.mp4            MP4 mudo (H.264, 1080x1920), em trechos paralelos (--workers N)
    --quadros 0.5,4,9 --dir D    PNGs de revisão nesses tempos
    --capa capa.png              capa 1080x1920
  Sempre com --dados dados.json (montado pelo ferramentas/video_liquid_glass.py).
  Normalmente é chamado pelo orquestrador Python, não à mão.
*/
const { chromium } = require('playwright');
const { spawn, spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

function lerArgs() {
  const a = {}, v = process.argv.slice(2);
  for (let i = 0; i < v.length; i++) {
    if (!v[i].startsWith('--')) continue;
    const k = v[i].slice(2), n = v[i + 1];
    if (n === undefined || n.startsWith('--')) a[k] = true; else { a[k] = n; i++; }
  }
  return a;
}

const A = lerArgs();
if (!A.dados) { console.error('uso: node render.js --dados dados.json (--saida v.mp4 | --quadros 1,2 --dir D | --capa c.png)'); process.exit(2); }
const dados = JSON.parse(fs.readFileSync(A.dados, 'utf8'));
const FPS = Number(A.fps || dados.fps || 30);
const URL = 'file://' + path.join(__dirname, 'reel.html');
const TELA = { width: 360, height: 640 }, ESCALA = 3;   // 360x640 px CSS x 3 = 1080x1920

async function abrir() {
  const browser = await chromium.launch({ args: ['--font-render-hinting=none', '--disable-lcd-text'] });
  const page = await browser.newPage({ viewport: TELA, deviceScaleFactor: ESCALA });
  page.on('pageerror', e => { console.error('ERRO na página:', e.message); process.exitCode = 1; });
  page.on('console', m => { if (m.type() === 'error') console.error('console:', m.text()); });
  await page.goto(URL);
  const info = await page.evaluate(async d => await window.iniciar(d), dados);
  const cdp = await page.context().newCDPSession(page);
  return { browser, page, cdp, info };
}

async function captura(w) {
  // o clip com scale garante a captura em 1080x1920 rasterizada nessa resolução (sem ele, o CDP devolve 360x640)
  const { data } = await w.cdp.send('Page.captureScreenshot', { format: 'png', optimizeForSpeed: true, clip: { x: 0, y: 0, ...TELA, scale: ESCALA } });
  return Buffer.from(data, 'base64');
}

async function quadro(w, t) {
  await w.page.evaluate(tt => window.renderAt(tt), t);
  return captura(w);
}

async function trecho(k, ini, fim, saida) {
  const w = await abrir();
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
    '-threads', '2', '-g', String(FPS * 2), '-r', String(FPS), saida], { stdio: ['pipe', 'inherit', 'inherit'] });
  const fimFF = new Promise((ok, erro) => ff.on('close', c => (c === 0 ? ok() : erro(new Error('ffmpeg saiu com ' + c)))));
  for (let f = ini; f < fim; f++) {
    const buf = await quadro(w, f / FPS);
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (k === 0 && (f - ini) % (FPS * 3) === 0) console.log(`  trecho 1: ${Math.round((f - ini) / (fim - ini) * 100)}%`);
  }
  ff.stdin.end();
  await fimFF;
  await w.browser.close();
}

(async () => {
  if (A.quadros) {
    const w = await abrir();
    fs.mkdirSync(A.dir || '.', { recursive: true });
    for (const t of String(A.quadros).split(',').map(Number)) {
      const p = path.join(A.dir || '.', `quadro_${t.toFixed(2).padStart(6, '0')}s.png`);
      fs.writeFileSync(p, await quadro(w, t));
      console.log('quadro:', p);
    }
    console.log('alturas dos cards (px CSS):', JSON.stringify(w.info.alturas));
    await w.browser.close();
    return;
  }
  if (A.capa) {
    const w = await abrir();
    await w.page.evaluate(() => window.renderCapa());
    fs.writeFileSync(A.capa, await captura(w));
    console.log('capa:', A.capa);
    await w.browser.close();
    return;
  }
  if (A.saida) {
    const total = Math.ceil(dados.duracao * FPS);
    const n = Math.max(1, Math.min(Number(A.workers || 3), 8));
    const tam = Math.ceil(total / n);
    const tmp = fs.mkdtempSync(path.join(path.dirname(path.resolve(A.saida)), '.trechos-'));
    const t0 = Date.now();
    const tarefas = [], partes = [];
    for (let k = 0; k < n; k++) {
      const ini = k * tam, fim = Math.min(total, ini + tam);
      if (ini >= fim) break;
      const s = path.join(tmp, `t${k}.mp4`);
      partes.push(s);
      tarefas.push(trecho(k, ini, fim, s));
    }
    await Promise.all(tarefas);
    const lista = path.join(tmp, 'lista.txt');
    fs.writeFileSync(lista, partes.map(p => `file '${p}'`).join('\n') + '\n');
    const r = spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lista, '-c', 'copy', A.saida], { stdio: 'inherit' });
    fs.rmSync(tmp, { recursive: true, force: true });
    if (r.status !== 0) throw new Error('concat falhou');
    console.log(`vídeo mudo: ${A.saida} · ${total} quadros em ${((Date.now() - t0) / 1000).toFixed(0)} s com ${partes.length} trechos`);
  }
})().catch(e => { console.error(e); process.exit(1); });
