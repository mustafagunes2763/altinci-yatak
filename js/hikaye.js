// ALTINCI YATAK — hikâye. Her sahne bağımsız başlar; kayıt sahne başında alınır.
import * as B from './belgeler.js';

const G = (o, k, n) => { o.v.g[k] = (o.v.g[k] || 0) + n; };
export const ilkDurum = () => ({ g: { baran: 0, kerem: 0, selim: 0, yusuf: 0, hasan: 0, nermin: 0 }, kanit: [], sayfa: 1, para: 640, uyari: 0, imza: 0, imzaSay: 0, saglik: 0 });

export const sahneler = [
  // ------------------------------------------------------------------ BÖLÜM 1
  { id: 'b1_dis', b: 1, ad: 'Boş Değil', oku: async o => {
    await o.sahne('dis', 'gece', { yer: 'basla', ses: 'o_dis', kar: 1, siyah: 1 });
    await o.kart(1, 'Boş Değil', '3 Kasım 2026, Salı', 'Erzurum');
    o.saat('22.47'); await o.ac(1.6); o.muzik('m_huzun', .5);
    await o.ic('Ekim ayını dayımın bir tanıdığının kanepesinde geçirdim. Dün akşam mesaj geldi: ek yerleştirme.');
    await o.ic('Akçatepe Öğrenci Yurdu. B Blok. Oda 412.');
    o.hedef('23.00’ten önce yurda gir'); o.ipucu('hareket');
    let yazdi = 0;
    o.yaklas([-19, 0], 3.2, async () => {
      if (yazdi) return; yazdi = 1; o.mesaj('Annem', 'Vardın mı oğlum'); o.mesaj('Annem', 'Orası soğukmuş atkını tak');
      const s = await o.sec(['“Vardım anne. Yurt güzel.”', '“Kapısındayım. Çok kar var.”'], { baslik: 'Annene ne yazacaksın?' });
      o.gonderdim('Annem', s ? 'Kapısındayım. Çok kar var' : 'Vardım anne. Yurt güzel'); await o.bekle(1.2); o.mesaj('Annem', s ? 'Üşütme sakın. Babanın montunu iyi ki koymuşum' : 'Çok şükür. Baban da sevindi'); o.v.anne = s;
    });
    o.nokta('bank', { p: [-10.2, 2.35, .7], ad: 'Bank', f: () => o.ic('Karın üstünde taze bir el izi var. Biri az önce buradan kalkmış.') });
    o.nokta('pencere', { p: [-3, 4.8, 3.2], ad: 'Dördüncü kat', uzak: 9, r: 11, f: () => o.ic('Dördüncü katta tek bir pencere sapsarı yanıyor. Orası mı acaba?') });
    await o.nokta('kapi', { p: [-.4, 0, 1.2], ad: 'İçeri gir', r: 2.2, zorunlu: 1 });
    o.efekt('kapi_ac'); await o.karart(.7);
  } },

  { id: 'b1_giris', b: 1, ad: 'Danışma', oku: async o => {
    await o.sahne('giris', 'gece', { yer: 'dis_kapi', ses: 'o_giris' }); o.saat('22.54'); o.muzik(null);
    const H = await o.kisi('hasan', { yer: 'hasan_ayak', anim: 'dur', ruh: 'yorgun', bak: 1 });
    await o.ac(.8); o.hedef('Danışmaya git');
    o.nokta('pano', { p: [6.7, .05, 1.5], ad: 'Duyuru panosu', r: 2.4, f: () => o.belge(B.pano()) });
    await o.nokta('hasan', { p: [4.3, 7.1, 1.3], ad: 'Güvenlik görevlisi', r: 2.4, zorunlu: 1 });
    o.kilit(1); o.bakAna('hasan');
    await o.de('hasan', 'Dur bakalım evladım. Bu saatte valizle gelen, ya yeni kayıttır ya da evden kovulmuştur.');
    const s = await o.sec(['Yeni kayıt. Ek yerleştirmeden geldim.', 'Otobüs gecikti, kusura bakmayın.']);
    if (s) { G(o, 'hasan', 1); await o.de('hasan', 'Bu havada gelmiş olması mucize. Gel, ısın biraz.', { ruh: 'sicak' }); }
    else await o.de('hasan', 'Kasımda ek yerleştirme… Demek biri çıkmış, sen girmişsin.');
    await o.de('hasan', 'Kimliğini ver. Emre… Şu ekrana da yüzünü göster, sistem seni tanısın.');
    o.kilit(0); o.hedef('Turnikedeki ekrana yüzünü göster');
    await o.nokta('terminal', { p: [3.9, 3.55, 1.32], ad: 'Yüz tanıma ekranı', r: 1.5, zorunlu: 1 });
    o.efekt('bip_ret'); o.yazi('KAYIT BULUNAMADI', 'kotu'); await o.bekle(1.1); o.kilit(1); o.bakAna('hasan');
    await o.de('hasan', 'Tanımaz. Kimseyi ilk seferde tanımaz o. Ben elle yazarım.', { ruh: 'gulumse' });
    await o.de('hasan', 'On bire altı var. Ucu ucuna yetişmişsin. On birde sistem kapanır, sonrası benim elimde değil.');
    await o.de('hasan', 'Oda dört yüz on iki.');
    H.ruh = 'uzgun'; H.bak(null); await o.bekle(1.4); H.bak(o.goz);
    await o.de('hasan', 'Altıncı yatak.', { ruh: 'uzgun' });
    const k = await o.sec(['Bir sorun mu var?', 'Oda altı kişilik mi?']);
    if (!k) await o.de('hasan', 'Yok. Uzun zamandır boştu da. Yani… boş görünüyordu.', { ruh: 'suclu' });
    else await o.de('hasan', 'Altı kişilik. Ama sen kendini beşinci gibi düşün. Alışırsın.', { ruh: 'suclu' });
    await o.de('hasan', 'Nevresimin, battaniyen burada. Şuraya bir imza at.'); o.efekt('kalem'); await o.bekle(1.2);
    await o.de('hasan', 'Asansör çalışıyor. Çalışıyor da… dördüncü kat dediğin nedir, genç adamsın. Merdivenden çık sen.', { ruh: 'suclu' });
    o.kilit(0); o.hedef('4. kata çık'); o.efekt('turnike');
    o.nokta('otomat', { p: [9.4, .8, 1.2], ad: 'Otomat', r: 1.8, f: () => o.ic('Tost 95 lira. Cebimde 640 lira var. Tok sayılırım.') });
    const y = await o.biri({ asansor: { p: [13.9, 3.5, 1.15], ad: 'Asansör', r: 1.9 }, merdiven: { p: [13.9, 6.8, 1.2], ad: 'Merdiven', r: 1.9 } });
    o.v.ilkYol = y; if (y === 'asansor') { o.efekt('ding'); await o.asansorKapi('giris', 1); } await o.karart(.6);
  } },

  { id: 'b1_yol', b: 1, ad: 'Dört Kat', oku: async o => {
    if (o.v.ilkYol === 'asansor') {
      await o.kabin('acik', { kat: 'Z' }); await o.ac(.6); o.hedef('4. kat düğmesine bas');
      o.nokta('form', { p: [0, .54, 1.57], ad: 'Bakım formu', r: 1.2, f: () => o.ic('“Asansör aylık bakım formu.” Her ayın yanında aynı imza var.') });
      await o.nokta('buton', { p: [1.22, 1.17, 1.3], ad: '4', r: 1.4, zorunlu: 1 }); o.efekt('bip_ok'); await o.kabinKapi(0); o.hedef('');
      await o.kabinGit(['Z', '1', '2', '3'], 2.1);
      o.efekt('as_fren'); o.sars(.05, 1.9); o.titre(2.2); await o.bekle(2.1); o.dongu('as_motor', 0); o.kabinEkran('3'); await o.bekle(1.4);
      await o.ic('Üç yaz dayımın yanında çalıştım. Asansör bakımına giderdik. Bu sesi bilirim.'); await o.ic('Fren balatası. Bitmiş.'); await o.bekle(.6);
      o.sars(.02, .5); await o.kabinGit(['3', '4'], 1.7); o.efekt('ding'); o.sars(.025, .4); await o.kabinKapi(1);
      await o.ic('Kabin kata tam oturmadı. Dört parmak aşağıda kaldı.');
    } else {
      o.siyahta(); o.dongu('adim', 1); await o.ic('Dört kat. Valiz yirmi iki kilo.'); await o.bekle(.6); o.efekt('as_fren', .35);
      await o.ic('Üçüncü katta durdum. Duvarın arkasından asansör geçti. Bir ses çıkardı.'); o.dongu('adim', 0);
      await o.ic('Üç yaz dayımın yanında asansör bakımına gittim. O sesi bilirim. Fren balatası bitince öyle öter.');
    }
    o.v.balata = 1; await o.karart(.5);
  } },

  { id: 'b1_kat', b: 1, ad: 'Dördüncü Kat', oku: async o => {
    await o.sahne('kat', 'acik', { yer: o.v.ilkYol === 'asansor' ? 'asansor' : 'merdiven', ses: 'o_kat' }); o.saat('22.56');
    const K = await o.kisi('kerem', { yer: [13.1, .55, 1.9], anim: 'mesaj' }); await o.ac(.7); o.hedef('412’yi bul');
    o.nokta('pano', { p: [4.57, -1.35, 1.5], ad: 'Duyuru panosu', r: 2, f: () => o.belge(B.pano()) });
    await o.yakin([13.1, .9], 3.6); o.kilit(1); K.bak(o.goz); K.oyna('dur'); o.bakAna('kerem');
    await o.de('kerem', 'Hop. Kayboldun mu kardeşim? Dördüncü kat burası, çıkış aşağıda.', { ruh: 'gulumse' });
    await o.sec(['412’yi arıyorum.', 'Yeni geldim. Oda 412.']);
    await o.de('kerem', 'Dört yüz on iki mi?', { ruh: 'saskin' }); K.ruh = 'notr'; await o.bekle(.7);
    await o.de('kerem', 'Şaka yapıyorsun. Orası bizim oda.');
    await o.de('kerem', 'Neyse, gel. Ben Kerem. Baştan söyleyeyim, Selim’in yanında çorapla yatağa çıkma. Kafayı yer.', { ruh: 'gulumse' });
    o.kilit(0); o.hedef('Kerem’i takip et'); K.bak(null); o.yuru('kerem', [[14.6, 1.1], [16.7, 1.35]], { bitis: 'dur' }).then(() => { K.don(1.57); K.bak(o.goz); });
    await o.nokta('kapi', { p: [17.2, 2.2, 1.2], ad: '412', r: 1.7, zorunlu: 1 }); o.efekt('kapi_ac'); await o.karart(.5);
  } },

  { id: 'b1_oda', b: 1, ad: 'Oda 412', oku: async o => {
    await o.sahne('oda', 'aksam0', { yer: 'giris', ses: 'o_oda' }); o.saat('22.57');
    const S = await o.kisi('selim', { yer: 'masa1o', anim: 'otur', poz: 'masa' }), Y = await o.kisi('yusuf', { yer: 'yusufo', anim: 'otur', poz: 'yatak' }), K = await o.kisi('kerem', { yer: [1.75, 2.75, .1], anim: 'dur' });
    await o.ac(.7); o.kilit(1); o.bakAna('kerem');
    await o.de('kerem', 'Beyler, misafir var.', { ruh: 'gulumse' }); S.poz = null; S.don(2.6); S.bak(o.goz); Y.bak(o.goz); o.bakAna('selim');
    await o.de('selim', 'Ne misafiri? Saat on bir.', { ruh: 'sert' });
    await o.de('kerem', 'Misafir değil aslında. Bizim odaya yerleştirmişler.');
    await o.de('selim', 'Nereye? Burada yer yok ki.', { ruh: 'saskin' }); o.kilit(0);
    o.hedef('Valizini boş yatağa bırak'); o.yuru('kerem', [[3.1, 2.6]], { bitis: 'dur' }).then(() => { K.don(0); K.bak(o.goz); });
    await o.nokta('yatak', { p: [5.8, .7, .75], ad: 'Boş yatak', r: 1.8, zorunlu: 1 }); o.kilit(1); o.bakAna('selim');
    await o.de('selim', 'Oraya oturma.', { ruh: 'sert' });
    const s = await o.sec(['Sistemde boş görünüyor.', 'Kimin yatağı?', '(Yatağa otur.)']);
    if (s === 0) await o.de('selim', 'Sistemde boş görünür. Orası boş değil.', { ruh: 'sert' });
    else if (s === 1) await o.de('selim', 'Kimsenin. Yani… Orası boş değil, o kadar.', { ruh: 'suclu' });
    else { G(o, 'selim', -1); o.efekt('yatak'); await o.de('selim', 'Kardeşim, sana bir şey söyledim. Orası boş değil.', { ruh: 'kizgin' }); }
    o.bakAna('yusuf'); await o.de('yusuf', 'Eşyaları hâlâ dolapta. Ondan diyorlar.');
    await o.de('yusuf', 'Ben Yusuf. Ben de yeniyim, eylülde geldim. Bana da anlatmadılar.', { ruh: 'sicak' });
    o.efekt('kapi_ac'); o.kapi('oda', 1); o.saat('22.58'); const A = await o.kisi('baran', { yer: [.45, 2.2, 0], anim: 'dur', ruh: 'yorgun' }); o.bakAna('baran'); [S, Y, K].forEach(k => k.bak(() => A.kafa())); await o.bekle(.8);
    o.kapi('oda', 0); o.efekt('kapi_kapa', .6); o.yuru('baran', [[2.0, 2.25], [4.0, 2.2]], { hiz: 1.0, bitis: 'dur' }).then(() => A.bak(o.goz)); await o.bekle(2.6);
    await o.de('baran', 'Kim bu?', { ruh: 'yorgun' }); await o.de('kerem', 'Ek yerleştirme abi. Altıncı yatağa vermişler.', { ruh: 'suclu' }); A.ruh = 'uzgun'; await o.bekle(1.8);
    await o.de('baran', 'Adın ne?'); await o.sec(['Emre.', 'Emre. Makine Mühendisliği, birinci sınıf.']);
    await o.de('baran', 'Ben Baran. Yatak adama bir şey yapmaz Emre. Ser nevresimini, yat.', { ruh: 'yorgun' });
    await o.de('selim', 'Baran abi…', { ruh: 'saskin' }); await o.de('baran', 'Yatsın dedim Selim. Üstünde isim mi yazıyor?', { ruh: 'sert' });
    o.kilit(0); [S, Y, K].forEach(k => k.bak(o.goz)); o.hedef('Eşyalarını dolaba koy');
    await o.nokta('dolap', { p: [1.32, .58, 1.5], ad: 'Boş dolap', r: 1.6, zorunlu: 1 }); o.kilit(1);
    await o.ic('Yatağın üstünde yazmıyordu. Dolabın üstünde yazıyordu: ONUR.');
    const e = await o.sec(['Etiketi sök.', 'Etikete dokunma.']); o.v.etiket = e ? 'durur' : 'sokuldu';
    if (!e) { o.efekt('etiket'); G(o, 'baran', -1); await o.bekle(1.2); o.bakAna('baran'); await o.ic('Baran gördü. Bir şey demedi. Montunu bile çıkarmadan yatağına uzandı.'); }
    else { G(o, 'baran', 1); G(o, 'yusuf', 1); o.bakAna('yusuf'); await o.de('yusuf', 'İyi yaptın.', { ruh: 'sicak' }); }
    o.bakAna('kerem'); await o.de('kerem', 'Çay içer misin? Kettle yasak ama bizimkini kimse görmez.', { ruh: 'gulumse' });
    const c = await o.sec(['İçerim.', 'Sağ ol, yatacağım.']); if (!c) { G(o, 'kerem', 1); o.efekt('cay'); await o.de('kerem', 'Üç şeker mi? Bu odada üç şeker atan adama güvenilir.', { ruh: 'gulumse' }); }
    o.kilit(0); o.hedef('Yatağını yap'); await o.nokta('yatak2', { p: [5.8, .7, .75], ad: 'Nevresimi ser', r: 1.8, zorunlu: 1 }); o.efekt('yatak'); await o.karart(.7);
    await o.sahne('oda', 'aksam1', { yer: [5.1, 1.75, .4], ses: 'o_oda', kisiKalsin: 1 }); o.saat('23.50'); await o.ac(.7); o.kilit(1); o.bakAna('baran');
    await o.de('baran', 'Işığı kapatıyorum. Sabah altı buçukta sıcak su var. Yedide yok.'); o.efekt('isik_ka'); await o.karart(.05);
  } },

  { id: 'b1_gece', b: 1, ad: 'Altıncı Yatak', oku: async o => {
    await o.sahne('oda', 'gece', { yer: 'orta', ses: 'o_odagece' }); o.saat('02.40'); o.yat(1);
    await o.kisi('baran', { yer: 'baran_u', anim: 'uyu', kapali: 1 }); await o.kisi('yusuf', { yer: 'yusuf_u', anim: 'uyu', kapali: 1 }); await o.ac(2.2);
    o.mesaj('Annem', 'Yatağın rahat mı'); const s = await o.sec(['“Rahat anne. Uyu artık.”', '“Biraz gıcırdıyor.”'], { baslik: 'Annem, 02.38' }); o.gonderdim('Annem', s ? 'Biraz gıcırdıyor' : 'Rahat anne. Uyu artık'); 
    await o.ic('Uyuyamadım. Yatağın ortasında bir sertlik vardı. Yay değil. Köşeli bir şey.'); o.hedef('Yatağın altına bak'); o.dyn('defter', 1, [5.62, .62, .66]);
    await o.nokta('defter', { p: [5.62, .62, .72], ad: 'Yatağın altındaki şey', r: 4, zorunlu: 1 }); o.efekt('sayfa'); o.dyn('defter', 0);
    await o.belge(B.defter(1)); o.v.defter = 1; o.v.sayfa = 1; o.kanit('defter'); o.hedef('');
    await o.ic('“Isı Transferi” yazıyordu kapağında. İçinde ders notu yoktu.'); o.saat('03.17'); await o.bekle(1.2);
    o.efekt('ding', .3); await o.bekle(.9); o.dongu('as_motor', .28); await o.bekle(2.6); await o.ic('Saat 03.17. Koridorda kimse yoktu.'); await o.ic('Asansör kendi kendine çalıştı.'); o.dongu('as_motor', 0); o.efekt('ding', .5); await o.bekle(1);
    o.efekt('askapi', .4); await o.bekle(2.4); await o.ic('Dördüncü katta durdu. Kapısı açıldı. Kapandı.'); await o.karart(2); o.muzik('m_gerilim', .5); await o.bekle(2.5); o.muzik(null);
  } },

  // ------------------------------------------------------------------ BÖLÜM 2
  { id: 'b2_sabah', b: 2, ad: 'Tok', oku: async o => {
    await o.sahne('oda', 'gunduz', { yer: [5.0, 1.9, 1.2], ses: 'o_oda', siyah: 1 }); await o.kart(2, 'Tok', '19 Kasım 2026, Perşembe', '');
    o.saat('07.40'); const K = await o.kisi('kerem', { yer: [6.0, 2.9, -2.4], anim: 'mesaj' }), S = await o.kisi('selim', { yer: [2.75, 2.75, .2], anim: 'dur' }), Y = await o.kisi('yusuf', { yer: 'yusufo', anim: 'otur', poz: 'yatak' }), A = await o.kisi('baran', { yer: 'baran_u', anim: 'uyu', kapali: 1 });
    await o.ac(1); await o.ic('İki hafta oldu. Kimin çayına kaç şeker attığını öğrendim. Onur’un adını kimseden duymadım.');
    o.para(4000, 'KYK burs ödemesi'); o.mesaj('Banka', 'Hesabınıza 4.000,00 TL yatırıldı. Açıklama: KYK BURS'); await o.bekle(.8); o.kilit(1); o.bakAna('kerem'); K.oyna('gul'); [S, Y, K].forEach(k => k.bak(o.goz));
    await o.de('kerem', 'Yattı mı? Bende yattı! Dört bin lira! Bugün kral benim!', { ruh: 'gulumse', anim: 'gul' }); K.oyna('dur');
    await o.de('kerem', 'Yusuf, sana da yattı mı?', { ruh: 'gulumse' }); o.bakAna('yusuf'); await o.de('yusuf', 'Yattı, yattı.', { ruh: 'suclu' });
    await o.ic('Telefonuna bakmadan söyledi.'); o.bakAna('kerem');
    await o.de('kerem', 'Çayı ben koyarım. Emre, kettle camın kenarında, suyu kaynadıysa uzatsana.', { ruh: 'gulumse' }); o.kilit(0); o.hedef('Kettle’ı al'); o.dongu('kaynama', .5); o.dyn('kettle', 1);
    await o.nokta('kettle', { p: [6.95, 2.45, 1.1], ad: 'Kettle', r: 1.6, zorunlu: 1 }); o.dongu('kaynama', 0); o.kilit(1); o.bakAna('selim');
    await o.de('selim', 'Kaldırın şunu. Bugün denetim var diyorlar.', { ruh: 'sert' }); await o.de('kerem', 'Her perşembe denetim var diyorlar.', { ruh: 'gulumse' }); await o.bekle(.3); o.efekt('kapi_cal'); await o.bekle(.9);
    await o.de('nermin', 'Oda denetimi. Müsait misiniz?', { uzak: 1 }); K.ruh = 'korku';
    const h = await o.sec(['Kettle’ı kendi dolabına sakla.', 'Perdenin arkasına it.', 'Kerem’in eline ver.'], { sure: 9, vars: 1 }); o.dyn('kettle', h === 1); o.efekt('bardak'); if (h === 2) G(o, 'kerem', -1);
    o.efekt('kapi_ac'); o.kapi('oda', 1); const N = await o.kisi('nermin', { yer: [.5, 2.2, 0], anim: 'dur', ruh: 'notr' }); o.bakAna('nermin'); [S, Y, K].forEach(k => k.bak(() => N.kafa())); N.bak(o.goz); await o.yuru('nermin', [[2.6, 2.1]], { hiz: 1.1, bitis: 'dur' });
    await o.de('nermin', 'Günaydın arkadaşlar. Kalkmayın.'); await o.yuru('nermin', [[4.4, 2.3]], { hiz: 1, bitis: 'dur' }); await o.de('nermin', 'Cam buğulanmış. Bütün katta bir tek bu camda.');
    await o.de('nermin', 'Priz de sıcak. Kettle kimin?', { ruh: 'sert' });
    const s = await o.sec(['Benim.', '(Sus.)', 'Kerem’in.']); o.v.kettle = ['ustlendi', 'sustu', 'soyledi'][s];
    if (s === 0) { G(o, 'kerem', 2); G(o, 'selim', 1); o.v.uyariKagit = 1; await o.de('nermin', 'Adın Emre, değil mi? Ek yerleştirme. İkinci haftandasın.', { ruh: 'sert' }); await o.de('nermin', 'Yazılı uyarı alacaksın. Üçüncüsünde yurtla ilişiğin kesilir. Bunu ben istemem, sen hiç isteme.'); }
    else if (s === 1) { G(o, 'kerem', 1); G(o, 'selim', -1); await o.de('nermin', 'Kimse konuşmuyorsa hepinize yazıyorum.', { ruh: 'sert' }); o.bakAna('selim'); await o.de('selim', 'Hocam ben memurluk sınavına giriyorum. Dosyamda kettle yazmasın.', { ruh: 'uzgun' }); }
    else { G(o, 'kerem', -2); G(o, 'nermin', 1); o.bakAna('kerem'); await o.de('kerem', 'Sağ ol be. Gerçekten sağ ol.', { ruh: 'uzgun' }); }
    o.bakAna('nermin'); await o.de('nermin', 'Binanın tesisatı kırk yıllık. Bir priz yansa altı yüz kişi o merdivenden inecek. Bunu keyfimden yapmıyorum.', { ruh: 'yorgun' });
    const a = await o.sec(['Peki asansör güvenli mi?', '(Bir şey söyleme.)']);
    if (!a) { o.v.sordu = 1; N.ruh = 'saskin'; await o.bekle(1.2); await o.de('nermin', 'Asansörün bakımı her ay yapılıyor. Formu kabinde asılı, isteyen bakar.', { ruh: 'suclu' }); }
    N.bak(null); await o.yuru('nermin', [[2.2, 2.2], [.4, 2.2]], { hiz: 1.2, bitis: 'dur' }); o.gonder('nermin'); o.kapi('oda', 0); o.efekt('kapi_kapa'); [S, Y, K].forEach(k => k.bak(o.goz));
    if (s === 0) { o.bakAna('kerem'); await o.de('kerem', 'Kardeşim, niye yaptın bunu? Vallahi unutmam.', { ruh: 'sicak' }); }
    A.kapali = 0; A.bak(o.goz); o.bakAna('baran'); await o.de('baran', o.v.sordu ? 'Asansörü karıştırma Emre.' : 'Gitti mi?', { ruh: 'yorgun' });
    if (o.v.sordu) { await o.ic('Uyuyor sanıyordum.'); }
    await o.karart(.8);
  } },

  { id: 'b2_form', b: 2, ad: 'Bakım Formu', oku: async o => {
    await o.sahne('kat', 'acik', { yer: 'k412_on', yaw: 3.14, ses: 'o_kat' }); o.saat('08.25'); await o.ac(.7); o.hedef('Asansördeki bakım formuna bak');
    const g1 = await o.kisi('ogr1', { yer: [9.6, 1.6, .1], anim: 'mesaj' }); await o.nokta('asansor', { p: [2.2, -2.55, 1.2], ad: 'Asansörü çağır', r: 1.9, zorunlu: 1 }); o.efekt('bip_ok', .5); o.dongu('as_motor', .3); await o.bekle(2.2); o.dongu('as_motor', 0); o.efekt('ding'); await o.asansorKapi('kat', 1); await o.karart(.5);
    await o.kabin('acik', { kat: '4', acik: 1 }); o.yer([1.0, .74, 3.12]); await o.ac(.5); o.hedef('Kabini incele'); let f = 0, e = 0;
    await new Promise(ok => {
      const bak = () => { if (f && e) ok(); };
      o.nokta('form', { p: [0, .54, 1.57], ad: 'Bakım formu', r: 1.4, f: async () => { o.efekt('kagit'); await o.belge(B.form()); if (!f) { await o.ic('Bugün 19 Kasım. Aralık’ın imzası atılmış. Ocak’ınki de.'); o.efekt('foto'); o.flas(); o.kanit('form'); f = 1; bak(); } } });
      o.nokta('etiket', { p: [0, .95, 1.62], ad: 'Kontrol etiketi', r: 1.4, f: async () => {
        if (e) return; await o.belge(B.etiket('mavi')); await o.ic('Mavi, “hafif kusurlu” demek. Köşesi kalkmış. Altında başka bir etiket var.'); const s = await o.sec(['Köşesinden kaldır.', 'Dokunma, fotoğrafını çek.']); o.efekt(s ? 'foto' : 'etiket');
        if (!s) { o.dyn('et_mavi', 0); await o.bekle(.9); await o.belge(B.etiket('kirmizi')); await o.ic('Kırmızı. “Güvensiz, kullanılamaz.” Üstüne mavisini yapıştırmışlar.'); o.efekt('foto'); o.flas(); o.kanit('etiket'); } else { o.flas(); await o.ic('Altındaki kırmızı köşe fotoğrafta belli oluyor.'); o.kanit('etiket'); } e = 1; bak();
      } });
    }); await o.bekle(.5); await o.karart(.5);
    await o.sahne('kat', 'acik', { yer: 'asansor', yaw: .9, ses: 'o_kat' }); const C = await o.kisi('cevat', { yer: [3.35, -1.1, 3.6], anim: 'yaz', bak: 1 }); await o.ac(.6); o.kilit(1); C.oyna('dur'); C.bak(o.goz); o.bakAna('cevat');
    await o.de('cevat', 'Hayırdır genç? Kabinde bir şey mi düşürdün?');
    const s = await o.sec(['Ocak ayının imzasını kim attı?', 'Kolay gelsin usta. Dayım da asansörcü.']);
    if (!s) {
      await o.de('cevat', 'Sen kimsin de bana imza soruyorsun?', { ruh: 'kizgin' }); const t = await o.sec(['412’de kalıyorum. Altıncı yatakta.', 'Bu asansöre her gün binen biriyim.']);
      C.ruh = 'suclu'; await o.bekle(1.2); await o.de('cevat', t ? 'Binme o zaman.' : 'O yatak… dolmuş mu?', { ruh: 'suclu' }); await o.de('cevat', 'Merak ediyorsan git danışmadaki arıza defterine bak. Nisan ayına. Her şey orada yazıyor.', { ruh: 'yorgun' });
    } else {
      o.v.cevat = 1; await o.de('cevat', 'Öyle mi? O zaman sesini duymuşsundur.', { ruh: 'uzgun' }); await o.de('cevat', 'Ben fren takımı yazıyorum, parça gelmiyor. Tekrar yazıyorum, yine gelmiyor. Firma diyor ki, imzayı at, ay sonunu çıkaralım.', { ruh: 'yorgun' });
      await o.de('cevat', 'Üç çocuk var bende. Atıyorum.', { ruh: 'suclu' }); await o.de('cevat', 'Danışmada bir arıza defteri var. Nisanın on dördüne bak. Ben sana bir şey söylemedim.');
    }
    C.bak(null); await o.karart(.8);
  } },

  { id: 'b2_yemek', b: 2, ad: 'Dört Dilim Ekmek', oku: async o => {
    await o.sahne('yemek', 'aksam', { yer: 'kapi', ses: 'o_yemek' }); o.saat('18.35'); o.dyn('tepsi_ben', 0); o.dyn('tepsi_yusuf', 1);
    const Y = await o.kisi('yusuf', { yer: 'yusufo', anim: 'otur', poz: 'sofra' }), Ay = await o.kisi('ayse', { yer: 'ayse', anim: 'bas', bak: 1 }); await o.kisi('ogr1', { yer: [9.4, 2.26, 1.57], anim: 'otur' }); await o.kisi('ogr3', { yer: [8.8, 3.54, -1.57], anim: 'otur' }); await o.kisi('ogr2', { yer: [4.4, 5.99, -1.57], anim: 'otur' });
    await o.ac(.8); o.mesaj('Annem', 'Burs yattı mı oğlum'); 
    const p = await o.sec(['1.000 lira gönder.', '“Yattı anne. Size lazım mı?”'], { baslik: 'Annem: Burs yattı mı oğlum' });
    if (!p) { o.para(-1000, 'Annem'); o.gonderdim('Annem', 'Yattı. Bin lira gönderdim'); await o.bekle(.9); o.mesaj('Annem', 'Niye gönderdin be oğlum. Sen orada ye iç'); o.v.anneGonder = 1; } else { o.gonderdim('Annem', 'Yattı anne. Size lazım mı?'); await o.bekle(.9); o.mesaj('Annem', 'Yok oğlum. Sen kendine et al, et ye'); }
    o.hedef('Yemeğini al'); await o.nokta('servis', { p: [13.15, 3.2, 1.0], ad: 'Tepsini uzat', r: 1.7, zorunlu: 1 }); o.kilit(1); o.bakAna('ayse');
    await o.de('ayse', 'Gel oğlum gel. Fasulye var bugün. Zayıf olana iki kepçe.', { ruh: 'gulumse' }); o.efekt('bardak'); await o.de('ayse', 'O arkadaşın yine sadece çorba aldı. Söyle ona, günah değil bu yemek.', { ruh: 'uzgun' }); o.kilit(0);
    o.hedef('Yusuf’un karşısına otur'); await o.nokta('masa', { p: [4.7, 7.6, .8], ad: 'Otur', r: 1.7, zorunlu: 1 }); o.dyn('tepsi_ben', 1); o.efekt('bardak'); o.otur([4.55, 7.22, 1.18], 1.35); Y.bak(o.goz); o.bakAna('yusuf'); await o.bekle(.8);
    await o.ic('Tepsisinde bir kâse çorba vardı. Bir de dört dilim ekmek.'); await o.de('yusuf', 'Fasulye sevmiyorum ben.', { ruh: 'suclu' }); await o.ic('Geçen hafta da pilav sevmiyordu.');
    await o.de('yusuf', 'Bu ikisini gece için ayırıyorum. İnsan ders çalışırken acıkıyor.', { ruh: 'suclu' });
    const s = await o.sec(['Burs yatmadı, değil mi?', '(Tabağını ortaya it.)', '(Konuyu açma.)']);
    if (s === 2) { o.v.yardim = 'yok'; o.v.saglik = -1; await o.bekle(.8); await o.ic('Fark ettiğimi fark etti. İkimiz de önümüze baktık.'); }
    else {
      G(o, 'yusuf', 1); if (s === 1) { o.efekt('bardak', .6); await o.bekle(1.2); await o.de('yusuf', 'Acıdığın için yapma.', { ruh: 'uzgun' }); }
      Y.ruh = 'uzgun'; await o.bekle(1); await o.de('yusuf', 'Yatmadı. Başvuruda bir belge eksikmiş. Evdekilere yattı dedim. Babamın kışın işi yok. Bir de beni düşünmesin.', { ruh: 'uzgun' });
      await o.de('yusuf', 'Günde bir kere yiyince idare ediyor insan. Tokum gerçekten. Alışıyorsun.', { ruh: 'suclu' });
      const t = await o.sec(['Sana 1.000 lira vereyim. Ne zaman olursa.', 'İtirazı bu akşam beraber yazalım.', 'Müdüre söyleyelim. Yemek desteği varmış.']); o.v.yardim = ['para', 'itiraz', 'mudur'][t];
      if (t === 0) { o.para(-1000, 'Yusuf'); o.v.saglik = 1; await o.de('yusuf', 'Yazarım bir kenara. Vallahi yazarım.', { ruh: 'sicak' }); }
      else if (t === 1) { G(o, 'yusuf', 1); o.v.saglik = 1; await o.de('yusuf', 'Son gün cumaymış. Yazabilir miyiz gerçekten?', { ruh: 'sicak' }); }
      else { G(o, 'yusuf', -1); G(o, 'nermin', 1); o.v.saglik = 1; await o.de('yusuf', 'Olmaz. Kimsenin önünde… Olmaz.', { ruh: 'uzgun' }); await o.ic('Yine de söyledim. Ertesi gün yemekhane kartına sessizce yükleme yapılmıştı.'); }
    }
    await o.bekle(.5); await o.de('yusuf', 'Emre. Yatakta bir defter vardı, değil mi? Okuduğunu gördüm.', { ruh: 'notr' }); await o.de('yusuf', 'Baran abi görmesin.', { ruh: 'korku' }); o.kalk(); await o.karart(.8);
  } },

  { id: 'b2_gece', b: 2, ad: 'Yırtık Sayfa', oku: async o => {
    await o.sahne('oda', 'gece', { yer: 'orta', ses: 'o_odagece' }); o.saat('01.12'); o.yat(1); await o.kisi('yusuf', { yer: 'yusuf_u', anim: 'uyu', kapali: 1 }); await o.ac(1.4); o.fener(1);
    await o.ic('Yorganın altında telefonun ışığıyla okudum.'); o.efekt('sayfa'); await o.belge(B.defter(2)); o.efekt('sayfa'); await o.belge(B.defter(3)); o.v.sayfa = 3; await o.ic('14 Nisan’ın sayfası yoktu. Yırtılmıştı.'); o.efekt('gicir'); o.muzik('m_gerilim', .35);
    const A = await o.kisi('baran', { yer: [4.75, 2.05, -.95], anim: 'dur', ruh: 'sert' }); A.bak(o.goz); await o.bekle(.5); o.bakAna('baran', .5); await o.bekle(1.2); await o.de('baran', 'Onu nereden buldun?', { ruh: 'sert' });
    const s = await o.sec(['Yatağın altındaydı.', '14 Nisan’da ne oldu?']); A.ruh = 'uzgun'; await o.bekle(1.5);
    if (!s) await o.de('baran', 'Yerine koy.', { ruh: 'uzgun' }); else { o.v.sorduNisan = 1; await o.de('baran', 'On dört Nisan diye bir gün yok Emre. Yat.', { ruh: 'uzgun' }); }
    o.fener(0); await o.karart(1.6); o.muzik(null);
  } },

  // ------------------------------------------------------------------ BÖLÜM 3
  { id: 'b3_telefon', b: 3, ad: '23.00', oku: async o => {
    await o.sahne('giris', 'acik', { yer: [9.4, 1.9, -1.57], ses: 'o_giris', siyah: 1 }); await o.kart(3, '23.00', '8 Aralık 2026, Salı', '');
    const H = await o.kisi('hasan', { yer: 'hasano', anim: 'otur' }); o.saat('22.49'); await o.ac(1); await o.ic('Otomattan su almaya inmiştim. Telefon çaldı.'); o.efekt('titresim'); await o.telefon('Baran');
    await o.de('baran', 'Emre, neredesin? İyi. Dinle. Motor kaydı, bileğimi burktum. Kapının dışındayım ama doğru dürüst basamıyorum.', { tel: 1 });
    await o.de('baran', 'Bu dönem iki geç girişim var. Üçüncüde dosyam müdürlüğe gider. Dört yıl Emre. Dört yılın sonunda sokakta kalırım.', { tel: 1 }); o.telKapat(); await o.bekle(.4);
    const s = await o.sec(['Dışarı çık, Baran’ı getir.', 'İçeride kal, Hasan abiyi oyala.']); o.v.b3 = s ? 'oyala' : 'getir';
    if (!s) { o.hedef('Baran’a koş'); o.kilit(0); await o.nokta('cik', { p: [.1, 5, 1.1], ad: 'Dışarı çık', r: 2, zorunlu: 1 }); o.efekt('kapi_ac'); await o.karart(.5); return; }
    o.kilit(0); o.hedef('Hasan abiyle konuş'); await o.nokta('hasan', { p: [4.4, 7.1, 1.2], ad: 'Hasan abi', r: 2.5, zorunlu: 1 }); o.kilit(1); o.bakAna('hasan'); H.bak(o.goz); o.saat('22.54'); let iyi = 0;
    await o.de('hasan', 'Yatmadın mı sen daha?', { ruh: 'gulumse' });
    const a = await o.sec(['Tansiyonun nasıl oldu abi?', 'Arıza defterine bakabilir miyim?', 'Bu akşam gelen giden yok galiba.']);
    if (a === 0) { iyi++; G(o, 'hasan', 1); await o.de('hasan', 'On beşe dokuz. Hanım tuzu kesti, hayatın tadı kalmadı.', { ruh: 'gulumse' }); } else if (a === 1) { iyi--; await o.de('hasan', 'O defteri ne yapacaksın sen? O defter benim uykumu kaçırıyor zaten.', { ruh: 'sert' }); } else await o.de('hasan', 'Bir kişi eksik. Baran gelmedi daha.', { ruh: 'notr' });
    o.saat('22.57'); const b = await o.sec(['Senin çocukların da okuyor mu?', 'Baran gelir abi, trafik vardır.', '(Kapıya bak.)']);
    if (b === 0) { iyi++; G(o, 'hasan', 1); await o.de('hasan', 'Oğlan Sivas’ta. O da yurtta. Bazı gece arıyorum, kapı kapandı mı diye soruyorum. Kapandı deyince uyuyorum ben.', { ruh: 'uzgun' }); } else if (b === 1) await o.de('hasan', 'Erzurum’da saat on birde ne trafiği evladım.', { ruh: 'gulumse' }); else { iyi--; await o.de('hasan', 'Kapıda ne var?', { ruh: 'sert' }); }
    o.saat('22.59'); await o.bekle(.8); await o.de('hasan', 'Sen beni oyalıyorsun. Yirmi iki yıldır kapı bekliyorum. Kapıya bakmamaya çalışan çocuğu tanırım.', { ruh: 'notr' });
    const c = await o.sec(['Baran dışarıda. Ayağı burkuldu.', 'Yok abi, sohbet ediyoruz.']); if (!c) iyi++; o.saat('23.00');
    if (iyi >= 2) { G(o, 'hasan', 1); G(o, 'baran', 1); await o.de('hasan', 'Benim saatim iki dakika geri. Görmedin mi? Git getir şu çocuğu.', { ruh: 'sicak' }); o.v.gec = 0; }
    else { o.v.gec = 1; await o.de('hasan', 'Saat on bir. Sistem kapandı. Gelsin ama yazmak zorundayım. Ben de emir kuluyum.', { ruh: 'suclu' }); }
    await o.karart(.8);
  } },

  { id: 'b3_dis', b: 3, ad: 'Buz', oku: async o => {
    if (o.v.b3 !== 'getir') return; await o.sahne('dis', 'gece', { yer: 'kapi_cik', ses: 'o_dis', kar: 1.6 }); o.saat('22.52'); o.motor([-13.9, -.95, .35], 1);
    const A = await o.kisi('baran', { yer: [-13.0, .35, .1], anim: 'agir', ruh: 'yorgun', bak: 1 }); A.oyna('dur'); await o.ac(.6); o.hedef('Baran’a ulaş'); await o.yakin([-13, .35], 2.2); o.kilit(1); o.bakAna('baran');
    await o.de('baran', 'Sana çık demedim ki. Şimdi ikimiz de geç kalacağız.', { ruh: 'yorgun' }); const s = await o.sec(['Omzuma yaslan.', 'Motoru bırak, sabah alırız.']); G(o, 'baran', 1);
    await o.de('baran', s ? 'Benim değil ki motor. Bırakamam, ama… Tamam. Tamam, bırak.' : 'Montun ince. Anan bunu görse bana kızar.', { ruh: s ? 'uzgun' : 'sicak' });
    o.kilit(0); o.hedef('23.00’ten önce kapıya yetiş'); o.yavas(.62); o.takip('baran'); o.saatAkit('22.54', 5.2, '23.00');
    let kon = 0; o.yaklas([-8.5, 0], 2.4, async () => { if (kon++) return; await o.de('baran', 'Annemler beni restoranda garson sanıyor. Kuryeyim desem uyumazlar.', { ruh: 'uzgun', serbest: 1 }); });
    await o.nokta('kapi', { p: [-.4, 0, 1.2], ad: 'İçeri gir', r: 2.2, zorunlu: 1 }); o.v.gec = o.saatDur() >= 23 * 60 ? 1 : 0; o.yavas(1); o.takip(null); o.efekt('kapi_ac'); await o.karart(.5);
  } },

  { id: 'b3_kapi', b: 3, ad: 'Kapı', oku: async o => {
    await o.sahne('giris', 'acik', { yer: [1.6, 4.4, .5], ses: 'o_giris' }); o.saat(o.v.gec ? '23.02' : '22.59'); const H = await o.kisi('hasan', { yer: 'hasan_ayak', anim: 'dur', bak: 1 }), A = await o.kisi('baran', { yer: [2.3, 5.5, .3], anim: 'dur', ruh: 'yorgun' }); A.bak(() => H.kafa()); await o.ac(.6); o.kilit(1); o.bakAna('hasan');
    if (o.v.b3 === 'getir') {
      if (o.v.gec) { await o.de('hasan', 'On biri iki geçiyor. İkiniz de geç kaldınız.', { ruh: 'suclu' }); const s = await o.sec(['Beni yaz. O bana yardıma çıkmıştı.', 'Ayağı burkuldu abi. Hastaneden sayamaz mısın?']); if (!s) { G(o, 'baran', 2); G(o, 'hasan', 1); o.v.uyariKagit = (o.v.uyariKagit || 0) + 1; o.v.gec = 0; await o.de('hasan', 'Senin adına yazıyorum o zaman. İyi mi ettin, kötü mü ettin, bilmiyorum.', { ruh: 'uzgun' }); } else { await o.de('hasan', 'Raporu varsa sayarım. Rapor var mı? Yok. Yazıyorum.', { ruh: 'suclu' }); } }
      else { G(o, 'baran', 1); await o.de('hasan', 'Bir dakika kala. Bu çocuklar beni kalpten götürecek.', { ruh: 'gulumse' }); }
    } else if (!o.v.gec) await o.de('hasan', 'Geç, geç. Ben görmedim, sen de topallamadın.', { ruh: 'sicak' }); else { G(o, 'baran', -1); await o.de('hasan', 'Yazdım Baran. Kusura bakma.', { ruh: 'suclu' }); }
    o.bakAna('baran'); await o.de('baran', 'Merdiven.', { ruh: 'sert' }); await o.bekle(.5); await o.de('baran', 'Of… Basamıyorum. Tamam. Asansör. Asansör.', { ruh: 'korku' }); await o.ic('Baran’ın asansöre bindiğini hiç görmemiştim.');
    o.kilit(0); o.yavas(.8); o.takip('baran'); o.hedef('Baran’la asansöre bin'); await o.nokta('asansor', { p: [13.9, 3.5, 1.15], ad: 'Asansör', r: 2.1, zorunlu: 1 }); o.yavas(1); o.takip(null); o.efekt('ding'); await o.asansorKapi('giris', 1); await o.karart(.5);
  } },

  { id: 'b3_kabin', b: 3, ad: 'Aynı Aralık', oku: async o => {
    await o.kabin('acik', { kat: 'Z' }); const A = await o.kisi('baran', { yer: [.92, .42, 2.3], anim: 'dur', ruh: 'korku' }); o.yer([.34, .55, .5]); await o.ac(.5); await o.kabinKapi(0); o.efekt('bip_ok'); o.hedef('');
    A.bak(() => o.nk(1.2, 1.17, 1.5)); await o.kabinGit(['Z', '1', '2'], 2.1); await o.de('baran', 'Konuşma. Bir şey söyleme. Sadece çıksın.', { ruh: 'korku', serbest: 1 }); await o.kabinGit(['2', '3'], 2.0); o.muzik('m_gerilim', .55);
    o.dongu('as_motor', 0); o.efekt('as_kayma'); o.sars(.13, 2.2); o.titre(1.7); o.kabinDus(1.7); await o.bekle(1.75); o.isikKes(); o.sars(.22, .7); o.efekt('isik_git'); await o.bekle(1.1); await o.kabin('los', { kat: '--', devam: 1 }); A.koy(.92, .42, 2.4, 0); A.ruh = 'korku'; A.bak(o.goz); o.bakAna('baran');
    await o.de('baran', 'Kapıya yaklaşma! Kapıya yaklaşma Emre!', { ruh: 'korku' }); o.kilit(0); o.hedef('Yardım çağır');
    await o.nokta('acil', { p: [1.22, 1.17, 1.02], ad: 'Acil telefon', r: 1.5, zorunlu: 1 }); o.kilit(1); o.efekt('bip_ok'); await o.bekle(.5); o.efekt('caliyor', .7); await o.bekle(3.4); await o.de('anons', 'Aradığınız numara kullanılmamaktadır.', { tel: 1 });
    await o.ic('Acil telefonun bağlı olduğu numara yoktu.'); o.efekt('askapi', .8); await o.kabinKapi(.55, 'duvar'); o.bakYon([.62, 2.0, 1.75]); await o.bekle(.6); await o.ic('Kapı yarım açıldı. Önümüz beton. Üstte kırk santim aralık, dördüncü katın ışığı.');
    const s = await o.sec(['Aralıktan tırman.', 'Kapıdan uzaklaş, bekle.'], { sure: 10, vars: 1 }); o.bakAna('baran');
    if (!s) { o.v.tirmandi = 1; await o.de('baran', 'Hayır!', { ruh: 'korku' }); o.efekt('as_kayma', .8); o.sars(.2, 1.1); await o.bekle(1.4); await o.ic('Beni montumdan çekti. Kabin bir karış daha kaydı. Az önce başımın olduğu yer kapanmıştı.'); await o.de('baran', 'Onur da böyle yaptı. Onur da böyle yaptı!', { ruh: 'korku' }); }
    else await o.de('baran', 'İyi. İyi yaptın. Onur beklemedi.', { ruh: 'uzgun' });
    o.muzik('m_huzun', .4); const r = await o.sec(['(Telefonun ses kaydını gizlice başlat.)', '(Telefonu cebine koy. Dinle.)']); if (!r) { o.v.kayit = 1; o.kanit('kayit'); }
    A.ruh = 'uzgun'; await o.de('baran', 'On dört Nisan. Aynı kabin, aynı aralık. Ben, Selim, Onur.', { ruh: 'uzgun' }); await o.de('baran', 'Onur video çekiyordu. Kanıt olsun diye. Kabin durdu. Ben de dedim ki, çık oğlum, derse geç kalacağız.', { ruh: 'uzgun' });
    await o.bekle(.5); await o.de('baran', 'O çıkarken kabin kaydı. Bacağı arada kaldı.', { ruh: 'uzgun' }); await o.bekle(1); await o.de('baran', 'Ertesi hafta önümüze bir kâğıt koydular. Öğrenciler kabinde zıplıyordu, yazıyordu. İmzalayın, yeriniz dursun dediler.', { ruh: 'suclu' });
    const c = await o.sec(['İmzaladın mı?', '(Sus.)']); if (c) await o.bekle(1.6); await o.de('baran', 'İmzaladım. Selim de imzaladı. Yurttan atılsam gidecek yerim yoktu Emre.', { ruh: 'suclu' }); await o.de('baran', 'Onur okulu dondurdu. Sekiz ay oldu. Bir kere aramadım. Bir kere.', { ruh: 'uzgun' });
    const d = await o.sec(['Belki ben de imzalardım.', 'Onu aramalısın.', 'O kâğıt hâlâ orada duruyor.']); G(o, 'baran', d === 2 ? 0 : 1); if (d === 0) await o.de('baran', 'İmzalama. Sana soran olursa, imzalama.', { ruh: 'uzgun' }); else if (d === 1) await o.de('baran', 'Ne diyeceğim? Alo, nasılsın, bacağın nasıl?', { ruh: 'uzgun' }); else await o.de('baran', 'Biliyorum. Her gece biliyorum.', { ruh: 'uzgun' });
    o.efekt('as_vurma', .7); await o.bekle(1); await o.de('hasan', 'Çocuklar! Duyuyor musunuz? Kıpırdamayın! Şalteri indirdim, elle indiriyorum kabini!', { uzak: 1 }); await o.de('hasan', 'Kapıdan uzak durun!', { uzak: 1 }); o.sars(.03, 2.5); o.dongu('as_motor', .25); await o.bekle(2.4); o.dongu('as_motor', 0);
    await o.de('baran', 'Emre. Defteri yerine koyma. Sende kalsın.', { ruh: 'uzgun' }); await o.karart(1.6); o.muzik(null);
    o.siyahta(); o.mesaj('Akçatepe Yurt Müdürlüğü', 'Sayın öğrencimiz, görüşme için 22.12.2026 Salı günü 10.00’da müdürlük odasına bekleniyorsunuz.'); await o.bekle(3);
  } },

  // ------------------------------------------------------------------ BÖLÜM 4
  { id: 'b4_sabah', b: 4, ad: 'Tutanak', oku: async o => {
    await o.sahne('oda', 'gunduz', { yer: [3.6, 2.2, .3], ses: 'o_oda', siyah: 1 }); await o.kart(4, 'Tutanak', '22 Aralık 2026, Salı', ''); o.saat('09.10');
    const K = await o.kisi('kerem', { yer: [5.3, 2.6, 3.3], anim: 'dur', bak: 1 }), S = await o.kisi('selim', { yer: 'masa1o', anim: 'otur', bak: 1 }), A = await o.kisi('baran', { yer: 'barano', anim: 'otur', poz: 'yatak', bak: 1, ruh: 'yorgun' }), Y = await o.kisi('yusuf', { yer: 'yusufo', anim: 'otur', poz: 'yatak', bak: 1, ruh: o.v.saglik < 0 ? 'hasta' : 'notr' });
    await o.ac(1); o.kilit(1); o.bakAna('kerem'); await o.de('kerem', 'Asansör çalışıyor. Sabah gördüm, millet biniyor. Şaka gibi.', { ruh: 'kizgin' }); await o.de('selim', 'Sıfırlamışlar. Kapatıp açmışlar, düzelmiş.', { ruh: 'suclu' }); 
    if (o.v.saglik < 0) { o.efekt('oksuruk', .7); o.bakAna('yusuf'); await o.bekle(1.4); await o.ic('Yusuf iki haftadır öksürüyor. Kazağının içinde kaybolmuş gibi.'); }
    o.bakAna('baran'); await o.de('baran', 'Bugün seni çağırdılar. Önüne bir kâğıt koyacaklar.', { ruh: 'sert' }); o.kilit(0); o.hedef('Dayını ara'); o.telefonBtn(1);
    await o.nokta('pencere', { p: [6.9, 2.2, 1.6], ad: 'Dayını ara', r: 2.2, zorunlu: 1 }); o.kilit(1); o.bakYon([10, 2.2, 1.7]); await o.telefon('Dayım', 1);
    await o.de('dayi', 'Oğlum? Hayırdır, sabah sabah.', { tel: 1 }); await o.ic('Sesi anlattım. Kaymayı, aralığı, kırmızı etiketi anlattım. Uzun süre sustu.'); await o.de('dayi', 'Balata bitmiş. Regülatör de tutmuyorsa, o kabini tutan şey halatla dua. Kimseyi bindirmeyin.', { tel: 1 });
    await o.de('dayi', 'Bir de şunu aklına yaz. Elektrik gidip gelirse kabin kendi kendine hareket eder. İçeride biri varsa önce şalteri indir. Önce şalter, sonra kapı.', { tel: 1 }); await o.sec(['Önce şalter, sonra kapı.', 'Tamam dayı.']); o.v.salter = 1; o.kanit('dayi'); await o.de('dayi', 'Dikkat et kendine. Annene söylemiyorum bunları.', { tel: 1 }); o.telKapat(); await o.karart(.8);
  } },

  { id: 'b4_mudur', b: 4, ad: 'Müdür Odası', oku: async o => {
    await o.sahne('mudur', 'gunduz', { yer: 'kapi', ses: 'o_oda' }); o.saat('10.00'); const N = await o.kisi('nermin', { yer: 'nermino', anim: 'otur', bak: 1, ruh: 'yorgun' }); await o.ac(.8); await o.de('nermin', 'Gel Emre. Otur.'); o.hedef('Otur'); await o.nokta('otur', { p: [2.0, 3.05, .7], ad: 'Koltuk', r: 1.8, zorunlu: 1 }); o.hedef(''); o.otur([2.15, 2.92, 1.14], -.35); o.bakAna('nermin'); await o.bekle(.8);
    await o.de('nermin', 'Önce geçmiş olsun. Korkutucu bir şey yaşadınız.', { ruh: 'uzgun' }); await o.de('nermin', 'Olayla ilgili bir tutanak hazırladık. Oku, imzala.'); o.efekt('kagit'); await o.belge(B.tutanak());
    await o.de('nermin', o.v.uyariKagit ? 'İmzalarsan dosyandaki uyarıyı da kapatırım. Yerin de belli kalır.' : 'İmzalarsan bu iş burada kapanır. Yerin de belli kalır.', { ruh: 'suclu' });
    const s = await o.sec(['Biz zıplamadık.', 'Onur da mı zıplamıştı?']); N.ruh = 'uzgun'; await o.bekle(1.4);
    if (s) { G(o, 'nermin', 1); await o.de('nermin', 'O ismi sana kim söyledi?', { ruh: 'saskin' }); await o.sec(['Yatağında yatıyorum.']); }
    await o.de('nermin', 'Ben o çocuğu hastanede gördüm. Annesi bana teşekkür etti. İlgilendiğim için.', { ruh: 'uzgun' }); await o.de('nermin', 'Üç kere yazdım Emre. Üçü de aynı cevapla döndü. Ödenek bekleniyor.', { ruh: 'yorgun' });
    await o.de('nermin', 'Asansörü mühürlesem, tekerlekli sandalyeyle beşinci katta kalan bir öğrencim var. Mühürlemezsem… Mühürlemezsem bunu imzalatıyorum.', { ruh: 'suclu' }); o.efekt('titresim'); await o.bekle(.9); await o.de('nermin', 'Bir dakika. Buna bakmam lazım.'); 
    N.oyna('dur'); N.koy(4.75, 3.15, .2); N.bak(() => o.nk(7, 3.1, 1.6)); o.efekt('kagit'); o.kalk(); o.kilit(0); o.hedef('Masanın üstünde sarı bir dosya var'); let gordu = 0; o.yer([2.6, 2.6, -.4]);
    o.nokta('dosya', { p: [3.5, 1.57, .84], ad: 'Sarı dosyaya bak', r: 1.5, f: async () => { gordu = 1; o.sayacDur(); o.efekt('kagit'); await o.belge(B.yazilar()); o.efekt('foto', .5); o.flas(); o.kanit('yazi'); await o.ic('Üç yazı. Üçü de onun imzasıyla. Doğruyu söylüyormuş.'); } }); await o.sayac(16, () => gordu); o.sil('dosya'); o.kilit(1);
    o.oturt('nermin', 'nermino'); N.bak(o.goz); o.otur([2.15, 2.92, 1.14], -.35); o.bakAna('nermin'); await o.bekle(.7); await o.de('nermin', 'Kusura bakma. Ne diyorsun?', { ruh: 'yorgun' });
    const sec = ['İmzala.', 'İmzalama.']; if (gordu || o.v.g.nermin > 0) sec.push('Sizin yazılarınızı da koyalım. Beraber verelim.'); const k = await o.sec(sec);
    if (k === 0) { o.v.imza = 1; o.efekt('kalem'); await o.bekle(2); await o.ic('Elim titremedi. En kötüsü buydu.'); await o.de('nermin', 'Teşekkür ederim.', { ruh: 'suclu' }); await o.ic('Bana mı teşekkür etti, kendine mi, anlamadım.'); }
    else if (k === 1) { await o.de('nermin', 'O zaman bunu imzasız göndereceğim. Senin için ne olacağını ben de bilmiyorum.', { ruh: 'uzgun' }); G(o, 'selim', 1); }
    else { G(o, 'nermin', 2); o.v.nerminYan = 1; N.ruh = 'saskin'; await o.bekle(2); await o.de('nermin', 'Yirmi yıllık memurum ben. Yirmi yıldır benden kimse böyle bir şey istemedi.', { ruh: 'uzgun' }); await o.de('nermin', 'Bana bir gece ver Emre.', { ruh: 'uzgun' }); }
    o.kalk(); await o.karart(.9);
  } },

  { id: 'b4_defter', b: 4, ad: 'Arıza Defteri', oku: async o => {
    await o.sahne('giris', 'gece', { yer: [7.9, 6.0, 2.6], ses: 'o_giris' }); o.saat('22.20'); const H = await o.kisi('hasan', { yer: 'hasano', anim: 'otur', ruh: 'yorgun' }); await o.ac(.7); o.hedef('Hasan abiden arıza defterini iste'); await o.nokta('hasan', { p: [4.4, 7.1, 1.2], ad: 'Hasan abi', r: 2.5, zorunlu: 1 }); o.kilit(1); H.bak(o.goz); o.bakAna('hasan');
    let ver = o.v.g.hasan >= 2; await o.de('hasan', 'Yine sen. Bu sefer kimi oyalıyorsun?', { ruh: 'gulumse' }); await o.sec(['Kimseyi. Arıza defterine bakmam lazım.']); H.ruh = 'uzgun'; await o.bekle(1);
    if (!ver) { await o.de('hasan', 'Olmaz evladım. Ekmeğim bu benim.', { ruh: 'suclu' }); const s = await o.sec(['Rica ediyorum abi.', 'Oğlun bu asansöre binse ister miydin?', 'O zaman müdüre söylerim.']); if (s === 1) ver = 1; else if (s === 0) await o.de('hasan', 'Rica etme. Rica edince daha zor oluyor.', { ruh: 'suclu' }); else { G(o, 'hasan', -1); await o.de('hasan', 'Söyle. O da biliyor zaten.', { ruh: 'sert' }); } }
    if (ver) {
      await o.de('hasan', 'Ben çay almaya gidiyorum. Dört dakika sürer. Defter tezgâhın üstünde. Bakmayın diye tembihlediler.', { ruh: 'uzgun' }); await o.de('hasan', 'Sen de bakma, olur mu?', { ruh: 'sicak' }); H.oyna('dur'); H.koy(4.3, 7.95, 0); H.bak(null); o.yuru('hasan', [[6.1, 8.3], [6.2, 9.2], [8.6, 9.0]], { hiz: 1.1 }).then(() => o.gonder('hasan'));
      o.kilit(0); o.hedef('14 Nisan’a bak'); await o.nokta('kdefter', { p: [5.89, 7.1, 1.14], ad: 'Arıza defteri', r: 1.8, zorunlu: 1 }); o.efekt('sayfa'); await o.belge(B.ariza()); await o.ic('14 Nisan’ın satırı duruyordu. Üstüne tek çizgi çekmişler, altına “bu sayfa yeniden yazılacak” demişler. Unutmuşlar.'); o.efekt('foto'); o.flas(); o.kanit('ariza');
    } else await o.ic('Defter tezgâhın üstündeydi. Aramızda bir metre vardı. Uzanamadım.');
    await o.karart(.8);
  } },

  { id: 'b4_onur', b: 4, ad: 'Alo', oku: async o => {
    await o.sahne('kat', 'gece', { yer: [21.6, 1.1, 0], ses: 'o_kat' }); o.saat('22.48'); await o.ac(.8); await o.ic('Defterin son sayfasında bir numara vardı. Altında tek kelime: “Sessizde.”'); o.hedef('Onur’u ara'); await o.nokta('pencere', { p: [23.9, 1.1, 1.5], ad: 'Numarayı ara', r: 2.4, zorunlu: 1 }); o.kilit(1); o.bakYon([30, 1.1, 1.5]); await o.telefon('Defterdeki numara', 1); o.muzik('m_huzun', .4);
    await o.de('onur', 'Alo?', { tel: 1 }); const s = await o.sec(['Ben Emre. Altıncı yatakta yatıyorum.', 'Defterini buldum.']); await o.bekle(1.6); await o.de('onur', s ? 'Isı Transferi mi? Güzel dersti.' : 'Hâlâ gıcırdıyor mu?', { tel: 1 }); await o.de('onur', 'Sağa dönme. Sağa dönünce gıcırdar.', { tel: 1 }); await o.bekle(.6); await o.de('onur', 'Baran nasıl?', { tel: 1 });
    const b = await o.sec(['Her gece uyanıyor.', 'Bana anlattı. İmzayı da.', 'Sana sormaya cesaret edemiyor.']); await o.bekle(.9); await o.de('onur', 'Ben ona kızmadım. Yani kızdım. Altı ay kızdım. Sonra fizik tedavide bir amca dedi ki, evladım, kızmak da kas yoruyor.', { tel: 1 });
    await o.de('onur', 'O günün videosu bende duruyor. Bugüne kadar kimse istemedi.', { tel: 1 }); const v = await o.sec(['Bana gönderir misin?', 'Sen kendin vermek ister misin?']);
    if (v) { o.v.onurGelir = 1; await o.bekle(1.5); await o.de('onur', 'Bunu bana bir daha sorsana. Bir hafta sonra.', { tel: 1 }); await o.de('onur', 'Videoyu atıyorum. Ne olur ne olmaz.', { tel: 1 }); } else await o.de('onur', 'Atıyorum. Sesini kapat ama. Sesli izleme.', { tel: 1 }); o.telKapat(); o.mesaj('Onur', 'Video · 0:47'); o.kanit('video'); await o.bekle(1.2); await o.ic('Kırk yedi saniye. Kimse zıplamıyordu.'); await o.karart(1); o.muzik(null);
  } },

  { id: 'b4_oda', b: 4, ad: 'Beş İmza', oku: async o => {
    await o.sahne('oda', 'aksam1', { yer: 'giris', ses: 'o_oda' }); o.saat('23.30'); const K = await o.kisi('kerem', { yer: [5.35, 2.7, 3.2], anim: 'dur', bak: 1 }), S = await o.kisi('selim', { yer: 'masa1o', anim: 'otur', bak: 1 }), A = await o.kisi('baran', { yer: 'barano', anim: 'otur', poz: 'yatak', bak: 1, ruh: 'yorgun' }), Y = await o.kisi('yusuf', { yer: 'yusufo', anim: 'otur', poz: 'yatak', bak: 1, ruh: o.v.saglik < 0 ? 'hasta' : 'notr' });
    await o.ac(.8); o.hedef('Masaya geç'); await o.nokta('masa', { p: [3.6, 1.0, .8], ad: 'Kanıtları masaya koy', r: 1.8, zorunlu: 1 }); o.kilit(1); o.efekt('kagit'); await o.belge(B.masa(o.v.kanit)); o.bakAna('baran');
    if (o.v.imza) { await o.de('baran', 'Sabah imzaladın mı o kâğıdı?', { ruh: 'sert' }); const s = await o.sec(['İmzaladım.', 'Hayır.']); if (!s) { await o.bekle(1.4); await o.de('baran', 'Hoş geldin.', { ruh: 'uzgun' }); await o.de('baran', 'O zaman bu da senin ikinci imzan olsun.', { ruh: 'uzgun' }); G(o, 'baran', 1); o.v.itiraf = 1; } else { o.v.yalan = 1; G(o, 'baran', -2); await o.bekle(1); await o.de('baran', 'İyi.', { ruh: 'sert' }); await o.ic('Bildiğini biliyordum.'); } }
    if (o.v.kayit) { const s = await o.sec(['Baran’ın asansördeki ses kaydını da çıkar.', 'Kaydı sil. Kimseye söyleme.']); if (!s) { o.efekt('dokun'); await o.de('baran', 'Beni mi kaydettin sen?', { ruh: 'kizgin' }); G(o, 'baran', -3); await o.bekle(1.2); await o.de('baran', 'Ben sana… Ben onu kimseye anlatmamıştım.', { ruh: 'uzgun' }); } else { o.v.kayit = 0; o.kanitSil('kayit'); await o.ic('Sildim. Bunu da kimse bilmeyecek.'); } }
    const t = await o.sec(['Dilekçeyi hep beraber imzalayalım.', 'Ben tek başıma vereceğim. Siz karışmayın.']); let n = 1; o.v.tek = t;
    if (t) { await o.de('selim', 'Tek imzayı ciddiye almazlar.', { ruh: 'uzgun' }); G(o, 'baran', 1); }
    await o.bekle(.5); o.bakAna('yusuf'); if (o.v.g.yusuf >= 0) { n++; await o.de('yusuf', 'Ben atarım. Kaybedecek yerim var aslında. Ama atarım.', { ruh: 'sicak' }); } else await o.de('yusuf', 'Ben… Bursum çıkarsa. Şimdi olmaz.', { ruh: 'suclu' });
    o.bakAna('kerem'); if (o.v.g.kerem >= 0) { n++; await o.de('kerem', o.v.kettle === 'ustlendi' ? 'O kettle benimdi be. Sen üstlendin. Ver kalemi.' : 'Ver şu kalemi. Mezun olunca torunlarıma anlatırım.', { ruh: 'sicak' }); } else await o.de('kerem', 'Sen beni sattın oğlum. Şimdi benden imza mı istiyorsun?', { ruh: 'kizgin' });
    o.bakAna('selim'); if (o.v.g.selim >= 0) { n++; await o.de('selim', 'Ben memur olacağım. Memur dediğin imza atar. Bir kere yanlış kâğıda attım. Ver.', { ruh: 'notr' }); } else await o.de('selim', 'Ben yapamam. Özür dilerim. Yapamam.', { ruh: 'suclu' });
    o.bakAna('baran'); await o.bekle(1.2); if (o.v.g.baran >= 0) { n++; await o.de('baran', 'İsmimi en üste yaz.', { ruh: 'notr' }); } else await o.de('baran', 'Benim imzam sende var zaten.', { ruh: 'sert' });
    o.mesaj('Fırat (412)', 'nöbetteyim. sabah 7de gelince ben de imzalarım, başlamayın bensiz'); if (n >= 4) n++; o.v.imzaSay = n; o.efekt('kalem'); await o.bekle(1.4); o.yazi(`${n} imza`, n >= 4 ? 'iyi' : 'notr'); o.v.dilekce = 1; o.kanit('dilekce');
    await o.ic('Dilekçe yarın gidecekti. Asansör bu gece de çalışıyordu.'); const u = await o.sec(['Her kata “Binmeyin” kâğıdı asalım.', 'Yarını bekleyelim.']);
    if (!u) { o.v.uyari = 1; await o.karart(.6); await o.sahne('kat', 'gece', { yer: [2.2, -1.0, -1.57], ses: 'o_kat' }); o.saat('00.40'); o.dyn('uyari', 0); await o.kisi(o.v.g.kerem >= 0 ? 'kerem' : 'yusuf', { yer: [3.2, -1.5, 3.6], bak: 1 }); await o.ac(.6); o.hedef('Kâğıdı kapıya yapıştır'); await o.nokta('yapistir', { p: [2.2, -2.6, 1.42], ad: 'Kâğıdı yapıştır', r: 2, zorunlu: 1 }); o.efekt('bant'); o.dyn('uyari', 1); await o.bekle(1.2); await o.ic('Altı kat, altı kâğıt. Sabah üçü yerinde yoktu. Üçü kaldı.'); }
    await o.karart(1.2);
  } },

  // ------------------------------------------------------------------ BÖLÜM 5
  { id: 'b5_oda', b: 5, ad: 'Altıncı Yatak', oku: async o => {
    const guvenli = o.v.uyari && (o.v.imzaSay >= 3 || o.v.nerminYan); o.v.guvenli = guvenli ? 1 : 0;
    await o.sahne('oda', 'aksam1', { yer: [3.8, 2.1, .4], ses: 'o_tipi', siyah: 1 }); await o.kart(5, 'Altıncı Yatak', '12 Ocak 2027, Salı', 'Tipi. Dışarısı eksi yirmi dört.'); o.saat('22.21');
    const K = await o.kisi('kerem', { yer: [2.95, 2.8, .2], anim: 'dur' }), S = await o.kisi('selim', { yer: 'masa1o', anim: 'otur', poz: 'masa' }), A = await o.kisi('baran', { yer: [6.5, 2.7, 2.7], anim: 'dur', ruh: 'uzgun' }), Y = await o.kisi('yusuf', { yer: 'yusuf_u', anim: 'uyu', ruh: 'hasta' }); await o.ac(1.2);
    await o.ic(o.v.guvenli ? 'Dilekçe gideli üç hafta oldu. Asansörün kapısında bizim kâğıt vardı, üstünde müdürlüğün bandı. Altı kat merdiven. Kimse şikâyet etmedi.' : 'Dilekçe gideli üç hafta oldu. “Değerlendirmeye alınmıştır.” Asansör çalışıyordu.');
    o.kilit(1); o.bakAna('baran'); A.bak(o.goz); await o.de('baran', 'Emre, gel. Yusuf yanıyor.', { ruh: 'korku' }); o.kilit(0); o.hedef('Yusuf’a bak'); await o.nokta('yusuf', { p: [5.7, 3.7, .85], ad: 'Alnına dokun', r: 1.9, zorunlu: 1 }); o.kilit(1); Y.bak(null); o.bakYon([5.2, 3.9, .9]);
    await o.de('yusuf', 'İyiyim ya. Üşüttüm biraz.', { ruh: 'hasta' }); await o.ic(o.v.saglik < 0 ? 'Alnı sobaya dokunmak gibiydi. Bileği iki parmağımın arasına sığıyordu.' : 'Alnı sobaya dokunmak gibiydi.'); o.bakAna('baran'); await o.de('baran', 'Otuz dokuz buçuk. Buna doktor lazım.', { ruh: 'uzgun' }); await o.sec(['112’yi ara.']); await o.telefon('112', 1);
    await o.de('operator', 'Yüz on iki acil çağrı merkezi. Ekip yönlendiriyorum. Tipi nedeniyle gecikebilir. Hastayı giriş kata indirin, sıcak tutun.', { tel: 1 }); o.telKapat(); 
    if (o.v.guvenli) { await o.de('baran', 'Sırtıma alıyorum. Merdivenden. Kerem, kapıları aç.', { ruh: 'sert' }); await o.de('kerem', 'Ben öndeyim. Selim, battaniyeyi al.', { ruh: 'notr' }); await o.karart(.8); return; }
    o.bakAna('kerem'); await o.de('kerem', 'Dört kat yürüyemez bu. Ben indiririm, siz çantasını hazırlayın.', { ruh: 'notr' }); o.kilit(0); o.hedef('Yusuf’un dolabından kimliğini al'); o.gonder('kerem'); o.gonder('yusuf'); o.efekt('kapi_kapa');
    await o.nokta('dolap', { p: [.72, .58, 1.4], ad: 'Yusuf’un dolabı', r: 1.6, zorunlu: 1 }); await o.ic('Kimliği bir zarfın içindeydi. Zarfta bir liste: “Emre 1.000. Kantin 85. Baran abi mont.”'); o.efekt('isik_git'); await o.isikGitti(); await o.sahne('oda', 'gece', { yer: [1.1, 1.6, 1.2], ses: 'o_tipi', kisiKalsin: 1, ani: 1 }); o.saat('22.34'); await o.bekle(1); o.muzik('m_gerilim', .5);
    await o.de('selim', 'Elektrik gitti.', { ruh: 'korku' }); await o.bekle(.7); await o.de('kerem', 'Emre! Emre! Yusuf asansörde kaldı!', { uzak: 1 }); o.v.kaldi = 1; o.fener(1); o.hedef('Koridora çık'); await o.nokta('kapi', { p: [0, 2.2, 1.2], ad: 'Kapı', r: 1.8, zorunlu: 1 }); o.efekt('kapi_ac'); await o.karart(.3);
  } },

  { id: 'b5_asansor', b: 5, ad: 'Önce Şalter', oku: async o => {
    if (!o.v.kaldi) return; await o.sahne('kat', 'karanlik', { yer: [11.5, 1.1, 3.14], ses: 'o_karanlik' }); o.saat('22.35'); o.fener(1); o.muzik('m_gerilim', .6); o.dyn('yarik', 0); const K = await o.kisi('kerem', { yer: [2.75, -1.75, -1.57], anim: 'dur', ruh: 'korku' }); K.bak(o.goz); await o.ac(.5); o.efekt('as_vurma', .8); o.hedef('Asansöre koş'); o.yavas(1.35); await o.yakin([3.4, -.4], 3.4); o.kilit(1); o.yavas(1); o.bakAna('kerem');
    await o.de('kerem', 'Bindirdim, merdivenden koştum. Üçle dört arasında kaldı. Benim yüzümden!', { ruh: 'korku' }); await o.de('yusuf', 'Emre? Burası çok dar. Kapı biraz açıldı, çıkayım mı?', { uzak: 1, bogul: 1 }); o.efekt('titresim', .3);
    o.kilit(0); if (o.v.salter) o.ipucu('salter'); o.hedef('Elektrik her an gelebilir'); let son = null; const t0 = o.sure(); o.geriSay(26);
    son = await Promise.race([o.biri({ kapi: { p: [2.2, -2.55, 1.3], ad: 'Kapıyı zorla', r: 1.8 }, salter: { p: [.14, -.81, 1.42], ad: 'Şalteri indir', r: 1.5, basili: 1.6 }, seslen: { p: [2.2, -2.55, 1.75], ad: '“Yusuf, otur! Kapıdan uzaklaş!”', r: 2.4 } }), o.bekle(26).then(() => 'gec')]);
    if (son === 'seslen') { o.v.seslendi = 1; await o.de('yusuf', 'Tamam. Oturdum. Tamam.', { uzak: 1, bogul: 1, serbest: 1 }); son = await Promise.race([o.biri({ kapi: { p: [2.2, -2.55, 1.3], ad: 'Kapıyı zorla', r: 1.8 }, salter: { p: [.14, -.81, 1.42], ad: 'Şalteri indir', r: 1.5, basili: 1.6 } }), o.bekle(Math.max(8, 26 - (o.sure() - t0))).then(() => 'gec')]); }
    o.geriSay(0); o.temizNokta(); o.kilit(1);
    if (son === 'salter') {
      o.salterIndir(); o.efekt('salter'); await o.bekle(1.4); await o.ic('Önce şalter.'); await o.bekle(1.6); o.efekt('salter_ac', .5); await o.sahne('kat', 'gece', { yer: 'burada', ses: 'o_kat', kisiKalsin: 1, ani: 1 }); o.fener(0); o.dongu('as_motor', 0); await o.bekle(1.2); await o.ic('Işıklar geldi. Bütün bina uğuldadı. Asansör kıpırdamadı.'); o.v.kurtuldu = 1; G(o, 'yusuf', 2); o.bakAna('kerem'); await o.de('kerem', 'Kıpırdamadı. Kıpırdamadı lan!', { ruh: 'saskin' });
      const Hs = await o.kisi('hasan', { yer: [1.2, .9, -.8], anim: 'dur', ruh: 'korku' }); o.efekt('kapi_ac'); o.bakAna('hasan'); await o.de('hasan', 'Şalteri kim indirdi? Sen mi? Aferin evladım. Aferin. Çekilin, elle çıkarıyorum çocuğu.', { ruh: 'sicak' }); o.efekt('gicir'); await o.karart(1); o.siyahta(); await o.ic('On bir dakika sürdü. Kabin kata karış karış indi. Yusuf çıktı. Boş kabin iki saat sonra kendi kendine düştü.'); o.efekt('as_carpma', .7); await o.bekle(2.5);
    } else {
      if (son === 'kapi') { o.efekt('as_vurma'); await o.bekle(1); await o.ic('Kapı iki parmak aralandı. İçeriden bir el uzandı.'); await o.de('yusuf', 'Gördüm ışığı. Çıkıyorum!', { uzak: 1, bogul: 1 }); } else await o.ic('Bir saniye daha düşündüm.');
      o.efekt('salter_ac', .5); await o.sahne('kat', 'gece', { yer: 'burada', ses: 'o_kat', kisiKalsin: 1, ani: 1 }); o.fener(0); await o.bekle(.7); await o.ic('Elektrik geldi.'); o.efekt('as_kayma'); o.sars(.12, 1.8); await o.bekle(1.2); await o.karart(.12); o.siyahta(); o.muzik(null); await o.bekle(4); o.v.yarali = 1; await o.ic('Önce şalter, sonra kapı.'); await o.ic(o.v.salter ? 'Dayım söylemişti. Yazmıştım bile.' : 'Sonradan öğrendim.');
    }
    o.muzik(null);
  } },

  { id: 'b5_merdiven', b: 5, ad: 'Boş Kabin', oku: async o => {
    if (o.v.kaldi) return; await o.sahne('kat', 'acik', { yer: [6.0, .6, 3.0], ses: 'o_tipi' }); o.saat('22.33'); o.dyn('uyari', 1); o.dyn('bant', 1); const A = await o.kisi('baran', { yer: [4.4, 1.2, 3.1], anim: 'agir', ruh: 'sert' }), S = await o.kisi('selim', { yer: [5.2, 1.7, 3.1], anim: 'dur' }), K = await o.kisi('kerem', { yer: [1.6, .7, .2], anim: 'dur' }); A.oyna('dur'); await o.ac(.6); o.hedef('Merdivene in');
    o.efekt('isik_git'); await o.isikGitti(); await o.sahne('kat', 'karanlik', { yer: 'burada', ses: 'o_karanlik', kisiKalsin: 1, ani: 1 }); o.dyn('uyari', 1); o.dyn('bant', 1); o.fener(1); await o.de('selim', 'Elektrik gitti.', { ruh: 'korku', serbest: 1 }); await o.yakin([2.6, .4], 2.6); o.kilit(1); o.muzik('m_gerilim', .4); await o.bekle(.8); o.efekt('salter_ac', .5); await o.sahne('kat', 'gece', { yer: 'burada', ses: 'o_kat', kisiKalsin: 1, ani: 1 }); o.dyn('uyari', 1); o.dyn('bant', 1); o.fener(0); await o.bekle(.9);
    o.bakYon([2.2, -2.6, 1.4]); [A, S, K].forEach(k => k.bak(() => o.nk(2.2, -2.6, 1.4))); await o.ic('Işıklar geldi. Bandın arkasında asansör kendi kendine kıpırdadı.'); o.dongu('as_motor', .4); await o.bekle(1.6); o.dongu('as_motor', 0); o.efekt('as_fren'); o.sars(.03, 1.6); await o.bekle(1.9); o.efekt('as_carpma'); o.sars(.12, 1.4); o.titre(.7); await o.bekle(3.6); o.muzik(null); await o.ic('Kimse konuşmadı. Toz, kapının altından ince ince çıktı.'); o.bakAna('baran'); [A, S, K].forEach(k => k.bak(o.goz)); await o.de('baran', 'İçinde kimse yoktu.', { ruh: 'uzgun' }); await o.bekle(.8); await o.de('baran', 'Kimse yoktu.', { ruh: 'uzgun' }); o.v.kurtuldu = 1; await o.karart(1.2);
  } },

  { id: 'b5_giris', b: 5, ad: 'Giriş Katı', oku: async o => {
    await o.sahne('giris', 'gece', { yer: [10.8, 5.1, 3.0], ses: 'o_tipi' }); o.saat('23.20'); o.ambulans(1); const N = await o.kisi('nermin', { yer: [7.9, 4.95, 0], anim: 'dur', ruh: 'korku' }), A = await o.kisi('baran', { yer: [8.4, 6.6, -.4], anim: 'dur', ruh: 'yorgun' }), H = await o.kisi('hasan', { yer: 'hasano', anim: 'otur', ruh: 'uzgun' }); if (!o.v.yarali) { const Y = await o.kisi('yusuf', { yer: [9.12, 3.62, -1.57], anim: 'otur', ruh: 'hasta' }); Y.bak(o.goz); } N.bak(o.goz); A.bak(() => N.kafa()); await o.ac(1); o.kilit(1); o.bakAna('nermin');
    if (!o.v.yarali) {
      await o.de('nermin', 'Kabinde biri var mıydı? Emre, kabinde biri var mıydı?', { ruh: 'korku' }); await o.sec(['Yoktu.']); N.ruh = 'uzgun'; await o.bekle(1.6); await o.de('nermin', 'Yoktu.', { ruh: 'uzgun' }); await o.de('nermin', o.v.nerminYan ? 'Yazıları sabah kendi elimle götürüyorum. Seninkini de, benimkileri de.' : 'O sarı dosyayı sabah kendi elimle götürüyorum. Dördüncü yazı olmayacak.', { ruh: 'sert' });
      if (o.v.imza) { await o.de('nermin', 'Senin imzaladığın kâğıt da dosyada Emre.', { ruh: 'uzgun' }); const s = await o.sec(['Geri çekiyorum. Yalandı.', 'Kalsın. Yanına bir tane daha yazarım.']); o.v.geri = s; await o.de('baran', 'Ben de geri çekiyorum. Benimki nisandan kalma.', { ruh: 'notr' }); }
    } else {
      N.ruh = 'uzgun'; await o.de('nermin', 'Yaşıyor. Ameliyata alacaklar. Yaşıyor.', { ruh: 'uzgun' }); await o.bekle(1.4); await o.de('nermin', 'Bu gece bir tutanak yazılması lazım.', { ruh: 'suclu' });
      const s = await o.sec(['Olanı olduğu gibi yazacağız.', o.v.imza ? 'Aynı cümleyi yazın. “Zıplıyorlardı.”' : '(Sus. Uzattığı kalemi al.)']); o.v.sonImza = s; if (!s) { await o.de('nermin', 'Evet. Bu sefer evet.', { ruh: 'uzgun' }); o.bakAna('baran'); await o.de('baran', 'Kalemi ver. Benimkinden başla.', { ruh: 'uzgun' }); } else { o.efekt('kalem'); await o.bekle(1.8); o.bakAna('baran'); await o.ic('Baran bana baktı. Bana değil. Dokuz ay önceki kendine.'); }
    }
    await o.karart(1.6); o.ambulans(0);
  } },

  // ------------------------------------------------------------------ SONLAR
  { id: 'son', b: 6, ad: 'Son', oku: async o => {
    const v = o.v; const son = v.yarali ? (v.sonImza ? 'D' : 'C') : v.imza ? 'B' : v.imzaSay >= 4 ? 'A' : 'E'; v.son = son; o.sonKaydet(son); o.saat('');
    if (son === 'A' || son === 'B') {
      await o.sahne('oda', 'gunduz', { yer: [3.2, 2.5, -.1], ses: 'o_oda', siyah: 1 }); o.muzik('m_tema', .55); await o.kart(0, son === 'A' ? 'Boş Kabin' : 'İkinci İmza', '6 Mart 2027, Cumartesi', '');
      const A = await o.kisi('baran', { yer: [3.15, 3.0, -.1], anim: 'dur', ruh: 'suclu' }), K = await o.kisi('kerem', { yer: [4.6, 3.15, -1.2], anim: 'dur', ruh: 'gulumse' }), Y = await o.kisi('yusuf', { yer: 'yusufo', anim: 'otur', poz: 'yatak', ruh: 'sicak' }), S = await o.kisi('selim', { yer: 'masa1o', anim: 'otur' }); o.efekt('kapi_cal'); await o.ac(1.4); o.kilit(1); o.kapi('oda', 1); o.efekt('kapi_ac'); const O = await o.kisi('onur', { yer: [.4, 2.2, 0], anim: 'dur', ruh: 'sicak' }); o.degnek('onur'); [A, K, Y, S].forEach(k => k.bak(() => O.kafa())); o.bakAna('onur'); O.bak(o.goz); await o.bekle(1.2);
      await o.de('onur', 'Merdivenden çıktım. Dört kat. Fizik tedavi sayılır.', { ruh: 'gulumse' }); await o.yuru('onur', [[2.4, 2.1], [4.9, 1.75], [5.5, 1.45]], { hiz: .8, bitis: 'dur' }); o.oturt('onur', 'altinci_o'); o.efekt('yatak'); O.bak(() => A.kafa()); await o.bekle(1.6); await o.de('onur', 'Gıcırdamıyor artık.', { ruh: 'sicak' }); await o.bekle(1.2); o.bakAna('baran'); await o.de('baran', 'Onur…', { ruh: 'uzgun' }); await o.bekle(1.4); o.bakAna('onur'); await o.de('onur', 'Gel otur Baran. Yer var.', { ruh: 'sicak' }); O.bak(o.goz); await o.bekle(2.2); await o.karart(2.4);
    } else if (son === 'E') {
      await o.sahne('dis', 'gece', { yer: 'kapi_cik', ses: 'o_dis', kar: 1.2, siyah: 1 }); o.muzik('m_tema', .55); await o.kart(0, 'Valiz', '29 Ocak 2027, Cuma', ''); await o.ac(1.4); await o.ic('Naklim çıktı. Başka şehir, başka yurt. “Öğrencinin kendi isteğiyle” yazıyordu. İstememiştim.'); o.hedef('Yürü'); await o.yakin([-10.5, 0], 1.6); o.mesaj('Baran', 'Asansöre kırmızı bant çektiler. Bu sefer üstüne mavi yapıştırmadılar'); await o.bekle(2); o.mesaj('Baran', 'Kâğıdı imzaladık. Beşimiz de'); await o.bekle(1.6); await o.ic('Döndüm, baktım.'); o.kilit(1); o.bakYon([0, 4.8, 13.6]); await o.bekle(3); o.mesaj('Baran', 'Yatağını kimseye vermiyoruz. Boş görünüyor ama boş değil'); await o.bekle(3.4); await o.karart(2.4);
    } else if (son === 'C') {
      await o.sahne('oda', 'gece', { yer: 'orta', ses: 'o_odagece', siyah: 1 }); o.muzik('m_tema', .5); await o.kart(0, 'Geç Kalan', '9 Şubat 2027, Salı', ''); o.yat(1); await o.ac(1.6); await o.ic('Yusuf iki ameliyat geçirdi. Yürüyecek, dediler. Ne zaman, demediler.'); await o.ic('Asansör mühürlü. Dosya açıldı. Herkes ifade verdi. Baran, Selim, Nermin Hanım. Ben.'); await o.ic('Doğruyu yazdık. Bir gün geç yazdık.'); o.fener(1); o.efekt('kalem'); await o.belge(B.defter(9)); o.fener(0); await o.karart(2.4);
    } else {
      await o.sahne('oda', 'aksam1', { yer: [3.0, 1.75, 1.0], ses: 'o_oda', siyah: 1 }); await o.kart(0, 'Boş Değil', '14 Eylül 2027, Salı', ''); o.saat('22.57'); await o.ac(1.2); await o.ic('Kerem mezun oldu. Selim memur oldu. Baran’ı bir daha görmedim. Asansör çalışıyor.'); o.efekt('kapi_ac'); o.kapi('oda', 1); const X = await o.kisi('ogr2', { yer: [.45, 2.2, 0], anim: 'dur', ruh: 'sicak' }); o.kilit(1); o.bakAna('ogr2'); X.bak(o.goz); await o.bekle(.8); await o.de('yeni', 'Selamün aleyküm. Ek yerleştirmeden geldim. Boş yatak hangisi?', { ruh: 'sicak' }); await o.yuru('ogr2', [[2.4, 2.6], [5.1, 2.4], [5.7, 1.35]], { hiz: 1.1, bitis: 'dur' }); X.don(-1.57); await o.bekle(.6); await o.sec(['Oraya oturma.']); X.don(2.6); X.bak(o.goz); await o.bekle(.6); await o.de('yeni', 'Niye? Sistemde boş görünüyor.', { ruh: 'saskin' }); await o.sec(['Orası boş değil.']); await o.bekle(1); await o.karart(.05); o.muzik('m_tema', .5);
    }
    await o.jenerik(son);
  } },
];
