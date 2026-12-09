"""Siteyi üretir: index.html (TR), en/index.html (EN), 404.html, sitemap.xml.
Metni değiştirmek için STR / listeleri düzenleyip `python3 tools/build.py` çalıştır."""
import os
from html import escape as E

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://mdenizdemir.com"
EMAIL = "muratdenizdemir.dev@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/murat-deniz-demir-693181252"
FORM_URL = "https://form.mdenizdemir.com"
# Cloudflare Turnstile site anahtarı (herkese açık; gizli anahtar Worker'da).
TURNSTILE_SITEKEY = "0x4AAAAAAGnrKNwCe3pPqX3e"
TURNSTILE_JS = '\n<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>'
GITHUB = "https://github.com/DenizGoksu"

STR = {
 "tr": dict(
  html_lang="tr", path="/", other="/en/", title="Murat Deniz Demir · Full-stack ve iOS geliştirici",
  desc="Python ve FastAPI ile güvenli web platformları, Swift ile sade iPhone uygulamaları. Damper ve Netmetre'nin geliştiricisi.",
  skip="İçeriğe geç", navApps="Uygulamalar", navServices="Hizmetler", navProjects="Projeler", navAbout="Hakkımda", navContact="İletişim",
  themeLabel="Koyu ya da açık tema", langLabel="Dil",
  kicker="FULL-STACK VE IOS GELİŞTİRİCİ · İSTANBUL",
  h1="Merhaba, ben Deniz.\nWeb ve iPhone için yazılım geliştiriyorum.",
  lead="Web platformlarının arayüzünü HTML, CSS ve JavaScript ile, altyapısını Python ve FastAPI ile; iPhone uygulamalarını Swift ile geliştiriyorum. Siber güvenlik eğitimim sayesinde güvenliği sonradan eklemiyorum, baştan kuruyorum.",
  ctaContact="İletişime geçin", cvBtn="Özgeçmiş (PDF)", cv="/cv/Murat_Deniz_Demir_CV_TR.pdf", cvOther="English CV (PDF)", cvOtherUrl="/cv/Murat_Deniz_Demir_CV_EN.pdf", cvOtherLang="en",
  appsNote="App Store'da, ücretsiz", download="App Store'dan indir",
  servicesTitle="Sizin için geliştirebilirim",
  servicesLead="İşletmeniz ya da fikriniz için uygulama, web sitesi veya yönetim paneli mi lazım? Fikirden yayına kadar tek elden yapıyorum.",
  servicesCta="Projenizi anlatın",
  services=[("iPhone uygulaması", "Fikirden App Store'a: tasarım, geliştirme, TestFlight ve yayın süreci."),
            ("Web sitesi", "İşletmeniz ya da kendiniz için hızlı, mobil uyumlu tanıtım siteleri."),
            ("Web uygulaması ve API", "Rezervasyon sistemleri, yönetim panelleri ve FastAPI ile REST API'ler. Yayındaki bir rezervasyon platformunu tek başıma geliştirdim."),
            ("Güvenlik incelemesi", "Web uygulamanızın OWASP Top 10'a göre güvenlik kontrolü ve düzeltme önerileri.")],
  projectsTitle="GitHub projeleri", allProjects="Tüm projeler →",
  about1="Siber güvenlik eğitimi almış bir full-stack geliştiriciyim. Çekici, araç kiralama ve taksi hizmetleri sunan bir platformu tek geliştirici olarak sıfırdan geliştirip canlıda yönetiyorum.",
  about2="Boş zamanlarımda gerçek bir derdi çözen iPhone uygulamaları yapıyorum: Damper her gün gelen bahis SMS'lerinden bıkınca doğdu, Netmetre sınava hazırlananlar için.",
  tools="Kullandığım araçlar", expTitle="Deneyim", eduTitle="Eğitim", certTitle="Sertifikalar",
  exp=[("Full-Stack Developer", "Medjet Sağlık Hizmetleri", "Mayıs 2026 – Halen", "147 uç noktalı REST API, JWT ve rol bazlı yetkilendirme, iki adımlı doğrulama, WebSocket ile anlık bildirimler; platformun tek geliştiricisi."),
       ("Siber Güvenlik Stajyeri", "Nextray AI", "Temmuz – Ağustos 2024", "Suricata'da IDS/IPS kuralları yazdım; loglarda brute force ve yetkisiz erişim olaylarını analiz ettim."),
       ("Siber Güvenlik Stajyeri", "İstanbul Ticaret Üniversitesi Adli Bilişim Laboratuvarı", "Haziran – Temmuz 2023", "Android, iOS ve bilgisayar imajlarının alınması ve dijital kanıt analizi.")],
  edu=[("Web Tasarım ve Kodlama (Önlisans)", "İstanbul Üniversitesi", "2025 – 2027"),
       ("Siber Güvenlik (Önlisans)", "İstanbul Ticaret Üniversitesi", "2022 – 2024"),
       ("Web Geliştirme", "Handan Hayrettin Yelkikanat M.T.A.L.", "2018 – 2022")],
  certs=["Siber Olay Müdahale · BTK Akademi", "Sızma Testi · BTK Akademi", "Web Uygulama Güvenliği ve Sızma Testi · BTK Akademi",
         "Python ile Siber Güvenlik Uygulamaları · BTK Akademi", "Cyber Security Fundamentals · CyberExam"],
  contactTitle="Birlikte çalışalım", contactText="İş teklifi, freelance proje ya da uygulamalarım ve yazılımlarımla ilgili her şey: bir hata mı buldunuz, bir özellik mi istiyorsunuz, yoksa geliştirmeye katkı vermek mi istiyorsunuz? Yazın, hepsini okuyorum.",
  direct="Doğrudan ulaş", copy="Kopyala", copied="Kopyalandı ✓", fName="Adınız", fEmail="E-postanız", fMsg="Mesajınız", fMsgPh="İş teklifi, proje fikri, bir hata ya da öneri… Birkaç cümle yeterli.",
  fSend="Gönder", fSending="Gönderiliyor…", fOk="Mesajınız ulaştı, teşekkürler! En kısa sürede dönüş yapacağım.", fErr="Mesaj gönderilemedi. Biraz sonra tekrar deneyin ya da doğrudan e-posta gönderin.",
  fCaptcha="Güvenlik doğrulaması tamamlanmadı. Kutunun yüklenmesini bekleyip tekrar deneyin.", fFields="Lütfen adınızı, geçerli bir e-posta adresinizi ve en az 10 karakterlik bir mesaj yazın.",
  notFound="Sayfa bulunamadı", notFoundText="Aradığınız sayfa taşınmış ya da hiç olmamış olabilir.", home="Ana sayfaya dön",
 ),
 "en": dict(
  html_lang="en", path="/en/", other="/", title="Murat Deniz Demir · Full-stack and iOS developer",
  desc="Secure web platforms with Python and FastAPI, simple iPhone apps with Swift. Maker of Damper and Netmetre.",
  skip="Skip to content", navApps="Apps", navServices="Services", navProjects="Projects", navAbout="About", navContact="Contact",
  themeLabel="Dark or light theme", langLabel="Language",
  kicker="Full-stack and iOS developer · Istanbul",
  h1="Hi, I'm Deniz.\nI build software for the web and iPhone.",
  lead="I build web front ends with HTML, CSS and JavaScript, backends with Python and FastAPI, and iPhone apps with Swift. Thanks to my cybersecurity background, I don't bolt security on later; I build it in from the start.",
  ctaContact="Get in touch", cvBtn="Résumé (PDF)", cv="/cv/Murat_Deniz_Demir_CV_EN.pdf", cvOther="Türkçe özgeçmiş (PDF)", cvOtherUrl="/cv/Murat_Deniz_Demir_CV_TR.pdf", cvOtherLang="tr",
  appsNote="On the App Store, free", download="Download on the App Store",
  servicesTitle="I can build it for you",
  servicesLead="Need an app, a website or an admin panel for your business or idea? I take it from idea to launch, end to end.",
  servicesCta="Tell me about your project",
  services=[("iPhone apps", "From idea to the App Store: design, development, TestFlight and release."),
            ("Websites", "Fast, mobile-friendly sites for your business or for yourself."),
            ("Web apps and APIs", "Booking systems, admin panels and REST APIs built with FastAPI. I built a live booking platform on my own."),
            ("Security review", "A check of your web app against the OWASP Top 10, with fixes you can apply.")],
  projectsTitle="GitHub projects", allProjects="All projects →",
  about1="I'm a full-stack developer with a background in cybersecurity. I am the sole developer of a live booking platform for tow-truck, car rental and taxi services, built from scratch.",
  about2="In my spare time I build iPhone apps that solve real problems: Damper started when I got tired of daily betting spam, and Netmetre is for students preparing for exams.",
  tools="Tools I use", expTitle="Experience", eduTitle="Education", certTitle="Certifications",
  exp=[("Full-Stack Developer", "Medjet Sağlık Hizmetleri", "May 2026 – Present", "Sole developer of the platform: a 147-endpoint REST API, JWT and role-based access, two-factor login, real-time WebSocket notifications."),
       ("Cybersecurity Intern", "Nextray AI", "Jul – Aug 2024", "Wrote IDS/IPS rules in Suricata; analyzed brute-force and unauthorized-access events in logs."),
       ("Cybersecurity Intern", "Istanbul Ticaret University, Digital Forensics Lab", "Jun – Jul 2023", "Acquired Android, iOS and computer storage images and analyzed digital evidence.")],
  edu=[("Associate Degree, Web Design and Coding", "Istanbul University", "2025 – 2027"),
       ("Associate Degree, Cybersecurity", "Istanbul Ticaret University", "2022 – 2024"),
       ("High School Diploma, Web Development", "Vocational and Technical High School", "2018 – 2022")],
  certs=["Cyber Incident Response · BTK Akademi", "Penetration Testing · BTK Akademi", "Web Application Security and Penetration Testing · BTK Akademi",
         "Cybersecurity Applications with Python · BTK Akademi", "Cyber Security Fundamentals · CyberExam"],
  contactTitle="Let's work together", contactText="Job offers, freelance projects or anything about my apps and software: found a bug, want a feature, or want to help build it further? Write to me, I read every message.",
  direct="Reach me directly", copy="Copy", copied="Copied ✓", fName="Your name", fEmail="Your email", fMsg="Your message", fMsgPh="A job offer, a project idea, a bug or a suggestion… A few sentences is enough.",
  fSend="Send", fSending="Sending…", fOk="Your message arrived, thank you! I will get back to you soon.", fErr="The message could not be sent. Try again in a moment or email me directly.",
  fCaptcha="The security check did not finish. Wait for the box to load and try again.", fFields="Please enter your name, a valid email address and a message of at least 10 characters.",
  notFound="Page not found", notFoundText="The page you are looking for may have moved or never existed.", home="Back to the home page",
 ),
}

