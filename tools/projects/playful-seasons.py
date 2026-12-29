"""Playful Seasons case study — EN + AR pages from one template. Built by tools/build.py.
The playable page itself lives in /seasons (also hosted on Vercel) and is embedded here with ?embed."""
from html import escape
from kit import Page

SLUG = "playful-seasons"
LIVE = "https://hamda-seasons.vercel.app/"
ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='16' fill='%23f8cfd8'/%3E%3Cpath d='M0 22Q10 14 18 19T32 17A16 16 0 0 1 0 22' fill='%2386b873'/%3E%3C/svg%3E"
CL = '<span class="ltr">Claude</span>'

T = {
 "en": dict(
  dir="ltr", title="Playful Seasons — Interactive Web Experience Case Study | Hamda Alshamsi",
  desc="Playful Seasons is an interactive web experience: four seasons you can touch and hear. A short case study by Hamda Alshamsi on motion, sound and designing in collaboration with Claude.",
  og_t="Playful Seasons — Interactive Web Experience", og_d="Four seasons you can touch and hear. A case study by Hamda Alshamsi on motion, sound and working with AI.",
  skip="Skip to content", back="← All case studies", view="Play it ↓",
  by="Case study by Hamda Alshamsi", h1="Playful Seasons",
  lead="Grass that bends, water that splashes, leaves that scatter and snow that rolls into a ball. Four seasons you can touch and hear, designed in collaboration with Claude.",
  tags=["Interactive Web", "Motion & Sound", "Human + AI"], tags_label="Project tags",
  banner_alt="The four seasons side by side: a spring garden, a summer pool, autumn leaves and winter snow, each sitting on top of a box.",
  what_h="The idea",
  ch_h="The problem", ch="Many websites look good but feel still. I wanted to add interaction that gives visitors a small moment of joy, without covering the content or getting in the way of buttons.",
  so_h="The solution", so="A thin layer of life on top of any element on the page. Each season behaves in its own way, answers the mouse or the finger, and has its own sounds with separate volume controls.",
  meta=[("Type", "Interactive web experience"), ("My role", "Concept, direction & experience design"), ("Built with", "Claude · JavaScript · Canvas · Web Audio")],
  evo_h="how it grew", evo_l="The project started with one question about snow and grew one request at a time.",
  evo=[
   ("The spark", "I noticed snow gathering on the message box in the Claude app, and it moved when I played with it. I wanted something like it for the websites I design, so I asked what it was called and how to build it.", "soft", "First piling snow: soft and shaded, with a snowball rolling on a box."),
   ("A paper-cut style", "I shared reference images to guide the look. The snow became matte and grainy, as if cut from paper, and the snowballs became slightly uneven so you can see them roll.", "paper", "The same snow in a flat paper-cut style with a grainy, uneven snowball."),
   ("Four seasons", "I asked for the same playfulness in the other seasons, then brought all four together in one place: a garden, a pool, a pile of leaves and the snow.", "banner", "The four seasons side by side."),
   ("Sound", "I asked for background sound in every season and for sounds on touch. Every sound is generated in the browser, with no audio files.", "sound", "Sound waves recorded from the four seasons while playing: spring, summer, autumn and winter."),
   ("Control", "I designed how the speaker button behaves: one press opens two volume bars, a second press mutes everything.", "mixer-en", "The speaker button open, showing two volume bars: ambience, and effects and motion."),
  ],
  dec_h="design decisions", dec_l="What came up while testing, and what changed because of it.", dec_a="Observation", dec_b="What changed",
  dec=[("The background sound competed with the effects", "Ambience was lowered to less than half, and the effects stayed the same."),
       ("The mute button took attention away from the scene", "It became a small round icon beside the season tabs, with its label shown only on hover."),
       ("Some people want the effects without the ambience", "Two separate bars, and the browser remembers the visitor’s choice."),
       ("On a phone, flicking a snowball up scrolled the page", "Touching the strip above the box now plays, and the rest of the screen scrolls as usual.")],
  col_h="me + Claude", col_l="I used AI as a partner in making, and kept the direction and the decisions.",
  me_h="My part", me=["The starting idea, and expanding it to four seasons", "Guiding the style with reference images", "Deciding on the sounds, their balance and how they are controlled", "Testing every version and asking for changes"],
  ai_h="Claude’s part", ai=["Suggesting how each season could play", "Writing the motion, physics and sound code", "Testing on different screen sizes and finding the phone issues", "Making the changes I asked for"],
  learn_h="what I learned",
  learn=[("Interaction brings a page to life", "I learned how to add creative, interactive touches to a website so it doesn’t feel boring, while the content stays clear."),
         ("Learning with AI, not leaning on it", "I built these ideas with Claude to learn from them, not to depend on it completely. After putting them into practice, I understand my work and the code behind it.")],
  play_h="play with it", play_l="Choose a season, then move your mouse or finger over the edge of the box. Sound starts with your first press.",
  frame="Playful Seasons, interactive", full="Open full screen ↗", full_note="The full page is in Arabic.",
  thanks="thank you for your time", love="Made with love ❤️", credit="A case study by Hamda Alshamsi",
  all="All case studies", top="Back to top ↑", foot_label="Footer",
 ),
 "ar": dict(
  dir="rtl", title="المواسم تلعب معاك — دراسة حالة لتجربة ويب تفاعلية | حمدة الشامسي",
  desc="المواسم تلعب معاك تجربة ويب تفاعلية: أربعة فصول تلمسها وتسمعها. دراسة حالة قصيرة من حمدة الشامسي عن الحركة والصوت والتصميم بالتعاون مع Claude.",
  og_t="المواسم تلعب معاك — تجربة ويب تفاعلية", og_d="أربعة فصول تلمسها وتسمعها. دراسة حالة من حمدة الشامسي عن الحركة والصوت والعمل مع الذكاء الاصطناعي.",
  skip="انتقل إلى المحتوى", back="→ جميع دراسات الحالة", view="جرّبها ↓",
  by="دراسة حالة من حمدة الشامسي", h1="المواسم تلعب معاك",
  lead=f"عشب يتمايل، وماء يتناثر، وأوراق تتطاير، وثلج يتكوّر ويتدحرج. أربعة فصول تلمسها وتسمعها، صمّمتها بالتعاون مع {CL}.",
  tags=["ويب تفاعلي", "حركة وصوت", "إنسان + ذكاء اصطناعي"], tags_label="وسوم المشروع",
  banner_alt="الفصول الأربعة جنباً إلى جنب: حديقة ربيع، ومسبح صيف، وأوراق خريف، وثلج شتاء، كلٌّ منها فوق صندوق.",
  what_h="الفكرة",
  ch_h="المشكلة", ch="كثير من المواقع جميلة الشكل لكنها ساكنة. أردت إضافة تفاعل يمنح الزائر لحظة متعة صغيرة، دون أن يغطي المحتوى أو يعيق الضغط على الأزرار.",
  so_h="الحل", so="طبقة خفيفة من الحياة فوق أي عنصر في الصفحة. لكل فصل سلوكه الخاص، ويتجاوب مع الماوس أو الإصبع، وله أصواته مع تحكم منفصل في مستواها.",
  meta=[("النوع", "تجربة ويب تفاعلية"), ("دوري", "الفكرة والتوجيه وتصميم التجربة"), ("الأدوات", '<span class="ltr">Claude · JavaScript · Canvas · Web Audio</span>')],
  evo_h="كيف تطوّر المشروع", evo_l="بدأ المشروع بسؤال واحد عن الثلج، وكبر طلباً بعد طلب.",
  evo=[
   ("الشرارة", f"لاحظت ثلجاً يتجمّع فوق صندوق المحادثة في تطبيق {CL} ويتحرك عندما ألعب به. أردت شيئاً مثله للمواقع التي أصمّمها، فسألت عن اسم هذه الحركة وكيف تُبنى.", "soft", "أول ثلج يتجمع: ناعم ومظلل، مع كرة ثلج تتدحرج فوق صندوق."),
   ("ستايل الورق المقصوص", "شاركت صوراً مرجعية لتوجيه الشكل، فصار الثلج مطفياً ومحبّباً كأنه مقصوص من ورق، وصارت الكرات غير منتظمة قليلاً حتى تظهر دحرجتها.", "paper", "الثلج نفسه بستايل ورق مسطح وكرة محببة غير منتظمة."),
   ("أربعة فصول", "طلبت الروح المرحة نفسها لبقية الفصول، ثم جمعت الأربعة في مكان واحد: حديقة، ومسبح، وكومة أوراق، والثلج.", "banner", "الفصول الأربعة جنباً إلى جنب."),
   ("الصوت", "طلبت صوت بيئة لكل فصل وأصواتاً عند اللمس. كل الأصوات تتولّد داخل المتصفح دون أي ملفات صوتية.", "sound", "موجات صوتية مسجلة من الفصول الأربعة أثناء اللعب: الربيع والصيف والخريف والشتاء."),
   ("التحكم", "صمّمت سلوك زر السبيكر: ضغطة واحدة تفتح شريطين لمستوى الصوت، وضغطة ثانية تكتم كل شيء.", "mixer-ar", "زر السبيكر مفتوح ويعرض شريطين: البيئة، والتأثيرات والحركات."),
  ],
  dec_h="قرارات التصميم", dec_l="ما ظهر أثناء التجربة، وما تغيّر بسببه.", dec_a="الملاحظة", dec_b="ما تغيّر",
  dec=[("صوت البيئة ينافس أصوات التأثيرات", "خُفِّض صوت البيئة إلى أقل من النصف، وبقيت التأثيرات كما هي."),
       ("زر الكتم يشتت الانتباه عن المشهد", "صار أيقونة دائرية صغيرة بجانب الفصول، ولا يظهر اسمها إلا عند المرور عليها."),
       ("بعض الزوار يريد التأثيرات دون صوت البيئة", "شريطان منفصلان، والمتصفح يتذكّر اختيار الزائر."),
       ("على الجوال، رمي كرة الثلج للأعلى كان يحرّك الصفحة", "اللمس فوق الصندوق صار للعب، وبقية الشاشة للتمرير كالمعتاد.")],
  col_h=f"<span>أنا و{CL}</span>", col_l="استخدمت الذكاء الاصطناعي شريكاً في التنفيذ، وبقي التوجيه والقرار عندي.",
  me_h="دوري", me=["الفكرة الأولى، وتوسيعها إلى أربعة فصول", "توجيه الستايل بصور مرجعية", "اختيار الأصوات وتوازنها وطريقة التحكم فيها", "تجربة كل نسخة وطلب التعديلات"],
  ai_h=f"دور {CL}", ai=["اقتراح طريقة اللعب في كل فصل", "كتابة كود الحركة والفيزياء والصوت", "الاختبار على مقاسات شاشات مختلفة واكتشاف مشاكل الجوال", "تنفيذ التعديلات التي طلبتها"],
  learn_h="ماذا تعلّمت",
  learn=[("التفاعل يمنح الصفحة حياة", "تعلّمت كيف أضيف لمسات تفاعلية وإبداعية إلى المواقع حتى لا تكون مملة، مع بقاء المحتوى واضحاً."),
         ("أتعلّم معه، ولا أعتمد عليه", f"طبّقت هذه الأفكار مع {CL} لأتعلّم منها، لا لأعتمد عليه اعتماداً كاملاً. وبعد التطبيق صرت أفهم عملي جيداً وأفهم الكود الذي وراءه.")],
  play_h="جرّبها بنفسك", play_l="اختر فصلاً، ثم مرّر الماوس أو إصبعك فوق حافة الصندوق. يبدأ الصوت مع أول ضغطة.",
  frame="المواسم تلعب معاك، تجربة تفاعلية", full="افتحها بملء الشاشة ↗", full_note="",
  thanks="شكراً لوقتك", love="صُنع بحب ❤️", credit="دراسة حالة من حمدة الشامسي",
  all="جميع دراسات الحالة", top="العودة للأعلى ↑", foot_label="روابط التذييل",
 ),
}


