// node scripts/cdp-pdf.cjs <port> <out.pdf> <preExprFile>
const fs = require('fs');

async function main() {
  const port = process.argv[2];
  const out = process.argv[3];
  const pre = process.argv[4] ? fs.readFileSync(process.argv[4], 'utf8') : 'null';
  const targets = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
  const page = targets.find((t) => t.type === 'page');
  if (!page) { console.error('NO_PAGE'); process.exit(2); }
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
    ws.send(JSON.stringify({ id: mid, method, params }));
  });
  await send('Runtime.enable', {});
  await send('Emulation.setEmulatedMedia', { media: 'print' });
  const preRes = await send('Runtime.evaluate', { expression: pre, returnByValue: true, awaitPromise: true });
  console.log('pre:', JSON.stringify((preRes.result && preRes.result.result && preRes.result.result.value) || null));
  const r = await send('Page.printToPDF', { printBackground: true, paperWidth: 8.27, paperHeight: 11.69, marginTop: 0, marginBottom: 0, marginLeft: 0, marginRight: 0, preferCSSPageSize: true });
  if (!r.result || !r.result.data) { console.error('PDF_FAIL', JSON.stringify(r).slice(0, 400)); process.exit(3); }
  fs.writeFileSync(out, Buffer.from(r.result.data, 'base64'));
  await send('Emulation.setEmulatedMedia', { media: '' });
  console.log('pdf bytes:', fs.statSync(out).size);
  ws.close();
}
main().catch((e) => { console.error('FAIL', e.message); process.exit(1); });
