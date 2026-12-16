// Layout probe: node scripts/cdp-probe.cjs <port> <width> <height> <exprFile>
const fs = require('fs');

async function main() {
  const [port, w, h, exprFile] = process.argv.slice(2);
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

  await send('Emulation.setDeviceMetricsOverride', {
    width: Number(w), height: Number(h), deviceScaleFactor: 1, mobile: Number(w) < 700,
  });
  if (process.env.MEDIA) {
    await send('Emulation.setEmulatedMedia', { media: process.env.MEDIA });
  }
  await new Promise((r) => setTimeout(r, 500));
  const r = await send('Runtime.evaluate', {
    expression: fs.readFileSync(exprFile, 'utf8'), awaitPromise: true, returnByValue: true,
  });
  const result = r.result && r.result.result;
  if (!result) { console.error('NO_RESULT', JSON.stringify(r)); process.exit(3); }
  if (result.subtype === 'error') { console.error('EVAL_ERROR', result.description); process.exit(4); }
  console.log(JSON.stringify(result.value, null, 2));
  // kembalikan metrics agar sesi berikut tidak mewarisi ukuran mobile
  await send('Emulation.clearDeviceMetricsOverride');
  ws.close();
  process.exit(0);
}

main().catch((e) => { console.error('PROBE_FAIL', e.message); process.exit(1); });