def page(lang):
    t = T[lang]; pg = Page(SLUG, lang, t); img, d = pg.img, pg.d
    size = {"banner": (1560, 832)}
    evo = "".join(f'''
        <li class="evo reveal">
          <div class="evo__text"><span class="n">{pg.num(i + 1)}</span><h3 class="h3">{h}</h3><p>{p}</p></div>
          <img src="{img}{im}.webp" width="{size.get(im, (1200, 750))[0]}" height="{size.get(im, (1200, 750))[1]}" loading="lazy" alt="{escape(a)}">
        </li>''' for i, (h, p, im, a) in enumerate(t["evo"]))
    dec = "".join(f'<li class="reveal"><div><span class="k">{t["dec_a"]}</span><p>{a}</p></div><div><span class="k">{t["dec_b"]}</span><p>{b}</p></div></li>' for a, b in t["dec"])
    src = f'{pg.up}seasons/?embed{"" if pg.ar else "&amp;lang=en"}'
    note = f'<p class="note">{t["full_note"]}</p>' if t["full_note"] else ""

    return pg.head("#f8cfd8", ICON,
                  "family=Baloo+Bhaijaan+2:wght@500;700&family=Montserrat:wght@400;500;600;700&family=Readex+Pro:wght@400;500",
                  "family=Baloo+Bhaijaan+2:wght@500;700&family=Readex+Pro:wght@300;400;500;600&family=Montserrat:wght@500;600",
                  og_size=(1560, 832), preload="banner.webp") + "\n\n" + pg.topbar("#play", t["view"]) + f'''

<main id="main">
  <section class="hero" aria-labelledby="title">
    <div class="wrap">
      <p class="eyebrow">{t["by"]}</p>
      <h1 id="title" class="h1">{t["h1"]}</h1>
      <p class="lead">{t["lead"]}</p>
      <ul class="pills" aria-label="{t["tags_label"]}">{pg.pills()}</ul>
    </div>
    <img class="hero__img" src="{img}banner.webp" width="1560" height="832" alt="{escape(t["banner_alt"])}">
  </section>

  <section class="band" aria-labelledby="idea">
    <div class="wrap stack">
      {pg.title("idea", t["what_h"])}
      <div class="grid grid-2">
        <article class="reveal"><h3 class="h3">{t["ch_h"]}</h3><p class="muted">{t["ch"]}</p></article>
        <article class="reveal" data-delay="1"><h3 class="h3">{t["so_h"]}</h3><p class="muted">{t["so"]}</p></article>
      </div>
      <dl class="facts">{"".join(f'<div class="reveal"{d(i)}><dt>{k}</dt><dd>{v}</dd></div>' for i, (k, v) in enumerate(t["meta"]))}</dl>
    </div>
  </section>

  <section class="band spring" aria-labelledby="grew">
    <div class="wrap stack">
      {pg.title("grew", t["evo_h"])}
      <p class="lead reveal">{t["evo_l"]}</p>
      <ol class="evos">{evo}
      </ol>
    </div>
  </section>

  <section class="band summer" aria-labelledby="decisions">
    <div class="wrap stack">
      {pg.title("decisions", t["dec_h"])}
      <p class="lead reveal">{t["dec_l"]}</p>
      <ul class="decs">{dec}</ul>
    </div>
  </section>

  <section class="band autumn" aria-labelledby="together">
    <div class="wrap stack">
      {pg.title("together", t["col_h"])}
      <p class="lead reveal">{t["col_l"]}</p>
      <div class="grid grid-2">
        <article class="reveal"><h3 class="h3">{t["me_h"]}</h3><ul class="bullets">{pg.li(t["me"])}</ul></article>
        <article class="reveal" data-delay="1"><h3 class="h3">{t["ai_h"]}</h3><ul class="bullets">{pg.li(t["ai"])}</ul></article>
      </div>
    </div>
  </section>

  <section class="band" aria-labelledby="learned">
    <div class="wrap stack">
      {pg.title("learned", t["learn_h"])}
      <div class="grid grid-2">{pg.learns("lesson")}</div>
    </div>
  </section>

  <section class="band winter" aria-labelledby="play">
    <div class="wrap stack">
      {pg.title("play", t["play_h"])}
      <p class="lead reveal">{t["play_l"]}</p>
      <iframe class="demo" src="{src}" title="{t["frame"]}" loading="lazy" allow="autoplay"></iframe>
      <div class="open"><a class="btn" href="{LIVE}" target="_blank" rel="noopener">{t["full"]}</a>{note}</div>
    </div>
  </section>
</main>

''' + pg.footer()
