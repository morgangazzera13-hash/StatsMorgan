// Vérifie StatsMorgan sans rien installer. Usage : node outils/verifier.mjs
// Avec --syntaxe (après chaque modification), les numéros de version ne sont pas contrôlés.
import { readFileSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import vm from 'node:vm';

const lire = f => readFileSync(fileURLToPath(new URL('../' + f, import.meta.url)), 'utf8');
const present = f => existsSync(fileURLToPath(new URL('../' + f, import.meta.url)));
const erreurs = [];
const syntaxe = (code, nom) => {
  try { new vm.Script(code, { filename: nom }); } catch (e) { erreurs.push(`${nom} : ${e.message}\n${String(e.stack).split('\n')[0]}`); }
};

const html = lire('index.html'), sw = lire('sw.js');
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
if (!scripts.length) erreurs.push('index.html : aucun script trouvé');
// Les lignes vides gardent les bons numéros de ligne dans les messages.
for (const m of scripts) syntaxe('\n'.repeat(html.slice(0, m.index).split('\n').length - 1) + m[1], 'index.html');
syntaxe(sw, 'sw.js');

if (!process.argv.includes('--syntaxe')) {
  const app = html.match(/>Version (\d+)</)?.[1], cache = sw.match(/stats-morgan-v(\d+)/)?.[1];
  if (!app || app !== cache) erreurs.push(`Versions différentes : ${app ?? 'absente'} dans index.html, ${cache ?? 'absente'} dans sw.js`);
  const cites = new Set([...html.matchAll(/["'`]([\w-]+\.(?:onnx|js|json|wasm|webmanifest|png))["'`]/g)].map(m => m[1]));
  for (const f of (sw.match(/F=\[([^\]]*)\]/)?.[1] ?? '').matchAll(/"([^"]+\.\w+)"/g)) cites.add(f[1]);
  for (const f of ['ballon-2.js', 'moteur.js', 'moteur-aide.js', 'moteur.wasm']) cites.add(f);
  for (const f of cites) if (!present(f)) erreurs.push(`Fichier manquant : ${f}`);
  if (!erreurs.length) console.log(`OK : version ${app}, ${cites.size} fichiers présents.`);
}
if (erreurs.length) { console.error(erreurs.join('\n')); process.exit(2); }
