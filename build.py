"""Run: python3 build.py   Writes every page of the site from the copy below (EN at /, TR at /tr/)."""
import hashlib, html, os

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://fixcraft.emrebastas.com'
MAIL = '<a href="mailto:hi@emrebastas.com">hi@emrebastas.com</a>'
EULA = 'https://www.apple.com/legal/internet-services/itunes/dev/stdeula/'
REFUND = 'https://reportaproblem.apple.com'


def ver(name):
    return hashlib.md5(open(os.path.join(ROOT, name), 'rb').read()).hexdigest()[:8]


UI = {
    'en': dict(base='/', other='/tr/', skip='Skip to content', lang='Language', home='Home', privacy='Privacy', terms='Terms', support='Support',
               foot='Made by Emre Baştaş', nav='Footer'),
    'tr': dict(base='/tr/', other='/', skip='İçeriğe geç', lang='Dil', home='Ana sayfa', privacy='Gizlilik', terms='Koşullar', support='Destek',
               foot='Yapan: Emre Baştaş', nav='Alt menü'),
}

HOME = {
    'en': dict(
        title='Fixcraft: learn home repairs by doing them',
        desc='An iPhone app that teaches home and bike repairs by touch. 20 lessons and 5 exams, the first lesson in every room is free.',
        h1='Learn repairs by doing them',
        start='Turn the orange lever and shut off the water. Every lesson works this way.',
        done='The water is off. That was your first repair move.',
        soon='Coming soon to the App Store for iPhone',
        grip='Shutoff valve lever', open='Open, water running', shut='Closed, water off',
        rooms='Twenty repairs in five rooms',
        intro='Find the part, pick the tool and turn it with your finger. If you pick the wrong one, you see what would go wrong. Every room ends with an exam.',
        free=' (free)',
        free_h='Five lessons are free',
        free_p='The first lesson in every room is yours to keep, with no account and no ads. You can also try the opening steps of every Pro lesson.',
        pro_h='Pro is a single payment',
        pro_p='It opens all 20 lessons, the 5 exams and the full emergency library. There is no subscription, and future packs are included.',
        packs=[
            ('plumbing', 'Plumbing', ['Shut off the sink valve', 'Unclog a sink trap', 'Stop a dripping faucet', 'Fix a running toilet']),
            ('electrical-us', 'Electrical safety', ['Check a tripped breaker', 'Spot a dangerous outlet', 'Change a bulb safely', 'Keep a power strip within its load']),
            ('furniture', 'Furniture', ['Align a sagging cabinet door', 'Fix a drawer and a loose handle', 'Rescue a stripped screw hole', 'Quiet a squeaky door']),
            ('walls', 'Walls and tools', ['Match the bit to the screw', 'Drill clear of wires', 'Plug the holes, hang the shelf', 'Reseal the bathtub']),
            ('bicycle', 'Bicycle', ['Patch a flat tire', 'Adjust the brakes', 'Index the gears', 'Put a dropped chain back']),
        ]),
    'tr': dict(
        title='Fixcraft: tamiri dokunarak öğren',
        desc='Ev ve bisiklet tamirini dokunarak öğreten iPhone uygulaması. 20 ders, 5 sınav, her bölümün ilk dersi ücretsiz.',
        h1='Tamiri dokunarak öğren',
        start='Turuncu kolu çevir, suyu kes. Derslerin hepsi böyle.',
        done='Su kesildi. İlk tamir hamleni yaptın.',
        soon='Yakında iPhone için App Store’da',
        grip='Ara vananın kolu', open='Açık, su akıyor', shut='Kapalı, su kesik',
        rooms='Beş bölümde yirmi tamir',
        intro='Parçayı bul, aleti seç, parmağınla çevir. Yanlışı seçersen neyin ters gideceğini görürsün. Her bölüm bir sınavla biter.',
        free=' (ücretsiz)',
        free_h='Beş ders ücretsiz',
        free_p='Her bölümün ilk dersi hep senin: hesap açmak yok, reklam yok. Pro derslerin ilk adımlarını da deneyebilirsin.',
        pro_h='Pro için bir kez ödersin',
        pro_p='20 dersin tamamı, 5 sınav ve bütün acil durum rehberleri açılır. Abonelik yoktur, gelecek paketler de dahildir.',
        packs=[
            ('plumbing', 'Su tesisatı', ['Lavabonun vanasını kapat', 'Tıkanan sifonu aç', 'Damlatan musluğu onar', 'Sürekli akan klozeti düzelt']),
            ('electrical-eu', 'Elektrik güvenliği', ['Atan sigortayı kontrol et', 'Tehlikeli prizi tanı', 'Ampulü güvenle değiştir', 'Çoklu prizi aşırı yükleme']),
            ('furniture', 'Mobilya', ['Sarkan dolap kapağını ayarla', 'Çekmeceyi ve gevşek kulbu düzelt', 'Yalama olan vida deliğini kurtar', 'Gıcırdayan kapıyı sustur']),
            ('walls', 'Duvar ve aletler', ['Vidaya uyan ucu seç', 'Kabloya denk gelmeden del', 'Dübeli tak, rafı as', 'Küvetin silikonunu yenile']),
            ('bicycle', 'Bisiklet', ['Patlak lastiği yamala', 'Frenleri ayarla', 'Vitesleri ayarla', 'Atan zinciri tak']),
        ]),
}

