"""Athar case study — EN + AR, layout from tools/story.py. Built by tools/build.py.
Screens come from the built-in demo account (sample person), never a real user."""
from story import render
SLUG = "athar"
LIVE = "https://athar-nest.vercel.app/"
ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%230b1424'/%3E%3Cpath d='M7 16q9 10 18 0' fill='none' stroke='%23fff' stroke-width='3' stroke-linecap='round'/%3E%3Ccircle cx='14' cy='12' r='1.8' fill='%23fff'/%3E%3Ccircle cx='21' cy='9' r='2.6' fill='%23c9a24b'/%3E%3C/svg%3E"
F = "family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Montserrat:wght@400;500;600"
FONTS = {"en": F, "ar": F}
SIZES = {"banner": (1560, 832), "d-review": (1280, 800), "d-result": (1280, 800), **{f"m-{n}": (624, 1350) for n in ("home", "start", "review", "result", "profile")}}
CL = '<span class="ltr">Claude</span>'
ATS = '<span class="ltr">ATS</span>'
T = {
 "en": dict(
  title="Athar — AI CV Platform Case Study | Hamda Alshamsi",
  desc="Athar is a live AI platform that turns a job ad into a tailored CV and cover letter in Arabic and English. A product case study by Hamda Alshamsi.",
  og_t="Athar — AI CV Platform", og_d="From an idea to a live product in eight days. A case study by Hamda Alshamsi.",
  jump=("live", "Try it ↓"), h1="Athar",
  lead="A live platform that starts from the job ad, not an empty template. Add your CV and the ad, and get a tailored CV and cover letter in Arabic and English.",
  tags=["Digital Product", "UI/UX Design", "AI"], banner_alt="Athar home page: a headline about leaving your mark on every job you apply for, beside a CV preview.",
  sections=[
   dict(kind="idea", id="idea", h="The idea", pair=[
     ("The problem", "Many companies filter CVs with software (ATS) before a person reads them, and most job seekers send the same CV to every job. Tailoring it each time is hard, and the tools are scattered."),
     ("The solution", "Athar reads the job ad, fits the CV and the letter to it, and lets the user edit both by simply asking. It opens from a link and works like an app, with nothing to download.")],
     facts=[("Users", "Graduates, employees, career changers, freelancers"), ("My role", "Concept, product and design direction"), ("Made with", "Claude, Supabase, Vercel, Gemini, Groq"), ("Status", "Live")]),
   dict(kind="cards", id="name", band="b2", h="A name with two meanings", lead="Athar (أثر) means a trace: we follow the trace of the opportunity, and show the mark you leave.", items=[
     ("The logo", "Built from the letter ث in the name. The bowl is the CV, the two dots are steps and experience, and the gold dot is the achievement."),
     ("The colours", "Deep velvet navy for a formal, calm feeling. Gold appears only for achievement."),
     ("The type", "IBM Plex Sans Arabic in three weights, clear in both languages.")]),
   dict(kind="phones", id="screens", h="Three steps to a ready CV", items=[
     ("Two ways in", "“Start my CV” or “I have an ad”. The choice shapes everything after it.", "m-home", "Athar home page on a phone."),
     ("Add the ad", "Paste the text or upload a photo of it.", "m-start", "Job ad form on a phone."),
     ("Review first", "The user corrects what the AI understood before anything is written.", "m-review", "Review screen on a phone."),
     ("See the match", "Missing keywords appear with a reminder: add only what is true for you.", "m-result", "Result screen with an ATS match score."),
     ("Come back anytime", "Files and data are saved for the next ad.", "m-profile", "Profile page with saved files.")]),
   dict(kind="wide", id="desktop", band="b2", h="Edit by conversation", lead="Thyon, the assistant, grew out of the logo. He edits the CV and the letter through chat, and can bring back any of the last 15 versions.", items=[
     ("d-result", "Result page on desktop with the CV beside the chat with Thyon.", "The document and the conversation side by side, so every change is seen at once.")]),
   dict(kind="cards", id="decisions", h="design decisions", items=[
     ("The human checks the AI", "A review screen sits between reading the CV and writing the new one, with uncertain fields marked."),
     ("Honest scores", "The match score is shown as an estimate, because every company uses a different system."),
     ("Two languages, never mixed", "Arabic and English versions are kept apart and checked after every edit.")]),
   dict(kind="cards", id="days", band="b2", h="Eight days from idea to live", cols=2, items=[
     ("Day 1", "Shaping the idea."), ("Day 2", "The brief: three features that solve the main problem."),
     ("Days 3–4", "The logo, the identity guide and the screens."), ("Days 5–8", "Building the website and putting it online.")]),
   dict(kind="split", id="roles", h="me + Claude", lead="I used AI as a partner in making, and kept the direction and the decisions.", items=[
     ("My part", ["The idea, the name and who it serves", "Choosing what goes in the first version", "Directing the identity and the screens", "Testing and improving after launch"]),
     ("Claude’s part", ["Organising the brief", "Drawing the logo and the screens under my direction", "Writing and publishing the code"])]),
   dict(kind="cards", id="meaning", band="b2", h="what it means to me", cols=2, items=[
     ("Confidence", "Athar gave me trust in my ability to build websites, and a starting point in this field."),
     ("The next challenge", "The real risk is falling behind what users need and how jobs change, so Athar has to keep growing.")]),
   dict(kind="live", id="live", h="Try it yourself", url=LIVE, btn="Open Athar ↗", note="The interface is in Arabic. The person in these screens is a sample."),
  ]),
 "ar": dict(
  title="أثر — دراسة حالة لمنصة سيرة ذاتية بالذكاء الاصطناعي | حمدة الشامسي",
  desc="أثر منصة تعمل فعلياً وتحوّل إعلان الوظيفة إلى سيرة ورسالة تغطية مخصصتين بالعربية والإنجليزية. دراسة حالة من حمدة الشامسي.",
  og_t="أثر — منصة سيرة ذاتية بالذكاء الاصطناعي", og_d="من فكرة إلى منتج يعمل في ثمانية أيام. دراسة حالة من حمدة الشامسي.",
  jump=("live", "جرّبها ↓"), h1="أثر",
  lead="منصة تعمل فعلياً وتبدأ من إعلان الوظيفة، لا من قالب فارغ. أضف سيرتك والإعلان، واحصل على سيرة ورسالة تغطية مخصصتين بالعربية والإنجليزية.",
  tags=["منتج رقمي", "تصميم واجهات وتجربة", "ذكاء اصطناعي"], banner_alt="الصفحة الرئيسية لأثر: عنوان «اترك أثرك في كل وظيفة تتقدم لها» بجانب معاينة سيرة.",
  sections=[
   dict(kind="idea", id="idea", h="الفكرة", pair=[
     ("المشكلة", f"شركات كثيرة تفرز السير بأنظمة آلية ({ATS}) قبل أن يقرأها إنسان، وأغلب الباحثين يرسلون السيرة نفسها لكل وظيفة. تخصيصها كل مرة صعب، والأدوات متفرقة."),
     ("الحل", "يقرأ أثر الإعلان ويفصّل السيرة والرسالة عليه، ويعدّلهما المستخدم بالمحادثة. يفتح من الرابط ويعمل كتطبيق دون تحميل.")],
     facts=[("المستخدمون", "خريجون وموظفون ومن يغيّر مساره ومستقلون"), ("دوري", "الفكرة وتوجيه المنتج والتصميم"), ("الأدوات", '<span class="ltr">Claude, Supabase, Vercel, Gemini, Groq</span>'), ("الحالة", "يعمل الآن")]),
   dict(kind="cards", id="name", band="b2", h="اسم بمعنيين", lead="نتتبّع أثر الفرصة، ونُبرز أثر إمكانياتك.", items=[
     ("الشعار", "مأخوذ من حرف الثاء في الاسم. الوعاء هو السيرة، والنقطتان خطوات وتجارب، والنقطة الذهبية هي الإنجاز."),
     ("الألوان", "كحلي مخملي يعطي إحساساً رسمياً وهادئاً، والذهبي للإنجاز فقط."),
     ("الخط", '<span class="ltr">IBM Plex Sans Arabic</span> بثلاثة أوزان، واضح باللغتين.')]),
   dict(kind="phones", id="screens", h="ثلاث خطوات إلى سيرة جاهزة", items=[
     ("طريقان للبداية", "«ابدأ سيرتي» أو «عندي إعلان»، والاختيار يحدد ما بعده.", "m-home", "الصفحة الرئيسية لأثر على الجوال."),
     ("أضف الإعلان", "ألصق النص أو ارفع صورته.", "m-start", "نموذج إعلان الوظيفة على الجوال."),
     ("راجع أولاً", "يصحّح المستخدم ما فهمه الذكاء الاصطناعي قبل كتابة أي شيء.", "m-review", "شاشة المراجعة على الجوال."),
     ("شاهد التوافق", "تظهر الكلمات الناقصة مع تنبيه: أضف ما ينطبق عليك فقط.", "m-result", "شاشة النتيجة ونسبة التوافق."),
     ("ارجع متى شئت", "ملفاتك وبياناتك محفوظة للإعلان القادم.", "m-profile", "الملف الشخصي والملفات المحفوظة.")]),
   dict(kind="wide", id="desktop", band="b2", h="التعديل بالمحادثة", lead="ثيون، المساعد الذكي، خرج من شكل الشعار. يعدّل السيرة والرسالة بالمحادثة، ويرجّع أي نسخة من آخر 15 نسخة.", items=[
     ("d-result", "صفحة النتيجة على الكمبيوتر: السيرة بجانب المحادثة مع ثيون.", "الملف والمحادثة جنباً إلى جنب، فيظهر كل تعديل مباشرة.")]),
   dict(kind="cards", id="decisions", h="قرارات التصميم", items=[
     ("الإنسان يراجع الذكاء", "شاشة مراجعة بين قراءة السيرة وكتابة الجديدة، والحقول غير المؤكدة مميزة."),
     ("نِسَب صادقة", "تظهر نسبة التوافق على أنها تقديرية، لأن كل جهة تستخدم نظاماً مختلفاً."),
     ("لغتان دون خلط", "النسختان العربية والإنجليزية منفصلتان، وتُفحصان بعد كل تعديل.")]),
   dict(kind="cards", id="days", band="b2", h="ثمانية أيام من الفكرة إلى الإطلاق", cols=2, items=[
     ("اليوم 1", "صياغة الفكرة."), ("اليوم 2", "البريف: ثلاث ميزات تحل المشكلة الأهم."),
     ("اليومان 3 و4", "الشعار ودليل الهوية والشاشات."), ("من اليوم 5 إلى 8", "بناء الموقع ونشره.")]),
   dict(kind="split", id="roles", h=f"أنا و{CL}", lead="استخدمت الذكاء الاصطناعي شريكاً في التنفيذ، وبقي التوجيه والقرار عندي.", items=[
     ("دوري", ["الفكرة والاسم والفئة التي يخدمها", "اختيار ما يدخل في النسخة الأولى", "توجيه الهوية والشاشات", "التجربة والتحسين بعد الإطلاق"]),
     (f"دور {CL}", ["ترتيب البريف", "رسم الشعار والشاشات بتوجيهي", "كتابة الكود ونشره"])]),
   dict(kind="cards", id="meaning", band="b2", h="ماذا يعني لي", cols=2, items=[
     ("ثقة", "أعطاني أثر ثقة بقدرتي على بناء المواقع، ونقطة انطلاق في هذا المجال."),
     ("التحدي القادم", "الخطر الحقيقي ألا يواكب احتياجات المستخدمين وتطورات الوظائف، لذلك يجب أن يستمر في النمو.")]),
   dict(kind="live", id="live", h="جرّبه بنفسك", url=LIVE, btn="افتح أثر ↗", note="الشخصية الظاهرة في الشاشات عينة للعرض."),
  ]),
}
def page(lang): return render(SLUG, lang, T[lang], SIZES, "#0b1424", ICON, FONTS)
