// Minimal CDP eval helper: node scripts/cdp-eval.cjs <port> <exprFile>
const fs = require('fs');

async function main() {
  const port = process.argv[2];
  const expr = fs.readFileSync(process.argv[3], 'utf8');
  const ver = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json();
  const targets = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
  const page = targets.find((t) => t.type === 'page');
  if (!page) { console.error('NO_PAGE_TARGET', JSON.stringify(targets.map(t=>t.type+':'+t.title))); process.exit(2); }
  console.log('browser:', ver.Browser, '| page:', page.title, '|', page.url);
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
  const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
  const result = r.result && r.result.result;
  if (!result) { console.error('NO_RESULT', JSON.stringify(r)); process.exit(3); }
  if (result.subtype === 'error') { console.error('EVAL_ERROR', result.description); process.exit(4); }
  console.log(JSON.stringify(result.value, null, 2));
  ws.close();
}
main().catch((e) => { console.error('FAIL', e.message); process.exit(1); });