PROJECTS = [
 ("Beacon", "beacon", "Swift · macOS · MIT", "MacBook çentiği için ücretsiz, açık kaynak Dynamic Island.", "A free, open-source Dynamic Island for your MacBook's notch."),
 ("The Shield", "The_Shield", "Python · FastAPI · Tailwind CSS", "Parolaları 13 milyardan fazla sızdırılmış kayda karşı sorgulayan, kırılma süresini tahmin eden web uygulaması.", "Web app that checks passwords against 13+ billion breached records and estimates crack time."),
 ("Log Alert System", "Log_Alert_System", "Python · Splunk · SMTP", "Sistem loglarını anlık izler, brute force ve yetkisiz erişim denemelerinde e-posta uyarısı gönderir.", "Monitors system logs in real time and sends email alerts on brute-force and unauthorized access attempts."),
 ("Port Scanner", "Python_Port_Scanner", "Python · Docker", "Multi-threading ile açık portları bulan, banner grabbing ile servis sürümlerini tespit eden araç.", "Multi-threaded scanner that finds open ports and identifies service versions through banner grabbing."),
 ("URL Analyze", "URL-Analyze", "Python", "URL'lerdeki şüpheli kalıpları işaretleyen, IP, ülke ve ISP bilgisini sorgulayan komut satırı aracı.", "Command-line tool that flags suspicious URL patterns and looks up IP, country and ISP."),
 ("Crypto Tracker", "Crypto_Tracker", "C# · CoinGecko API", "BTC, ETH ve SOL fiyatlarını 10 saniyede bir güncelleyen asenkron terminal paneli.", "Async terminal dashboard that refreshes BTC, ETH and SOL prices every 10 seconds."),
]
TOOLS = ["Python", "FastAPI", "SQLAlchemy", "MySQL", "JavaScript", "Tailwind CSS", "Swift", "SwiftUI", "SwiftData · CloudKit",
         "Docker", "Linux", "GitHub Actions", "Suricata", "Splunk", "Burp Suite", "C#"]