TEXT = {
    'privacy': {
        'en': ('Privacy policy', 'What Fixcraft stores on your iPhone and what Apple and RevenueCat process when you buy Pro.', 'Last updated: 16 December 2026', f'''
<p class="summary">Fixcraft has no accounts, no ads and no tracking. What you do in the app stays on your iPhone. Only a purchase involves anyone else.</p>
<h2>What stays on your iPhone</h2>
<ul>
<li>Your progress: finished lessons and exams, badges, savings, ticked tools and quests.</li>
<li>Your choices: language, wiring standard, reminders and votes for upcoming packs.</li>
</ul>
<p>We do not receive any of this. Deleting the app deletes it from your iPhone. If you use iCloud or computer backups, Apple may include app data in your own backup.</p>
<h2>Reminders</h2>
<p>If you turn on a maintenance reminder, the app asks for permission to send notifications. Your iPhone schedules them itself; nothing is sent to a server.</p>
<h2>Sharing a skill card</h2>
<p>The card is made on your iPhone. It goes only where you choose to send it.</p>
<h2>Buying Pro</h2>
<p>Apple handles the payment. We never see your name, card or Apple Account details. To confirm and restore purchases we use RevenueCat, which receives a random ID, the purchase record and basic technical details such as the app version, device type and country. It is not used for advertising. See <a href="https://www.revenuecat.com/privacy">RevenueCat’s privacy policy</a> and <a href="https://www.apple.com/legal/privacy/">Apple’s privacy policy</a>.</p>
<h2>Writing to us</h2>
<p>If you email us, we use your address and message only to answer you. Ask and we will delete them.</p>
<h2>Children</h2>
<p>Fixcraft does not knowingly collect personal information from children.</p>
<h2>This website</h2>
<p>This site sets no cookies and has no analytics. It is hosted on GitHub Pages, which may keep server logs such as IP addresses for security.</p>
<h2>Your rights and contact</h2>
<p>You can ask what we hold about you, or ask us to correct or delete it. Fixcraft is made by Emre Baştaş. Write to {MAIL}.</p>
<p>If this policy changes, the new version and its date appear on this page.</p>'''),
        'tr': ('Gizlilik politikası', 'Fixcraft iPhone’unda neleri saklar, Pro alırken Apple ve RevenueCat neleri işler.', 'Son güncelleme: 16 Aralık 2026', f'''
<p class="summary">Fixcraft’ta hesap, reklam ve takip yok. Uygulamada yaptıkların iPhone’unda kalır. Yalnız satın alma sırasında başkaları devreye girer.</p>
<h2>iPhone’unda kalanlar</h2>
<ul>
<li>İlerlemen: bitirdiğin dersler ve sınavlar, rozetler, birikim, işaretlediğin aletler ve görevler.</li>
<li>Seçimlerin: dil, elektrik standardı, hatırlatıcılar ve gelecek paketlere verdiğin oylar.</li>
</ul>
<p>Bunların hiçbiri bize ulaşmaz. Uygulamayı silersen iPhone’undan da silinir. iCloud ya da bilgisayar yedeği kullanıyorsan Apple, uygulama verisini kendi yedeğine ekleyebilir.</p>
<h2>Hatırlatıcılar</h2>
<p>Bir bakım hatırlatıcısını açarsan uygulama bildirim izni ister. Bildirimi iPhone’un kendisi kurar, sunucuya bir şey gönderilmez.</p>
<h2>Beceri kartını paylaşmak</h2>
<p>Kart iPhone’unda hazırlanır. Yalnız senin seçtiğin yere gider.</p>
<h2>Pro satın almak</h2>
<p>Ödemeyi Apple alır. Adını, kartını ve Apple hesabı bilgilerini görmeyiz. Satın almayı doğrulamak ve geri yüklemek için RevenueCat kullanırız. RevenueCat’e rastgele bir kimlik, satın alma kaydı ve uygulama sürümü, cihaz türü, ülke gibi temel teknik bilgiler gider. Bunlar reklam için kullanılmaz. Ayrıntılar: <a href="https://www.revenuecat.com/privacy">RevenueCat gizlilik politikası</a>, <a href="https://www.apple.com/legal/privacy/">Apple gizlilik politikası</a>.</p>
<h2>Bize yazmak</h2>
<p>E-posta gönderirsen adresini ve mesajını yalnız sana cevap vermek için kullanırız. İstersen sileriz.</p>
<h2>Çocuklar</h2>
<p>Fixcraft çocuklardan bilerek kişisel bilgi toplamaz.</p>
<h2>Bu site</h2>
<p>Sitede çerez ve ziyaretçi ölçümü yok. Site GitHub Pages’te durur. GitHub, güvenlik için IP adresi gibi sunucu kayıtları tutabilir.</p>
<h2>Hakların ve iletişim</h2>
<p>Hakkında ne tuttuğumuzu sorabilir, düzeltilmesini ya da silinmesini isteyebilirsin. Fixcraft’ı Emre Baştaş yapıyor. Adres: {MAIL}.</p>
<p>Bu metin değişirse yeni hâli ve tarihi bu sayfada yer alır.</p>'''),
    },
    'terms': {
        'en': ('Terms of use', 'The terms for using Fixcraft, buying Pro and doing repairs safely.', 'Last updated: 16 December 2026', f'''
<p class="summary">Pro is a single payment. Fixcraft teaches common repairs, but you decide whether a job is safe for you to do.</p>
<h2>The licence</h2>
<p>Your use of the app is covered by <a href="{EULA}">Apple’s standard licence agreement</a>. The points below add to it.</p>
<h2>Repair safely</h2>
<ul>
<li>Lessons are general information. Your home, your parts and your local rules may differ.</li>
<li>Before electrical work, switch off the breaker and test that the power is off. Before plumbing work, shut off the water.</li>
<li>In some places the law allows only licensed professionals to do certain work. Follow your local rules.</li>
<li>After working on bicycle brakes, test them at walking pace before you ride.</li>
<li>If you are unsure, or you notice burning, sparks, a gas smell or a leak you cannot stop, leave it and call a professional. In danger, call your local emergency number.</li>
</ul>
<p>An exam or badge in the app is not a professional qualification.</p>
<h2>Fixcraft Pro</h2>
<p>Pro is a one-time purchase through the App Store, not a subscription. The price is shown before you buy. It opens all current lessons and exams, the full emergency library and packs added later. Upcoming packs and their order may change.</p>
<p>You can restore your purchase with the same Apple Account, from Settings inside the app.</p>
<h2>Refunds</h2>
<p>Apple handles payments and decides on refunds. You can ask for one at <a href="{REFUND}">reportaproblem.apple.com</a>. Your legal rights as a consumer are not affected.</p>
<h2>Contact</h2>
<p>Fixcraft is made by Emre Baştaş. Write to {MAIL}.</p>'''),
        'tr': ('Kullanım koşulları', 'Fixcraft’ı kullanma, Pro satın alma ve güvenli tamir koşulları.', 'Son güncelleme: 16 Aralık 2026', f'''
<p class="summary">Pro için bir kez ödersin. Fixcraft sık görülen tamirleri öğretir, bir işin senin için güvenli olup olmadığına sen karar verirsin.</p>
<h2>Lisans</h2>
<p>Uygulamayı kullanımın <a href="{EULA}">Apple’ın standart lisans sözleşmesine</a> (İngilizce) bağlıdır. Aşağıdakiler ona ektir.</p>
<h2>Güvenli tamir</h2>
<ul>
<li>Dersler genel bilgidir. Evin, parçaların ve bulunduğun yerin kuralları farklı olabilir.</li>
<li>Elektrik işinden önce sigortayı kapat ve elektriğin kesildiğini ölçerek doğrula. Su işinden önce suyu kes.</li>
<li>Bazı yerlerde belirli işleri yalnız yetkili ustalar yapabilir. Bulunduğun yerin kurallarına uy.</li>
<li>Bisikletin freniyle uğraştıktan sonra yola çıkmadan önce yürüme hızında dene.</li>
<li>Emin değilsen ya da yanık, kıvılcım, gaz kokusu veya durduramadığın bir sızıntı varsa işi bırak, ustayı çağır. Tehlike varsa 112’yi ya da bulunduğun ülkenin acil numarasını ara.</li>
</ul>
<p>Uygulamadaki sınavlar ve rozetler mesleki yeterlilik belgesi değildir.</p>
<h2>Fixcraft Pro</h2>
<p>Pro, App Store’dan tek seferlik satın almadır, abonelik değildir. Fiyatı almadan önce görürsün. Şu anki bütün dersleri ve sınavları, bütün acil durum rehberlerini ve sonradan eklenen paketleri açar. Gelecek paketler ve sıraları değişebilir.</p>
<p>Satın almanı aynı Apple hesabıyla, uygulamadaki Ayarlar bölümünden geri yükleyebilirsin.</p>
<h2>İade</h2>
<p>Ödemeyi Apple alır, iadeye de Apple karar verir. İade isteğini <a href="{REFUND}">reportaproblem.apple.com</a> adresinden yapabilirsin. Tüketici olarak yasal hakların saklıdır.</p>
<h2>İletişim</h2>
<p>Fixcraft’ı Emre Baştaş yapıyor. Adres: {MAIL}.</p>'''),
    },
    'support': {
        'en': ('Support', 'Help with Fixcraft: restoring Pro, refunds, reminders and contact.', '', f'''
<p class="summary">Write to {MAIL}. Tell us your iPhone model and the lesson you were in, and add a screenshot if you can.</p>
<h2>I bought Pro but the lessons are locked</h2>
<p>Open Profile, then Settings, and tap Restore Purchases. Use the Apple Account you bought it with. This also works on a new iPhone.</p>
<h2>How do I get a refund?</h2>
<p>Apple handles refunds. Sign in at <a href="{REFUND}">reportaproblem.apple.com</a>, choose the purchase and ask for a refund.</p>
<h2>My reminder does not arrive</h2>
<p>In your iPhone’s Settings, open Notifications, then Fixcraft, and allow notifications. Then turn the reminder off and on again in the app.</p>
<h2>The fuse box looks different from mine</h2>
<p>Fixcraft shows European or US wiring based on your region. You can change it under Profile, Settings.</p>
<h2>I changed phones and my progress is gone</h2>
<p>Progress is stored only on your iPhone. It moves with an iCloud or computer backup, but we have no copy to restore from.</p>
<h2>Is it urgent?</h2>
<p>Email is not for emergencies. If there is danger, get out and call your local emergency number.</p>'''),
        'tr': ('Destek', 'Fixcraft yardım: Pro’yu geri yükleme, iade, hatırlatıcılar ve iletişim.', '', f'''
<p class="summary">{MAIL} adresine yaz. iPhone modelini ve hangi derste olduğunu söyle, varsa ekran görüntüsü ekle.</p>
<h2>Pro aldım ama dersler kilitli</h2>
<p>Profil’de Ayarlar’ı aç ve satın alımı geri yükle. Satın aldığın Apple hesabını kullan. Yeni iPhone’da da böyle yapılır.</p>
<h2>Nasıl iade alırım?</h2>
<p>İadeye Apple bakar. <a href="{REFUND}">reportaproblem.apple.com</a> adresinde oturum aç, satın alımı seç ve iade iste.</p>
<h2>Hatırlatıcım gelmiyor</h2>
<p>iPhone’un Ayarlar uygulamasında Bildirimler’i, sonra Fixcraft’ı aç ve bildirimlere izin ver. Ardından uygulamada hatırlatıcıyı kapatıp yeniden aç.</p>
<h2>Sigorta kutusu benimkine benzemiyor</h2>
<p>Fixcraft, bölgene göre Avrupa ya da ABD tesisatını gösterir. Profil’deki Ayarlar’dan değiştirebilirsin.</p>
<h2>Telefon değiştirdim, ilerlemem gitti</h2>
<p>İlerleme yalnız iPhone’unda durur. iCloud ya da bilgisayar yedeğiyle taşınır, ama bizde geri yükleyecek bir kopyası yoktur.</p>
<h2>Acil mi?</h2>
<p>E-posta acil durumlar için değildir. Tehlike varsa oradan uzaklaş ve 112’yi ya da bulunduğun ülkenin acil numarasını ara.</p>'''),
    },
}


