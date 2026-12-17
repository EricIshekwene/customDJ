// Tiny static server for the reference-render page. Usage: node server.cjs <modelsRoot> [port]
// Serves /page/* from this folder, /three/* from app/node_modules/three, /models/* from <modelsRoot> (read-only).
const http = require('http'), fs = require('fs'), path = require('path');
const modelsRoot = path.resolve(process.argv[2] || '/home/user/refs3d-work');
const port = Number(process.argv[3] || 5199);
const roots = {
  page: __dirname,
  three: path.resolve(__dirname, '../../app/node_modules/three'),
  models: modelsRoot,
};
const types = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json',
  '.glb': 'model/gltf-binary', '.png': 'image/png', '.wasm': 'application/wasm' };
http.createServer((req, res) => {
  try {
    const u = decodeURIComponent(new URL(req.url, 'http://x').pathname);
    const m = /^\/(page|three|models)\/(.*)$/.exec(u);
    if (!m) { res.writeHead(404); return res.end('no'); }
    const root = roots[m[1]];
    const file = path.resolve(root, m[2]);
    if (!file.startsWith(root + path.sep)) { res.writeHead(403); return res.end('no'); }
    fs.stat(file, (e, st) => {
      if (e || !st.isFile()) { res.writeHead(404); return res.end('nf'); }
      res.writeHead(200, { 'Content-Type': types[path.extname(file)] || 'application/octet-stream', 'Content-Length': st.size, 'Cache-Control': 'no-store' });
      fs.createReadStream(file).pipe(res);
    });
  } catch (e) { res.writeHead(500); res.end('err'); }
}).listen(port, '127.0.0.1', () => console.log('refs3d server on ' + port + ' pid ' + process.pid));