DAMPER_ICON = '<svg width="64" height="64" viewBox="0 0 64 64" role="img" aria-label="Damper"><rect width="64" height="64" rx="15" fill="#FFB020"/><path d="M19 15h13a15 15 0 0 1 0 30h-6l-8 6v-6h1z" fill="none" stroke="#0B1424" stroke-width="4" stroke-linejoin="round"/><path d="M24 30h15" stroke="#0B1424" stroke-width="4" stroke-linecap="round"/></svg>'
NET_ICON = '<svg width="64" height="64" viewBox="0 0 64 64" role="img" aria-label="Netmetre"><rect width="64" height="64" rx="15" fill="#F4F5F9"/><rect x="10" y="26" width="44" height="12" rx="3" fill="#FFE066"/><g fill="none" stroke="#C9295F" stroke-width="3"><circle cx="18" cy="18" r="5"/><circle cx="32" cy="18" r="5"/><circle cx="46" cy="18" r="5"/><circle cx="18" cy="32" r="5"/><circle cx="46" cy="32" r="5"/><circle cx="18" cy="46" r="5"/><circle cx="32" cy="46" r="5"/><circle cx="46" cy="46" r="5"/></g><circle cx="32" cy="32" r="5" fill="#23252B"/></svg>'
# YENİ UYGULAMA EKLEMEK: bu listeye bir kayıt ekle (ikon + renkler + TR/EN metin), `python3 tools/build.py` çalıştır.
# Alt alan adı için: Cloudflare'de <ad> CNAME denizgoksu.github.io (proxy kapalı) + uygulama reposunda docs/CNAME.
# Renkler: kartın zemini, yazısı ve düğmesi. "var(--...)" değerleri açık/koyu temaya göre kendiliğinden değişir.
APPS = [
 dict(name="Damper", icon=DAMPER_ICON, store="https://apps.apple.com/tr/app/id6841896082", site="damper.mdenizdemir.com",
      colors=dict(bg="#0B1424", fg="#F2F4F8", text="#B8C0D0", list="#DCE1EA", border="var(--damperLine)", btn="#FFB020", btnFg="#0B1424", link="#FFB020"),
      tr=("Bahis ve dolandırıcılık SMS'lerini sessizce İstenmeyen'e taşır. Kargo ve banka mesajları yerinde kalır.",
          ["Telefonda çalışan akıllı filtre", "Saldırı modu: SMS bombardımanına karşı", "Reklamsız, veri toplamaz, açık kaynak"]),
      en=("Quietly moves betting and scam texts to Junk. Your delivery and bank messages stay where they are.",
          ["On-device smart filter", "Attack mode against SMS floods", "No ads, no data collection, open source"])),
 dict(name="Netmetre", icon=NET_ICON, store="https://apps.apple.com/tr/app/id6843988809", site="netmetre.mdenizdemir.com",
      colors=dict(bg="var(--card)", fg="var(--fg)", text="var(--muted)", list="var(--fg)", border="var(--cardLine)", btn="#C9295F", btnFg="#FFFFFF", link="var(--netLink)"),
      tr=("YKS, KPSS, LGS ve diğer sınavlar için geri sayım, deneme ve net takibi, pomodoro.",
          ["Ders ders net grafikleri", "Süreli soru çözme ve çalışma serisi", "iCloud yedeği, reklamsız, açık kaynak"]),
      en=("Countdown, mock exam and score tracking, and a study timer for YKS, KPSS, LGS and more.",
          ["Per-subject score charts", "Timed practice and study streaks", "iCloud backup, no ads, open source"])),
]



