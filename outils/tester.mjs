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
  await test('Geste : passe, attaque, réception et block reconnus au trajet du ballon', async () => {
    const p6 = await ouvrir();
    const r = await p6.evaluate(() => {
      // caméra à 3 m de haut, ligne arrière à 12 m, milieu à 16 m, filet vers 19 m
      const N = { a: 0.33, y0: 200, zn: 16, zb: 12 }, px = (x, y, z) => [640 + 1000 * x / z, 200 + 1000 * (3 - y) / z];
      TR.res = { Y: 0, r: [], ask: [] };
      // vol : [vitesse à droite, vers le haut, vers le filet] avant et après une touche à 2,3 m de haut
      const g = (z, k, sv, avant, apres, t = 6, touche = 9) => {
        const F = [];
        for (let d = -.8; d <= .8001; d += .04) {
          const [vx, vy, vz] = d < 0 ? avant : apres, e = d < -touche ? -touche : d;
          const q = px(vx * e, 2.3 + vy * e - 4.905 * e * e + (d < -touche ? 12 * (-touche - d) : 0), z + vz * e);
          F.push(t + d, .9, q[0], q[1], 8);
        }
        const pied = 200 + 1000 / z / N.a, h = 1750 / z, P = [-1, 0, 1].map(d => [t + d, 640 - h / 5, pied - h, 640 + h / 5, pied]);
        return geste({ s: { s: 0, e: 20 }, r: { s: 0, e: 20, k, P }, F, sv }, t, { first: false, top: .15, by: -.1, vo: -3 }, N)[0];
      };
      return {
        passe: g(15, 4, 'N2', [1, -5, 3], [-3, 8, 1], 10),
        attaque: g(16.5, 4, 'N2', [2, -5, 0], [1, 1, 8], 10),
        reception: g(12, 1, 'E2', [-1, -5, -9], [1, 7, 2]),
        block: g(18.5, 4, 'N2', [0, -1, -2], [1, 2, -3], 10, .5),
        sansTerrain: geste({ s: { s: 0 }, r: {}, F: [], sv: 'N2' }, 6, { top: .2, by: -.2, vo: 1 }, null)[0]
      };
    });
    assert.deepEqual(r, { passe: 'Relais', attaque: 'Attaque', reception: 'Réception', block: 'Block', sansTerrain: 'Attaque' });
    await p6.context().close();
  });
  await test('Score d’un set rempli après validation, même si un autre set a déjà un score', async () => {
    const p7 = await ouvrir();
    const r = await p7.evaluate(() => {
      const m = M(), a = (g, t) => ({ set: 3, us: 0, th: 0, line: 'Avant', g, r: 'Jouable', t, v: 3, playerId: m.player });
      m.vs = 3; m.sc = { 1: [19, 21] };
      VS.segs = [[0, 20], [30, 50], [60, 80], [90, 110]].map(([s, e]) => ({ s, e }));
      m.actions = [a('Relais', 40), a('Service', 59.5)];
      m.va = { D: [{ t: 40, p: 'Relais', g: 'Relais' }, { t: 59.5, p: 'Attaque', g: 'Service' }] };
      // l'app croyait que l'adversaire servait au 3e échange ; Morgan y a validé un service
      TC = { k: VK(), v: { v: GV, dv: DV, L: [], V: Object.fromEntries(VS.segs.map((s, i) => [trKey(s), ['N2', 'E2', 'E1', 'E2'][i]])) } };
      const fait = wLate(), encore = wLate();
      return { fait, encore, sc: M().sc, points: M().actions.map(x => [x.set, x.us, x.th]), liste: VS.segs.map(s => actsOf(s).length) };
    });
    assert.deepEqual(r, { fait: true, encore: false, sc: { 1: [19, 21], 3: [1, 2] }, points: [[3, 0, 1], [3, 1, 1]], liste: [0, 1, 1, 0] });
    await p7.context().close();
  });
  await test('Revue des échanges : le score rempli n’est jamais effacé', async () => {
    const p = await ouvrir();
    const r = await p.evaluate(() => {
      const m = M(), O = {};
      const neuf = () => {
        m.vs = 3; m.sc = { 1: [19, 21], 3: [2, 2] }; m.actions = [{ set: 3, us: 2, th: 1, line: 'Avant', g: 'Relais', r: 'Jouable', t: 100, v: 3, playerId: m.player }];
        VS.segs = [[0, 20], [30, 50], [60, 80], [90, 110]].map(([s, e]) => ({ s, e }));
        m.rv = { i: 0, H: [], W: [[10, 'us', 1, 0], [40, 'th', 1, 1], [70, 'us', 2, 1], [100, 'th', 2, 2]].map(([t, w, us, th]) => ({ t, w, set: 3, us, th, a: 1 })) };
      };
      const etat = () => [m.sc, m.rv.W.length, m.actions[0].us, m.actions[0].th];
      const point = (i, w) => { const z = wAv(m.rv.W, VS.segs[i]) || wAv(m.rv.T || m.rv.W, VS.segs[0]); wTrim(i); [cs.set, cs.us, cs.th] = [z.set, z.us, z.th]; if (w !== 'x') cs[w]++; svSc(); wPut(VS.segs[i], w); m.rv.i = i + 1; };
      neuf(); wFin(); O.rien = etat();
      neuf(); point(0, 'us'); wFin(); O.pareil = etat();
      neuf(); point(0, 'us'); point(1, 'us'); wFin(); O.change = etat();
      neuf(); wTrim(1); VS.segs.splice(1, 1); m.rv.i = 1; wFin(); O.retire = etat();
      return O;
    });
    assert.deepEqual(r, {
      rien: [{ 1: [19, 21], 3: [2, 2] }, 4, 2, 1], pareil: [{ 1: [19, 21], 3: [2, 2] }, 4, 2, 1],
      change: [{ 1: [19, 21], 3: [3, 1] }, 4, 3, 0], retire: [{ 1: [19, 21], 3: [2, 1] }, 3, 2, 0],
    });
    await p.context().close();
  });
  await test('Service : refusé si le ballon est d’abord vu loin de moi', async () => {
    const p = await ouvrir();
    const r = await p.evaluate(() => {
      const box = () => [600, 300, 680, 500];
      // [instant, confiance, x, y, rayon] : le ballon part de x et avance régulièrement
      const vol = (x, v, c = .9) => Float32Array.from(Array.from({ length: 40 }, (_, i) => [10 + i / 30, c, x + v * i, 330, 8]).flat());
      return { deMoi: bfLoin(vol(640, 12), box, 13), dEnFace: bfLoin(vol(1100, -12), box, 13), nonLu: bfLoin(vol(1100, -12, .1), box, 13), tropTard: bfLoin(vol(1100, -12), box, 10.1) };
    });
    assert.deepEqual(r, { deMoi: false, dEnFace: true, nonLu: false, tropTard: false });
    await p.context().close();
  });

  await test('YouTube : lien, saisie au bon moment, revoir, sets, sauvegarde', async () => {
    const p7 = await ouvrir();
    const charges = [];
    // faux lecteur : mêmes messages que celui de YouTube, sans réseau
    await p7.route('https://www.youtube-nocookie.com/**', r => {
      charges.push(r.request().url());
      r.fulfill({ contentType: 'text/html', body: `<script>
        let t = 0, st = -1; const dire = (event, info) => parent.postMessage(JSON.stringify({ event, info }), '*');
        window.cmd = []; window.dire = dire;
        addEventListener('message', e => { const o = JSON.parse(e.data);
          if (o.event === 'listening') dire('initialDelivery', { currentTime: t, duration: 600, playerState: st, playbackRate: 1 });
          if (o.event !== 'command') return; cmd.push([o.func, ...o.args]);
          if (o.func === 'seekTo') t = o.args[0]; if (o.func === 'playVideo') st = 1; if (o.func === 'pauseVideo') st = 2;
          if (/seekTo|playVideo|pauseVideo/.test(o.func)) dire('infoDelivery', { currentTime: t, playerState: st }); });
      </script>` });
    });
    assert.deepEqual(await p7.evaluate(() => ['https://youtu.be/Z46tdtuHs20?is=x', 'https://m.youtube.com/watch?app=m&v=Z46tdtuHs20&t=3', 'youtube.com/live/Z46tdtuHs20', 'https://youtu.be/court', 'https://exemple.fr/"><img>'].map(ytId)), ['Z46tdtuHs20', 'Z46tdtuHs20', 'Z46tdtuHs20', '', '']);
    await p7.click('#t4');
    await p7.click('#valt');
    await p7.fill('#ytin', 'https://youtu.be/Z46tdtuHs20?is=abc');
    await p7.click('#ytok');
    await p7.waitForFunction(() => YT.t != null);
    // pas de moment tant que la vidéo n'a pas été lancée
    assert.equal(await p7.evaluate(() => VT()), undefined);
    const lecteur = () => p7.frames().find(f => f.url().includes('/embed/Z46tdtuHs20'));
    await lecteur().evaluate(() => dire('infoDelivery', { currentTime: 65.2, playerState: 2 }));
    await p7.waitForFunction(() => YT.t === 65.2);
    await p7.click('#sayv [data-s="us+"]');
    await p7.click('#vg [data-g="Attaque"]');
    await p7.click('#vr [data-r="Point"]');
    assert.deepEqual((await actions(p7)).map(a => [a.g, a.r, a.us, a.t]), [['Attaque', 'Point', 1, 65]]);
    // un message d'une autre origine est ignoré
    await p7.evaluate(() => postMessage(JSON.stringify({ event: 'infoDelivery', info: { currentTime: 999 } }), '*'));
    await p7.click('#vlast [data-seek]');
    await p7.waitForFunction(() => YT.st === 1);
    assert.ok((await lecteur().evaluate(() => cmd)).some(c => c[0] === 'seekTo' && c[1] === 63));
    // quitter l'écran met en pause ; un autre set n'a pas cette vidéo
    await p7.click('#t2');
    await p7.waitForFunction(() => YT.st === 2);
    await p7.click('#t4');
    await p7.selectOption('#vsel', '2');
    await p7.waitForFunction(() => !document.querySelector('#ytbox iframe') && !document.getElementById('p4').classList.contains('yt'));
    await p7.selectOption('#vsel', '0');
    await p7.waitForFunction(() => YT.t != null);
    assert.match(charges.at(-1), /start=65&/);
    // vidéo interdite hors de YouTube
    await lecteur().evaluate(() => dire('onError', 150));
    await p7.waitForFunction(() => /interdit/.test(document.getElementById('ytmsg').textContent));
    // la sauvegarde garde la vidéo ; rien n'est demandé à YouTube hors de l'écran Vidéo
    await p7.click('#t3');
    await deplier(p7, 'Sauvegarde');
    const [d] = await Promise.all([p7.waitForEvent('download'), p7.click('#backupout')]);
    const p8 = await ouvrir(), demandes = [];
    p8.on('request', q => { if (/youtube/.test(q.url())) demandes.push(q.url()); });
    await p8.setInputFiles('#backupin', await d.path());
    await p8.waitForFunction(() => M().yt === 'Z46tdtuHs20');
    await p8.click('#t1');
    assert.deepEqual(demandes, []);
    // un identifiant abîmé est ignoré
    assert.equal(await p8.evaluate(() => { M().yt = '"><img src=x>'; return ytOn(); }), false);
    await p8.context().close();
    // retirer la vidéo garde les actions
    await p7.click('#t4');
    p7.on('dialog', x => x.accept());
    await p7.click('#ytdel');
    assert.equal(await p7.evaluate(() => ytOn()), false);
    assert.equal((await actions(p7)).length, 1);
    await p7.context().close();
  });
  await test('Ballon bas : contact retrouvé même si le ballon n’est pas lu sur les bras', async () => {
    const p = await ouvrir();
    const r = await p.evaluate(() => {
      // arrive de (800, 100) et touche les bras en (650, 480) à 1,000 s ; repart vers le haut ; pas lu de 0,95 à 1,10 s, un pied est lu à la place
      const F = [];
      for (let i = 0; i < 60; i++) {
        const t = i / 30, d = t - 1, cache = d > -.05 && d < .1, x = cache ? 900 : d < 0 ? 650 - 250 * d : 650 + 60 * d, y = cache ? 640 : d < 0 ? 480 + 800 * d + 450 * d * d : 480 - 900 * d + 450 * d * d;
        F.push(t, .9, x, y, 22);
      }
      const C = bfCont(Float32Array.from(F)), c = C[0], b = [560, 330, 700, 660];
      // poses : épaules en 400, bras tendus vers le ballon, ou le long du corps
      const pose = (x, y) => { const P = Array.from({ length: 33 }, () => [620, 450]); P[11] = P[12] = [630, 400]; P[13] = P[14] = [(630 + x) / 2, (400 + y) / 2]; for (let i = 15; i <= 22; i++) P[i] = [x, y]; return P; };
      const avec = pose(655, 478), sans = pose(570, 560);
      return { n: C.length, t: Math.abs(c.t - 1) < .02, ou: Math.hypot(c.x - 650, c.y - 480) < 15, avec: bfMain(c, b, [avec, avec, avec]).p > .3, sans: bfMain(c, b, [sans, sans, sans]).p < .3, vide: bfCont(new Float32Array(0)).length };
    });
    assert.deepEqual(r, { n: 1, t: true, ou: true, avec: true, sans: true, vide: 0 });
    await p.context().close();
  });

  await test('Bras relus : une touche hésitante est gardée si le ballon est sur les bras, refusée sinon', async () => {
    const p = await ouvrir();
    const r = await p.evaluate(async () => {
      // faux deuxième modèle : bras droit du coude (60, 100) au poignet (90, 80), dans une vue de 192 x 256 ; le reste en (10, 10)
      const X = new Float32Array(17 * 384), Y = new Float32Array(17 * 512);
      for (let k = 0; k < 17; k++) { const [x, y] = k === 8 ? [60, 100] : k === 10 ? [90, 80] : [10, 10]; X[k * 384 + 2 * x] = 1; Y[k * 512 + 2 * y] = 1; }
      BR = async () => [X, Y];
      // vue posée en (500, 300), un point de la vue = 2 points de l'image
      const v = { p: new Uint8ClampedArray(192 * 256 * 4), x: 500, y: 300, s: 2 };
      const dessus = await brDist([v, v, v], () => [695, 450], 200), loin = await brDist([0, v, 0], () => [900, 700], 200);
      return { dessus: dessus < .05, loin: loin === 1.2, gardee: brNote(.2, dessus) >= .42, refusee: brNote(.35, loin) < .42, sure: brNote(.9, .1) > .8 };
    });
    assert.deepEqual(r, { dessus: true, loin: true, gardee: true, refusee: true, sure: true });
    await p.context().close();
  });

  await test('Numéro de maillot : il départage deux coéquipiers, et ne sert pas s’il n’est pas lu ou contredit les photos', async () => {
    const p = await ouvrir();
    const r = await p.evaluate(() => {
      // deux joueurs, le 12 à gauche et le 8 à droite ; un mauvais 1 de temps en temps
      const b = [[0, 0, 50, 200], [300, 0, 350, 200]], F = n => Array.from({ length: 20 }, (_, i) => ({ t: i / 5, b, n: n(i) }));
      const lus = i => [[0, 12, 80, 17, 10], [1, i % 9 ? 8 : 1, 85]], ech = (f, R) => [[{ F: f }], [f.map(() => R)]];
      const L = nuNote(...ech(F(lus), 0), 12)[0], jamais = nuNote(...ech(F(() => [[0, 8, 90]]), 0), 12);
      const photo = F(lus).concat({ t: 4.1, b, tap: 1 }), contre = nuNote(...ech(photo, 1), 12);
      const joueur = M().players.find(p => p.id === M().player), avant = joueur.number, no = v => { joueur.number = v; return nuNo(); };
      const nos = [no('12'), no(' 7 '), no(''), no('A1')]; joueur.number = avant;
      return { lui: L.every(x => x[0] > 2), autre: L.every(x => x[1] < 0), jamais, contre, nos };
    });
    assert.deepEqual(r, { lui: true, autre: true, jamais: null, contre: null, nos: [12, 7, null, null] });
    await p.context().close();
  });

  await test('Voir par étapes : saut de 0,5 s mesuré, rien sans saut', async () => {
    const p = await ouvrir();
    const r = await p.evaluate(() => {
      // joueur de 200 px, 1,85 m : épaules, hanches et chevilles montent ensemble pendant le saut
      const pose = y => Array.from({ length: 17 }, (_, k) => [100, (k < 5 ? 20 : k < 11 ? 36 : k < 13 ? 100 : k < 15 ? 150 : 200) - y, .9]);
      const saut = haut => Array.from({ length: 68 }, (_, i) => { const t = (i - 40) / 30, h = Math.max(0, haut * (1 - (t / .25) ** 2)); return [10 + t, pose(h), [60, 0, 140, 210]]; });
      const o = etPas(saut(33), [], 10), sans = etPas(saut(0), [], 10);
      return { air: Math.abs(o.air - .5) < .07, sommet: Math.abs(o.som) < .03, frappe: o.tc, sans: sans.T === undefined };
    });
    assert.deepEqual(r, { air: true, sommet: true, frappe: null, sans: true });
    await p.context().close();
  });

  await test('Ballon jaune : confirmé s’il est jaune et bouge, pas s’il est immobile ou blanc', async () => {
    const p = await ouvrir();
    const r = await p.evaluate(() => {
      // 9 images de la zone, fond gris, un disque de rayon 3 en (60 + pas × image, 80)
      const vue = (c, pas) => { const px = new Uint8Array(36 * QC * QL).fill(120); for (let f = 0; f < 9; f++) for (let y = 77; y < 84; y++) for (let x = 57; x < 64; x++) if (Math.hypot(x - 60, y - 80) < 3.2) px.set([...c, 255], 4 * ((f * QL + y) * QC + x + pas * f)); return px; };
      const lit = (c, pas) => bfJaune(vue(c, pas), 4, 60 + 4 * pas, 80);
      return { vole: lit([230, 200, 40], 8), immobile: lit([230, 200, 40], 0), blanc: lit([240, 240, 240], 8), bleu: lit([30, 60, 220], 8) };
    });
    assert.deepEqual(r, { vole: true, immobile: false, blanc: false, bleu: false });
    await p.context().close();
  });

  await test('Aucune erreur JavaScript', async () => assert.deepEqual(erreurs, []));
} finally {
  await nav.close();
  serveur.close();
}
process.exit(echecs ? 1 : 0);
