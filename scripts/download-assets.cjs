const fs = require('fs');
const https = require('https');
const http = require('http');

async function get(url, redirects = 0) {
  return new Promise((resolve, reject) => {
    const lib = url.startsWith('https') ? https : http;
    const req = lib.get(url, { headers: { 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)' } }, (res) => {
      if ([301, 302, 303, 307, 308].includes(res.statusCode) && res.headers.location && redirects < 6) {
        res.resume();
        const next = new URL(res.headers.location, url).toString();
        console.log('redirect', url, '->', next);
        return get(next, redirects + 1).then(resolve, reject);
      }
      if (res.statusCode !== 200) {
        res.resume();
        return reject(new Error('HTTP ' + res.statusCode + ' for ' + url));
      }
      const chunks = [];
      res.on('data', (c) => chunks.push(c));
      res.on('end', () => resolve(Buffer.concat(chunks)));
    });
    req.setTimeout(120000, () => req.destroy(new Error('timeout ' + url)));
    req.on('error', reject);
  });
}

(async () => {
  const jobs = JSON.parse(process.argv[2]);
  for (const j of jobs) {
    const buf = await get(j.url);
    fs.mkdirSync(require('path').dirname(j.out), { recursive: true });
    fs.writeFileSync(j.out, buf);
    console.log('OK', j.out, buf.length);
  }
})().catch((e) => { console.error('FAIL', e.message); process.exit(1); });
