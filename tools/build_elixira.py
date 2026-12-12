"""Builds elixira/index.html (EN) and elixira/ar/index.html (AR) from one template.
Run:  python3 tools/build_elixira.py
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://cyberx000.github.io/case-studies"
PROTO = ("https://www.figma.com/proto/f6yiUgyclQ3a7x3BSUboQo/Hamda-Alshamsi_Week-3-Tasks---AFK-Bootcamp-17.0--Community-"
         "?node-id=2138-7704&page-id=1%3A22406&starting-point-node-id=2138%3A7704&scaling=scale-down-width&content-scaling=fixed&hide-ui=1")
EMBED = "https://www.figma.com/embed?embed_host=share&url=" + (
    PROTO.replace("%", "%25").replace(":", "%3A").replace("/", "%2F").replace("?", "%3F").replace("=", "%3D").replace("&", "%26"))
V = "7"
ARROW = '<svg class="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

T = {
 "en": dict(
  dir="ltr", title="Elixira — Wellness E-commerce App UI Case Study | Hamda Alshamsi",
  desc="Elixira is a calm, dark e-commerce app for superfood supplements, mushroom coffees and natural body care. A UI/UX case study by Hamda Alshamsi: persona, user flow, wireframes, hi-fi screens and an interactive prototype.",
  og_t="Elixira — Wellness E-commerce App UI Case Study", og_d="Superfoods, natural beauty care and handmade blends in one calm storefront. A UI/UX case study by Hamda Alshamsi.",
  skip="Skip to content", back="← All case studies", view="View prototype ↗",
  by="Made by Hamda Alshamsi", h1="Case study",
  lead="Superfoods, mushroom coffees, natural beauty care and handmade blends — gathered in one calm storefront that feels like a quiet apothecary.",
  tags=["E-commerce App", "UI Design", "Mobile · iOS"], tags_label="Project tags",
  banner_alt="The Elixira wordmark behind a phone showing the app’s home screen.",
  what_h="What is Elixira?",
  what="Elixira is a wellness e-commerce app for superfood supplements, mushroom coffees and teas, natural skin and body care, perfumes, incense and handmade blends. It is built around one idea: health is a daily ritual, not a quick fix. The app is designed for the whole family — men and women, from little ones to grandparents.",
  sum_h="project summary", ch_h="Challenge",
  ch="People who shop for natural wellness products jump between Instagram pages, WhatsApp sellers and generic marketplaces. Ingredients and origins are rarely explained, photos are inconsistent, and there is no single trusted place that feels as calm and honest as the products themselves.",
  so_h="Solution",
  so="Elixira gathers superfoods, beauty care and handmade blends in one calm, dark storefront: browse by category, read clear ingredient details and real reviews, choose a size, and check out on a single page with local payment options — then follow the order live until it arrives.",
  meta=[("Category", "E-commerce 🛍️"), ("My Role", "UI Designer"), ("Tools", "Figma")],
  proc_h="design process", proc=["Research", "Moodboard", "Persona", "User Flow", "Wireframes", "Hi-Fi & Prototype"],
  per_h="persona", per_alt="3D illustration of Faisal, a Gulf man in a white ghutra holding a small supplement jar.",
  per_name="Faisal Al-Mutairi", per_role="34 · Project Manager · Riyadh",
  per_quote="“I want natural products I can trust — and to know exactly what’s inside before I buy.”",
  per_bio="Faisal swapped his afternoon energy drink for mushroom coffee last year, and now he shops for the whole family: supplements for himself, gentle care for his kids and incense for home. He orders from his phone, usually late at night when the house is quiet.",
  goals_h="Goals", goals=["Find trusted natural products for the whole family in one place", "Understand ingredients and origins before buying", "Reorder favourites in a few taps", "Know exactly when his order will arrive"],
  pains_h="Pain Points", pains=["Scattered sellers on social media with no real reviews", "Vague labels and unclear ingredients", "Checkout spread across too many steps", "No tracking once he has paid"],
  flow_h="user flow", flow_l="The main path from first launch to a delivered order. Every screen in the hi-fi section below maps to a step here.",
  flow=["Onboarding", "Sign in", "Home · browse", "Product details", "Add to cart", "Checkout", "Order placed", "Track order"], flow_label="User flow steps",
  mood_h="mood-board", c_label="Color", c1="Coffee Brown", c2="Pastel Beige", c3="& Green", k_label="Keywords", kw="#Coffee #Superfood #Dietary",
  concept_label="Concept",
  concept="Elixira blends coffee brown for grounding trust, pastel beige for clarity and pastel green for renewal. The dark interface feels warm, intuitive and poetic — like a quiet apothecary that guides every visitor toward balance and vitality.",
  mood_alts=["Inspiration: dark wallet app with a wooden clock and copper accents.", "Inspiration: dark hotel app with warm interior photos.", "Inspiration: smart-home app with a glowing lamp.", "Inspiration: bright coffee shop app screens.", "Inspiration: dark coffee ordering app.", "Inspiration: gold and brown finance app."],
  swatches=[("Charcoal", "#2C2E32"), ("Peach", "#F7B87B"), ("Sage", "#9AC79F"), ("Blush → Sage", "Gradient")],
  type_w="Regular · Medium · Semibold · Bold", type_s="Find Your Daily Elixir",
  wf_h="wire-frames", wf_l="Low-fidelity layouts for the six key screens — used to test the order of content and the position of the main actions before adding color and imagery.",
  wf_alts=["Wireframe: splash", "Wireframe: onboarding", "Wireframe: sign in", "Wireframe: home", "Wireframe: product details", "Wireframe: cart"],
  hifi_h="hi-fi", hifi_l="The final screens, and the reasoning behind each design decision.",
  blocks=[
   ("01 — Onboarding", "Onboarding", "Four photo-led slides introduce the four worlds of the store — superfoods, beauty care, handmade remedies and the herb-lore community — before asking anything of the user.",
    ["Rich product photography fades into the charcoal so the text stays easy to read", "The gradient “Next” button is the only bright element on the screen", "A pill-shaped indicator shows how many slides are left"],
    "four", ["onb1", "onb2", "onb3", "onb4"], ["Onboarding: Nature’s Apothecary", "Onboarding: Elemental Beauty Care", "Onboarding: Handmade Remedies", "Onboarding: Herb Lore & Community"]),
   ("02 — Sign in", "Sign in", "A quiet, focused screen: two fields, one gradient button and three social shortcuts.",
    ["Dark inputs with soft contrast keep the calm mood", "“Remember me” and “Forgot password?” share one line", "Apple, Facebook and Google sign-in for a one-tap start"],
    "", ["signin"], ["Sign in screen"]),
   ("03 — Home", "Home", "“Find Your Daily Elixir” sets the tone: shopping here is a ritual, not a race. Everything starts from search or a category.",
    ["Category pills (SuperFood, Coffee & Tea, Beauty Care, HandMades) filter instantly", "A promo carousel highlights the first-purchase discount", "Product cards keep photo, name, price and quick add-to-cart together"],
    "", ["home"], ["Home screen: Find Your Daily Elixir"]),
   ("04 — Product details", "Product details", "Everything needed to decide, in the order people actually check it: photos, rating, price, ingredients, size and reviews.",
    ["The chosen size is highlighted in peach, so it is clear at a glance", "The old price is struck through next to the new one", "“Add To Cart” stays pinned to the bottom while scrolling"],
    "", ["detail"], ["Product details for a botanical shampoo"]),
   ("05 — Cart & checkout", "Cart & checkout", "From cart to confirmation in two screens. Checkout groups items, address, payment and summary into calm, collapsible cards.",
    ["Quantity steppers and a promo code field right in the cart", "Saved Home and Office addresses — one tap to choose", "Apple Pay, Visa and Mastercard; a friendly “A graceful click!” confirmation"],
    "three", ["cart", "checkout", "done"], ["My cart", "One-page checkout", "Order confirmation"]),
   ("06 — After the purchase", "Tracking & account", "The relationship continues after paying: live tracking, order history, favourites and a simple profile.",
    ["Live map with the rider’s contact and a clear delivery timeline", "Rating a delivered order earns points", "A favourites grid for quick reorders, and a dark-mode toggle in the profile"],
    "four", ["track", "history", "fav", "profile"], ["Order tracking", "Order history", "Favourites", "Profile"]),
  ],
  learn_h="what I learned",
  learn=[("Calm sells wellness", "Keeping the interface dark and quiet let the product photography do the talking — and made the store feel trustworthy instead of loud."),
         ("One page, fewer doubts", "Grouping address, payment and summary into cards cut the checkout steps without hiding any information."),
         ("Next steps", "Add an Arabic (RTL) version of the app, link each product to its herb-lore article, and test checkout with five shoppers.")],
  proto_h="prototype", try_h="Try it yourself",
  try_p="Tap through the full journey — from onboarding to tracking your order — in the interactive Figma prototype. It works on desktop and on your phone.",
  play="▶ Play prototype here", loaded="Prototype loaded ✓", full="Open full screen ↗", proto_alt="Elixira home screen", proto_title="Elixira interactive prototype",
  thanks="thank you for your time", love="Made with love ❤️", credit="A UI case study by Hamda Alshamsi",
  all="All case studies", top="Back to top ↑", foot_label="Footer",
 ),
 "ar": dict(
  dir="rtl", title="إلكسيرا — دراسة حالة لتطبيق متجر عافية | حمدة الشامسي",
  desc="إلكسيرا تطبيق متجر هادئ بواجهة داكنة للمكملات الغذائية الطبيعية وقهوة الفطر ومنتجات العناية الطبيعية. دراسة حالة في تصميم الواجهات من حمدة الشامسي: الشخصية، رحلة المستخدم، المخططات، التصميم النهائي ونموذج تفاعلي.",
  og_t="إلكسيرا — دراسة حالة لتطبيق متجر عافية", og_d="أغذية خارقة وعناية طبيعية وخلطات يدوية في متجر واحد هادئ. دراسة حالة من تصميم حمدة الشامسي.",
  skip="انتقل إلى المحتوى", back="→ جميع دراسات الحالة", view="جرّب النموذج ↗",
  by="من تصميم حمدة الشامسي", h1="دراسة حالة",
  lead="أغذية خارقة، قهوة الفطر، عناية طبيعية بالبشرة والجسم، وخلطات يدوية — في متجر واحد هادئ يشبه صيدلية أعشاب قديمة.",
  tags=["تطبيق متجر إلكتروني", "تصميم واجهات", "جوال · <span class=\"ltr\">iOS</span>"], tags_label="وسوم المشروع",
  banner_alt="كلمة Elixira بخط كبير خلف جوال يعرض الشاشة الرئيسية للتطبيق.",
  what_h="ما هو إلكسيرا؟",
  what="إلكسيرا تطبيق متجر للعافية يجمع المكملات الغذائية الطبيعية، وقهوة وشاي الفطر، ومنتجات العناية الطبيعية بالبشرة والجسم، والعطور والبخور والخلطات اليدوية. فكرته بسيطة: الصحة طقس يومي، لا حلّ سريع. والتطبيق مصمَّم للعائلة كلها — رجالاً ونساءً، من الصغار إلى الكبار.",
  sum_h="ملخص المشروع", ch_h="التحدي",
  ch="من يبحث عن منتجات العافية الطبيعية يتنقّل بين صفحات إنستقرام وبائعي واتساب والمتاجر العامة. نادراً ما تُشرح المكونات أو مصادرها، والصور غير متناسقة، ولا يوجد مكان واحد موثوق يشعر فيه المتسوّق بالهدوء والصدق الذي تَعِد به المنتجات نفسها.",
  so_h="الحل",
  so="يجمع إلكسيرا الأغذية الخارقة ومنتجات العناية والخلطات اليدوية في متجر واحد هادئ بواجهة داكنة: تصفّح حسب الفئة، واقرأ تفاصيل المكونات وآراء حقيقية، واختر الحجم، وأتمم الطلب في صفحة دفع واحدة بخيارات دفع محلية — ثم تابع طلبك مباشرة حتى يصل.",
  meta=[("الفئة", "متجر إلكتروني 🛍️"), ("دوري", "مصممة واجهات"), ("الأدوات", "<span class=\"ltr\">Figma</span>")],
  proc_h="مراحل التصميم", proc=["البحث", "لوحة الإلهام", "الشخصية", "رحلة المستخدم", "المخططات الأولية", "التصميم النهائي والنموذج"],
  per_h="الشخصية", per_alt="رسمة ثلاثية الأبعاد لفيصل، رجل خليجي بغترة بيضاء يحمل علبة مكمّل صغيرة.",
  per_name="فيصل المطيري", per_role="٣٤ عاماً · مدير مشاريع · الرياض",
  per_quote="«أبحث عن منتجات طبيعية أثق بها — وأريد أن أعرف بالضبط ما بداخلها قبل أن أشتري.»",
  per_bio="استبدل فيصل مشروب الطاقة في العصر بقهوة الفطر قبل سنة، وصار يتسوّق للعائلة كلها: مكملات له، ومنتجات عناية لطيفة لأطفاله، وبخور للبيت. يطلب من جواله، غالباً في آخر الليل حين يهدأ البيت.",
  goals_h="الأهداف", goals=["إيجاد منتجات طبيعية موثوقة للعائلة كلها في مكان واحد", "فهم المكونات ومصادرها قبل الشراء", "إعادة طلب المنتجات المفضلة بضغطات قليلة", "معرفة موعد وصول الطلب بالضبط"],
  pains_h="نقاط الألم", pains=["بائعون متفرقون على مواقع التواصل بلا تقييمات حقيقية", "ملصقات غامضة ومكونات غير واضحة", "خطوات دفع كثيرة ومتفرقة", "لا يوجد تتبع للطلب بعد الدفع"],
  flow_h="رحلة المستخدم", flow_l="المسار الأساسي من أول تشغيل حتى وصول الطلب. كل شاشة في قسم التصميم النهائي بالأسفل تقابل خطوة هنا.",
  flow=["شاشات الترحيب", "تسجيل الدخول", "الرئيسية · التصفّح", "تفاصيل المنتج", "الإضافة للسلة", "الدفع", "تأكيد الطلب", "تتبع الطلب"], flow_label="خطوات رحلة المستخدم",
  mood_h="لوحة الإلهام", c_label="الألوان", c1="بُنّي القهوة", c2="بيج هادئ", c3="وأخضر", k_label="كلمات مفتاحية", kw="#قهوة #أغذية_خارقة #تغذية",
  concept_label="الفكرة",
  concept="يمزج إلكسيرا بُنّي القهوة للثقة والثبات، والبيج الهادئ للوضوح، والأخضر الناعم للتجدّد. الواجهة الداكنة دافئة وسهلة وشاعرية — كأنها صيدلية أعشاب هادئة ترشد كل زائر نحو التوازن والحيوية.",
  mood_alts=["مصدر إلهام: تطبيق محفظة داكن بساعة خشبية ولمسات نحاسية.", "مصدر إلهام: تطبيق فنادق داكن بصور داخلية دافئة.", "مصدر إلهام: تطبيق منزل ذكي بمصباح مضيء.", "مصدر إلهام: شاشات تطبيق مقهى بألوان مشرقة.", "مصدر إلهام: تطبيق طلب قهوة داكن.", "مصدر إلهام: تطبيق مالي بألوان ذهبية وبنية."],
  swatches=[("فحمي", "#2C2E32"), ("خوخي", "#F7B87B"), ("مريمي", "#9AC79F"), ("وردي ← مريمي", "تدرّج")],
  type_w="عادي · متوسط · شبه عريض · عريض", type_s="Find Your Daily Elixir",
  wf_h="المخططات الأولية", wf_l="مخططات بسيطة للشاشات الست الأساسية، استخدمتها لاختبار ترتيب المحتوى ومكان الأزرار الرئيسية قبل إضافة الألوان والصور.",
  wf_alts=["مخطط: شاشة البداية", "مخطط: شاشة الترحيب", "مخطط: تسجيل الدخول", "مخطط: الرئيسية", "مخطط: تفاصيل المنتج", "مخطط: السلة"],
  hifi_h="التصميم النهائي", hifi_l="الشاشات النهائية، والسبب وراء كل قرار تصميمي.",
  blocks=[
   ("٠١ — شاشات الترحيب", "شاشات الترحيب", "أربع شاشات بصور غنية تعرّف بعوالم المتجر الأربعة — الأغذية الخارقة، العناية بالجمال، الخلطات اليدوية، ومجتمع حكايات الأعشاب — قبل أن تطلب أي شيء من المستخدم.",
    ["صور المنتجات تذوب في الخلفية الفحمية فتبقى النصوص سهلة القراءة", "زر «التالي» المتدرّج هو العنصر المضيء الوحيد في الشاشة", "مؤشر على شكل كبسولة يوضح عدد الشاشات المتبقية"],
    "four", ["onb1", "onb2", "onb3", "onb4"], ["شاشة ترحيب: صيدلية الطبيعة", "شاشة ترحيب: العناية بالجمال", "شاشة ترحيب: الخلطات اليدوية", "شاشة ترحيب: مجتمع الأعشاب"]),
   ("٠٢ — تسجيل الدخول", "تسجيل الدخول", "شاشة هادئة ومركّزة: خانتان، وزر متدرّج واحد، وثلاثة اختصارات للدخول عبر الحسابات الاجتماعية.",
    ["خانات داكنة بتباين ناعم تحافظ على هدوء الأجواء", "«تذكرني» و«نسيت كلمة المرور؟» في سطر واحد", "الدخول عبر <span class=\"ltr\">Apple</span> و<span class=\"ltr\">Facebook</span> و<span class=\"ltr\">Google</span> بضغطة واحدة"],
    "", ["signin"], ["شاشة تسجيل الدخول"]),
   ("٠٣ — الرئيسية", "الرئيسية", "عبارة <span class=\"ltr\">«Find Your Daily Elixir»</span> تحدد النبرة: التسوّق هنا طقس، لا سباق. كل شيء يبدأ من البحث أو من الفئات.",
    ["أزرار الفئات (أغذية خارقة، قهوة وشاي، عناية بالجمال، صناعة يدوية) تفلتر فوراً", "شريط عروض يُبرز خصم الطلب الأول", "بطاقات المنتجات تجمع الصورة والاسم والسعر وزر الإضافة للسلة"],
    "", ["home"], ["الشاشة الرئيسية"]),
   ("٠٤ — تفاصيل المنتج", "تفاصيل المنتج", "كل ما يحتاجه المتسوّق ليقرر، بالترتيب الذي يتحقق به فعلاً: الصور، التقييم، السعر، المكونات، الحجم، والآراء.",
    ["الحجم المختار مميَّز باللون الخوخي فيتضح بنظرة", "السعر القديم مشطوب بجانب السعر الجديد", "زر «أضف للسلة» ثابت أسفل الشاشة أثناء التصفّح"],
    "", ["detail"], ["تفاصيل منتج شامبو نباتي"]),
   ("٠٥ — السلة والدفع", "السلة والدفع", "من السلة إلى التأكيد في شاشتين. صفحة الدفع تجمع المنتجات والعنوان وطريقة الدفع والملخص في بطاقات هادئة قابلة للطي.",
    ["أزرار الكمية وخانة كود الخصم داخل السلة مباشرة", "عنوانا «البيت» و«المكتب» محفوظان — الاختيار بضغطة", "<span class=\"ltr\">Apple Pay</span> وفيزا وماستركارد، ورسالة تأكيد لطيفة <span class=\"ltr\">«A graceful click!»</span>"],
    "three", ["cart", "checkout", "done"], ["السلة", "صفحة الدفع", "تأكيد الطلب"]),
   ("٠٦ — ما بعد الشراء", "التتبع والحساب", "العلاقة تستمر بعد الدفع: تتبع مباشر، وسجل الطلبات، والمفضلة، وملف شخصي بسيط.",
    ["خريطة مباشرة مع بيانات المندوب وخط زمني واضح للتوصيل", "تقييم الطلبات المستلمة يمنح نقاطاً", "شبكة المفضلة لإعادة الطلب بسرعة، ووضع داكن في الملف الشخصي"],
    "four", ["track", "history", "fav", "profile"], ["تتبع الطلب", "سجل الطلبات", "المفضلة", "الملف الشخصي"]),
  ],
  learn_h="ماذا تعلّمت",
  learn=[("الهدوء يبيع العافية", "إبقاء الواجهة داكنة وهادئة ترك صور المنتجات تتحدث عن نفسها، وجعل المتجر يبدو موثوقاً لا صاخباً."),
         ("صفحة واحدة، شكوك أقل", "تجميع العنوان والدفع والملخص في بطاقات قلّل خطوات الدفع دون إخفاء أي معلومة."),
         ("الخطوات القادمة", "إضافة نسخة عربية للتطبيق نفسه، وربط كل منتج بمقالة عن أصل أعشابه، واختبار صفحة الدفع مع خمسة متسوّقين.")],
  proto_h="النموذج التفاعلي", try_h="جرّبه بنفسك",
  try_p="تنقّل في الرحلة كاملة — من شاشات الترحيب حتى تتبع طلبك — داخل نموذج <span class=\"ltr\">Figma</span> التفاعلي. يعمل على الكمبيوتر وعلى جوالك.",
  play="▶ شغّل النموذج هنا", loaded="تم تشغيل النموذج ✓", full="افتحه بملء الشاشة ↗", proto_alt="الشاشة الرئيسية لتطبيق إلكسيرا", proto_title="نموذج إلكسيرا التفاعلي",
  thanks="شكراً لوقتك", love="صُنع بحب ❤️", credit="دراسة حالة في تصميم الواجهات من حمدة الشامسي",
  all="جميع دراسات الحالة", top="العودة للأعلى ↑", foot_label="روابط التذييل",
 ),
}

def page(lang):
    t = T[lang]; ar = lang == "ar"
    up = "../../" if ar else "../"          # to site root
    img = "../img/" if ar else "img/"
    url = f"{BASE}/elixira/ar/" if ar else f"{BASE}/elixira/"
    en_href, ar_href = ("../", "./") if ar else ("./", "ar/")
    def toggle():
        a_en = ' class="is-active" aria-current="page"' if not ar else ""
        a_ar = ' class="is-active" aria-current="page"' if ar else ""
        return (f'<nav class="lang-toggle" data-pos="{1 if ar else 0}" aria-label="Language / اللغة"><span class="lang-thumb" aria-hidden="true"></span>'
                f'<a href="{en_href}" lang="en" hreflang="en"{a_en}>EN</a><a href="{ar_href}" lang="ar" hreflang="ar"{a_ar}>عربي</a></nav>')
    num = (lambda i: "٠١٢٣٤٥٦٧٨٩"[i]) if ar else (lambda i: str(i))
    li = lambda items: "".join(f"<li>{x}</li>" for x in items)
    d = lambda i: f' data-delay="{i % 3}"' if i % 3 else ""

    flow = []
    for i, s in enumerate(t["flow"]):
        end = " chip--end" if i in (0, len(t["flow"]) - 1) else ""
        flow.append(f'<li><span class="chip{end}"><b>{num(i+1)}</b>{s}</span></li>')
        if i < len(t["flow"]) - 1:
            flow.append(f'<li aria-hidden="true">{ARROW}</li>')

    blocks = []
    for i, (lab, h, p, bul, cls, ims, alts) in enumerate(t["blocks"]):
        rev = " shot--rev" if i % 2 else ""
        if cls == "four": rev = " shot--wide"
        alt = " shot--alt" if i % 2 else ""
        figs = "".join(f'<figure class="screen" style="margin:0"><img src="{img}{n}.webp" width="390" height="844" loading="lazy" alt="{escape(a)}"></figure>' for n, a in zip(ims, alts))
        blocks.append(f'''
        <article class="shot{rev}{alt} reveal">
          <div class="shot__text">
            <p class="shot__label">{lab}</p>
            <h3 class="h3">{h}</h3>
            <p>{p}</p>
            <ul class="bullets">{li(bul)}</ul>
          </div>
          <div class="shot__screens {cls}" data-journey-point>{figs}</div>
        </article>''')

    mood_cls = ["a", "b", "c", "d", "e", "f"]
    mood = "".join(f'<img class="{c}" src="{img}mood{i+1}.webp" loading="lazy" alt="{escape(a)}">' for i, (c, a) in enumerate(zip(mood_cls, t["mood_alts"])))
    sw_bg = ["#2C2E32", "#F7B87B", "#9AC79F", "linear-gradient(135deg,#E6A88A,#9AC79F)"]
    sw_fg = ["#fff", "#1b1c1f", "#1b1c1f", "#1b1c1f"]
    swatches = "".join(f'<div class="swatch" style="background:{b};color:{f}"><b>{n}</b><span class="ltr">{h}</span></div>' for (n, h), b, f in zip(t["swatches"], sw_bg, sw_fg))
    wfs = "".join(f'<img class="reveal"{d(i)} src="{img}wf{i+1}.webp" width="366" height="792" loading="lazy" alt="{escape(a)}">' for i, a in enumerate(t["wf_alts"]))
    procs = "".join(f'<li class="card step reveal"{d(i)}><span class="n">{num(0)}{num(i+1)}</span><span class="t">{s}</span></li>' for i, s in enumerate(t["proc"]))
    metas = "".join(f'<div class="card meta reveal"{d(i)}><dt class="k">{k}</dt><dd class="v" style="margin:0">{v}</dd></div>' for i, (k, v) in enumerate(t["meta"]))
    learns = "".join(f'<article class="card reveal"{d(i)}><h3 class="h4">{h}</h3><p class="muted">{p}</p></article>' for i, (h, p) in enumerate(t["learn"]))
    pills = "".join(f'<li class="pill{" pill--solid" if i == 0 else ""}">{x}</li>' for i, x in enumerate(t["tags"]))
    fonts = ("family=Readex+Pro:wght@300;400;500;600;700&family=Poppins:wght@500;600;700&family=Montserrat:wght@500;600"
             if ar else "family=Poppins:wght@400;500;600;700&family=Montserrat:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Readex+Pro:wght@400;500")
    rtl_css = f'\n  <link rel="stylesheet" href="{up}assets/css/rtl.css?v={V}">' if ar else ""
    css_proj = "../elixira.css" if ar else "elixira.css"
    home_link = f"{up}ar/" if ar else up

    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{t["dir"]}" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t["title"]}</title>
  <meta name="description" content="{escape(t["desc"])}">
  <meta name="author" content="{"حمدة الشامسي" if ar else "Hamda Alshamsi"}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="{BASE}/elixira/">
  <link rel="alternate" hreflang="ar" href="{BASE}/elixira/ar/">
  <link rel="alternate" hreflang="x-default" href="{BASE}/elixira/">
  <meta name="theme-color" content="#2c2e32">
  <meta property="og:type" content="article">{'''
  <meta property="og:locale" content="ar_SA">''' if ar else ""}
  <meta property="og:title" content="{escape(t["og_t"])}">
  <meta property="og:description" content="{escape(t["og_d"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}/elixira/img/og.jpg">
  <meta property="og:image:width" content="1560">
  <meta property="og:image:height" content="832">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='0' y2='1'%3E%3Cstop offset='0' stop-color='%23E6A88A'/%3E%3Cstop offset='1' stop-color='%239AC79F'/%3E%3C/linearGradient%3E%3C/defs%3E%3Cpath d='M8 34a24 22 0 0 1 48 0z' fill='url(%23g)'/%3E%3Crect x='22' y='34' width='20' height='20' rx='6' fill='url(%23g)'/%3E%3C/svg%3E">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{up}assets/css/base.css?v={V}">
  <link rel="stylesheet" href="{css_proj}?v={V}">{rtl_css}
  <link rel="preload" as="image" href="{img}home.webp">
  <script type="application/ld+json">{{"@context":"https://schema.org","@type":"CreativeWork","name":"{t["og_t"]}","author":{{"@type":"Person","name":"{"حمدة الشامسي" if ar else "Hamda Alshamsi"}"}},"image":"{BASE}/elixira/img/og.jpg","inLanguage":"{lang}"}}</script>
</head>
<body>
<a class="skip-link" href="#main">{t["skip"]}</a>

<header class="topbar">
  <div class="wrap">
    <a class="back" href="{home_link}">{t["back"]}</a>
    <div class="topbar__end"><a href="#prototype">{t["view"]}</a>{toggle()}</div>
  </div>
</header>

<main id="main">
  <section class="hero" aria-labelledby="title">
    <div class="wrap">
      <div class="hero__text">
        <p class="eyebrow">{t["by"]}</p>
        <img class="hero__logo" src="{img}logo.webp" width="926" height="362" alt="Elixira" dir="ltr">
        <h1 id="title" class="h1">{t["h1"]}</h1>
        <p class="lead">{t["lead"]}</p>
        <ul class="pills" aria-label="{t["tags_label"]}">{pills}</ul>
      </div>
      <div class="hero__phones" aria-hidden="true">
        <div class="phone"><img src="{img}detail.webp" width="390" height="1340" alt=""></div>
        <div class="phone"><img src="{img}home.webp" width="390" height="1332" alt=""></div>
      </div>
    </div>
  </section>

  <section class="section" aria-label="Brand">
    <div class="wrap">
      <picture class="banner reveal">
        <source media="(max-width: 600px)" srcset="{img}banner-sm.webp" width="700" height="518">
        <img src="{img}banner.webp" width="1560" height="832" loading="lazy" alt="{escape(t["banner_alt"])}">
      </picture>
    </div>
  </section>

  <section class="section" aria-labelledby="what">
    <div class="wrap">
      <article class="card reveal">
        <h2 id="what" class="h3">{t["what_h"]}</h2>
        <p class="muted">{t["what"]}</p>
      </article>
    </div>
  </section>

  <section class="section" aria-labelledby="summary">
    <div class="wrap">
      <div class="glass stack">
        <h2 id="summary" class="section-title reveal">{t["sum_h"]} <span class="star" aria-hidden="true">*</span></h2>
        <div class="grid grid-2">
          <article class="card reveal"><h3 class="h3">{t["ch_h"]}</h3><p class="muted">{t["ch"]}</p></article>
          <article class="card solution reveal" data-delay="1"><h3 class="h3">{t["so_h"]}</h3><p>{t["so"]}</p></article>
        </div>
        <dl class="grid grid-3" style="margin:0">{metas}</dl>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="process">
    <div class="wrap">
      <div class="glass stack">
        <h2 id="process" class="section-title reveal">{t["proc_h"]} <span class="star" aria-hidden="true">*</span></h2>
        <ol class="grid grid-6" style="padding:0;list-style:none;margin:0">{procs}</ol>
      </div>
    </div>
  </section>

  <section class="band persona-band" aria-labelledby="persona">
    <div class="wrap stack">
      <h2 id="persona" class="section-title reveal">{t["per_h"]} <span class="star" aria-hidden="true">*</span></h2>
      <article class="card persona-card reveal">
        <div class="persona-head">
          <img src="{img}persona.webp" width="240" height="240" loading="lazy" alt="{escape(t["per_alt"])}">
          <div><h3 class="h3">{t["per_name"]}</h3><p class="role">{t["per_role"]}</p></div>
        </div>
        <p class="quote">{t["per_quote"]}</p>
        <p class="muted">{t["per_bio"]}</p>
      </article>
      <div class="grid grid-2">
        <article class="card goal-card reveal"><h3 class="h4">{t["goals_h"]}</h3><ul class="bullets">{li(t["goals"])}</ul></article>
        <article class="card goal-card pain reveal" data-delay="1"><h3 class="h4">{t["pains_h"]}</h3><ul class="bullets">{li(t["pains"])}</ul></article>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="flow">
    <div class="wrap stack">
      <h2 id="flow" class="section-title reveal">{t["flow_h"]} <span class="star" aria-hidden="true">*</span></h2>
      <p class="lead reveal">{t["flow_l"]}</p>
      <ol class="flow reveal" aria-label="{t["flow_label"]}">{"".join(flow)}</ol>
    </div>
  </section>

  <section class="band light" aria-labelledby="mood">
    <div class="wrap stack">
      <h2 id="mood" class="section-title reveal">{t["mood_h"]} <span class="star" aria-hidden="true">*</span></h2>
      <div class="concept reveal">
        <div>
          <p class="label">{t["c_label"]}</p>
          <p class="colors"><span class="c1">{t["c1"]}</span> + <span class="c2">{t["c2"]}</span> <span class="c3">{t["c3"]}</span></p>
          <p class="label" style="margin-top:18px">{t["k_label"]}</p>
          <p class="tags">{t["kw"]}</p>
        </div>
        <div><p class="label">{t["concept_label"]}</p><p>{t["concept"]}</p></div>
      </div>
      <div class="mood-grid reveal">{mood}</div>
      <div class="swatches reveal">{swatches}</div>
      <div class="card type-card reveal">
        <span class="aa grad-text" aria-hidden="true">Aa</span>
        <div class="stack" style="gap:8px">
          <p class="name ltr">Poppins</p>
          <p class="muted">{t["type_w"]}</p>
          <p class="sample ltr">{t["type_s"]}</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="wire">
    <div class="wrap stack">
      <h2 id="wire" class="section-title reveal">{t["wf_h"]} <span class="star" aria-hidden="true">*</span></h2>
      <p class="lead reveal">{t["wf_l"]}</p>
      <div class="grid grid-6 wf">{wfs}</div>
    </div>
  </section>

  <section class="band hifi" aria-labelledby="hifi">
    <div class="wrap stack">
      <h2 id="hifi" class="section-title reveal">{t["hifi_h"]} <span class="star" aria-hidden="true">*</span></h2>
      <p class="lead reveal">{t["hifi_l"]}</p>
      <div class="journey-wrap" data-journey>{"".join(blocks)}
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="learned">
    <div class="wrap stack">
      <h2 id="learned" class="section-title reveal">{t["learn_h"]} <span class="star" aria-hidden="true">*</span></h2>
      <div class="grid grid-3 learn">{learns}</div>
    </div>
  </section>

  <section class="section" id="prototype" aria-labelledby="proto">
    <div class="wrap stack">
      <h2 id="proto" class="section-title reveal">{t["proto_h"]} <span class="star" aria-hidden="true">*</span></h2>
      <div class="proto reveal">
        <div class="proto-stage" id="proto-stage" data-title="{t["proto_title"]}" data-src="{escape(EMBED)}">
          <div class="phone"><img src="{img}home.webp" width="390" height="1332" loading="lazy" alt="{t["proto_alt"]}"></div>
        </div>
        <div class="proto__text">
          <h3 class="h3">{t["try_h"]}</h3>
          <p class="muted">{t["try_p"]}</p>
          <div class="proto__btns">
            <button class="btn" type="button" data-embed="proto-stage" data-loaded="{t["loaded"]}">{t["play"]}</button>
            <a class="btn btn--ghost" href="{escape(PROTO)}" target="_blank" rel="noopener">{t["full"]}</a>
          </div>
        </div>
      </div>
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
    (ROOT / "elixira").mkdir(exist_ok=True)
    (ROOT / "elixira" / "ar").mkdir(exist_ok=True)
    (ROOT / "elixira" / "index.html").write_text(page("en"), encoding="utf-8")
    (ROOT / "elixira" / "ar" / "index.html").write_text(page("ar"), encoding="utf-8")
    print("built elixira EN + AR")
