// Screenshot helper: node scripts/cdp-shot.cjs <port> <outPng> <width> <height> [preludeJsFile]
const fs = require('fs');

async function main() {
  const [port, out, w, h, prelude] = process.argv.slice(2);
  const targets = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
  const page = targets.find((t) => t.type === 'page');
  if (!page) { console.error('NO_PAGE_TARGET'); process.exit(2); }

  const ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
  let id = 0;
  const pending = new Map();
  ws.onmessage = (ev) => {
    const msg = JSON.parse(ev.data);
    if (msg.id && pending.has(msg.id)) { pending.get(msg.id)(msg); pending.delete(msg.id); }
  };
  const send = (method, params) => new Promise((res) => {
    const mid = ++id;
    pending.set(mid, res);
    ws.send(JSON.stringify({ id: mid, method, params: params || {} }));
  });

  await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', {
    width: Number(w), height: Number(h), deviceScaleFactor: 1, mobile: Number(w) < 700,
  });
  if (prelude) {
    await send('Runtime.evaluate', { expression: fs.readFileSync(prelude, 'utf8'), awaitPromise: true });
  }
  await new Promise((r) => setTimeout(r, 800));
  const shot = await send('Page.captureScreenshot', { format: 'png' });
  const data = shot.result && shot.result.data;
  if (!data) { console.error('SHOT_FAIL', JSON.stringify(shot)); process.exit(3); }
  fs.writeFileSync(out, Buffer.from(data, 'base64'));
  console.log('shot', out, fs.statSync(out).size, 'bytes', `${w}x${h}`);
  ws.close();
  process.exit(0);
}

main().catch((e) => { console.error('SHOT_FAIL', e.message); process.exit(1); });
