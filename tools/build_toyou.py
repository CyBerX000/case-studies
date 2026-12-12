"""Builds toyou/index.html (EN) and toyou/ar/index.html (AR) from one template.
Run:  python3 tools/build_toyou.py
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://cyberx000.github.io/case-studies"
V = "7"

T = {
 "en": dict(
  dir="ltr", title="To You — UI Audit & Redesign Case Study | Hamda Alshamsi",
  desc="A UI audit and redesign of To You, a Saudi food and delivery app. Nine UI heuristics, before/after comparisons and the redesigned screens — a case study by Hamda Alshamsi.",
  og_t="To You — UI Audit & Redesign", og_d="Nine UI heuristics, before/after comparisons and a cleaner, food-first redesign. A case study by Hamda Alshamsi.",
  skip="Skip to content", back="← All case studies", jump="Before / after ↓",
  by="Made by Hamda Alshamsi", h1="UI Audit<br><span style=\"white-space:nowrap\">&amp; Redesign</span>",
  lead="A self-initiated audit of a Saudi delivery app: what gets in the way of ordering food, and how a calmer, food-first interface could fix it.",
  tags=["UI Audit", "Redesign", "Mobile · iOS"], tags_label="Project tags",
  about_h="About To You",
  about="To You is a Saudi delivery app that brings a wide range of restaurants, groceries and shops to your doorstep. It covers a lot — food, groceries, gifts, a wallet, a loyalty club — which is exactly why its interface has to work hard to stay simple.",
  statement="I decided to rethink the design of the To You app and audit its interface against core UI design principles.",
  meta=[("Category", "Food delivery 🍔"), ("My Role", "UI Auditor & Designer"), ("Tools", "Figma")],
  before_h="core screens", before_l="The original To You app, captured in March 2024 — the six screens on the main ordering path.",
  caps=["Onboarding", "Home", "Restaurant", "Cart", "Checkout", "More"],
  heur_h="UI audit heuristics", heur_l="I checked every screen against nine heuristics. For each one: what I found, and what the redesign does about it.",
  was="Found", now="Fix",
  heur=[
   ("Layout", "Home stacks three different grids (Order Now, ToYou with, Services) with no clear priority, and a floating cart bubble covers content.", "One promo banner, one category row and one list — the cart moves into the centre of the tab bar."),
   ("Alignment", "Labels, icons and floating buttons sit on different edges; the restaurant header text overlaps its photo.", "Every element snaps to the same side margin and a shared left edge."),
   ("Spacing", "Tiles are tightly packed and sections run into each other, so the screen feels crowded.", "Generous space between sections and the same inner padding in every card."),
   ("Consistency", "Filled, outlined and illustrated icons are mixed, and buttons come in three different shapes.", "One outlined icon set, one pill-shaped button style and one card radius everywhere."),
   ("Typography", "Many sizes and weights compete; grey captions are small and hard to read.", "A clear scale: bold titles, medium labels and regular body text in one family."),
   ("Colors", "The light-cyan “Place order” button looks disabled, and cyan, teal, navy and red badges all compete.", "Navy for primary actions, green for positive states, red only for alerts."),
   ("Visual Hierarchy", "The red “22 messages” badge draws more attention than the cart or the checkout button.", "One clear primary action per screen, with the total placed right next to it."),
   ("Imagery", "Small, inconsistent thumbnails; onboarding uses a busy street map.", "Large, appetizing food photography leads onboarding, product pages and cards."),
   ("Sizing", "Small tap targets — hearts, the quantity stepper and the “Edit options” link.", "Thumb-friendly buttons and steppers, and full-width Add / Checkout / Pay buttons."),
  ],
  cmp_h="before / after", cmp_l="Drag the handle on each screen to compare the original app with the redesign.",
  cmp_tag_b="Before", cmp_tag_a="After", cmp_aria="Drag to compare the original and redesigned screen",
  pairs=[
   ("Onboarding", "A map full of pins becomes one appetizing photo and a single clear button."),
   ("Home", "Three competing grids become one banner, one category row and a list of favourites."),
   ("Restaurant → Product", "The crowded header is replaced by a big photo, key facts and one Add button."),
   ("Cart → Basket", "Clear quantities and prices per item, with the total next to Checkout."),
   ("Checkout → Confirmation", "Address and payment in one bottom sheet; the Pay button is never disabled-looking."),
   ("More → My Account", "A long settings list becomes quick shortcuts plus grouped options."),
  ],
  red_h="Introducing the redesigned To You app", red_caps=["Onboarding", "Home", "Product", "Basket", "Order confirmation", "My account"],
  learn_h="what I learned",
  learn=[("Audit before you redesign", "Naming each problem against a heuristic made every change easy to explain — it was never “I just like it better”."),
         ("Less on home, more ordering", "Removing competing grids made the main path — find food, add, pay — obvious within seconds."),
         ("Next steps", "Test the redesign with real To You users, design the Arabic (RTL) version and extend the system to groceries and gifts.")],
  disclaimer="Note: this is a personal, self-initiated audit done for learning. It is not affiliated with, reviewed by or endorsed by To You.",
  thanks="thank you for your time", love="Made with love ❤️", credit="A UI audit & redesign by Hamda Alshamsi",
  all="All case studies", top="Back to top ↑", foot_label="Footer",
  logo_alt="To You logo", phone_alt="",
 ),
 "ar": dict(
  dir="rtl", title="تو يو — دراسة حالة لتدقيق الواجهة وإعادة التصميم | حمدة الشامسي",
  desc="تدقيق واجهة وإعادة تصميم لتطبيق تو يو السعودي للتوصيل. تسعة معايير لتصميم الواجهات، ومقارنات قبل وبعد، والشاشات بعد إعادة التصميم — دراسة حالة من حمدة الشامسي.",
  og_t="تو يو — تدقيق الواجهة وإعادة التصميم", og_d="تسعة معايير، ومقارنات قبل وبعد، وتصميم أبسط يضع الطعام أولاً. دراسة حالة من حمدة الشامسي.",
  skip="انتقل إلى المحتوى", back="→ جميع دراسات الحالة", jump="قبل / بعد ↓",
  by="من تصميم حمدة الشامسي", h1="تدقيق الواجهة<br>وإعادة التصميم",
  lead="تدقيق شخصي لتطبيق توصيل سعودي: ما الذي يعيق طلب الطعام، وكيف يمكن لواجهة أهدأ تضع الطعام أولاً أن تحلّ ذلك.",
  tags=["تدقيق واجهة", "إعادة تصميم", "جوال · <span class=\"ltr\">iOS</span>"], tags_label="وسوم المشروع",
  about_h="عن تو يو",
  about="تو يو تطبيق توصيل سعودي يوصل إليك تشكيلة واسعة من المطاعم والبقالات والمتاجر حتى باب البيت. يغطي أشياء كثيرة — طعام، بقالة، هدايا، محفظة، ونادي ولاء — ولهذا بالضبط تحتاج واجهته أن تجتهد لتبقى بسيطة.",
  statement="قررت أن أعيد التفكير في تصميم تطبيق تو يو، وأن أدقّق واجهته وفق المبادئ الأساسية لتصميم الواجهات.",
  meta=[("الفئة", "توصيل طعام 🍔"), ("دوري", "مدققة ومصممة واجهات"), ("الأدوات", "<span class=\"ltr\">Figma</span>")],
  before_h="الشاشات الأساسية", before_l="تطبيق تو يو الأصلي كما كان في مارس ٢٠٢٤ — الشاشات الست على مسار الطلب الأساسي.",
  caps=["الترحيب", "الرئيسية", "المطعم", "السلة", "الدفع", "المزيد"],
  heur_h="معايير التدقيق", heur_l="راجعت كل شاشة وفق تسعة معايير. لكل معيار: ما الذي وجدته، وكيف تعالجه إعادة التصميم.",
  was="المشكلة", now="الحل",
  heur=[
   ("التخطيط", "الرئيسية تكدّس ثلاث شبكات مختلفة (اطلب الآن، تو يو معك، الخدمات) بلا أولوية واضحة، وفقاعة السلة العائمة تغطي المحتوى.", "شريط عروض واحد، وصف فئات واحد، وقائمة واحدة — والسلة تنتقل إلى منتصف شريط التنقل."),
   ("المحاذاة", "العناوين والأيقونات والأزرار العائمة على حواف مختلفة، ونص رأس صفحة المطعم يتداخل مع صورته.", "كل العناصر تلتزم بهامش جانبي واحد وحافة مشتركة."),
   ("المسافات", "المربعات متلاصقة والأقسام متداخلة، فتبدو الشاشة مزدحمة.", "مسافات مريحة بين الأقسام، والحشو الداخلي نفسه في كل بطاقة."),
   ("الاتساق", "أيقونات مصمتة وأخرى مفرّغة وأخرى مرسومة، وأزرار بثلاثة أشكال مختلفة.", "مجموعة أيقونات مفرّغة واحدة، وشكل زر واحد على هيئة كبسولة، وزوايا بطاقات موحّدة."),
   ("الخطوط", "أحجام وأوزان كثيرة تتنافس، والنصوص الرمادية صغيرة وصعبة القراءة.", "تدرّج واضح: عناوين عريضة، وتسميات متوسطة، ونص عادي من عائلة خط واحدة."),
   ("الألوان", "زر «إتمام الطلب» بلونه السماوي الفاتح يبدو معطّلاً، والسماوي والفيروزي والكحلي وشارات الأحمر كلها تتنافس.", "الكحلي للأفعال الرئيسية، والأخضر للحالات الإيجابية، والأحمر للتنبيهات فقط."),
   ("التسلسل البصري", "شارة «٢٢ رسالة» الحمراء تلفت الانتباه أكثر من السلة وزر الدفع.", "فعل رئيسي واحد واضح في كل شاشة، والإجمالي بجانبه مباشرة."),
   ("الصور", "صور مصغّرة صغيرة وغير متناسقة، وشاشة الترحيب تستخدم خريطة شوارع مزدحمة.", "صور طعام كبيرة وشهية تقود الترحيب وصفحات المنتجات والبطاقات."),
   ("الأحجام", "مساحات ضغط صغيرة — القلوب، وأزرار الكمية، ورابط «تعديل الخيارات».", "أزرار تناسب الإبهام، وأزرار إضافة ودفع بعرض كامل."),
  ],
  cmp_h="قبل / بعد", cmp_l="اسحب المقبض على كل شاشة لتقارن التطبيق الأصلي بإعادة التصميم.",
  cmp_tag_b="قبل", cmp_tag_a="بعد", cmp_aria="اسحب للمقارنة بين الشاشة الأصلية والمعاد تصميمها",
  pairs=[
   ("الترحيب", "خريطة مليئة بالدبابيس تصبح صورة طعام شهية وزراً واحداً واضحاً."),
   ("الرئيسية", "ثلاث شبكات متنافسة تصبح شريط عروض واحداً وصف فئات وقائمة مفضلات."),
   ("المطعم ← المنتج", "رأس الصفحة المزدحم يتحول إلى صورة كبيرة ومعلومات أساسية وزر إضافة واحد."),
   ("السلة", "كميات وأسعار واضحة لكل منتج، والإجمالي بجانب زر الدفع."),
   ("الدفع ← التأكيد", "العنوان وطريقة الدفع في نافذة سفلية واحدة، وزر الدفع لا يبدو معطّلاً أبداً."),
   ("المزيد ← حسابي", "قائمة إعدادات طويلة تتحول إلى اختصارات سريعة وخيارات مجمّعة."),
  ],
  red_h="تو يو بعد إعادة التصميم", red_caps=["الترحيب", "الرئيسية", "المنتج", "السلة", "تأكيد الطلب", "حسابي"],
  learn_h="ماذا تعلّمت",
  learn=[("دقّق قبل أن تعيد التصميم", "ربط كل مشكلة بمعيار واضح جعل كل تغيير سهل الشرح — لم يكن الأمر يوماً «هذا أجمل في نظري»."),
         ("أقل في الرئيسية، أكثر في الطلب", "إزالة الشبكات المتنافسة جعلت المسار الأساسي — ابحث عن الطعام، أضف، ادفع — واضحاً خلال ثوانٍ."),
         ("الخطوات القادمة", "اختبار التصميم الجديد مع مستخدمين حقيقيين لتو يو، وتصميم النسخة العربية، وتوسيع النظام ليشمل البقالة والهدايا.")],
  disclaimer="ملاحظة: هذا تدقيق شخصي قمت به بمبادرة مني بهدف التعلّم، ولا يتبع لتطبيق تو يو ولم يراجعه أو يعتمده.",
  thanks="شكراً لوقتك", love="صُنع بحب ❤️", credit="تدقيق واجهة وإعادة تصميم من حمدة الشامسي",
  all="جميع دراسات الحالة", top="العودة للأعلى ↑", foot_label="روابط التذييل",
  logo_alt="شعار تو يو", phone_alt="",
 ),
}

def page(lang):
    t = T[lang]; ar = lang == "ar"
    up = "../../" if ar else "../"
    img = "../img/" if ar else "img/"
    url = f"{BASE}/toyou/ar/" if ar else f"{BASE}/toyou/"
    en_href, ar_href = ("../", "./") if ar else ("./", "ar/")
    a_en = ' class="is-active" aria-current="page"' if not ar else ""
    a_ar = ' class="is-active" aria-current="page"' if ar else ""
    toggle = (f'<nav class="lang-toggle" data-pos="{1 if ar else 0}" aria-label="Language / اللغة"><span class="lang-thumb" aria-hidden="true"></span>'
              f'<a href="{en_href}" lang="en" hreflang="en"{a_en}>EN</a><a href="{ar_href}" lang="ar" hreflang="ar"{a_ar}>عربي</a></nav>')
    num = (lambda i: "".join("٠١٢٣٤٥٦٧٨٩"[int(c)] for c in str(i).zfill(2))) if ar else (lambda i: str(i).zfill(2))
    d = lambda i: f' data-delay="{i % 3}"' if i % 3 else ""

    pills = "".join(f'<li class="pill{" pill--solid" if i == 0 else ""}">{x}</li>' for i, x in enumerate(t["tags"]))
    metas = "".join(f'<div class="card card--navy meta reveal"{d(i)}><dt class="k">{k}</dt><dd class="v" style="margin:0">{v}</dd></div>' for i, (k, v) in enumerate(t["meta"]))
    before = "".join(f'<figure class="reveal"{d(i)} style="margin:0"><div class="shot-img"><img src="{img}b{i+1}.webp" width="390" height="824" loading="lazy" alt="{escape(c)} — original"></div><figcaption class="cap">{c}</figcaption></figure>' for i, c in enumerate(t["caps"]))
    heur = "".join(f'''<article class="reveal"{d(i)}><span class="icon">{num(i+1)}</span><h3>{h}</h3>
          <p class="row was"><b>{t["was"]}</b>{w}</p><p class="row now"><b>{t["now"]}</b>{n}</p></article>''' for i, (h, w, n) in enumerate(t["heur"]))
    pairs = "".join(f'''
        <article class="pair reveal"{d(i)}>
          <div class="compare" style="--pos:50%">
            <img src="{img}b{i+1}.webp" alt="{escape(h)} — {t["cmp_tag_b"]}" loading="lazy">
            <img class="after" src="{img}a{i+1}.webp" alt="{escape(h)} — {t["cmp_tag_a"]}" loading="lazy">
            <span class="tag b">{t["cmp_tag_b"]}</span><span class="tag a">{t["cmp_tag_a"]}</span>
            <span class="handle" aria-hidden="true"></span>
            <input type="range" min="0" max="100" value="50" aria-label="{t["cmp_aria"]}: {escape(h)}">
          </div>
          <h3>{h}</h3><p>{p}</p>
        </article>''' for i, (h, p) in enumerate(t["pairs"]))
    after = "".join(f'<figure class="reveal"{d(i)}><img src="{img}a{i+1}.webp" width="390" height="842" loading="lazy" alt="{escape(c)}"><figcaption>{c}</figcaption></figure>' for i, c in enumerate(t["red_caps"]))
    learns = "".join(f'<article class="card card--navy reveal"{d(i)}><h3 class="h4">{h}</h3><p class="muted">{p}</p></article>' for i, (h, p) in enumerate(t["learn"]))
    fonts = ("family=Readex+Pro:wght@300;400;500;600;700&family=Montserrat:wght@500;600" if ar
             else "family=Montserrat:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Readex+Pro:wght@400;500")
    rtl_css = f'\n  <link rel="stylesheet" href="{up}assets/css/rtl.css?v={V}">' if ar else ""
    css_proj = "../toyou.css" if ar else "toyou.css"
    home_link = f"{up}ar/" if ar else up
    author = "حمدة الشامسي" if ar else "Hamda Alshamsi"

    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{t["dir"]}" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t["title"]}</title>
  <meta name="description" content="{escape(t["desc"])}">
  <meta name="author" content="{author}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="{BASE}/toyou/">
  <link rel="alternate" hreflang="ar" href="{BASE}/toyou/ar/">
  <link rel="alternate" hreflang="x-default" href="{BASE}/toyou/">
  <meta name="theme-color" content="#003463">
  <meta property="og:type" content="article">{'''
  <meta property="og:locale" content="ar_SA">''' if ar else ""}
  <meta property="og:title" content="{escape(t["og_t"])}">
  <meta property="og:description" content="{escape(t["og_d"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}/toyou/img/og.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23003463'/%3E%3Cpath d='M14 14l38 18-38 18 10-18z' fill='%235FD08A'/%3E%3C/svg%3E">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{up}assets/css/base.css?v={V}">
  <link rel="stylesheet" href="{css_proj}?v={V}">{rtl_css}
  <script type="application/ld+json">{{"@context":"https://schema.org","@type":"CreativeWork","name":"{t["og_t"]}","author":{{"@type":"Person","name":"{author}"}},"image":"{BASE}/toyou/img/og.jpg","inLanguage":"{lang}"}}</script>
</head>
<body>
<a class="skip-link" href="#main">{t["skip"]}</a>
<header class="topbar">
  <div class="wrap">
    <a class="back" href="{home_link}">{t["back"]}</a>
    <div class="topbar__end"><a href="#compare">{t["jump"]}</a>{toggle}</div>
  </div>
</header>

<main id="main">
  <section class="hero" aria-labelledby="title">
    <div class="hero__rings" aria-hidden="true"></div>
    <div class="wrap">
      <div class="hero__text">
        <p class="eyebrow">{t["by"]}</p>
        <img class="hero__logo" src="{img}logo.webp" width="741" height="344" alt="{t["logo_alt"]}" dir="ltr">
        <h1 id="title" class="h1">{t["h1"]}</h1>
        <p class="lead">{t["lead"]}</p>
        <ul class="pills" aria-label="{t["tags_label"]}">{pills}</ul>
      </div>
      <div class="hero__phones" aria-hidden="true">
        <img class="pa" src="{img}phoneA.webp" width="662" height="1077" alt="">
        <img class="pb" src="{img}phoneB.webp" width="593" height="999" alt="">
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="about">
    <div class="wrap stack">
      <article class="card card--navy about reveal">
        <div class="stack" style="gap:14px"><h2 id="about" class="h3">{t["about_h"]}</h2><p class="muted">{t["about"]}</p></div>
        <img src="{img}logo.webp" width="741" height="344" alt="" loading="lazy">
      </article>
      <article class="card card--navy reveal"><p class="statement">{t["statement"]}</p></article>
      <dl class="grid grid-3" style="margin:0">{metas}</dl>
    </div>
  </section>

  <section class="section" aria-labelledby="before">
    <div class="wrap stack">
      <h2 id="before" class="section-title reveal">{t["before_h"]} <span class="star" aria-hidden="true">*</span></h2>
      <p class="lead reveal">{t["before_l"]}</p>
      <div class="before-grid">{before}</div>
    </div>
  </section>

  <section class="section" aria-labelledby="heur">
    <div class="wrap stack">
      <h2 id="heur" class="section-title reveal">{t["heur_h"]} <span class="star" aria-hidden="true">*</span></h2>
      <p class="lead reveal">{t["heur_l"]}</p>
      <div class="heur">{heur}</div>
    </div>
  </section>

  <section class="band compare-wrap" id="compare" aria-labelledby="cmp">
    <div class="wrap stack">
      <h2 id="cmp" class="section-title reveal">{t["cmp_h"]} <span class="star" aria-hidden="true">*</span></h2>
      <p class="lead reveal">{t["cmp_l"]}</p>
      <div class="pairs">{pairs}
      </div>
    </div>
  </section>

  <section class="band redesign" aria-labelledby="red">
    <div class="wrap stack">
      <h2 id="red" class="h3 reveal" style="text-align:center;font-size:var(--fs-h3)">{t["red_h"]}</h2>
      <div class="after-grid">{after}</div>
    </div>
  </section>

  <section class="section" aria-labelledby="learned">
    <div class="wrap stack">
      <h2 id="learned" class="section-title reveal">{t["learn_h"]} <span class="star" aria-hidden="true">*</span></h2>
      <div class="grid grid-3 learn">{learns}</div>
      <p class="disclaimer reveal">{t["disclaimer"]}</p>
    </div>
  </section>
</main>

<footer class="band footer">
  <div class="wrap stack">
    <p class="section-title">{t["thanks"]}</p>
    <p class="h4">{t["love"]}</p>
    <hr>
    <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:16px;align-items:center">
      <small>{t["credit"]} · <span data-year>2026</span></small>
      <nav aria-label="{t["foot_label"]}"><a href="{home_link}">{t["all"]}</a><a href="#main">{t["top"]}</a></nav>
    </div>
  </div>
</footer>
<script src="{up}assets/js/main.js?v={V}" defer></script>
</body>
</html>
'''

if __name__ == "__main__":
    (ROOT / "toyou" / "ar").mkdir(parents=True, exist_ok=True)
    (ROOT / "toyou" / "index.html").write_text(page("en"), encoding="utf-8")
    (ROOT / "toyou" / "ar" / "index.html").write_text(page("ar"), encoding="utf-8")
    print("built toyou EN + AR")
