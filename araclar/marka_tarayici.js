await (async () => {
// Yatırım Enstitüsü logosu (12 Aralık 2026 kararı): Telegram webhook'una giden her 'photo' görseline
// ortada silik filigran + sağ üst köşede logo ekler. Sekmede BİR KEZ çalıştır (sayfa yenilenirse tekrar).
if (window.__markaKurulu) return 'zaten-kurulu';
const R = 'https://raw.githubusercontent.com/volkankocabas82-svg/geri-alim-videolari/main/gorseller/logo/';
const yukle = u => new Promise((ok, no) => { const i = new Image(); i.crossOrigin = 'anonymous'; i.onload = () => ok(i); i.onerror = () => no(new Error('logo yüklenemedi: ' + u)); i.src = R + u; });
const L = { renkli: await yukle('logo_renkli.png'), beyaz: await yukle('logo_beyaz.png'), isaret: await yukle('isaret_beyaz.png') };
window.__marka = async (blob) => {
  const bm = await createImageBitmap(blob); const W = bm.width, H = bm.height;
  const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d'); x.drawImage(bm, 0, 0);
  const px = (a, b) => x.getImageData(a, b, 1, 1).data;
  const z = px(3, Math.floor(H / 2)); const acik = z[0] + z[1] + z[2] > 450;
  // sağ üstte boş (tek renkli) yer ara: logo yazının/çizginin üstüne binmesin
  const bosMu = (x0, y0, w, h) => { const d = x.getImageData(x0, y0, w, h).data; const r0 = d[0], g0 = d[1], b0 = d[2];
    for (let i = 0; i < d.length; i += 16) { if (Math.abs(d[i] - r0) + Math.abs(d[i + 1] - g0) + Math.abs(d[i + 2] - b0) > 40) return false; } return true; };
  const k = acik ? L.renkli : L.beyaz; const m = Math.max(8, Math.round(W * 0.018)); let yer = null;
  for (let kw = Math.round(W * 0.16); kw >= Math.round(W * 0.075) && !yer; kw -= Math.round(W * 0.01)) {
    const kh = Math.round(kw * k.height / k.width);
    for (let y = Math.round(m * 0.6); y < H * 0.22 && !yer; y += 3) { if (bosMu(W - kw - m - 6, y - 4, kw + 12, kh + 8)) yer = [W - kw - m, y, kw, kh]; }
  }
  // filigran (ortada, çok silik)
  const f = acik ? L.renkli : L.isaret; let fw = acik ? W * 0.5 : Math.min(W, H) * 0.55, fh = fw * f.height / f.width;
  if (fh > H * 0.7) { fh = H * 0.7; fw = fh * f.width / f.height; }
  x.globalAlpha = acik ? 0.07 : 0.06; x.drawImage(f, (W - fw) / 2, (H - fh) / 2, fw, fh);
  if (yer) { x.globalAlpha = acik ? 1 : 0.9; x.drawImage(k, yer[0], yer[1], yer[2], yer[3]); }
  x.globalAlpha = 1; window.__markaSon = yer ? 'kose+filigran' : 'yalniz-filigran';
  return await new Promise(r => c.toBlob(r, 'image/png'));
};
const ozgun = window.fetch.bind(window);
window.fetch = async (u, o) => {
  if (String(u).includes('hooks.zapier.com') && o && o.body instanceof FormData && o.body.get('photo') instanceof Blob) {
    const fd = new FormData();
    for (const [a, v] of o.body.entries()) { if (a === 'photo' && v instanceof Blob) fd.append(a, await window.__marka(v), v.name || 'gorsel.png'); else fd.append(a, v); }
    o = { ...o, body: fd };
  }
  return ozgun(u, o);
};
window.__markaKurulu = true; return 'kuruldu';
})()