def shell(lang, path, title, desc, main, script=''):
    u = UI[lang]
    en, tr = f'/{path}', f'/tr/{path}'
    here = en if lang == 'en' else tr
    cur = lambda l: ' aria-current="page"' if l == lang else ''
    links = ''.join(f'<a href="{u["base"]}{p}/">{u[p]}</a>' for p in ('privacy', 'terms', 'support'))
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{here}">
<link rel="alternate" hreflang="en" href="{SITE}{en}">
<link rel="alternate" hreflang="tr" href="{SITE}{tr}">
<link rel="alternate" hreflang="x-default" href="{SITE}{en}">
<link rel="icon" href="/img/icon-64.png" type="image/png">
<link rel="apple-touch-icon" href="/img/icon-180.png">
<link rel="stylesheet" href="/styles.css?v={ver('styles.css')}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F7F7F5">
</head>
<body>
<a class="skip" href="#main">{u['skip']}</a>
<header class="site-header"><div class="frame">
<a class="brand" href="{u['base']}">fixcraft</a>
<nav class="langs" aria-label="{u['lang']}"><a href="{en}" lang="en" hreflang="en" aria-label="English"{cur('en')}>EN</a><a href="{tr}" lang="tr" hreflang="tr" aria-label="Türkçe"{cur('tr')}>TR</a></nav>
</div></header>
<main id="main">
{main}
</main>
<footer class="site-footer"><div class="frame"><div>
<nav aria-label="{u['nav']}">{links}</nav>
<p>{u['foot']}, 2026</p>
</div></div></footer>
{script}</body>
</html>
'''


def home(lang):
    c = HOME[lang]
    rooms = ''
    for img, name, lessons in c['packs']:
        items = ''.join(f'<li{" class=" + chr(34) + "free" + chr(34) if i == 0 else ""}>{l}{c["free"] if i == 0 else ""}</li>' for i, l in enumerate(lessons))
        rooms += f'<li><img src="/img/{img}.webp" alt="" width="720" height="936" loading="lazy"><h3>{name}</h3><ul>{items}</ul></li>\n'
    main = f'''<section class="hero">
