"""Run: python3 build.py   Writes every page of the site from the copy below (EN at /, TR at /tr/)."""
import hashlib, html, os, re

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
        soon='Coming soon on the App Store',
        grip='Shutoff valve lever', open='Open, water running', shut='Closed, water off',
        rooms='Twenty repairs in five rooms',
        intro='Find the part, pick the tool and turn it with your finger. If you pick the wrong one, you see what would go wrong. Every room ends with an exam.',
        free_h='Five lessons are free',
        free_p='The first lesson in every room is yours to keep,|with no account and no ads. You can also try the opening steps of every Pro lesson.',
        pro_h='Pro is a single payment',
        pro_p='It opens all 20 lessons, the 5 exams|and the full emergency library. There is no subscription, and future updates are included.',
        packs=[
            ('plumbing', '#e6e4e1', 'Plumbing', ['Stop the water in 10 seconds', 'Clear a clogged sink without chemicals', 'Silence a dripping faucet', 'Stop a toilet that keeps running']),
            ('furniture', '#eff1ee', 'Furniture', ['Straighten a crooked door with one screw', 'Free a stuck drawer,|firm up its handle', 'Save a stripped screw hole with toothpicks', 'Quiet a squeaky door']),
            ('electrical-us', '#d6d1c7', 'Electrical safety', ['Breaker tripped?|Check in the right order', 'Catch a hot outlet before it burns', 'Get a stuck bulb out safely', 'Never overload a power strip']),
            ('walls', '#e2dcd8', 'Walls and tools', ['Turn any screw without stripping it', 'Drill without hitting a wire', 'Hang a shelf that stays up', 'Lay a clean bead around the bathtub']),
            ('bicycle', '#e7e7e5', 'Bicycle', ['Patch a flat and ride on', 'Stop brakes from rubbing', 'Tune gears that click', 'Refit a dropped chain in 20 seconds']),
        ],
        free_tag='Free',
        hinge_h='Straighten the door yourself',
        hinge_start='The left door sags. Turn the screw a quarter turn clockwise and watch the door.',
        hinge_done='Level again. All it took was one screw and a quarter turn.',
        hinge_grip='Hinge adjustment screw', hinge_open='Door sagging', hinge_shut='Door level',
        hinge_after='In the app you also find the right hinge|and pick the right screwdriver.',
        save_h='Keep the call-out fee',
        save_p='Which of these would you do yourself? Pick them and watch the jar fill with what a visit would have cost.',
        save_total='stays in your pocket', lira=False,
        save_note='Rough estimates from the app. Real prices depend on where you live and the job.',
        save_pro='Fixcraft Pro costs less than a single home repair visit.',
        picks=[('Dripping faucet', 110, 1), ('Clogged sink', 95, 0), ('Running toilet', 90, 0), ('Bathtub silicone', 95, 0), ('Squeaky door', 75, 0), ('Shelf on the wall', 70, 0), ('Crooked cabinet door', 60, 0), ('Flat bike tire', 35, 0)],
        lang_h='Learn in your own language',
        lang_p='Lessons, safety warnings and exams are complete in all eight. Tap one to see it.',
        lang_on='en',
    ),
    'tr': dict(
        title='Fixcraft: tamiri dokunarak öğren',
        desc='Ev ve bisiklet tamirini dokunarak öğreten iPhone uygulaması. 20 ders, 5 sınav, her bölümün ilk dersi ücretsiz.',
        h1='Tamiri dokunarak öğren',
        start='Turuncu kolu çevir, suyu kes. Derslerin hepsi böyle.',
        done='Su kesildi. İlk tamir hamleni yaptın.',
        soon='Yakında App Store’da',
        grip='Ara vananın kolu', open='Açık, su akıyor', shut='Kapalı, su kesik',
        rooms='Beş bölümde yirmi tamir',
        intro='Parçayı bul, aleti seç, parmağınla çevir. Yanlışı seçersen neyin ters gideceğini görürsün. Her bölüm bir sınavla biter.',
        free_h='Beş ders ücretsiz',
        free_p='Her bölümün ilk dersi hep senin:|hesap açmak yok, reklam yok. Pro derslerin ilk adımlarını da deneyebilirsin.',
        pro_h='Pro için bir kez ödersin',
        pro_p='20 dersin tamamı, 5 sınav|ve bütün acil durum rehberleri açılır. Abonelik yoktur, gelecek güncellemeler de dahildir.',
        packs=[
            ('plumbing', '#e6e4e1', 'Su tesisatı', ['Suyu 10 saniyede kes', 'Tıkanan lavaboyu kimyasalsız aç', 'Damlayan musluğu sustur', 'Durmadan akan klozeti durdur']),
            ('furniture', '#eff1ee', 'Mobilya', ['Yamuk kapağı tek vidayla düzelt', 'Takılan çekmeceyi kaydır,|kulbu sık', 'Boşa dönen vidayı kürdanla kurtar', 'Gıcırdayan kapıyı sustur']),
            ('electrical-eu', '#eaecec', 'Elektrik güvenliği', ['Sigorta attı:|önce neye bakmalı?', 'Isınan prizi yanmadan fark et', 'Sıkışan ampulü güvenle çıkar', 'Çoklu prize ne takılmaz, öğren']),
            ('walls', '#e2dcd8', 'Duvar ve aletler', ['Vidayı yalama etmeden sök', 'Kabloya değmeden duvarı del', 'Rafı bir daha düşmeyecek gibi as', 'Küvete usta işi silikon çek']),
            ('bicycle', '#e7e7e5', 'Bisiklet', ['Patlak lastiği yamala,|yola devam et', 'Sürten freni ayarla', 'Şıkırdayan vitesi düzelt', 'Atan zinciri 20 saniyede tak']),
        ],
        free_tag='Ücretsiz',
        hinge_h='Yamuk kapağı kendin düzelt',
        hinge_start='Soldaki kapak sarkmış. Vidayı saat yönünde çeyrek tur çevir, kapağı izle.',
        hinge_done='Kapak düzeldi. Tek vida, çeyrek tur yetti.',
        hinge_grip='Menteşe ayar vidası', hinge_open='Kapak sarkık', hinge_shut='Kapak düz',
        hinge_after='Uygulamada doğru menteşeyi de sen bulur,|doğru tornavidayı da sen seçersin.',
        save_h='Usta parası cebinde kalsın',
        save_p='Hangilerini kendin yapardın? Seç, ustaya vereceğin para kavanozda biriksin.',
        save_total='cebinde kaldı', lira=True,
        save_note='Uygulamadaki yaklaşık tutarlar. Gerçek fiyat bulunduğun yere ve işe göre değişir.',
        save_pro='Fixcraft Pro, tek bir usta ziyaretinden daha uygun.',
        picks=[('Damlayan musluk', 110, 1, 2750), ('Tıkanan lavabo', 95, 0, 2500), ('Akan klozet', 90, 0, 2250), ('Küvet silikonu', 95, 0, 2375), ('Gıcırdayan kapı', 75, 0, 1875), ('Duvara raf', 70, 0, 1750), ('Yamuk dolap kapağı', 60, 0, 2000), ('Patlak bisiklet lastiği', 35, 0, 300)],
        lang_h='Kendi dilinde öğren',
        lang_p='Dersler, güvenlik uyarıları ve sınavlar sekiz dilde de eksiksiz. Birine dokun, gör.',
        lang_on='tr',
    ),
}