def form_html(s, lang):
    """İletişim formu; Turnstile anahtarı girilene kadar gösterilmez (o zamana kadar sadece doğrudan iletişim)."""
    if not TURNSTILE_SITEKEY:
        return ""
    return f"""<form class="form" id="form" action="{FORM_URL}" method="post" novalidate data-ok="{E(s['fOk'])}" data-err="{E(s['fErr'])}" data-captcha="{E(s['fCaptcha'])}" data-fields="{E(s['fFields'])}" data-sending="{E(s['fSending'])}">
<input type="hidden" name="lang" value="{lang}">
<div class="hp" aria-hidden="true"><label>Website <input name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="f2">
<label>{s['fName']}<input name="name" required maxlength="100" autocomplete="name"></label>
<label>{s['fEmail']}<input type="email" name="email" required maxlength="200" autocomplete="email"></label>
</div>
<label>{s['fMsg']}<textarea name="message" rows="5" required minlength="10" maxlength="5000" placeholder="{E(s['fMsgPh'])}"></textarea></label>
<div class="cf-turnstile" data-sitekey="{TURNSTILE_SITEKEY}" data-theme="dark" data-language="{lang}" data-size="flexible"></div>
<button type="submit" class="send">{s['fSend']}</button>
<p class="status" role="status" aria-live="polite"></p>
</form>"""

