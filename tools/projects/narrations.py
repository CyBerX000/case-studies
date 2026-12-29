"""Narrations & Narrators case study — EN + AR, layout from tools/story.py. Built by tools/build.py.
The platform is private: show sample screens only, never members' names, and don't link to it."""
from story import render
SLUG = "narrations"
ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23f3ebda'/%3E%3Cpath d='M16 5v3M11 11h10l2 4v9H9v-9zM16 15v5' fill='none' stroke='%2394552a' stroke-width='2.4'/%3E%3C/svg%3E"
F = "family=Aref+Ruqaa:wght@700&family=Amiri:wght@400;700&family=Cairo:wght@400;500;600;700&family=Montserrat:wght@400;500;600"
FONTS = {"en": F, "ar": F}
SIZES = {"banner": (1560, 832), "form": (1280, 1022), "analysis": (1280, 1066), "marks": (1280, 1048), "home": (1280, 1022), "homedark": (1280, 1022)}
CL = '<span class="ltr">Claude</span>'
T = {
 "en": dict(
  title="Narrations & Narrators — Research Platform UI/UX Case Study | Hamda Alshamsi",
  desc="A private Arabic platform that turns a teacher's lessons on narrations and narrators from a shared spreadsheet into a searchable reference. A UI/UX case study by Hamda Alshamsi.",
  og_t="Narrations & Narrators — Research Platform UI/UX", og_d="From a tiring spreadsheet to a warm, searchable reference. A case study by Hamda Alshamsi.",
  jump=("flow", "See the design ↓"), h1="Narrations & Narrators",
  lead="A private Arabic workspace that turns a teacher’s lessons on hadith narrations and their narrators into a reference that is saved, linked and easy to search.",
  tags=["UI/UX Design", "Knowledge Platform", "Arabic RTL"], banner_alt="The sign-in page of the platform: a card over a warm library scene with books, a quill and a scroll.",
  sections=[
   dict(kind="idea", id="idea", h="The idea", pair=[
     ("The problem", "The lessons were recorded live in a shared spreadsheet. Numbering was tiring, nobody could tell who added what, and notes and questions had no place of their own."),
     ("The solution", "One shared workspace for the teacher and the students: record during the lesson, link every narrator to their narrations, and keep questions beside the record they belong to.")],
     facts=[("Users", "A teacher, editors and students"), ("My role", "Product owner, UX direction and one of its users"), ("Made with", "Claude"), ("Status", "Screens designed, private platform")]),
   dict(kind="cards", id="principles", band="b2", h="Rules before screens", lead="This is a scholar’s work, so accuracy came before speed.", cols=2, items=[
     ("Accuracy before automation", "Nothing is edited, merged, deleted or invented silently."),
     ("The teacher is the reference", "Members’ additions stay in the notebook until the teacher reviews them."),
     ("The original stays safe", "The spreadsheet is never changed, and its marking system carries over as it is."),
     ("Clear without explaining", "Every screen should make sense to the teacher with no technical help.")]),
   dict(kind="rows", id="flow", band="b3", h="From dictation to reference", items=[
     ("Record during the lesson", "The book details carry over from the previous narration and the number is given automatically, so the editor only writes what is new.", "form", "Form for recording a new narration, with book details already filled in."),
     ("Open the chain", "Each narrator in the chain gets a line with a clear status: new, recorded or complete. If a name looks like someone already recorded, the platform asks before linking.", "analysis", "Chain analysis screen listing narrators with their status, beside the lesson chat."),
     ("Keep the familiar marks", "The spreadsheet’s colours became small dots in a fixed order. A guide page explains every mark, so no one has to memorise them.", "marks", "Guide page explaining the coloured marks and their rules.")]),
   dict(kind="wide", id="look", band="night", h="A manuscript cabinet, not a dashboard", lead="Warm paper, ink and copper by day, and a library lit by a lantern at night. Ruqaa for titles, Amiri for the texts and Cairo for the interface.", items=[
     ("home", "Home page in the light manuscript theme.", "“The Manuscript”: parchment, ink and copper."),
     ("homedark", "Home page in the dark library theme.", "“The Library at Night”: deep green and lantern light.")]),
   dict(kind="cards", id="decisions", band="b2", h="design decisions", items=[
     ("Numbers can change, identity can’t", "Every record has a fixed hidden identity. When the order changes, the new number appears everywhere, and the old one can still be searched."),
     ("Warn before a big change", "Before renumbering, the platform shows how many records will change and asks for confirmation."),
     ("Conversation stays with the lesson", "Questions, references and requests are saved with the lesson and wait until someone answers them.")]),
   dict(kind="split", id="roles", h="me + Claude", lead="I know this problem from the inside, as a student in the same lessons.", items=[
     ("My part", ["Describing how the lesson really works", "Setting the rules, roles and permissions", "Approving the data structure and the identity", "Reviewing the screens and asking for changes"]),
     ("Claude’s part", ["Organising the brief and the data model", "Checking the spreadsheet for gaps", "Building the screens in light and dark"])]),
   dict(kind="live", id="private", band="b2", h="A private platform", note="Content is available to approved members only, so there is no public link. The screens here use sample data."),
  ]),
 "ar": dict(
  title="الروايات والتراجم — دراسة حالة لتصميم منصة بحثية | حمدة الشامسي",
  desc="منصة عربية خاصة تحوّل دروس المعلم في الروايات وتراجم الرواة من ملف إكسل مشترك إلى مرجع سهل البحث. دراسة حالة في تصميم الواجهات من حمدة الشامسي.",
  og_t="الروايات والتراجم — تصميم منصة بحثية", og_d="من ملف إكسل متعب إلى مرجع دافئ وسهل البحث. دراسة حالة من حمدة الشامسي.",
  jump=("flow", "شاهد التصميم ↓"), h1="الروايات والتراجم",
  lead="مساحة عمل عربية خاصة تحوّل دروس المعلم في الروايات وتراجم الرواة إلى مرجع محفوظ ومترابط وسهل البحث.",
  tags=["تصميم واجهات وتجربة", "منصة معرفية", "عربي بالكامل"], banner_alt="صفحة الدخول للمنصة: بطاقة فوق مشهد مكتبة دافئ فيه كتب وريشة ومخطوطة.",
  sections=[
   dict(kind="idea", id="idea", h="الفكرة", pair=[
     ("المشكلة", "كانت الدروس تُسجَّل مباشرة في ملف إكسل مشترك. الترقيم متعب، ولا يُعرف من أضاف ماذا، ولا مكان للملاحظات والأسئلة."),
     ("الحل", "مساحة واحدة تجمع المعلم والطالبات: تسجيل أثناء الدرس، وربط كل راوٍ برواياته، وأسئلة محفوظة بجانب السجل الذي تخصه.")],
     facts=[("المستخدمون", "معلم ومحررات وطلاب"), ("دوري", "صاحبة المنتج، وتوجيه التجربة، ومستخدمة للمنصة"), ("الأدوات", CL), ("الحالة", "الشاشات مصمّمة، والمنصة خاصة")]),
   dict(kind="cards", id="principles", band="b2", h="القواعد قبل الشاشات", lead="المادة علم معلّم، لذلك جاءت الدقة قبل السرعة.", cols=2, items=[
     ("الدقة قبل الأتمتة", "لا تعديل ولا دمج ولا حذف ولا اختلاق للبيانات بصمت."),
     ("المعلم هو المرجع", "تبقى إضافات الأعضاء في المفكرة حتى يراجعها المعلم."),
     ("الأصل محفوظ", "ملف الإكسل لا يُعدَّل، ونظام علاماته ينتقل كما هو."),
     ("واضحة بلا شرح", "كل شاشة يفهمها المعلم دون مساعدة تقنية.")]),
   dict(kind="rows", id="flow", band="b3", h="من الإملاء إلى المرجع", items=[
     ("التسجيل أثناء الدرس", "تنتقل بيانات الكتاب من الرواية السابقة ويُعطى الرقم تلقائياً، فلا تكتب المحررة إلا الجديد.", "form", "فورم تسجيل رواية جديدة وبيانات الكتاب معبأة."),
     ("تفصيل الإسناد", "لكل راوٍ في الإسناد سطر وحالة واضحة: جديد أو مسجل أو مكتمل. وإذا تشابه الاسم مع راوٍ مسجل، تسأل المنصة قبل الربط.", "analysis", "شاشة تحليل الإسناد وفيها الرواة وحالاتهم بجانب محادثة الدرس."),
     ("العلامات المألوفة نفسها", "تحولت ألوان الإكسل إلى نقاط صغيرة بترتيب ثابت، ولها صفحة دليل تشرح كل علامة فلا يحتاج أحد إلى حفظها.", "marks", "صفحة دليل العلامات الملونة وقواعدها.")]),
   dict(kind="wide", id="look", band="night", h="خزانة مخطوطات، لا لوحة أرقام", lead="ورق دافئ وحبر ونحاس في النهار، ومكتبة على ضوء فانوس في الليل. الرقعة للعناوين، وأميري للنصوص، والقاهرة للواجهة.", items=[
     ("home", "الصفحة الرئيسية بثيم المخطوطة الفاتح.", "«المخطوطة»: رق وحبر ونحاس."),
     ("homedark", "الصفحة الرئيسية بثيم المكتبة الداكن.", "«المكتبة في الليل»: أخضر ليلي وضوء فانوس.")]),
   dict(kind="cards", id="decisions", band="b2", h="قرارات التصميم", items=[
     ("الرقم يتغير، والهوية ثابتة", "لكل سجل هوية داخلية لا تتغير. إذا تغير الترتيب ظهر الرقم الجديد في كل مكان، وبقي البحث بالرقم القديم ممكناً."),
     ("تنبيه قبل التغيير الكبير", "قبل إعادة الترقيم تعرض المنصة عدد السجلات التي ستتغير وتطلب التأكيد."),
     ("المحادثة تبقى مع الدرس", "تُحفظ الأسئلة والمراجع والطلبات مع الدرس، وتبقى بالانتظار حتى يُرد عليها.")]),
   dict(kind="split", id="roles", h=f"أنا و{CL}", lead="أعرف هذه المشكلة من الداخل، فأنا طالبة في الدروس نفسها.", items=[
     ("دوري", ["وصف طريقة الدرس كما تحدث فعلاً", "تحديد القواعد والأدوار والصلاحيات", "اعتماد هيكل البيانات والهوية", "مراجعة الشاشات وطلب التعديلات"]),
     (f"دور {CL}", ["ترتيب البريف وهيكل البيانات", "فحص ملف الإكسل وكشف النواقص", "بناء الشاشات بالوضعين الفاتح والداكن"])]),
   dict(kind="live", id="private", band="b2", h="منصة خاصة", note="المحتوى متاح للأعضاء المقبولين فقط، لذلك لا يوجد رابط عام. والشاشات المعروضة هنا ببيانات عينة."),
  ]),
}
def page(lang): return render(SLUG, lang, T[lang], SIZES, "#f3ebda", ICON, FONTS)
