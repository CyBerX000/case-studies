"""Qayfar case study — EN + AR, layout from tools/story.py. Built by tools/build.py."""
from story import render
SLUG = "qayfar"
ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23120c08'/%3E%3Cpath d='M8 12l4-4h8l4 4v8l-4 4h-8l-4-4z' fill='none' stroke='%23ff7a1a' stroke-width='4'/%3E%3C/svg%3E"
F = "family=Reem+Kufi:wght@600;700&family=Chakra+Petch:wght@600;700&family=Readex+Pro:wght@300;400;500;600&family=Montserrat:wght@400;500;600"
FONTS = {"en": F, "ar": F}
SIZES = {"banner": (1560, 832), "sketch": (1200, 660), "logo": (1280, 864), "moods": (1280, 944), "extras": (1280, 640),
         "dark": (1280, 800), "soft": (1280, 800), "course": (1280, 800), **{f"m-{n}": (624, 1350) for n in ("landing", "dashboard", "course", "lesson", "quiz", "profile")}}
CL = '<span class="ltr">Claude</span>'
T = {
 "en": dict(
  title="Qayfar — Learning Platform Brand & UI Case Study | Hamda Alshamsi",
  desc="Qayfar is an Arabic learning platform concept that teaches 3D design through missions. A case study by Hamda Alshamsi on naming, logo and interface design.",
  og_t="Qayfar — Learning Platform Brand & UI", og_d="From a hand-drawn logo to a full learning platform. A case study by Hamda Alshamsi.",
  jump=("screens", "See the screens ↓"), h1="Qayfar",
  lead="An Arabic learning platform where every lesson is a mission. Its first course takes a beginner in Blender from a single cube to a floating island.",
  tags=["Branding", "UI/UX Design", "Learning Platform"], banner_alt="The Qayfar logo beside two phone screens: the home page and the learner's dashboard.",
  sections=[
   dict(kind="idea", id="idea", h="The idea", pair=[
     ("The problem", "Beginners often copy the steps of a tutorial without understanding them. I wanted a place in Arabic that builds strong basics and then leaves room for the learner’s own ideas."),
     ("The solution", "Free recorded courses split into short missions. Each one has a video, a booklet, a quiz and a practical exercise, and everything leads to one final project.")],
     facts=[("Audience", "Ages 14 and up, Gulf first"), ("My role", "Concept, naming, logo sketch, design direction"), ("Made with", "Claude"), ("Status", "Brand and screens designed")]),
   dict(kind="rows", id="brand", band="b2", h="A name and a logo from scratch", lead="Qayfar (قَيْفَر) is an invented word with an Arabic rhythm, short enough to carry courses, a currency and a whole digital world.", items=[
     ("My hand sketch", "I drew Latin letters wearing Arabic dots and vowel marks, so one logo can be read by both audiences.", "sketch", "Hand-drawn pencil sketch of the letters QYFR with Arabic dots and marks above them."),
     ("The final mark", "The sketch was redrawn on one grid with the same cut corners everywhere. I chose the hollow octagon for the sukun mark, because it can’t be confused with the solid dots.", "logo", "The final Qayfar logo on dark, light and orange backgrounds, with three options for the sukun mark."),
     ("Four colour moods", "The logo was tested in four palettes, each in dark and light. I picked Ember, a warm orange on charcoal, as the main one.", "moods", "Four colour palettes for Qayfar: Cyber Net, Retro Arcade, Desert Tech and Ember."),
     ("A currency called Daw", "Learners earn Daw (ضَوْ) from quizzes and accepted exercises, never from simply watching. The coin follows the logo’s octagon.", "extras", "The cover of the first course and the octagonal Daw coin in several sizes.")]),
   dict(kind="wide", id="directions", band="b3", h="Two directions for the interface", lead="The same pages were designed twice to compare the feeling, not only the colours.", items=[
     ("dark", "Qayfar home page in the dark Ember style.", "Ember: dark, high contrast, closer to the world of games."),
     ("soft", "Qayfar home page in a soft light style.", "Soft: a light, calm surface that is easier on long study sessions.")]),
   dict(kind="phones", id="screens", band="b2", h="The learner’s journey", items=[
     ("Start", "One clear promise and one main button.", "m-landing", "Mobile home page."),
     ("Today’s mission", "The next step comes first, before any numbers.", "m-dashboard", "Learner dashboard with the current mission."),
     ("The course", "Units open one after another, as a list or a map.", "m-course", "Course page listing units and lessons."),
     ("The lesson", "Video, booklet, quiz and exercise in one place.", "m-lesson", "Lesson page with exercise upload."),
     ("The result", "Theory is marked instantly, practice by a person.", "m-quiz", "Quiz result showing 90 percent."),
     ("The profile", "A room, badges and projects that grow with the learner.", "m-profile", "Learner profile with a room and badges.")]),
   dict(kind="wide", id="map", h="Progress you can see", lead="On a computer the course becomes a map. Every finished mission adds a piece to the learner’s island.", items=[
     ("course", "Course page on desktop with a mission map.", "The course map, with finished, current and locked missions.")]),
   dict(kind="cards", id="safety", band="b3", h="Safe from day one", lead="Learners can be as young as 14, so safety was part of the design from the first brief.", items=[
     ("No private messages", "Conversation happens only in public comments, and the profile owner can delete, close or block."),
     ("Hidden by default", "Real name, age and city stay hidden unless the learner chooses to show them."),
     ("Safety before sharing", "File sharing opens only after passing a safety course with 95% or more.")]),
   dict(kind="split", id="roles", h="me + Claude", lead="I used AI as a partner in making, and kept the direction and the decisions.", items=[
     ("My part", ["The platform idea and its learning approach", "Choosing the name, the currency and the first course", "Drawing the original logo by hand", "Approving the mark, the colours and the rules"]),
     ("Claude’s part", ["Organising the brief and the phases", "Redrawing the sketch digitally with variations", "Building the screens for computer and phone"])]),
  ]),
 "ar": dict(
  title="قَيْفَر — دراسة حالة لهوية وواجهات منصة تعليمية | حمدة الشامسي",
  desc="قَيْفَر منصة تعليمية عربية تعلّم التصميم ثلاثي الأبعاد على شكل مهمات. دراسة حالة من حمدة الشامسي عن التسمية والشعار وتصميم الواجهات.",
  og_t="قَيْفَر — هوية وواجهات منصة تعليمية", og_d="من شعار مرسوم باليد إلى منصة تعليمية كاملة. دراسة حالة من حمدة الشامسي.",
  jump=("screens", "شاهد الشاشات ↓"), h1="قَيْفَر",
  lead='منصة تعليمية عربية كل درس فيها مهمة. يأخذ أول كورس المبتدئ في <span class="ltr">Blender</span> من مكعب واحد إلى جزيرة طائرة.',
  tags=["هوية بصرية", "تصميم واجهات وتجربة", "منصة تعليمية"], banner_alt="شعار قيفر بجانب شاشتي جوال: الصفحة الرئيسية ولوحة المتعلم.",
  sections=[
   dict(kind="idea", id="idea", h="الفكرة", pair=[
     ("المشكلة", "كثير من المبتدئين يقلّدون خطوات الشرح دون أن يفهموها. أردت مكاناً بالعربية يبني أساساً قوياً، ثم يترك مساحة لأفكار المتعلم نفسه."),
     ("الحل", "كورسات مسجلة مجانية مقسّمة إلى مهمات قصيرة. لكل مهمة فيديو وكتيّب واختبار وتمرين عملي، وكلها تقود إلى مشروع نهائي واحد.")],
     facts=[("الجمهور", "من عمر 14 سنة، والخليج أولاً"), ("دوري", "الفكرة والتسمية ورسم الشعار وتوجيه التصميم"), ("الأدوات", CL), ("الحالة", "الهوية والشاشات مصمّمة")]),
   dict(kind="rows", id="brand", band="b2", h="اسم وشعار من الصفر", lead="قَيْفَر كلمة مبتكرة بإيقاع عربي، قصيرة وتتسع لكورسات وعملة وعالم رقمي كامل.", items=[
     ("رسمتي باليد", "رسمت حروفاً لاتينية فوقها نقاط وحركات عربية، حتى يقرأ الشعار الواحد جمهورين.", "sketch", "اسكتش بالقلم لحروف QYFR وفوقها نقاط وحركات عربية."),
     ("الشعار النهائي", "أُعيد رسم الاسكتش على شبكة واحدة وبالزوايا المشطوفة نفسها. واخترت الحلقة المثمنة المفرغة للسكون، لأنها لا تختلط بالنقاط المعبأة.", "logo", "شعار قيفر النهائي على خلفيات داكنة وفاتحة وبرتقالية، مع ثلاثة خيارات للسكون."),
     ("أربع لوحات ألوان", "جُرّب الشعار في أربع لوحات، كل منها بوضع داكن وفاتح. واعتمدت «جمر»، برتقالي دافئ على فحمي، لوناً أساسياً.", "moods", "أربع لوحات ألوان لقيفر: شبكة سايبر، وأركيد ريترو، وتقنية الصحراء، وجمر."),
     ("عملة اسمها ضَوْ", "يجمع المتعلم الضَوْ من الاختبارات والتمارين المقبولة، لا من مجرد المشاهدة. وشكل العملة مثمن مثل حروف الشعار.", "extras", "غلاف أول كورس وعملة ضو المثمنة بعدة أحجام.")]),
   dict(kind="wide", id="directions", band="b3", h="اتجاهان للواجهة", lead="صُمّمت الصفحات نفسها مرتين للمقارنة بين الإحساسين، لا بين الألوان فقط.", items=[
     ("dark", "الصفحة الرئيسية لقيفر بستايل جمر الداكن.", "جمر: داكن وتباينه عالٍ، وأقرب إلى عالم الألعاب."),
     ("soft", "الصفحة الرئيسية لقيفر بستايل ناعم فاتح.", "ناعم: سطح فاتح وهادئ، أريح لجلسات التعلم الطويلة.")]),
   dict(kind="phones", id="screens", band="b2", h="رحلة المتعلم", items=[
     ("البداية", "وعد واحد واضح، وزر رئيسي واحد.", "m-landing", "الصفحة الرئيسية على الجوال."),
     ("مهمة اليوم", "الخطوة التالية تظهر أولاً، قبل أي أرقام.", "m-dashboard", "لوحة المتعلم وفيها المهمة الحالية."),
     ("الكورس", "تنفتح الوحدات واحدة بعد الأخرى، قائمةً أو خريطة.", "m-course", "صفحة الكورس بالوحدات والدروس."),
     ("الدرس", "الفيديو والكتيّب والاختبار والتمرين في مكان واحد.", "m-lesson", "صفحة الدرس مع رفع التمرين."),
     ("النتيجة", "النظري يُصحَّح فوراً، والعملي يصحّحه إنسان.", "m-quiz", "نتيجة اختبار 90 بالمئة."),
     ("الملف الشخصي", "غرفة وشارات ومشاريع تكبر مع المتعلم.", "m-profile", "ملف المتعلم وفيه غرفة وشارات.")]),
   dict(kind="wide", id="map", h="تقدّم تراه بعينك", lead="يتحول الكورس على الكمبيوتر إلى خريطة، وكل مهمة مكتملة تضيف قطعة إلى جزيرة المتعلم.", items=[
     ("course", "صفحة الكورس على الكمبيوتر وفيها خريطة المهمات.", "خريطة الكورس بالمهمات المكتملة والحالية والمقفلة.")]),
   dict(kind="cards", id="safety", band="b3", h="آمنة من أول يوم", lead="قد يكون عمر المتعلم 14 سنة، لذلك دخل الأمان في التصميم من أول بريف.", items=[
     ("بدون رسائل خاصة", "التواصل بتعليقات عامة فقط، ولصاحب الملف أن يحذف أو يقفل أو يحظر."),
     ("مخفي تلقائياً", "الاسم الحقيقي والعمر والمدينة لا تظهر إلا إذا اختار المتعلم ذلك."),
     ("السلامة قبل المشاركة", "لا تنفتح مشاركة الملفات إلا بعد اجتياز كورس السلامة بنسبة 95% أو أكثر.")]),
   dict(kind="split", id="roles", h=f"أنا و{CL}", lead="استخدمت الذكاء الاصطناعي شريكاً في التنفيذ، وبقي التوجيه والقرار عندي.", items=[
     ("دوري", ["فكرة المنصة وأسلوبها التعليمي", "اختيار الاسم والعملة وأول كورس", "رسم الشعار الأصلي باليد", "اعتماد الشعار والألوان والقواعد"]),
     (f"دور {CL}", ["ترتيب البريف والمراحل", "إعادة رسم الاسكتش رقمياً مع تنويعات", "بناء الشاشات للكمبيوتر والجوال"])]),
  ]),
}
def page(lang): return render(SLUG, lang, T[lang], SIZES, "#120c08", ICON, FONTS)