def app_card(a, lang, download):
    desc, items = a[lang]
    css = "; ".join(f"--a-{k}: {v}" for k, v in a["colors"].items())
    lis = "".join(f"<li>{E(x)}</li>" for x in items)
    sub = f'<a class="sub" href="https://{a["site"]}/">{a["site"]}</a>' if a.get("site") else ""
    return (f'<article class="app" style="{css}">{a["icon"]}\n<div><h3>{E(a["name"])}</h3><p style="margin-top:8px">{E(desc)}</p></div>\n'
            f'<ul>{lis}</ul>\n<div class="foot"><a class="get" href="{a["store"]}">{E(download)}</a>{sub}</div>\n</article>')

DL_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>'
SUN = '<svg class="sun" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
MOON = '<svg class="moon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>'
THEME_INIT = "<script>(function(){var t;try{t=localStorage.getItem('theme')}catch(e){}if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.dataset.theme=t})()</script>"


def head(s, path, title, desc, noindex=False):
    tr, en = SITE + "/", SITE + "/en/"
    return f"""<!doctype html>
<html lang="{s['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{SITE}{path}">'}
<link rel="alternate" hreflang="tr" href="{tr}">
<link rel="alternate" hreflang="en" href="{en}">
<link rel="alternate" hreflang="x-default" href="{tr}">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{E(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F7F7F5" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0F1012" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
{THEME_INIT}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">{TURNSTILE_JS if TURNSTILE_SITEKEY else ""}
</head>
<body>
"""


def topbar(s, lang, home):
    seg = f'<div class="seg" role="group" aria-label="{s["langLabel"]}"><a href="/" hreflang="tr" lang="tr" aria-current="{str(lang == "tr").lower()}" style="text-decoration:none">TR</a><a href="/en/" hreflang="en" lang="en" aria-current="{str(lang == "en").lower()}" style="text-decoration:none">EN</a></div>'
    p = "" if home else s["path"]
    return f"""<a class="skip" href="#main">{s['skip']}</a>
<div class="wrap">
<header class="top">
<a class="logo" href="{s['path']}">M. Deniz Demir</a>
<nav class="nav">
<a class="sec" href="{p}#uygulamalar">{s['navApps']}</a>
<a class="sec" href="{p}#hizmetler">{s['navServices']}</a>
<a class="sec" href="{p}#projeler">{s['navProjects']}</a>
<a class="sec" href="{p}#hakkimda">{s['navAbout']}</a>
<a class="sec" href="{p}#iletisim">{s['navContact']}</a>
{seg}
<button class="theme" id="theme" type="button" aria-label="{s['themeLabel']}">{MOON}{SUN}</button>
</nav>
</header>
"""


