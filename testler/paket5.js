// Yazıcıoğlu Çilek Döviz: iş defteri (tamir, sipariş, emanet; kapora ve teslim tutarının kasaya işlenmesi, hatırlatma, WhatsApp
// mesajı), değişiklik geçmişi (silinen ve düzenlenen işlemler, geri yükleme, geri alınanın yazılmaması) ve uygulama kilidi (PIN).
const { chromium, devices } = require('playwright');
const assert = require('assert');
const ROOT = require('path').resolve(__dirname, '..');
// PIN özeti güvenli bağlamda SHA-256 ile alınır: localhost güvenli sayılır (istek diskten karşılanır, sunucu gerekmez)
const URL = 'http://localhost:9876/doviz-kasasi.html';
const iso = (back) => { const d = new Date(Date.now() - back * 864e5);
  return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
const SEED = {
  tx: [
    { id: '1', seq: 1, date: '2020-01-01', type: 'in', cur: 'TRY', amount: 500000, rate: 1, note: 'Açılış' },
    { id: '2', seq: 2, date: '2020-01-01', type: 'in', cur: 'USD', amount: 1000, rate: 40, note: '' },
    { id: 's1', seq: 3, date: iso(0), type: 'out', cur: 'USD', amount: 100, rate: 50.4, note: 'Ahmet Bey', ref: 49.9 },
    { id: 'd1', seq: 4, date: iso(0), type: 'in', cur: 'USD', amount: 200, rate: 49.9, note: 'Silinecek' },
  ],
  rates: { USD: 50 }, sell: { USD: 50.2 }, myRates: { USD: { buy: 49.9, sell: 50.4 } },
  ratesUpdated: new Date().toISOString(), rateSrc: 'tr',
};

(async () => {
  const b = await chromium.launch();
  const errors = [];
  const open = async (name, opts) => {
    const ctx = await b.newContext(opts);
    await ctx.route(/truncgil|er-api|frankfurter|gold-api/, (r) => r.abort());
    await ctx.route('http://localhost:9876/**', (r) => r.fulfill({ path: ROOT + new globalThis.URL(r.request().url()).pathname }));
    const p = await ctx.newPage();
    const dialogs = [];
    p.on('pageerror', (e) => errors.push(name + ': ' + e.message));
    p.on('dialog', (d) => { dialogs.push(d.message()); d.accept(); });
    await p.addInitScript((seed) => {
      if (!localStorage.getItem('doviz-kasasi-v1')) localStorage.setItem('doviz-kasasi-v1', JSON.stringify(seed));
      navigator.share = (d) => { window.__shared = d.text; return Promise.resolve(); };
      window.open = (u) => { window.__opened = u; return null; };
    }, SEED);
    await p.goto(URL);
    const txt = async (sel) => (await p.textContent(sel)).replace(/\s+/g, ' ').trim();
    const store = () => p.evaluate(() => JSON.parse(localStorage.getItem('doviz-kasasi-v1')));
    const uiStore = () => p.evaluate(() => JSON.parse(localStorage.getItem('doviz-kasasi-ui') || '{}'));
    return { ctx, p, txt, store, uiStore, dialogs };
  };

  for (const [name, opts] of [['telefon', { ...devices['iPhone 13'] }], ['masaustu', { viewport: { width: 1200, height: 900 } }]]) {
    const { ctx, p, txt, store, uiStore, dialogs } = await open(name, opts);
    const phone = name === 'telefon';
    const noSideScroll = async (where) => assert.ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), where + ': yatay kayma');
    let st;
    assert.ok(await p.evaluate(() => window.isSecureContext && !!crypto.subtle));
    assert.ok(await p.isHidden('#lock') && await p.isHidden('#jobBanner'));

    // ================= 1. İş defteri =================
    await p.click('button[data-go="cari"]'); await p.click('button[data-go="isler"]');
    assert.equal(await p.getAttribute('body', 'data-view'), 'isler');
    assert.ok(await p.isHidden('#jForm') && await p.isVisible('#jEmpty'));
    await p.click('[data-toggle="isler"]');
    await p.click('#jForm button[type="submit"]');
    assert.equal(await txt('#jMsg'), 'Müşterinin adını yazın.');
    await p.fill('#jName', 'Ayşe Hanım');
    await p.click('#jForm button[type="submit"]');
    assert.equal(await txt('#jMsg'), 'İşi ya da malı kısaca yazın.');
    await p.fill('#jWhat', 'Bilezik lehim'); await p.fill('#jPrice', '100'); await p.fill('#jDeposit', '200');
    await p.click('#jForm button[type="submit"]');
    assert.equal(await txt('#jMsg'), 'Kapora ücretten büyük olamaz.');
    const n0 = (await store()).tx.length;
    await p.fill('#jPhone', '0532 111 22 33'); await p.fill('#jDue', iso(0));
    await p.fill('#jPrice', '1.500'); await p.fill('#jDeposit', '500');
    assert.ok(await p.isChecked('#jPost'));
    await p.click('#jForm button[type="submit"]');
    assert.equal(await txt('#toastMsg'), 'Ayşe Hanım için tamir kaydedildi. Kapora TL kasasına işlendi.');
    st = await store();
    assert.deepEqual(st.jobs.map((j) => [j.kind, j.name, j.phone, j.what, j.due, j.price, j.deposit, j.status]),
      [['tamir', 'Ayşe Hanım', '05321112233', 'Bilezik lehim', iso(0), 1500, 500, 'open']]);
    assert.equal(st.tx.length, n0 + 1);
    let last = st.tx[st.tx.length - 1];
    assert.deepEqual([last.cur, last.type, last.amount, last.note], ['TRY', 'in', 500, 'Kapora: Ayşe Hanım — Bilezik lehim']);
    assert.equal(await p.inputValue('#jName'), '');
    // Teslim günü bugün: uyarı çıkar, satır işaretlenir
    assert.ok(await p.isVisible('#jobBanner'));
    assert.equal(await txt('#jobText'), 'Ayşe Hanım için tamir teslim günü geldi.');
    const job = p.locator('#jList li', { hasText: 'Ayşe Hanım' });
    assert.ok((await job.getAttribute('class')).includes('late'));
    let line = (await job.textContent()).replace(/\s+/g, ' ');
    assert.ok(line.includes('BUGÜN') && line.includes('Ücret ₺1.500,00') && line.includes('Kapora ₺500,00') && line.includes('Kalan ₺1.000,00'), line);
    // Hazır → müşteriye WhatsApp mesajı
    await job.getByRole('button', { name: 'Hazır' }).click();
    assert.ok((await job.getAttribute('class')).includes('ready'));
    assert.ok(await p.isHidden('#jobBanner'));
    await job.getByRole('button', { name: 'Haber ver' }).click();
    const wa = await p.evaluate(() => window.__opened);
    assert.ok(wa.startsWith('https://wa.me/905321112233?text='), wa);
    const msg = decodeURIComponent(wa.split('text=')[1]);
    assert.ok(msg.startsWith('Merhaba Ayşe Hanım, Yazıcıoğlu Çilek Döviz olarak') && msg.includes('tamire bıraktığınız “Bilezik lehim” hazır') &&
              msg.includes('Kalan tutar: ₺1.000,00.'), msg);
    // Teslim: kalan tutar önerilir, kasaya işlenir; geri alınabilir
    await job.getByRole('button', { name: 'Teslim et' }).click();
    assert.equal(await p.inputValue('#dlgInput'), '1000');
    await p.click('#dlgForm button[type="submit"]');
    st = await store();
    last = st.tx[st.tx.length - 1];
    assert.equal(st.jobs[0].status, 'done');
    assert.deepEqual([last.cur, last.type, last.amount, last.note], ['TRY', 'in', 1000, 'Tamir teslim: Ayşe Hanım — Bilezik lehim']);
    assert.equal(await txt('#toastMsg'), 'Ayşe Hanım teslim edildi. ₺1.000,00 TL kasasına işlendi.');
    await p.click('#toastUndo');
    st = await store();
    assert.equal(st.jobs[0].status, 'ready');
    assert.equal(st.tx.length, n0 + 1);
    // Emanet: para sorulmadan teslim edilir. Sipariş: kapora kasaya işlenmeden de kaydedilebilir
    await p.click('label[for="jEmanet"]'); await p.fill('#jName', 'Veli Bey'); await p.fill('#jWhat', 'Kapalı zarf');
    await p.click('#jForm button[type="submit"]');
    assert.equal(await txt('#toastMsg'), 'Veli Bey için emanet kaydedildi.');
    assert.ok(await p.isHidden('#toastUndo'));
    await p.locator('#jList li', { hasText: 'Veli Bey' }).getByRole('button', { name: 'Teslim et' }).click();
    assert.ok(!(await p.evaluate(() => document.getElementById('dlg').open)));
    st = await store();
    assert.equal(st.jobs.find((j) => j.name === 'Veli Bey').status, 'done');
    await p.click('label[for="jSiparis"]'); await p.fill('#jName', 'Can Bey'); await p.fill('#jWhat', '5 gr künye');
    await p.fill('#jDue', iso(-3)); await p.fill('#jDeposit', '750'); await p.uncheck('#jPost');
    await p.click('#jForm button[type="submit"]');
    st = await store();
    assert.equal(st.tx.length, n0 + 1);                                   // kapora kasaya işlenmedi
    assert.deepEqual(st.jobs.map((j) => j.kind + ':' + j.status), ['tamir:ready', 'emanet:done', 'siparis:open']);
    assert.ok(await p.isHidden('#jobBanner'));                            // teslim günü ileride
    // Sıra: hazır olan üstte, teslim edilen en altta. Silme
    assert.deepEqual((await p.locator('#jList li b').allTextContents()), ['Ayşe Hanım', 'Can Bey', 'Veli Bey']);
    await p.locator('#jList li', { hasText: 'Can Bey' }).locator('button.x').click();
    assert.ok(dialogs.pop().startsWith('Can Bey kaydı silinsin mi?'));
    assert.equal((await store()).jobs.length, 2);
    if (phone) await noSideScroll('işler');
    await p.reload();                                                     // kayıt kalıcı
    await p.click('button[data-go="cari"]'); await p.click('button[data-go="isler"]');
    assert.equal(await p.locator('#jList li').count(), 2);

    // ================= 2. Değişiklik geçmişi =================
    await p.click('button[data-go="gun"]'); await p.click('button[data-go="liste"]');
    assert.equal((await store()).log.length, 0);                          // eklemeler ve geri alınanlar geçmişe yazılmaz
    assert.ok(await p.isHidden('#logList'));
    await p.click('[data-toggle="gecmis"]');
    assert.ok(await p.isVisible('#logEmpty'));
    const row = (text) => p.locator('#txBody tr', { hasText: text }).first();
    const act = async (text, button) => {
      if (phone) await row(text).locator('td').nth(2).click();
      await row(text).getByRole('button', { name: button }).click();
    };
    await act('Silinecek', 'Sil');
    st = await store();
    assert.ok(!st.tx.some((t) => t.id === 'd1'));
    assert.deepEqual(st.log.map((e) => [e.kind, e.b.id, e.b.amount, e.a]), [['sil', 'd1', 200, null]]);
    await p.click('#toastUndo');                                          // geri alınan silme geçmişte kalmaz
    st = await store();
    assert.ok(st.tx.some((t) => t.id === 'd1'));
    assert.equal(st.log.length, 0);
    await act('Silinecek', 'Sil');
    assert.equal((await store()).log.length, 1);
    const entry = p.locator('#logList li').first();
    line = (await entry.textContent()).replace(/\s+/g, ' ');
    assert.ok(line.startsWith('Silindi ') && line.includes('Alış') && line.includes('200,00 USD') && line.includes('kur 49,9000') && line.includes('Silinecek'), line);
    await entry.getByRole('button', { name: 'Geri yükle' }).click();
    st = await store();
    assert.deepEqual(st.tx.filter((t) => t.id === 'd1').map((t) => [t.amount, t.rate, t.note]), [[200, 49.9, 'Silinecek']]);
    assert.ok(st.log[0].back);
    assert.equal(await txt('#toastMsg'), 'İşlem geri yüklendi.');
    assert.equal(await p.locator('#logList li').first().getByRole('button', { name: 'Geri yükle' }).count(), 0);
    assert.ok((await txt('#logList')).includes('Geri yüklendi'));
    // Düzenleme: eski ve yeni hali yazılır
    await act('Ahmet Bey', 'Düzenle');
    await p.fill('#fAmount', '150'); await p.click('#btnSave');
    st = await store();
    assert.deepEqual(st.log.map((e) => e.kind), ['sil', 'degis']);
    assert.deepEqual([st.log[1].b.id, st.log[1].b.amount, st.log[1].a.amount], ['s1', 100, 150]);
    await p.click('button[data-go="gun"]'); await p.click('button[data-go="liste"]');
    line = (await p.locator('#logList li').first().textContent()).replace(/\s+/g, ' ');   // en yeni üstte
    assert.ok(line.startsWith('Düzenlendi ') && line.includes('Eski: ') && line.includes('100,00 USD') && line.includes('Yeni: ') && line.includes('150,00 USD'), line);
    // Yeni işlem eklemek geçmişe yazılmaz; yeniden açılışta geçmiş durur
    await p.click('button[data-go="islem"]');
    await p.click('label[for="tIn"]'); await p.click('#quick button:has-text("USD")'); await p.fill('#fAmount', '10'); await p.click('#btnSave');
    assert.equal((await store()).log.length, 2);
    await p.reload();
    await p.click('button[data-go="gun"]'); await p.click('button[data-go="liste"]');
    assert.equal(await p.locator('#logList li').count(), 2);
    assert.ok(await p.isVisible('#logList'));                             // açık bırakılan bölüm hatırlanır
    if (phone) await noSideScroll('işlemler');

    // ================= 3. Uygulama kilidi =================
    assert.ok((await txt('#lockInfo')).startsWith('Tezgâhta duran telefona'));
    assert.ok(await p.isHidden('#btnLockNow') && await p.isHidden('#btnLockOff'));
    await p.click('#btnLockSet');
    assert.equal(await p.getAttribute('#dlgInput', 'type'), 'password');
    await p.fill('#dlgInput', '12'); await p.click('#dlgForm button[type="submit"]');
    assert.equal(await txt('#dlgMsg'), 'PIN 4–8 rakam olmalı.');
    await p.fill('#dlgInput', '2468'); await p.click('#dlgForm button[type="submit"]');
    await p.waitForFunction(() => !document.getElementById('dlg').open);
    let ui = await uiStore();
    assert.ok(ui.lock && /^[0-9a-f]{64}$/.test(ui.lock.hash) && ui.lock.salt && !JSON.stringify(ui).includes('2468'));
    assert.equal(await txt('#toastMsg'), 'PIN kaydedildi; uygulama artık kilitli açılacak.');
    assert.equal(await txt('#btnLockSet'), 'PIN’i değiştir');
    assert.ok(await p.isHidden('#lock'));                                 // PIN belirlemek o anda kilitlemez
    await p.click('#btnLockNow');
    assert.ok(await p.isVisible('#lock'));
    assert.equal(await txt('#lockTitle'), 'Yazıcıoğlu Çilek Döviz');
    await p.fill('#lockPin', '1111'); await p.click('#lockForm button[type="submit"]');
    await p.waitForFunction(() => document.getElementById('lockMsg').textContent === 'PIN yanlış.');
    assert.ok(await p.isVisible('#lock'));
    await p.fill('#lockPin', '2468'); await p.click('#lockForm button[type="submit"]');
    await p.waitForSelector('#lock', { state: 'hidden' });
    await p.reload();                                                     // açılışta kilitli gelir
    assert.ok(await p.isVisible('#lock'));
    // "PIN'imi unuttum": geri sayım başlar; PIN yazılırsa iptal olur, kilit yerinde kalır
    await p.click('#btnLockForgot');
    assert.ok((await txt('#lockMsg')).includes('saniye sonra kaldırılacak; kayıtlarınız silinmez'));
    await p.fill('#lockPin', '2468'); await p.click('#lockForm button[type="submit"]');
    await p.waitForSelector('#lock', { state: 'hidden' });
    assert.ok((await uiStore()).lock);
    // Geri sayım bitince kilit kalkar, kayıtlar durur
    await p.click('button[data-go="gun"]'); await p.click('button[data-go="liste"]');
    await p.clock.install();
    await p.click('#btnLockNow');
    await p.click('#btnLockForgot');
    await p.clock.runFor(62000);
    await p.waitForSelector('#lock', { state: 'hidden' });
    assert.equal((await uiStore()).lock, null);
    assert.equal((await store()).tx.length, st.tx.length + 1);
    assert.equal(await txt('#btnLockSet'), 'PIN belirle');
    // Kilidi elle kaldırma
    await p.click('#btnLockSet'); await p.fill('#dlgInput', '135790'); await p.click('#dlgForm button[type="submit"]');
    await p.waitForFunction(() => !document.getElementById('dlg').open);
    assert.ok((await uiStore()).lock);
    await p.click('#btnLockOff');
    assert.equal(dialogs.pop(), 'Uygulama kilidi kaldırılsın mı?');
    assert.equal((await uiStore()).lock, null);
    assert.ok(await p.isHidden('#btnLockOff'));
    await ctx.close();
  }
  await b.close();
  assert.deepEqual(errors, []);
  console.log('PAKET 5 SINAMALARI GEÇTİ');
})().catch((e) => { console.error('HATA', e.message, (e.stack || '').split('\n').filter((l) => l.includes('paket5.js')).slice(0, 2).join(' | ')); process.exit(1); });