<div class="stage">
<img class="wall" src="/img/valve.webp" alt="" width="1152" height="2064" fetchpriority="high" draggable="false">
<img class="lever-shadow turn" src="/img/lever-shadow.webp" alt="" draggable="false">
<img class="lever turn" src="/img/lever.webp" alt="" draggable="false">
<svg class="hint" viewBox="0 0 768 1376" aria-hidden="true"><path d="M 284 922 A 250 250 0 0 1 144 759 M 128 785 L 144 759 L 169 777" stroke="#050506" stroke-opacity=".5" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
<div class="tap" aria-hidden="true"><div class="window"><img src="/img/tap.webp" alt=""><img class="splash" src="/img/tap-splash.webp" alt=""><img class="stream" src="/img/tap-stream.webp" alt=""></div>
<svg class="check" viewBox="0 0 28 28"><circle cx="14" cy="14" r="13" fill="#15803d" stroke="#fff" stroke-width="2"/><path d="M8.5 14.5l3.7 3.7 7.3-8" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
<div class="grip turn" role="slider" tabindex="0" aria-label="{c['grip']}" aria-valuemin="0" aria-valuemax="90" aria-valuenow="0" aria-valuetext="{c['open']}" data-open="{c['open']}" data-shut="{c['shut']}"></div>
</div>
<div class="frame"><div class="copy">
<h1>{c['h1']}</h1>
<p class="lead" data-status data-start="{c['start']}" data-done="{c['done']}" aria-live="polite">{c['start']}</p>
<p class="soon">{c['soon']}</p>
</div></div>
</section>
<section class="rooms"><div class="frame">
<h2>{c['rooms']}</h2>
<p class="intro">{c['intro']}</p>
<ul class="wall-row">
{rooms}</ul>
</div></section>
<section class="pay"><div class="frame"><div>
<div><h2>{c['free_h']}</h2><p>{c['free_p']}</p></div>
<div><h2>{c['pro_h']}</h2><p>{c['pro_p']}</p></div>
</div></div></section>'''
    return shell(lang, '', c['title'], c['desc'], main, f'<script src="/valve.js?v={ver("valve.js")}" defer></script>\n')


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(text)


for lang, base in (('en', ''), ('tr', 'tr/')):
    write(base + 'index.html', home(lang))
    for page, copy in TEXT.items():
        title, desc, date, body = copy[lang]
        stamp = f'<p class="date">{date}</p>' if date else ''
        write(f'{base}{page}/index.html', shell(lang, page + '/', f'{title}: Fixcraft', desc, f'<div class="frame"><article class="prose"><h1>{title}</h1>{stamp}{body}\n</article></div>'))

lost = shell('en', '', 'Page not found: Fixcraft', 'This page does not exist.', '<div class="frame"><article class="prose"><h1>Page not found</h1><p>The link may be old or mistyped. <a href="/">Go to the home page</a></p><p lang="tr">Bu adreste sayfa yok. <a href="/tr/">Ana sayfaya git</a></p></article></div>')
write('404.html', lost.replace(f'<link rel="canonical" href="{SITE}/">', '<meta name="robots" content="noindex">'))
write('CNAME', 'fixcraft.emrebastas.com\n')
write('.nojekyll', '')
