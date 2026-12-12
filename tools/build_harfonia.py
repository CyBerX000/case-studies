"""Builds harfonia/index.html (EN) and harfonia/ar/index.html (AR) from one template.
Run:  python3 tools/build_harfonia.py
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://cyberx000.github.io/case-studies"
PROTO = ("https://www.figma.com/proto/Zo4lWfNxonBTzlYXNBXp75/Hmada_Alshamsi_The-Finale---AFK-Bootcamp--Community-"
         "?node-id=2014-1983&page-id=1%3A135&starting-point-node-id=2014%3A1983&scaling=scale-down-width&content-scaling=fixed&hide-ui=1")
EMBED = "https://www.figma.com/embed?embed_host=share&url=" + (
    PROTO.replace("%", "%25").replace(":", "%3A").replace("/", "%2F").replace("?", "%3F").replace("=", "%3D").replace("&", "%26"))
V = "8"
ARROW = '<svg class="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

T = {
 "en": dict(
  dir="ltr", title="Harfonia — AI Alphabet Learning App for Kids | UI Case Study | Hamda Alshamsi",
  desc="Harfonia is an AI-powered app that makes learning the Arabic and English alphabets fun for kids — lessons with instant pronunciation feedback, games and a level map. A UI case study by Hamda Alshamsi.",
  og_t="Harfonia — AI Alphabet Learning App for Kids", og_d="Arabic and English letters come alive with an AI companion, games and a treasure-filled level map. A UI case study by Hamda Alshamsi.",
  skip="Skip to content", back="← All case studies", view="View prototype ↗",
  by="Made by Hamda Alshamsi", h1="Case study",
  lead="An AI companion that listens, corrects and cheers kids on as they learn to say and write Arabic and English letters.",
  tags=["AI Integrated App", "Education", "Kids · Bilingual"], tags_label="Project tags",
  banner_alt="The Harfonia wordmark behind a phone showing the app's main screen.",
  what_h="What is Harfonia?",
  what="Harfonia is an AI-powered educational app that makes learning the Arabic and English alphabets fun. Kids explore interactive lessons to master pronunciation and letter shapes with playful guidance and games. An AI companion supports every step, offering feedback, encouragement and seamless navigation.",
  sum_h="project summary", ch_h="Challenge",
  ch=["Kids often <b>lose interest</b> because lessons feel repetitive or boring, with a <b>lack of real interactivity</b> — only passive watching or tapping.",
      "<b>No direct feedback</b>, so nothing helps them improve their pronunciation.",
      "<b>Most games focus too much on fun</b>, neglecting the actual learning outcomes."],
  so_h="Solution",
  so=["<b>AI Guide:</b> instant feedback on pronunciation and play.", "<b>Interactive:</b> kids speak, listen and play actively.",
      "<b>Arcade Fun:</b> levels, points and rewards keep them engaged.", "<b>Balanced:</b> learning and fun flow seamlessly together.",
      "<b>Bilingual:</b> Arabic and English alphabets side by side."],
  meta=[("Category", "Education 🎓"), ("My Role", "UI Designer"), ("Tools", "Figma ✨")],
  proc_h="design process", proc=["Research", "Moodboard", "Persona", "Wireframes", "Hi-Fi", "Prototype"],
  mood_h="mood-board", c_label="Color", c1="Turquoise", c2="&amp; Sand", k_label="Keywords",
  kw="#Cozy #Adventurous #Whimsical #RetroArcadeCharm #ModernEnchantment #PlayfulLearning #Joyful #Discovery #Bilingual #Interactive #Fun",
  concept_label="Concept",
  concept="Harfonia’s vibe: a whimsical alphabet world where learning feels like a quest from a dream world. The winding path, glowing buttons and lush scenery invite children into a joyful ritual of discovery. Each icon is a portal — play, stories and settings — all wrapped in vibrant colors and soft shapes. The atmosphere is cozy yet adventurous, blending retro arcade charm with modern enchantment. Harfonia isn’t just an app — it’s a sanctuary where letters come alive, guided by a gentle AI companion and the rhythm of bilingual wonder.",
  mood_alts=["Inspiration: wooden arcade menu with Play, Multiplayer, Shop and Leaders.", "Inspiration: glowing night-garden level path.", "Inspiration: desert, sea and jungle level maps.", "Inspiration: colorful pagoda game world.", "Inspiration: pirate-themed pixel inventory.", "Inspiration: forest inventory with round wooden buttons."],
  type_ar="أبجد هوز", swatches=[("Forest", "#223215", "#fff"), ("Sand", "#C4B49E", "#16200f"), ("Mint", "#A8E2DC", "#16200f")],
  per_h="persona", per_alt="3D illustration of Noura, a young mother in a sand-colored hijab, with her daughter holding an Arabic letter block.",
  per_name="Noura Al-Qahtani", facts=[("Age", "32"), ("Occupation", "Teacher & mother of two"), ("Hometown", "Dammam, KSA")],
  per_quote="“I want my daughter to say her letters correctly in Arabic and English — and actually enjoy practising.”",
  per_bio="Noura’s six-year-old, Jana, is starting school and learning both alphabets at once. Noura wants screen time that teaches something real, gives honest feedback on pronunciation, and keeps Jana motivated without constant help from her.",
  goals_h="Goals", goals=["Help her child pronounce every letter correctly in both languages", "Turn screen time into real learning", "See clear progress and know what to practise next", "Keep her child motivated without sitting beside her all the time"],
  pains_h="Pain Points", pains=["Most apps are passive: watch, tap, repeat", "No one corrects her child’s pronunciation", "Games that are fun but teach very little", "Arabic and English are taught in separate, unrelated apps"],
  wf_h="wire-frames", wf_l="Low-fidelity layouts for the main screen, the two language homes, the level map, a lesson and settings.",
  wf_alts=["Wireframe: main screen", "Wireframe: language home", "Wireframe: lesson grid", "Wireframe: level map", "Wireframe: letter lesson", "Wireframe: settings"],
  hifi_h="hi-fi", hifi_l="The final screens and what each one does.",
  blocks=[
   ("01 — Main & introductory", "Main & introductory", "These pages offer essential guidance and support — learn about Harfonia, adjust your settings and find answers to common questions. A cozy corner for clarity, care and connection.",
    ["Settings grouped into collapsible sections", "Help and FAQ sections written in simple language", "A short welcome explains how lessons, training and exercises work"],
    "three", ["intro1", "intro2", "intro3"], ["Settings", "Help and support", "About Harfonia"]),
   ("02 — Main page", "Main page", "The main page’s atmosphere is cozy yet adventurous, blending retro arcade charm with modern enchantment. It gathers all the essentials — parental controls, game information, guidance, support, FAQs and social links. At its heart, the Play button offers a joyful click, inviting users to step into the adventure.",
    ["The big turquoise Play button is the clear first action", "Info, settings and support sit around it as smaller round buttons", "Floating ABC and أبجد letters hint at the two languages"],
    "", ["main"], ["Harfonia main page with a big Play button"]),
   ("03 — Arabic home page", "Arabic home page", "Arabic and English alphabet and phonics lessons are organized into separate sections, with the home page divided into two parts — one for English and one for Arabic. Each section offers three options: Lessons, Training and Exercises.",
    ["A desert oasis backdrop gives the Arabic section its own culture and mood", "Exercises stay locked until the matching lessons are done", "The language switch is always one tap away at the top"],
    "", ["homeAr"], ["Arabic home page: Lessons, Training and Exercises"]),
   ("04 — English home page", "English home page", "Training is the educational gaming part of the app, making learning playful and interactive. The English and Arabic sections each feature distinct backgrounds, creating atmospheres tailored to their language and culture.",
    ["A lush garden backdrop for the English section", "The same three-button layout in both languages, so kids always know where to go", "Large, rounded buttons sized for small fingers"],
    "", ["homeEn"], ["English home page: Lessons, Trainings and Exercises"]),
   ("05 — Arabic lesson", "Arabic lesson", "The Arabic lesson page shows the letter at the centre, and the AI agent starts the lesson as soon as the child enters. The child can practise again and again until mastery. Below the letter are two buttons: one to record their voice while pronouncing the letter, and another to replay the recording, so both the child and the AI agent can listen, give feedback and correct mistakes.",
    ["A huge letter is the only focus on the screen", "Lips = record, ear = listen: icons kids understand without reading", "A progress bar shows how close they are to passing the level"],
    "", ["lesson"], ["Arabic lesson for the letter خ"]),
   ("06 — Levels map", "English levels map", "Here is an example of the levels map — the English map. Levels follow the alphabet lessons, with treasure chests placed along the path to keep children motivated. Collecting these chests adds excitement to the journey, keeping the app playful while supporting continuous educational progress.",
    ["Completed levels turn into check marks along a glowing path", "Stars show how well each letter was pronounced (1–3)", "Treasure chests reward progress between levels"],
    "", ["levels"], ["English levels map with treasure chests"]),
  ],
  learn_h="what I learned",
  learn=[("Design for little hands", "Big round buttons, icons instead of words and one clear action per screen made the app usable for kids who can’t read yet."),
         ("Two cultures, one system", "Giving Arabic and English their own scenery — while keeping the same layout — helped kids switch languages without getting lost."),
         ("Next steps", "Turn Harfonia into a real web app with live AI pronunciation feedback, and test it with children and parents.")],
  proto_h="prototype", try_h="Try it yourself",
  try_p="Tap through Harfonia — from the main page into the Arabic and English sections — in the interactive Figma prototype. It works on desktop and on your phone.",
  play="▶ Play prototype here", loaded="Prototype loaded ✓", full="Open full screen ↗", proto_alt="Harfonia main page", proto_title="Harfonia interactive prototype",
  thanks="thank you for your time", love="Made with love ❤️", credit="A UI case study by Hamda Alshamsi",
  all="All case studies", top="Back to top ↑", foot_label="Footer",
 ),
 "ar": dict(
  dir="rtl", title="حرفونيا — تطبيق تعليم الحروف للأطفال بالذكاء الاصطناعي | دراسة حالة | حمدة الشامسي",
  desc="حرفونيا تطبيق يعتمد على الذكاء الاصطناعي ويجعل تعلّم الحروف العربية والإنجليزية ممتعاً للأطفال — دروس مع تصحيح فوري للنطق، وألعاب، وخريطة مستويات. دراسة حالة في تصميم الواجهات من حمدة الشامسي.",
  og_t="حرفونيا — تطبيق تعليم الحروف للأطفال", og_d="الحروف العربية والإنجليزية تنبض بالحياة مع رفيق ذكي وألعاب وخريطة مستويات مليئة بالكنوز. دراسة حالة من حمدة الشامسي.",
  skip="انتقل إلى المحتوى", back="→ جميع دراسات الحالة", view="جرّب النموذج ↗",
  by="من تصميم حمدة الشامسي", h1="دراسة حالة",
  lead="رفيق ذكي يستمع للطفل ويصحّح نطقه ويشجّعه وهو يتعلّم نطق الحروف العربية والإنجليزية وكتابتها.",
  tags=["تطبيق بالذكاء الاصطناعي", "تعليم", "أطفال · ثنائي اللغة"], tags_label="وسوم المشروع",
  banner_alt="كلمة Harfonia بخط كبير خلف جوال يعرض الصفحة الرئيسية للتطبيق.",
  what_h="ما هو حرفونيا؟",
  what="حرفونيا تطبيق تعليمي يعتمد على الذكاء الاصطناعي ويجعل تعلّم الحروف العربية والإنجليزية ممتعاً. يستكشف الأطفال دروساً تفاعلية لإتقان نطق الحروف وأشكالها بإرشاد مرح وألعاب. ويرافقهم رفيق ذكي في كل خطوة، يقدّم الملاحظات والتشجيع ويسهّل التنقل.",
  sum_h="ملخص المشروع", ch_h="التحدي",
  ch=["كثيراً ما <b>يفقد الأطفال اهتمامهم</b> لأن الدروس مكررة أو مملة، مع <b>غياب التفاعل الحقيقي</b> — مجرد مشاهدة أو ضغط.",
      "<b>لا توجد ملاحظات مباشرة</b>، فلا شيء يساعدهم على تحسين نطقهم.",
      "<b>معظم الألعاب تركّز على المتعة</b> وتهمل نتائج التعلّم الفعلية."],
  so_h="الحل",
  so=["<b>مرشد ذكي:</b> ملاحظات فورية على النطق واللعب.", "<b>تفاعلي:</b> الطفل يتكلم ويستمع ويلعب بنشاط.",
      "<b>متعة الألعاب:</b> مستويات ونقاط ومكافآت تحافظ على حماسه.", "<b>متوازن:</b> التعلّم والمتعة يسيران معاً بانسجام.",
      "<b>ثنائي اللغة:</b> الحروف العربية والإنجليزية جنباً إلى جنب."],
  meta=[("الفئة", "تعليم 🎓"), ("دوري", "مصممة واجهات"), ("الأدوات", "<span class=\"ltr\">Figma</span> ✨")],
  proc_h="مراحل التصميم", proc=["البحث", "لوحة الإلهام", "الشخصية", "المخططات الأولية", "التصميم النهائي", "النموذج التفاعلي"],
  mood_h="لوحة الإلهام", c_label="الألوان", c1="فيروزي", c2="ورملي", k_label="كلمات مفتاحية",
  kw="#دافئ #مغامر #خيالي #سحر_الألعاب_القديمة #سحر_عصري #تعلّم_مرح #بهجة #اكتشاف #ثنائي_اللغة #تفاعلي #متعة",
  concept_label="الفكرة",
  concept="روح حرفونيا: عالم حروف خيالي يصبح فيه التعلّم مغامرة من عالم الأحلام. المسار المتعرّج والأزرار المضيئة والطبيعة الخضراء تدعو الأطفال إلى طقس مبهج من الاكتشاف. كل أيقونة بوابة — اللعب والقصص والإعدادات — ملفوفة بألوان زاهية وأشكال ناعمة. الأجواء دافئة ومغامِرة في آن واحد، تمزج سحر ألعاب الأركيد القديمة بسحر عصري. حرفونيا ليس مجرد تطبيق — بل ملاذ تنبض فيه الحروف بالحياة، يرشده رفيق ذكي لطيف وإيقاع لغتين.",
  mood_alts=["مصدر إلهام: قائمة لعبة خشبية بأزرار لعب ومتجر ومتصدرين.", "مصدر إلهام: مسار مستويات في حديقة ليلية مضيئة.", "مصدر إلهام: خرائط مستويات صحراوية وبحرية واستوائية.", "مصدر إلهام: عالم لعبة ملوّن بمعبد شرقي.", "مصدر إلهام: قائمة مقتنيات بأسلوب البكسل وطابع القراصنة.", "مصدر إلهام: قائمة مقتنيات في غابة بأزرار خشبية دائرية."],
  type_ar="أبجد هوز", swatches=[("أخضر الغابة", "#223215", "#fff"), ("رملي", "#C4B49E", "#16200f"), ("نعناعي", "#A8E2DC", "#16200f")],
  per_h="الشخصية", per_alt="رسمة ثلاثية الأبعاد لنورة، أم شابة بحجاب رملي، مع ابنتها التي تحمل مكعب حرف عربي.",
  per_name="نورة القحطاني", facts=[("العمر", "٣٢"), ("المهنة", "معلمة وأم لطفلين"), ("المدينة", "الدمام")],
  per_quote="«أريد أن تنطق ابنتي حروفها بشكل صحيح بالعربي والإنجليزي — وأن تستمتع فعلاً بالتمرين.»",
  per_bio="ابنة نورة، جنى، عمرها ست سنوات وبدأت المدرسة وتتعلّم الأبجديتين معاً. تريد نورة وقت شاشة يعلّم شيئاً حقيقياً، ويعطي ملاحظات صادقة على النطق، ويحافظ على حماس جنى دون أن تحتاج مساعدتها طوال الوقت.",
  goals_h="الأهداف", goals=["مساعدة طفلتها على نطق كل حرف بشكل صحيح باللغتين", "تحويل وقت الشاشة إلى تعلّم حقيقي", "رؤية تقدّم واضح ومعرفة ما يجب التمرّن عليه بعد ذلك", "الحفاظ على حماس طفلتها دون الجلوس بجانبها طوال الوقت"],
  pains_h="نقاط الألم", pains=["معظم التطبيقات سلبية: شاهد، اضغط، كرّر", "لا أحد يصحّح نطق طفلتها", "ألعاب ممتعة لكنها لا تعلّم إلا القليل", "العربي والإنجليزي يُدرَّسان في تطبيقات منفصلة لا رابط بينها"],
  wf_h="المخططات الأولية", wf_l="مخططات بسيطة للشاشة الرئيسية، وصفحتي اللغتين، وخريطة المستويات، ودرس الحرف، والإعدادات.",
  wf_alts=["مخطط: الشاشة الرئيسية", "مخطط: صفحة اللغة", "مخطط: شبكة الدروس", "مخطط: خريطة المستويات", "مخطط: درس الحرف", "مخطط: الإعدادات"],
  hifi_h="التصميم النهائي", hifi_l="الشاشات النهائية ووظيفة كل واحدة منها.",
  blocks=[
   ("٠١ — الصفحات التعريفية", "الصفحات الرئيسية والتعريفية", "تقدّم هذه الصفحات الإرشاد والدعم الأساسي — تعرّف على حرفونيا، واضبط إعداداتك، وابحث عن إجابات الأسئلة الشائعة. ركن دافئ للوضوح والاهتمام والتواصل.",
    ["الإعدادات مقسّمة إلى أقسام قابلة للطي", "أقسام المساعدة والأسئلة الشائعة بلغة بسيطة", "ترحيب قصير يشرح الدروس والتدريبات والتمارين"],
    "three", ["intro1", "intro2", "intro3"], ["الإعدادات", "المساعدة والدعم", "عن حرفونيا"]),
   ("٠٢ — الصفحة الرئيسية", "الصفحة الرئيسية", "أجواء الصفحة الرئيسية دافئة ومغامِرة، تمزج سحر ألعاب الأركيد القديمة بسحر عصري. تجمع كل الأساسيات — أدوات الأهل، ومعلومات اللعبة، والإرشاد، والدعم، والأسئلة الشائعة، وروابط التواصل. وفي قلبها زر اللعب يدعو بضغطة مبهجة لدخول المغامرة.",
    ["زر اللعب الفيروزي الكبير هو الخطوة الأولى الواضحة", "المعلومات والإعدادات والدعم حوله كأزرار دائرية أصغر", "حروف <span class=\"ltr\">ABC</span> و«أبجد» العائمة تلمّح إلى اللغتين"],
    "", ["main"], ["الصفحة الرئيسية لحرفونيا بزر لعب كبير"]),
   ("٠٣ — الصفحة العربية", "الصفحة الرئيسية العربية", "دروس الحروف والأصوات العربية والإنجليزية منظمة في أقسام منفصلة، والصفحة الرئيسية مقسومة إلى جزأين — واحد للإنجليزية وآخر للعربية. ويقدّم كل قسم ثلاثة خيارات: الدروس، والتدريبات، والتمارين.",
    ["خلفية واحة صحراوية تمنح القسم العربي ثقافته وأجواءه الخاصة", "التمارين مقفلة حتى ينهي الطفل الدروس المرتبطة بها", "زر تغيير اللغة دائماً على بُعد ضغطة في الأعلى"],
    "", ["homeAr"], ["الصفحة العربية: الدروس والتدريبات والتمارين"]),
   ("٠٤ — الصفحة الإنجليزية", "الصفحة الرئيسية الإنجليزية", "التدريبات هي الجزء التعليمي القائم على الألعاب، وتجعل التعلّم مرحاً وتفاعلياً. ولكل من القسمين العربي والإنجليزي خلفية مختلفة، تصنع أجواء تناسب لغته وثقافته.",
    ["خلفية حديقة خضراء للقسم الإنجليزي", "التخطيط نفسه بثلاثة أزرار في اللغتين، فيعرف الطفل طريقه دائماً", "أزرار كبيرة ودائرية تناسب الأصابع الصغيرة"],
    "", ["homeEn"], ["الصفحة الإنجليزية: الدروس والتدريبات والتمارين"]),
   ("٠٥ — درس الحرف", "درس حرف عربي", "تعرض صفحة الدرس العربي الحرف في المنتصف، ويبدأ الرفيق الذكي الدرس بمجرد دخول الطفل. يستطيع الطفل التمرّن مراراً حتى يتقن الحرف. وتحت الحرف زرّان: الأول لتسجيل صوته وهو ينطق الحرف، والثاني لإعادة تشغيل التسجيل ليستمع الطفل والرفيق الذكي معاً، فيقدّم الملاحظات ويصحّح الأخطاء.",
    ["حرف كبير هو محور الشاشة الوحيد", "الشفاه = تسجيل، الأذن = استماع: أيقونات يفهمها الطفل دون قراءة", "شريط تقدّم يوضح كم بقي لاجتياز المستوى"],
    "", ["lesson"], ["درس حرف الخاء"]),
   ("٠٦ — خريطة المستويات", "خريطة المستويات الإنجليزية", "هذا مثال على خريطة المستويات — خريطة القسم الإنجليزي. المستويات مقسّمة حسب دروس الحروف، وعلى طول المسار صناديق كنز تحافظ على حماس الأطفال. جمع هذه الصناديق يضيف إثارة للرحلة، فيبقى التطبيق مرحاً مع دعم تقدّم تعليمي مستمر.",
    ["المستويات المكتملة تتحول إلى علامات صح على مسار مضيء", "النجوم توضح مدى إتقان نطق كل حرف (١–٣)", "صناديق الكنز تكافئ التقدّم بين المستويات"],
    "", ["levels"], ["خريطة المستويات الإنجليزية مع صناديق الكنز"]),
  ],
  learn_h="ماذا تعلّمت",
  learn=[("صمّم للأيدي الصغيرة", "الأزرار الكبيرة الدائرية، والأيقونات بدل الكلمات، وفعل واحد واضح في كل شاشة، جعلت التطبيق سهلاً لأطفال لا يقرؤون بعد."),
         ("ثقافتان ونظام واحد", "منح العربي والإنجليزي مشهداً خاصاً بكل منهما — مع الحفاظ على التخطيط نفسه — ساعد الأطفال على التبديل بين اللغتين دون أن يضيعوا."),
         ("الخطوات القادمة", "تحويل حرفونيا إلى تطبيق ويب حقيقي يقدّم ملاحظات فورية على النطق بالذكاء الاصطناعي، واختباره مع الأطفال والأهل.")],
  proto_h="النموذج التفاعلي", try_h="جرّبه بنفسك",
  try_p="تنقّل في حرفونيا — من الصفحة الرئيسية إلى القسمين العربي والإنجليزي — داخل نموذج <span class=\"ltr\">Figma</span> التفاعلي. يعمل على الكمبيوتر وعلى جوالك.",
  play="▶ شغّل النموذج هنا", loaded="تم تشغيل النموذج ✓", full="افتحه بملء الشاشة ↗", proto_alt="الصفحة الرئيسية لحرفونيا", proto_title="نموذج حرفونيا التفاعلي",
  thanks="شكراً لوقتك", love="صُنع بحب ❤️", credit="دراسة حالة في تصميم الواجهات من حمدة الشامسي",
  all="جميع دراسات الحالة", top="العودة للأعلى ↑", foot_label="روابط التذييل",
 ),
}

def page(lang):
    t = T[lang]; ar = lang == "ar"
    up = "../../" if ar else "../"
    img = "../img/" if ar else "img/"
    url = f"{BASE}/harfonia/ar/" if ar else f"{BASE}/harfonia/"
    en_href, ar_href = ("../", "./") if ar else ("./", "ar/")
    a_en = ' class="is-active" aria-current="page"' if not ar else ""
    a_ar = ' class="is-active" aria-current="page"' if ar else ""
    toggle = (f'<nav class="lang-toggle" data-pos="{1 if ar else 0}" aria-label="Language / اللغة"><span class="lang-thumb" aria-hidden="true"></span>'
              f'<a href="{en_href}" lang="en" hreflang="en"{a_en}>EN</a><a href="{ar_href}" lang="ar" hreflang="ar"{a_ar}>عربي</a></nav>')
    num = (lambda i: "".join("٠١٢٣٤٥٦٧٨٩"[int(c)] for c in str(i).zfill(2))) if ar else (lambda i: str(i).zfill(2))
    d = lambda i: f' data-delay="{i % 3}"' if i % 3 else ""
    li = lambda items: "".join(f"<li>{x}</li>" for x in items)

    pills = "".join(f'<li class="pill{" pill--solid" if i == 0 else ""}">{x}</li>' for i, x in enumerate(t["tags"]))
    metas = "".join(f'<div class="card meta reveal"{d(i)}><dt class="k">{k}</dt><dd class="v" style="margin:0">{v}</dd></div>' for i, (k, v) in enumerate(t["meta"]))
    procs = "".join(f'<li class="card step reveal"{d(i)}><span class="n">{num(i+1)}</span><span class="t">{s}</span></li>' for i, s in enumerate(t["proc"]))
    mood = "".join(f'<img class="{c}" src="{img}mood{i+1}.webp" loading="lazy" alt="{escape(a)}">' for i, (c, a) in enumerate(zip("abcdef", t["mood_alts"])))
    sw = "".join(f'<div class="swatch" style="background:{h};color:{fg}"><b>{n}</b><span class="ltr">{h}</span></div>' for n, h, fg in t["swatches"])
    facts = "".join(f'<div><p class="k">{k}</p><p class="v">{v}</p></div>' for k, v in t["facts"])
    wfs = "".join(f'<img class="reveal"{d(i)} src="{img}wf{i+1}.webp" width="366" height="792" loading="lazy" alt="{escape(a)}">' for i, a in enumerate(t["wf_alts"]))
    blocks = []
    for i, (lab, h, p, bul, cls, ims, alts) in enumerate(t["blocks"]):
        rev = " shot--rev shot--alt" if i % 2 else ""
        figs = "".join(f'<figure class="screen" style="margin:0"><img src="{img}{n}.webp" width="390" height="800" loading="lazy" alt="{escape(a)}"></figure>' for n, a in zip(ims, alts))
        blocks.append(f'''
        <article class="shot{rev} reveal">
          <div class="shot__text"><p class="shot__label">{lab}</p><h3 class="h3">{h}</h3><p>{p}</p><ul class="bullets">{li(bul)}</ul></div>
          <div class="shot__screens {cls}" data-journey-point>{figs}</div>
        </article>''')
    learns = "".join(f'<article class="card reveal"{d(i)}><h3 class="h4">{h}</h3><p class="muted">{p}</p></article>' for i, (h, p) in enumerate(t["learn"]))
    fonts = ("family=Readex+Pro:wght@300;400;500;600;700&family=Alexandria:wght@400;500;600;700&family=Montserrat:wght@500;600" if ar
             else "family=Alexandria:wght@400;500;600;700&family=Montserrat:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Readex+Pro:wght@400;500")
    rtl_css = f'\n  <link rel="stylesheet" href="{up}assets/css/rtl.css?v={V}">' if ar else ""
    css_proj = "../harfonia.css" if ar else "harfonia.css"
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
  <link rel="alternate" hreflang="en" href="{BASE}/harfonia/">
  <link rel="alternate" hreflang="ar" href="{BASE}/harfonia/ar/">
  <link rel="alternate" hreflang="x-default" href="{BASE}/harfonia/">
  <meta name="theme-color" content="#208d6e">
  <meta property="og:type" content="article">{'''
  <meta property="og:locale" content="ar_SA">''' if ar else ""}
  <meta property="og:title" content="{escape(t["og_t"])}">
  <meta property="og:description" content="{escape(t["og_d"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}/harfonia/img/og.jpg">
  <meta property="og:image:width" content="1560">
  <meta property="og:image:height" content="832">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='30' fill='%2326A2A0' stroke='%23223215' stroke-width='4'/%3E%3Cpath d='M26 20l18 12-18 12z' fill='%23223215'/%3E%3C/svg%3E">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{up}assets/css/base.css?v={V}">
  <link rel="stylesheet" href="{css_proj}?v={V}">{rtl_css}
  <script type="application/ld+json">{{"@context":"https://schema.org","@type":"CreativeWork","name":"{t["og_t"]}","author":{{"@type":"Person","name":"{author}"}},"image":"{BASE}/harfonia/img/og.jpg","inLanguage":"{lang}"}}</script>
</head>
<body>
<a class="skip-link" href="#main">{t["skip"]}</a>
<header class="topbar">
  <div class="wrap">
    <a class="back" href="{home_link}">{t["back"]}</a>
    <div class="topbar__end"><a href="#prototype">{t["view"]}</a>{toggle}</div>
  </div>
</header>

<main id="main">
  <section class="hero" aria-labelledby="title">
    <div class="wrap">
      <div class="hero__text">
        <p class="eyebrow">{t["by"]}</p>
        <img class="hero__logo" src="{img}logo.webp" width="788" height="283" alt="Harfonia" dir="ltr">
        <h1 id="title" class="h1">{t["h1"]}</h1>
        <p class="lead" style="color:#eaf7f3">{t["lead"]}</p>
        <ul class="pills" aria-label="{t["tags_label"]}">{pills}</ul>
      </div>
      <div class="hero__phones" aria-hidden="true">
        <img class="pa" src="{img}phoneA.webp" width="481" height="906" alt="">
        <img class="pb" src="{img}phoneB.webp" width="532" height="972" alt="">
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="what">
    <div class="wrap">
      <div class="intro reveal">
        <picture class="banner">
          <source media="(max-width: 600px)" srcset="{img}banner-sm.webp" width="700" height="518">
          <img src="{img}banner.webp" width="1560" height="832" loading="lazy" alt="{escape(t["banner_alt"])}">
        </picture>
        <h2 id="what">{t["what_h"]}</h2>
        <div class="card"><p>{t["what"]}</p></div>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="summary">
    <div class="wrap">
      <div class="glass stack">
        <h2 id="summary" class="section-title reveal">{t["sum_h"]} <span class="star" aria-hidden="true">*</span></h2>
        <div class="grid grid-2">
          <article class="card reveal"><h3 class="h3">{t["ch_h"]}</h3><ul class="bullets muted">{li(t["ch"])}</ul></article>
          <article class="card solution reveal" data-delay="1"><h3 class="h3">{t["so_h"]}</h3><ul class="bullets">{li(t["so"])}</ul></article>
        </div>
        <dl class="grid grid-3" style="margin:0">{metas}</dl>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="process">
    <div class="wrap">
      <div class="process-band stack">
        <h2 id="process" class="section-title reveal">{t["proc_h"]} <span class="star" aria-hidden="true">*</span></h2>
        <ol class="grid grid-6" style="padding:0;list-style:none;margin:0">{procs}</ol>
      </div>
    </div>
  </section>

  <section class="band light" aria-labelledby="mood">
    <div class="wrap stack">
      <h2 id="mood" class="section-title reveal">{t["mood_h"]} <span class="star" aria-hidden="true">*</span></h2>
      <div class="concept reveal">
        <div>
          <p class="label">{t["c_label"]}</p>
          <p class="colors"><span class="c1">{t["c1"]}</span> <span class="c2">{t["c2"]}</span></p>
          <p class="label" style="margin-top:22px">{t["k_label"]}</p>
          <p class="tags">{t["kw"]}</p>
        </div>
        <div><p class="label">{t["concept_label"]}</p><p>{t["concept"]}</p></div>
      </div>
      <div class="mood-grid reveal">{mood}</div>
      <div class="type-row reveal">
        <div class="type-card"><span class="aa" aria-hidden="true">Aa</span><span class="ar" lang="ar" dir="rtl">{t["type_ar"]}</span><span class="brand ltr" style="font-size:var(--fs-h4)">Alexandria</span></div>
        {sw}
      </div>
    </div>
  </section>

  <section class="band persona-band" aria-labelledby="persona">
    <div class="wrap stack">
      <h2 id="persona" class="section-title reveal">{t["per_h"]} <span class="star" aria-hidden="true">*</span></h2>
      <article class="card persona-card reveal">
        <img class="avatar" src="{img}persona.webp" width="240" height="240" loading="lazy" alt="{escape(t["per_alt"])}">
        <div class="stack" style="gap:12px">
          <h3 class="h3">{t["per_name"]}</h3>
          <div class="facts">{facts}</div>
          <p class="quote">{t["per_quote"]}</p>
          <p class="muted">{t["per_bio"]}</p>
        </div>
      </article>
      <div class="grid grid-2">
        <article class="card goal-card reveal"><h3 class="h4">{t["goals_h"]}</h3><ul class="bullets">{li(t["goals"])}</ul></article>
        <article class="card goal-card reveal" data-delay="1"><h3 class="h4">{t["pains_h"]}</h3><ul class="bullets">{li(t["pains"])}</ul></article>
      </div>
    </div>
  </section>

  <section class="band wire-band" aria-labelledby="wire">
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
          <div class="phone"><img src="{img}main.webp" width="390" height="801" loading="lazy" alt="{t["proto_alt"]}"></div>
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
    (ROOT / "harfonia" / "ar").mkdir(parents=True, exist_ok=True)
    (ROOT / "harfonia" / "index.html").write_text(page("en"), encoding="utf-8")
    (ROOT / "harfonia" / "ar" / "index.html").write_text(page("ar"), encoding="utf-8")
    print("built harfonia EN + AR")
