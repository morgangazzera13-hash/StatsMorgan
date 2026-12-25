// Essaie les fonctions principales dans un navigateur de la taille d'un iPhone. Usage : npm test
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { basename } from 'node:path';
import { fileURLToPath } from 'node:url';
import assert from 'node:assert/strict';
import { chromium } from 'playwright';

const types = { html: 'text/html', js: 'text/javascript', png: 'image/png', webmanifest: 'application/manifest+json', wasm: 'application/wasm' };
const serveur = createServer(async (q, r) => {
  const f = basename(new URL(q.url, 'http://x').pathname) || 'index.html';
  try {
    const d = await readFile(fileURLToPath(new URL('../' + f, import.meta.url)));
    r.writeHead(200, { 'content-type': types[f.split('.').pop()] ?? 'application/octet-stream' }).end(d);
  } catch { r.writeHead(404).end(); }
});
await new Promise(ok => serveur.listen(0, '127.0.0.1', ok));
const base = `http://127.0.0.1:${serveur.address().port}/`;
const nav = await chromium.launch();
const erreurs = [];
const ouvrir = async (url = base) => {
  const c = await nav.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', acceptDownloads: true });
  const p = await c.newPage();
  p.on('pageerror', e => erreurs.push(e.message));
  await p.goto(url);
  return p;
};
const actions = p => p.evaluate(() => { const s = JSON.parse(localStorage.getItem('vb10')); return s.matches.find(m => m.id === s.cur).actions; });
const deplier = (p, titre) => p.locator('#p3 summary', { hasText: titre }).click();
const noter = async (p, geste, resultat) => {
  await p.locator(`#gestes [data-g="${geste}"]`).click();
  await p.locator(`#res [data-r="${resultat}"]`).click();
};

let echecs = 0;
const test = async (nom, f) => {
  try { await f(); console.log('OK     ' + nom); } catch (e) { echecs++; console.log('ÉCHEC  ' + nom + '\n       ' + e.message); }
};

try {
  const p = await ouvrir();
  await test('Saisie de deux actions et du score', async () => {
    await p.click('#t1');
    await p.click('[data-s="us+"]');
    await noter(p, 'Attaque', 'Point');
    await noter(p, 'Service', 'Faute');
    const a = await actions(p);
    assert.deepEqual(a.map(x => [x.g, x.r, x.us]), [['Attaque', 'Point', 1], ['Service', 'Faute', 1]]);
  });
  await test('Actions conservées après rechargement', async () => {
    await p.reload();
    assert.equal((await actions(p)).length, 2);
  });
  await test('Annulation de la dernière action', async () => {
    await p.click('#t1');
    await noter(p, 'Block', 'Point');
    assert.equal((await actions(p)).length, 3);
    await p.click('#undo');
    assert.equal((await actions(p)).length, 2);
  });
  await test('Écran Analyse affiché', async () => {
    await p.click('#t2');
    assert.ok((await p.locator('#ana').innerText()).trim().length > 20);
  });
  await test('Envoi d’un match par lien et ouverture sur un autre appareil', async () => {
    await p.click('#t3');
    await deplier(p, 'Envoyer ce match');
    await p.click('#lkmk');
    await p.waitForFunction(() => document.getElementById('lk').value.includes('#m='));
    const p2 = await ouvrir(await p.inputValue('#lk'));
    await p2.waitForFunction(() => (localStorage.getItem('vb10') || '').includes('(reçu)'));
    assert.deepEqual((await actions(p2)).map(x => [x.g, x.r]), [['Attaque', 'Point'], ['Service', 'Faute']]);
    await p2.context().close();
  });
  await test('Sauvegarde puis import sur un autre appareil', async () => {
    await deplier(p, 'Sauvegarde');
    const [d] = await Promise.all([p.waitForEvent('download'), p.click('#backupout')]);
    const p3 = await ouvrir();
    await p3.setInputFiles('#backupin', await d.path());
    await p3.waitForFunction(() => JSON.parse(localStorage.getItem('vb10')).matches.some(m => m.actions.length === 2));
    await p3.context().close();
  });
  await test('Texte piégé dans un nom de match affiché sans être exécuté', async () => {
    await deplier(p, 'Nom du match');
    await p.fill('#rn', '<img src=x onerror="window.piege=1">');
    await p.click('#rnok');
    await p.click('#t0');
    await p.waitForTimeout(200);
    assert.equal(await p.evaluate(() => window.piege), undefined);
  });
  await test('Fiabilité calculée sur les validations, données abîmées ignorées', async () => {
    const p4 = await ouvrir();
    assert.equal(await p4.locator('#fiab').count(), 0);
    await p4.evaluate(() => {
      const m = S.matches[0];
      m.actions = [{ set: 1, us: 0, th: 0, line: 'Avant', g: 'Attaque', r: 'Point', t: 5, playerId: m.player }];
      m.va = { D: [{ t: 5, p: 'Attaque', g: 'Attaque', r: 'Point' }, { t: 9, p: 'Attaque', g: null }, { t: 12, p: 'Relais', g: 'Défense', r: 'Jouable' }, { t: 1, p: '<b>x</b>', g: null }, null] };
      m.parts = { 2: { va: { D: [{ t: 3, p: 'Service', g: 'Service', r: 'Jouable' }] } } };
      save();
    });
    await p4.reload();
    await p4.click('#t2');
    const x = await p4.locator('#fiab').innerText();
    assert.match(x, /50\s%/);
    assert.match(x, /2 sur 4 proposées/);
    if (process.env.CAPTURE) await p4.locator('#fiab').screenshot({ path: process.env.CAPTURE });
    await p4.context().close();
  });
  await test('Aucune erreur JavaScript', async () => assert.deepEqual(erreurs, []));
} finally {
  await nav.close();
  serveur.close();
}
process.exit(echecs ? 1 : 0);