def page(lang):
    s = STR[lang]
    i = 1 if lang == "en" else 0
    li = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)
    out = [head(s, s["path"], s["title"], s["desc"]), topbar(s, lang, True), '<main id="main">']
    out.append(f"""<section class="hero">
<p class="kicker">{E(s['kicker'])}</p>
<h1>{E(s['h1']).replace(chr(10), '<br>')}</h1>
<p class="lead">{E(s['lead'])}</p>
<div class="btns">
<a class="btn primary" href="#iletisim">{s['ctaContact']}</a>
<a class="btn" href="{s['cv']}">{DL_ICON}{s['cvBtn']}</a>
<a class="note" href="{s['cvOtherUrl']}" hreflang="{s['cvOtherLang']}" lang="{s['cvOtherLang']}" style="align-self:center;margin-left:4px">{s['cvOther']}</a>
</div>
</section>

<section class="block" id="uygulamalar">
<div class="head"><h2>{s['navApps']}</h2><span class="note">{E(s['appsNote'])}</span></div>
<div class="grid g-apps">
{"".join(app_card(a, lang, s["download"]) for a in APPS)}
</div>
</section>

<section class="block" id="hizmetler">
<div class="head" style="flex-direction:column;align-items:flex-start;gap:0"><h2>{E(s['servicesTitle'])}</h2><p class="services-lead">{E(s['servicesLead'])}</p></div>
<div class="grid g-4">""")
    for n, (t, d) in enumerate(s["services"], 1):
        out.append(f'<div class="card"><span class="n">0{n}</span><span class="t">{E(t)}</span><span class="d">{E(d)}</span></div>')
    out.append(f"""</div>
<div class="row"><a class="btn primary" href="#iletisim">{E(s['servicesCta'])}</a></div>
</section>

<section class="block" id="projeler">
<div class="head"><h2>{s['projectsTitle']}</h2><a class="note" href="{GITHUB}?tab=repositories">{s['allProjects']}</a></div>
<div class="grid g-3">""")
    for name, repo, tech, tr, en in PROJECTS:
        out.append(f'<a class="card" href="{GITHUB}/{repo}"><span class="t">{E(name)}</span><span class="d">{E(en if lang == "en" else tr)}</span><span class="m">{E(tech)}</span></a>')
    out.append(f"""</div>
</section>

<section class="about" id="hakkimda">
<div class="col">
<h2>{s['navAbout']}</h2>
<p>{E(s['about1'])}</p>
<p>{E(s['about2'])}</p>
<div class="row"><a class="btn" href="{s['cv']}">{DL_ICON}{s['cvBtn']}</a><a class="note" href="{s['cvOtherUrl']}" hreflang="{s['cvOtherLang']}" lang="{s['cvOtherLang']}">{s['cvOther']}</a></div>
<div><h3 class="label">{s['tools']}</h3><div class="tags">{''.join(f'<span>{E(t)}</span>' for t in TOOLS)}</div></div>
</div>
<div class="col" style="gap:32px">
<div><h3 class="label">{s['expTitle']}</h3>""")
    for r, o, dt, x in s["exp"]:
        out.append(f'<div class="item"><div class="top2"><span class="r">{E(r)}</span><span class="dt">{E(dt)}</span></div><span class="o">{E(o)}</span><span class="x">{E(x)}</span></div>')
    out.append(f'</div><div><h3 class="label">{s["eduTitle"]}</h3>')
    for nm, sc, dt in s["edu"]:
        out.append(f'<div class="item"><div class="top2"><span class="r" style="font-size:16px">{E(nm)}</span><span class="dt">{E(dt)}</span></div><span class="x">{E(sc)}</span></div>')
    out.append(f"""</div><div><h3 class="label">{s['certTitle']}</h3><ul class="certs">{li(s['certs'])}</ul></div>
</div>
</section>

<section class="cta" id="iletisim">
<div class="txt"><h2>{E(s['contactTitle'])}</h2><p>{E(s['contactText'])}</p>
<div class="direct"><span class="dl">{s['direct']}</span>
<div class="mailrow"><span class="addr">{EMAIL}</span><button type="button" class="copy" data-copy="{EMAIL}" data-done="{E(s['copied'])}">{s['copy']}</button></div>
<div class="two"><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a></div>
</div>
</div>
{form_html(s, lang)}
</section>
</main>
<footer><span>© 2026 Murat Deniz Demir</span><span>mdenizdemir.com</span></footer>
</div>
<script src="/assets/site.js" defer></script>
</body>
</html>
""")
    return "".join(out)


def not_found():
    s = STR["tr"]
    return head(s, "/404.html", "404 · Murat Deniz Demir", s["notFoundText"], noindex=True) + topbar(s, "tr", False) + f"""<main id="main"><section class="hero">
<p class="kicker">404</p><h1>{s['notFound']}</h1><p class="lead">{s['notFoundText']}<br><span lang="en">{STR['en']['notFoundText']}</span></p>
<div class="btns"><a class="btn primary" href="/">{s['home']}</a><a class="btn" href="/en/">{STR['en']['home']}</a></div>
</section></main></div><script src="/assets/site.js" defer></script></body></html>
"""


def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(text)
    print("yazıldı", rel)


write("index.html", page("tr"))
write("en/index.html", page("en"))
write("404.html", not_found())
write("sitemap.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>{SITE}/</loc></url>
<url><loc>{SITE}/en/</loc></url>
</urlset>
""")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
