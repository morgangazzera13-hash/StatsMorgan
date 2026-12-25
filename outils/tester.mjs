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
  await test('Fiabilité : ancienne détection et données abîmées ignorées, bon joueur et bon geste séparés', async () => {
    const p4 = await ouvrir();
    await p4.evaluate(() => {
      const m = S.matches[0], v = p => ({ va: { D: [], F: p } });
      m.actions = [{ set: 1, us: 0, th: 0, line: 'Avant', g: 'Attaque', r: 'Point', t: 5, playerId: m.player }];
      Object.assign(m, v({ dv: DV, L: [['Attaque', 'Attaque'], ['Attaque', null], ['Relais', 'Défense'], ['<b>x</b>', null], null] }));
      m.parts = { 2: v({ dv: DV, L: [['Service', 'Service']] }), 3: v({ dv: DV - 1, L: [['Attaque', null]] }) };
      save();
    });
    await p4.reload();
    await p4.click('#t2');
    const x = await p4.locator('#fiab').innerText();
    assert.match(x, /75\s%[^]*3 sur 4 proposées[^]*50\s%[^]*2 sur 4/);
    // une version de détection plus récente repart de zéro
    await p4.evaluate(() => { S.matches[0].va.F.dv = S.matches[0].parts[2].va.F.dv = DV - 1; ana(); });
    assert.equal(await p4.locator('#fiab').count(), 0);
    await p4.context().close();
  });
  await test('Fiabilité : propositions comparées à ce qui est déjà noté ou refusé', async () => {
    const p5 = await ouvrir();
    const r = await p5.evaluate(() => {
      const m = M(), a = (g, t) => ({ set: 1, us: 0, th: 0, line: 'Avant', g, r: 'Jouable', t, playerId: m.player }), p = (g, t) => ({ g, t, p: .8 });
      VS.segs = [[0, 20], [30, 50], [60, 80]].map(([s, e]) => ({ s, e }));
      // service validé avant à 3 s, relais refusé, défense notée à la main ; une attaque reste à valider
      m.actions = [a('Service', 3), a('Défense', 36)];
      m.va = { D: [{ t: 3, p: 'Service', g: 'Service' }, { t: 12, p: 'Relais', g: null }] };
      TC = { k: VK(), v: { v: 3, dv: DV, V: {}, L: [p('Service', 4.5), p('Relais', 12.1), p('Relais', 35), p('Attaque', 70)] } };
      const reste = vaTodo().map(x => x.t), tot = vaMes(), avant = M().va && M().va.F;
      ana();
      const texte = $('fiab').innerText;
      M().va.D.push({ t: 70, p: 'Attaque', g: null });
      vaMes();
      const F = JSON.stringify(M().va.F.L);
      TC.v.dv = 0; delete M().va.F; vaMes();
      return { reste, tot, avant, texte, F, ancienne: M().va.F };
    });
    assert.deepEqual(r.reste, [70]);
    // pas de pourcentage tant qu'une proposition n'est pas jugée
    assert.equal(r.tot, 1);
    assert.equal(r.avant, undefined);
    assert.match(r.texte, /Encore 1 action à valider/);
    assert.doesNotMatch(r.texte, /%/);
    assert.equal(r.F, JSON.stringify([['Service', 'Service'], ['Relais', null], ['Attaque', null], ['Relais', 'Défense']]));
    assert.equal(r.ancienne, undefined);
    await p5.context().close();
  });
  await test('Aucune erreur JavaScript', async () => assert.deepEqual(erreurs, []));
} finally {
  await nav.close();
  serveur.close();
}
process.exit(echecs ? 1 : 0);