TEXT = {
    'privacy': {
        'en': ('Privacy policy', 'What Fixcraft stores on your iPhone and what Apple and RevenueCat process when you buy Pro.', 'Last updated: 18 December 2026', f'''
<p class="summary">Fixcraft has no accounts, no ads and no tracking. What you do in the app stays on your iPhone. Nothing leaves it unless you buy or restore Pro, share a skill card or email us.</p>
<h2>What stays on your iPhone</h2>
<ul>
<li>Your progress: finished lessons and exams, badges, savings, ticked tools and quests.</li>
<li>Your choices: language, wiring standard and reminders.</li>
</ul>
<p>We do not receive any of this. Deleting the app deletes it from your iPhone. If you use iCloud or computer backups, Apple may include app data in your own backup.</p>
<h2>Reminders</h2>
<p>If you turn on a maintenance reminder, the app asks for permission to send notifications. Your iPhone schedules them itself; nothing is sent to a server. You can take the permission back at any time in your iPhone’s Settings, under Notifications.</p>
<h2>Sharing a skill card</h2>
<p>The card is made on your iPhone. It goes only where you choose to send it.</p>
<h2>Buying Pro</h2>
<p>Apple handles the payment. We never see your name, card or Apple Account details. To confirm and restore purchases, and to see overall sales numbers, we use RevenueCat. It receives a random ID, the purchase record and basic technical details such as the app version, device type and country. None of this is used for advertising or tracking.</p>
<p>RevenueCat processes this data for us and must protect it at least as well as this policy describes. It may do so outside your country, including in the United States. The record is kept for as long as it is needed to restore your purchase or the law requires it. To have it deleted, email us; restoring Pro may then stop working. See <a href="https://www.revenuecat.com/privacy">RevenueCat’s privacy policy</a> and <a href="https://www.apple.com/legal/privacy/">Apple’s privacy policy</a>.</p>
<h2>Writing to us</h2>
<p>If you email us, we use your address and message only to answer you and to consider your idea. We delete them when they are no longer needed, or sooner if you ask.</p>
<h2>Children</h2>
<p>Fixcraft does not knowingly collect personal information from children.</p>
<h2>This website</h2>
<p>This site sets no cookies and has no analytics. It is hosted on GitHub Pages, which may keep server logs such as IP addresses for security.</p>
<h2>Your rights and contact</h2>
<p>Emre Baştaş, an independent developer in Türkiye, is responsible for this data (the data controller). Write to {MAIL}.</p>
<p>We use purchase data to deliver what you bought, and overall sales numbers because we have a legitimate interest in knowing how the app is doing. You can ask what we hold about you, ask us to correct, delete or restrict it, or object to its use. You can also complain to the data protection authority in your country.</p>
<p>If this policy changes, the new version and its date appear on this page.</p>'''),
        'tr': ('Gizlilik politikası', 'Fixcraft iPhone’unda neleri saklar, Pro alırken Apple ve RevenueCat neleri işler.', 'Son güncelleme: 18 Aralık 2026', f'''
<p class="summary">Fixcraft’ta hesap, reklam ve takip yok. Uygulamada yaptıkların iPhone’unda kalır. Pro almadıkça ya da geri yüklemedikçe, kart paylaşmadıkça veya bize yazmadıkça dışarı hiçbir şey çıkmaz.</p>
<h2>iPhone’unda kalanlar</h2>
<ul>
<li>İlerlemen: bitirdiğin dersler ve sınavlar, rozetler, birikim, işaretlediğin aletler ve görevler.</li>
<li>Seçimlerin: dil, elektrik standardı ve hatırlatıcılar.</li>
</ul>
<p>Bunların hiçbiri bize ulaşmaz. Uygulamayı silersen iPhone’undan da silinir. iCloud ya da bilgisayar yedeği kullanıyorsan Apple, uygulama verisini kendi yedeğine ekleyebilir.</p>
<h2>Hatırlatıcılar</h2>
<p>Bir bakım hatırlatıcısını açarsan uygulama bildirim izni ister. Bildirimi iPhone’un kendisi kurar, sunucuya bir şey gönderilmez. İzni istediğin zaman iPhone’un Ayarlar uygulamasında, Bildirimler’den geri alabilirsin.</p>
<h2>Beceri kartını paylaşmak</h2>
<p>Kart iPhone’unda hazırlanır. Yalnız senin seçtiğin yere gider.</p>
<h2>Pro satın almak</h2>
<p>Ödemeyi Apple alır. Adını, kartını ve Apple hesabı bilgilerini görmeyiz. Satın almayı doğrulamak, geri yüklemek ve toplam satış sayılarını görmek için RevenueCat kullanırız. RevenueCat’e rastgele bir kimlik, satın alma kaydı ve uygulama sürümü, cihaz türü, ülke gibi temel teknik bilgiler gider. Bunların hiçbiri reklam ya da takip için kullanılmaz.</p>
<p>RevenueCat bu verileri bizim adımıza işler ve en az bu metinde anlatılan düzeyde korumak zorundadır. Veriler ABD dahil başka ülkelerde işlenebilir. Kayıt, satın almanı geri yüklemek için gerektiği ya da yasa istediği sürece saklanır. Silinmesini istersen bize yaz; o zaman Pro’yu geri yükleme çalışmayabilir. Ayrıntılar: <a href="https://www.revenuecat.com/privacy">RevenueCat gizlilik politikası</a>, <a href="https://www.apple.com/legal/privacy/">Apple gizlilik politikası</a>.</p>
<h2>Bize yazmak</h2>
<p>E-posta gönderirsen adresini ve mesajını yalnız sana cevap vermek ve fikrini değerlendirmek için kullanırız. Gerek kalmayınca, istersen daha önce sileriz.</p>
<h2>Çocuklar</h2>
<p>Fixcraft çocuklardan bilerek kişisel bilgi toplamaz.</p>
<h2>Bu site</h2>
<p>Sitede çerez ve ziyaretçi ölçümü yok. Site GitHub Pages’te barındırılır. GitHub, güvenlik için IP adresi gibi sunucu kayıtları tutabilir.</p>
<h2>Hakların ve iletişim</h2>
<p>Bu verilerden Türkiye’deki bağımsız geliştirici Emre Baştaş sorumludur (veri sorumlusu). Adres: {MAIL}.</p>
<p>Satın alma verilerini aldığın ürünü sana sunmak için, toplam satış sayılarını ise uygulamanın durumunu görmekteki meşru menfaatimiz için kullanırız. Hakkında ne tuttuğumuzu sorabilir, düzeltilmesini, silinmesini ya da sınırlanmasını isteyebilir, kullanılmasına itiraz edebilirsin. KVKK’nın 11. maddesindeki hakların saklıdır. Kişisel Verileri Koruma Kurumu’na ya da ülkendeki veri koruma kurumuna şikâyette de bulunabilirsin.</p>
<p>Bu metin değişirse yeni hâli ve tarihi bu sayfada yer alır.</p>'''),
    },
    'terms': {
        'en': ('Terms of use', 'The terms for using Fixcraft, buying Pro and doing repairs safely.', 'Last updated: 18 December 2026', f'''
<p class="summary">Pro is a single payment. Fixcraft teaches common repairs, but you decide whether a job is safe for you to do.</p>
<h2>The license</h2>
<p>Your use of the app is covered by <a href="{EULA}">Apple’s standard license agreement</a>. The points below add to it.</p>
<h2>Repair safely</h2>
<ul>
<li>Lessons are general information. Your home, your parts and your local rules may differ.</li>
<li>Before electrical work, switch off the breaker and test that the power is off. Before plumbing work, shut off the water.</li>
<li>In some places the law allows only licensed professionals to do certain work. Follow your local rules.</li>
<li>After working on bicycle brakes, first stand beside the bike, squeeze the levers and push it to check that they hold. Then test them slowly, away from traffic.</li>
<li>If you are unsure, or there is a water leak you cannot stop, leave the job and call a professional.</li>
<li>If you notice a gas smell, smoke, burning or sparks, do not touch switches or use a flame. Get out and call your local emergency number from a safe place.</li>
</ul>
<p>An exam or badge in the app is not a professional qualification.</p>
<h2>Fixcraft Pro</h2>
<p>Pro is a one-time purchase through the App Store, not a subscription. The price is shown before you buy. It opens all current lessons and exams, the full emergency library and future updates.</p>
<p>You can restore your purchase with the same Apple Account, from Settings inside the app.</p>
<h2>Refunds</h2>
<p>Apple handles payments and decides on refunds. You can ask for one at <a href="{REFUND}">reportaproblem.apple.com</a>. Your legal rights as a consumer are not affected.</p>
<h2>Contact</h2>
<p>Fixcraft is developed by Emre Baştaş. Write to {MAIL}.</p>'''),
        'tr': ('Kullanım koşulları', 'Fixcraft’ı kullanma, Pro satın alma ve güvenli tamir koşulları.', 'Son güncelleme: 18 Aralık 2026', f'''
<p class="summary">Pro için bir kez ödersin. Fixcraft sık görülen tamirleri öğretir, bir işin senin için güvenli olup olmadığına sen karar verirsin.</p>
<h2>Lisans</h2>
<p>Uygulamayı kullanımın <a href="{EULA}">Apple’ın standart lisans sözleşmesine</a> (İngilizce) bağlıdır. Aşağıdakiler ona ektir.</p>
<h2>Güvenli tamir</h2>
<ul>
<li>Dersler genel bilgidir. Evin, parçaların ve bulunduğun yerin kuralları farklı olabilir.</li>
<li>Elektrik işinden önce sigortayı kapat ve elektriğin kesildiğini ölçerek doğrula. Su işinden önce suyu kes.</li>
<li>Bazı yerlerde yasa, belirli işleri yalnız yetkili ustaların yapmasına izin verir. Bulunduğun yerin kurallarına uy.</li>
<li>Bisikletin freniyle uğraştıktan sonra önce bisikletin yanında dur, kolları sık ve iterek frenin tuttuğunu gör. Sonra trafikten uzakta, yavaşça dene.</li>
<li>Emin değilsen ya da durduramadığın bir su sızıntısı varsa işi bırak, ustayı çağır.</li>
<li>Gaz kokusu, duman, yanık ya da kıvılcım fark edersen elektrik düğmelerine dokunma, ateş yakma. Dışarı çık ve güvenli bir yerden 112’yi, gaz için 187’yi ya da bulunduğun ülkenin acil numarasını ara.</li>
</ul>
<p>Uygulamadaki sınavlar ve rozetler mesleki yeterlilik belgesi değildir.</p>
<h2>Fixcraft Pro</h2>
<p>Pro, App Store’dan tek seferlik satın almadır, abonelik değildir. Fiyatı almadan önce görürsün. Şu anki bütün dersleri ve sınavları, bütün acil durum rehberlerini ve gelecek güncellemeleri açar.</p>
<p>Satın almanı aynı Apple hesabıyla, uygulamadaki Ayarlar bölümünden geri yükleyebilirsin.</p>
<h2>İade</h2>
<p>Ödemeyi Apple alır, iadeye de Apple karar verir. İade isteğini <a href="{REFUND}">reportaproblem.apple.com</a> adresinden yapabilirsin. Tüketici olarak yasal hakların saklıdır.</p>
<h2>İletişim</h2>
<p>Fixcraft’ı Emre Baştaş geliştiriyor. Adres: {MAIL}.</p>'''),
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


LANGS = [  # the app's own welcome screen in each language (src/i18n/locales)
    ('en', 'English', 'Learn repairs by doing them', 'Turn the orange lever to shut off the water. Every lesson works this way.'),
    ('tr', 'Türkçe', 'Tamiri dokunarak öğren', 'Turuncu kolu çevir, suyu kes. Derslerin hepsi böyle.'),
    ('es', 'Español', 'Aprende a reparar haciéndolo', 'Gira la palanca naranja y corta el agua. Así funcionan todas las lecciones.'),
    ('fr', 'Français', 'Apprenez à réparer en le faisant', 'Tournez le levier orange pour couper l’eau. Toutes les leçons marchent ainsi.'),
    ('de', 'Deutsch', 'Reparieren lernst du beim Machen', 'Dreh den orangen Hebel und stell das Wasser ab. So läuft jede Lektion.'),
    ('pt-BR', 'Português', 'Aprenda a consertar fazendo', 'Gire a alavanca laranja e feche a água. Todas as lições são assim.'),
    ('ja', '日本語', '触って覚える、家の修理', 'オレンジのレバーを回して水を止めよう。どのレッスンもこの操作です。'),
    ('ko', '한국어', '직접 해 보며 배우는 집수리', '주황색 손잡이를 돌려 물을 잠가 보세요. 모든 레슨이 이런 방식이에요.'),
]


def lines(text):
    """Each sentence in a box of its own, so a line ends with a sentence wherever it fits. play.js does the same.
    A | in the copy marks one more good place to break."""
    return ' '.join(f'<span class="line">{t}</span>' for t in re.split(r'(?<=[.!?。])\s*(?=\S)|\|', text))


def asset(name):
    return f'/img/{name}?v={ver("img/" + name)}'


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
    for img, wall, name, lessons in c['packs']:
        photo = img + '.webp'
        first, last = lessons[0].rsplit(' ', 1)  # the tag never goes to a line of its own
        free = f'{first} <span class="last">{last} <b>{c["free_tag"]}</b></span>'
        items = ''.join(f'<li>{lines(l) if "|" in l else l}</li>' for l in [free, *lessons[1:]])
        rooms += f'<li style="--wall:{wall}"><img src="{asset(photo)}" alt="" width="720" height="1080" loading="lazy"><div><h3>{name}</h3><ul>{items}</ul></div></li>\n'
    picks = ''.join(f'<li><label><input type="checkbox" value="{usd}"{f" data-lira={tl[0]}" if tl else ""}{" checked" if on else ""}><span>{name}</span></label></li>' for name, usd, on, *tl in c['picks'])
    tongues = ''.join(f'<li><button type="button" lang="{k}" aria-pressed="{"true" if k == c["lang_on"] else "false"}" data-title="{html.escape(a)}" data-text="{html.escape(b)}">{n}</button></li>' for k, n, a, b in LANGS)
    said = next(l for l in LANGS if l[0] == c['lang_on'])
    main = f'''<section class="hero">
<div class="stage">
<img class="wall" src="/img/valve.webp" alt="" width="1152" height="2064" fetchpriority="high" draggable="false">
<img class="lever-shadow turn" src="/img/lever-shadow.webp" alt="" draggable="false">
<img class="lever turn" src="/img/lever.webp" alt="" draggable="false">
<svg class="hint" viewBox="0 0 768 1376" aria-hidden="true"><defs><linearGradient id="trail" gradientUnits="userSpaceOnUse" x1="315" y1="913" x2="158" y2="726"><stop offset="0" stop-color="#cf5217" stop-opacity="0"/><stop offset=".7" stop-color="#cf5217"/></linearGradient></defs>
<g class="sweep"><path class="trail" pathLength="1" d="M 314.9 912.7 A 230 230 0 0 1 158.2 726" stroke="url(#trail)"/><path class="tip" d="M 590 676 L 616 702 L 642 676" stroke="#cf5217"/></g></svg>
<div class="ring" aria-hidden="true"></div>
<div class="tap" aria-hidden="true"><div class="window"><img src="/img/tap.webp" alt=""><img class="splash" src="/img/tap-splash.webp" alt=""><img class="stream" src="/img/tap-stream.webp" alt=""></div>
<svg class="check" viewBox="0 0 28 28"><circle cx="14" cy="14" r="13" fill="#15803d" stroke="#fff" stroke-width="2"/><path d="M8.5 14.5l3.7 3.7 7.3-8" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
<div class="grip turn" role="slider" tabindex="0" aria-label="{c['grip']}" aria-valuemin="0" aria-valuemax="90" aria-valuenow="0" aria-valuetext="{c['open']}" data-begin="{c['open']}" data-end="{c['shut']}"></div>
</div>
<div class="frame"><div class="copy">
<h1>{c['h1']}</h1>
<p class="lead" data-valve data-start="{c['start']}" data-done="{c['done']}" aria-live="polite">{lines(c['start'])}</p>
<p class="soon">{c['soon']}</p>
</div></div>
</section>
<section class="hinge"><div class="frame">
<div class="copy"><h2>{c['hinge_h']}</h2>
<p class="intro" data-hinge data-start="{c['hinge_start']}" data-done="{c['hinge_done']}" aria-live="polite">{lines(c['hinge_start'])}</p>
<p class="after">{lines(c['hinge_after'])}</p></div>
<div class="bench">
<div class="cabinet"><img src="{asset('cabinet.webp')}" alt="" width="960" height="960" loading="lazy"><img class="door" src="{asset('cabinet-door.webp')}" alt="" loading="lazy"></div>
<div class="lens" role="slider" tabindex="0" aria-label="{c['hinge_grip']}" aria-valuemin="0" aria-valuemax="90" aria-valuenow="0" aria-valuetext="{c['hinge_open']}" data-begin="{c['hinge_open']}" data-end="{c['hinge_shut']}"><img src="{asset('screw.webp')}" alt="" draggable="false"><img class="disc turn" src="{asset('screw-disc.webp')}" alt="" draggable="false">
<svg class="hint" viewBox="0 0 100 100" aria-hidden="true"><defs><linearGradient id="trail2" gradientUnits="userSpaceOnUse" x1="53.2" y1="19.2" x2="80.7" y2="45.7"><stop offset="0" stop-color="#cf5217" stop-opacity="0"/><stop offset=".7" stop-color="#cf5217"/></linearGradient></defs>
<g class="sweep"><path class="trail" pathLength="1" d="M 53.2 19.2 A 31 31 0 0 1 80.7 45.7" stroke="url(#trail2)"/><path class="tip" d="M 76.6 45.6 L 81 50 L 85.4 45.6" stroke="#cf5217"/></g></svg></div>
</div>
</div></section>
<section class="rooms"><div class="frame">
<h2>{c['rooms']}</h2>
<p class="intro">{lines(c['intro'])}</p>
<ul class="cards">
{rooms}</ul>
</div></section>
<section class="save"><div class="frame">
<div class="jar" aria-hidden="true"><img src="{asset('jar.webp')}" alt="" width="1116" height="1368"><div class="well"></div><img class="glass" src="{asset('jar-front.webp')}" alt=""><img class="lid" src="{asset('jar-lid.webp')}" alt=""></div>
<div class="copy"><h2>{c['save_h']}</h2>
<p class="intro">{lines(c['save_p'])}</p>
<ul class="picks">{picks}</ul>
<p class="sum" aria-live="polite"><strong data-total>{"₺2.750" if c['lira'] else "$110"}</strong> {c['save_total']}</p>
<p class="less">{lines(c['save_pro'])}</p>
<p class="note">{lines(c['save_note'])}</p></div>
</div></section>
<section class="speak"><div class="frame">
<h2>{c['lang_h']}</h2>
<p class="intro">{lines(c['lang_p'])}</p>
<ul class="tongues">{tongues}</ul>
<div class="says" lang="{said[0]}" aria-live="polite"><p>{said[2]}</p><p>{lines(said[3])}</p></div>
</div></section>
<section class="pay"><div class="frame"><div>
<div><h2>{c['free_h']}</h2><p>{lines(c['free_p'])}</p></div>
<div><h2>{c['pro_h']}</h2><p>{lines(c['pro_p'])}</p></div>
</div></div></section>'''
    return shell(lang, '', c['title'], c['desc'], main, f'<script src="/play.js?v={ver("play.js")}" defer></script>\n')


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
