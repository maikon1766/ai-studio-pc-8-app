// service-worker.js — gerado pelo Mini SK em 15/12/2026, 16:02:59
// Não precisa mexer: ele guarda sozinho o que o app usa.
const PREFIXO = 'sk-ai-studio-pc-8-';
const CACHE = PREFIXO + 'mxp2k3y6';
// Lista feita automaticamente (para funcionar sem internet logo após instalar)
const GUARDAR = [
  "./",
  "./app/favicon.ico",
  "./app/icons/apple-touch-icon.png",
  "./app/icons/icon-16.png",
  "./app/icons/icon-32.png",
  "./app/icons/icon-48.png",
  "./app/icons/icon-72.png",
  "./app/icons/icon-96.png",
  "./app/icons/icon-128.png",
  "./app/icons/icon-144.png",
  "./app/icons/icon-152.png",
  "./app/icons/icon-180.png",
  "./app/icons/icon-192.png",
  "./app/icons/icon-384.png",
  "./app/icons/icon-512.png",
  "./app/icons/icon.svg",
  "./app/icons/maskable-192.png",
  "./app/icons/maskable-512.png",
  "./app/icons/maskable.svg",
  "./app/index.html",
  "./app/js/ais-tudo.js",
  "./app/js/baixar-seguro.js",
  "./app/js/celular-firme.js",
  "./app/js/conversa-celular.js",
  "./app/js/economico.js",
  "./app/js/editor-projeto.js",
  "./app/js/ferramentas-extras.js",
  "./app/js/github-projeto.js",
  "./app/js/juridico-motor.js",
  "./app/js/kits-terminal.js",
  "./app/js/modo-juridico.js",
  "./app/js/pacotes.js",
  "./app/js/partes-juntar.js",
  "./app/js/pc-acoes.js",
  "./app/js/pc-extras.js",
  "./app/js/ponte-pai.js",
  "./app/js/previa-viva.js",
  "./app/js/receitas-guardar.js",
  "./app/js/receitas-leitor.js",
  "./app/js/receitas-prontas.js",
  "./app/js/receitas.js",
  "./app/js/repo-ais.js",
  "./app/js/rodar-projeto.js",
  "./app/js/saldo-comum.js",
  "./app/js/sk-repo.js",
  "./app/js/tela-compacta.js",
  "./app/js/terminal-chat.js",
  "./app/js/voz-ais.js",
  "./app/js/voz-conversa.js",
  "./app/js/zip-indice.js",
  "./app/kits/juntar.py",
  "./app/kits/organizar.py",
  "./app/kits/servir.py",
  "./app/kits/verificar.bat",
  "./app/kits/verificar.sh",
  "./app/kits/voz-francisco.py",
  "./app/lib/jszip.min.js",
  "./app/lib/segredos.js",
  "./app/manifest.json",
  "./app/service-worker.js",
  "./electron/instalar.nsh",
  "./electron/main.cjs",
  "./electron/navegador.html",
  "./electron/ponte.cjs",
  "./electron/preload-nav.cjs",
  "./electron/preload.cjs",
  "./electron/saude.cjs",
  "./electron/terminal.cjs",
  "./electron/voz.cjs",
  "./favicon.ico",
  "./icons/apple-touch-icon.png",
  "./icons/icon-16.png",
  "./icons/icon-32.png",
  "./icons/icon-48.png",
  "./icons/icon-72.png",
  "./icons/icon-96.png",
  "./icons/icon-128.png",
  "./icons/icon-144.png",
  "./icons/icon-152.png",
  "./icons/icon-180.png",
  "./icons/icon-192.png",
  "./icons/icon-384.png",
  "./icons/icon-512.png",
  "./icons/icon.svg",
  "./icons/maskable-192.png",
  "./icons/maskable-512.png",
  "./icons/maskable.svg",
  "./index.html",
  "./LEIA-ME.md",
  "./manifest.json",
  "./package.json",
  "./PLANO.md",
  "./RECEITA.md"
];

self.addEventListener('install', (e) => {
  self.skipWaiting();
  e.waitUntil(caches.open(CACHE).then((c) => Promise.all(GUARDAR.map((u) => c.add(u).catch(() => null)))));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys()
    .then((ks) => Promise.all(ks.filter((k) => k.startsWith(PREFIXO) && k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});

// Primeiro a internet (sempre a versão nova); sem internet, a cópia guardada.
self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  e.respondWith(
    fetch(req).then((res) => {
      if (res.ok) { const copia = res.clone(); caches.open(CACHE).then((c) => c.put(req, copia)); }
      // Igual ao Workbox da Replit: página que não existe (rota do app) abre o index
      if (res.status === 404 && req.mode === 'navigate') return caches.match('./').then((r) => r || fetch('./'));
      return res;
    }).catch(() => caches.match(req, { ignoreSearch: true }).then((r) => r || (req.mode === 'navigate' ? caches.match('./') : undefined)))
  );
});
