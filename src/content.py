"""Every word on the site and in the PDF, English and Arabic side by side.

A text is a pair: (English, Arabic). Edit here, then run `python3 src/build.py`.
To add a project, append a dict to PROJECTS; the home page, the case study
page, the navigation between projects and the PDF all pick it up.
"""

SITE = {
    "url": "https://ahmad-al-zuhair.netlify.app",
    "name": ("Ahmad Al-Zuhair", "أحمد الزهير"),
    "email": "ahmadyalzuhair@gmail.com",
    "linkedin": "https://linkedin.com/in/a-zuhair",
    "github": "https://github.com/AYZuhair",
    "job": ("Full stack developer", "مطور ويب وتطبيقات Full Stack"),
    "title": ("Ahmad Al-Zuhair | Full stack developer in Iraq", "أحمد الزهير | مبرمج ومطور Full Stack في العراق"),
    "description": (
        "Full stack developer based in Iraq. I design and build websites, iPhone and Android apps in Arabic and English. See six projects with real screens.",
        "مبرمج ومطور Full Stack مقيم في العراق. أصمم وأبرمج مواقع الويب وتطبيقات آيفون وأندرويد بالعربية والإنجليزية. شاهد ستة مشاريع بلقطات حقيقية.",
    ),
    "headline": (
        "I build apps people teach, study and work with.",
        "أبني تطبيقات يدرّس بها الناس ويذاكرون ويعملون.",
    ),
    "intro": (
        "I'm a full stack developer in Iraq who also builds AI features. I design, animate and build the screens, help with the backend and connect the two, for web, iPhone and Android, in Arabic as well as English.",
        "أنا مطور Full Stack في العراق، أبني أيضًا ميزات الذكاء الاصطناعي. أصمم الشاشات وأحرّكها وأبنيها، وأساعد في الخادم وأربط بينهما، للويب وآيفون وأندرويد، بالعربية والإنجليزية.",
    ),
}

UI = {
    "work": ("Work", "الأعمال"), "about": ("About", "نبذة"), "contact": ("Contact", "تواصل"),
    "pdf": ("Portfolio PDF", "ملف PDF"), "lang": ("العربية", "English"),
    "read": ("Read the case study", "اقرأ دراسة الحالة"),
    "visit": ("Visit", "زيارة"),
    "by": ("Made at", "أُنجز في"), "role": ("My part", "دوري"), "status": ("Status", "الحالة"), "platforms": ("Runs on", "يعمل على"),
    "stack": ("Built with", "بُني باستخدام"), "since": ("When", "متى"),
    "next": ("Next project", "المشروع التالي"), "back": ("All work", "كل الأعمال"),
    "film": ("Play the film", "شغّل الفيلم"), "skip": ("Skip to content", "تخطَّ إلى المحتوى"),
    "earlier": ("Earlier work", "أعمال سابقة"),
    "years": ("Work and study, drawn to scale", "العمل والدراسة بمقياس زمني"), "experience": ("Experience", "الخبرة"), "education": ("Education", "التعليم"), "skills": ("What I work with", "الأدوات التي أعمل بها"),
    "contact_h": ("Tell me what you're building.", "حدّثني عمّا تبنيه."),
    "copy": ("Copy address", "نسخ العنوان"), "copied": ("Copied", "تم النسخ"),
    "clock": ("Right now in Iraq it's", "الساعة الآن في العراق"),
    "mail": ("Email me", "راسلني"),
    "cv": ("Download my CV", "تنزيل السيرة الذاتية"),
    "asked": ("Before you write", "قبل أن تراسلني"),
    "indev": ("In development", "قيد التطوير"),
    "notfound": ("That page isn't here.", "هذه الصفحة غير موجودة."),
}

ABOUT_LINE = ("Trained in Malaysia. On a team in Cairo. Based in Iraq.", "درستُ في ماليزيا. فريقي في القاهرة. وأعمل من العراق.")
ABOUT = (
    "I earned two engineering degrees and held three jobs over the same years: an IT helpdesk, an AI internship, and the team behind the products on this page. My part is usually what you notice first: the layout, the colour and the way things move. Arabic gets the same care as English, because many of the people I design for read from the right.",
    "حصلتُ على شهادتين في الهندسة وعملتُ في ثلاث وظائف خلال السنوات نفسها: مكتب دعم تقني، ثم تدريب في الذكاء الاصطناعي، ثم الفريق الذي بنى منتجات هذه الصفحة. دوري غالبًا هو أول ما تلاحظه: التخطيط واللون والحركة. وتنال العربية العناية نفسها التي تنالها الإنجليزية، فكثير ممن أصمم لهم يقرؤون من اليمين.",
)

# From Ahmad's CV of December 2026. Drawn to scale: (first month, month after the last), counted from January 2021. None = still going.
YEARS = (2021, 2027)
TIMELINE = [
    ((40, 72), ("May 2024 to December 2026", "مايو 2024 إلى ديسمبر 2026"), ("Full Stack Developer, AI Development", "مطور متكامل وذكاء اصطناعي"), ("Sigma Z Line, Cairo, remote", "Sigma Z Line، القاهرة، عن بُعد"),
     ("Design and animation for every product here, front end with the team, plus backend work and connecting the two.", "التصميم والحركة لكل المنتجات المعروضة هنا، والواجهات مع الفريق، مع المساعدة في الخادم والربط بينهما.")),
    ((44, 50), ("September 2024 to February 2025", "سبتمبر 2024 إلى فبراير 2025"), ("Junior AI Ops Engineer, internship", "مهندس عمليات ذكاء اصطناعي، تدريب"), ("Devan & Company, Kuala Lumpur", "Devan & Company، كوالالمبور"),
     ("Cut a chatbot's response times by about 60% and shipped a support chatbot for a pet air travel company.", "خفضت زمن استجابة روبوت محادثة بنحو 60%، وأطلقت روبوت دعم لشركة سفر جوي للحيوانات الأليفة.")),
    ((16, 24), ("May to December 2022", "مايو إلى ديسمبر 2022"), ("Technical Assistant, part-time", "مساعد تقني، دوام جزئي"), ("Asia Pacific University, Kuala Lumpur", "جامعة آسيا والمحيط الهادئ، كوالالمبور"),
     ("Worked the IT helpdesk and set up computer labs.", "عملت في مكتب الدعم التقني وجهّزت مختبرات الحاسوب.")),
    ((0, 72), ("2021 to 2026", "2021 إلى 2026"), ("Two engineering degrees", "شهادتان في الهندسة"), ("Asia Pacific University and De Montfort University", "جامعة آسيا والمحيط الهادئ وجامعة دي مونتفورت"),
     ("Bachelor of Engineering in Computer Engineering, and Master of Engineering.", "بكالوريوس هندسة الحاسوب، وماجستير الهندسة.")),
]
SKILLS = [
    (("Apps", "التطبيقات"), "React, React Native, Expo, Next.js, Angular, Ionic"),
    (("Design and motion", "التصميم والحركة"), "Layout, colour, animation, GSAP, Three.js"),
    (("Servers and data", "الخوادم والبيانات"), "Node.js, NestJS, Express, Django, Flask, PostgreSQL, WebSockets"),
    (("AI", "الذكاء الاصطناعي"), "RAG, vector search, OCR, speech, AI agents, chatbots"),
    (("Languages", "لغات البرمجة"), "TypeScript, JavaScript, Python, SQL"),
]

EARLIER = [
    ("Kooper AI", ("A library of writing and marketing agents behind one chat screen. Built with Angular and NestJS.",
                   "مكتبة وكلاء للكتابة والتسويق خلف شاشة محادثة واحدة. مبنية بـ Angular وNestJS."), "https://kooperai.netlify.app"),
    ("Mazraty", ("A mobile app for watching over a farm from a distance, with live readings and alerts.", "تطبيق جوال لمتابعة المزرعة عن بُعد، بقراءات مباشرة وتنبيهات."), ""),
    ("Tareekna", ("Ride sharing with live tracking and fare estimates, across rider, driver and admin apps.", "مشاركة رحلات بتتبع مباشر وتقدير للأجرة، في تطبيقات للراكب والسائق والإدارة."), ""),
    ("SZFD", ("A company website with a built-in AI assistant.", "موقع شركة بمساعد ذكاء اصطناعي مدمج."), ""),
]

# Short answers people and answer engines look for. (question, answer, [(link text, address)])
ASKED = [
    (("Where are you based?", "أين تقيم؟"),
     ("In Iraq. My team at Sigma Z Line was in Cairo and I worked with them remotely, so working at a distance is normal for me.",
      "في العراق. كان فريقي في Sigma Z Line في القاهرة وعملت معه عن بُعد، فالعمل عن بُعد أمر معتاد لي."), []),
    (("What can you build?", "ماذا تبني؟"),
     ("Websites, web apps, and apps for iPhone and Android. I design the screens, animate them and write the front end, then help with the backend and connect the two.",
      "مواقع الويب وتطبيقاتها، وتطبيقات آيفون وأندرويد. أصمم الشاشات وأحرّكها وأبرمج الواجهة، ثم أساعد في الخادم وأربط بينهما."), []),
    (("Do you build in Arabic?", "هل تبني بالعربية؟"),
     ("Yes. Arabic is my first language. G.A.R.D, Taalomy, IG-AIM and the Sigma Z Line site all run in Arabic and English, and the whole layout turns right to left.",
      "نعم، العربية لغتي الأم. يعمل G.A.R.D وتعلمي وIG-AIM وموقع Sigma Z Line بالعربية والإنجليزية، وينقلب التخطيط كاملًا من اليمين إلى اليسار."), []),
    (("Which of these can I open now?", "أي هذه المشاريع يمكنني فتحه الآن؟"),
     ("Four of them are live:", "أربعة منها متاحة الآن:"),
     [(("Taalomy Student", "تعلمي للطالب"), "https://student.taalomy.com"), (("Taalomy Lecturer", "تعلمي للمحاضر"), "https://lecturer.taalomy.com"), (("IG-AIM", "IG-AIM"), "https://ig-aim.com"), (("Sigma Z Line", "Sigma Z Line"), "https://www.sigmaz-line.com")]),
]

PROJECTS = [
    {
        "slug": "gard", "kind": ("voice assistant app", "تطبيق مساعد صوتي"), "name": ("G.A.R.D", "G.A.R.D"), "theme": "gard", "logo": "gard",
        "line": ("A voice assistant that gets on with it.", "مساعد صوتي يُنجز ولا يكتفي بالكلام."),
        "summary": (
            "You talk, it handles your tasks, notes, reminders and mail. It runs on iPhone, Android and Mac, and our own team uses it at Sigma Z Line.",
            "تتحدث إليه فيتولى مهامك وملاحظاتك وتذكيراتك وبريدك. يعمل على آيفون وأندرويد وماك، ويستخدمه فريقنا في Sigma Z Line.",
        ),
        "status": ("In use inside Sigma Z Line", "مستخدم داخل Sigma Z Line"),
        "since": ("Since November 2026", "منذ نوفمبر 2026"),
        "platforms": ("iPhone, Android, Mac", "آيفون، أندرويد، ماك"),
        "stack": "React Native, Expo, Swift, Flask, PostgreSQL",
        "role": ("I was responsible for the design: layouts, colours and animation. I built the front end with the team: sign-in, the tab bar, the Speak screen, light and dark themes, Arabic, the iPhone widgets and the Mac shell. I also helped with the backend, connected the app to it, and tuned it to run well on iPhone, Android and Mac.",
                 "كنت مسؤولًا عن التصميم: التخطيط والألوان والحركة. بنيت الواجهة مع الفريق: تسجيل الدخول وشريط التبويب وشاشة التحدث والوضعين الفاتح والداكن والعربية وودجات آيفون وغلاف ماك. وساعدت أيضًا في الخادم وربطت التطبيق به، وحسّنت أداءه على آيفون وأندرويد وماك."),
        "cover": {"type": "phones", "imgs": ["gard/today", "gard/speak", "gard/more"]},
        "thumb": "gard/speak",
        "why": (("The problem", "المشكلة"),
                ("Most assistants stop at a suggestion. Asking one to move a report to Thursday still ends with you reaching for the phone to press Confirm. We wanted one that finishes the job.",
                 "معظم المساعدين يتوقفون عند الاقتراح. تطلب نقل تقرير إلى الخميس، ثم تمد يدك إلى الهاتف لتضغط «تأكيد». أردنا مساعدًا يُتم المهمة.")),
        "diagram": {"title": ("One account, three places", "حساب واحد في ثلاثة أماكن"), "kind": "steps", "items": [
            (("iPhone", "آيفون"), ("The full app, with widgets on the home screen.", "التطبيق كاملًا، مع ودجات على الشاشة الرئيسية.")),
            (("Android", "أندرويد"), ("The same screens and the same tasks.", "الشاشات نفسها والمهام نفسها.")),
            (("Mac", "ماك"), ("Its own desktop app, unlocked with Touch ID.", "تطبيق مكتبي خاص، يُفتح ببصمة Touch ID.")),
        ]},
        "features": [
            {"h": ("The day at a glance", "يومك في نظرة"), "p": ("Today gathers tasks, alarms and calendar events in one list. Pick a folder and the list narrows to that project.", "تجمع شاشة اليوم المهام والمنبهات وأحداث التقويم في قائمة واحدة. اختر مجلدًا فتقتصر القائمة على ذلك المشروع."), "phones": ["gard/today", "gard/task"]},
            {"h": ("Two languages, two themes", "لغتان ومظهران"), "p": ("The whole app turns right to left in Arabic, and every screen has a light and a dark version.", "ينقلب التطبيق كاملًا من اليمين إلى اليسار بالعربية، ولكل شاشة نسخة فاتحة وأخرى داكنة."), "phones": ["gard/today-ar", "gard/settings"]},
        ],
        "film": {"src": "gard-walk", "cap": ("Opening the app, recorded with sample data, 13 seconds", "فتح التطبيق، مسجّل ببيانات تجريبية، 13 ثانية")},
    },
    {
        "slug": "taalomy-student", "kind": ("learning app for students", "تطبيق تعليمي للطلاب"), "name": ("Taalomy Student", "تعلمي للطالب"), "theme": "taalomy", "logo": "",
        "line": ("Every class a student has, in one app.", "كل حصص الطالب في تطبيق واحد."),
        "summary": (
            "Students see their timetable, join live lessons, hand in quizzes and carry a digital ID, in Arabic first.",
            "يرى الطالب جدوله ويدخل الحصص المباشرة ويسلّم الاختبارات ويحمل هوية رقمية، والعربية أولًا.",
        ),
        "status": ("Live", "متاح"), "since": ("Since 2025", "منذ 2025"),
        "platforms": ("Web, iPhone, Android", "الويب، آيفون، أندرويد"),
        "stack": "React Native, Expo, TypeScript, Django, PostgreSQL, Socket.IO",
        "url": "https://student.taalomy.com",
        "role": ("I was responsible for the design: layouts, colours and animation. I built the front end with the team: the dashboard, messaging with voice notes and read receipts, the student ID, the store, Arabic layout and the first-run setup. I also helped with the backend, connected the two, and tuned the app for web, iPhone and Android.",
                 "كنت مسؤولًا عن التصميم: التخطيط والألوان والحركة. بنيت الواجهة مع الفريق: لوحة البداية والرسائل مع التسجيلات الصوتية وإشعارات القراءة وهوية الطالب والمتجر والتخطيط العربي والإعداد الأول. وساعدت أيضًا في الخادم وربطت الاثنين، وحسّنت التطبيق للويب وآيفون وأندرويد."),
        "cover": {"type": "phones", "imgs": ["taalomy/glass-home", "taalomy/glass-profile-light", "taalomy/glass-chat"]},
        "thumb": "taalomy/glass-home",
        "why": (("The problem", "المشكلة"),
                ("A student with five tutors has five group chats, five payment habits and no single timetable. Taalomy gives them one login, and whatever the lecturer changes shows up on the student's side.",
                 "طالب لديه خمسة معلمين يعني خمس مجموعات محادثة وخمس طرق دفع ولا جدول واحدًا. تعلمي يمنحه حسابًا واحدًا، وكل ما يغيّره المحاضر يظهر عند الطالب.")),
        "diagram": {"title": ("One record, read four ways", "سجل واحد يُقرأ بأربع طرق"), "kind": "steps", "items": [
            (("Lecturer", "المحاضر"), ("Takes attendance and publishes the quiz.", "يأخذ الحضور وينشر الاختبار.")),
            (("Student", "الطالب"), ("Sees the next lesson, the work due and the marks.", "يرى الحصة القادمة والواجب والدرجات.")),
            (("Parent", "ولي الأمر"), ("Sees whether their child attended.", "يعرف هل حضر ابنه.")),
            (("Centre", "المركز"), ("Sees every class together.", "يرى كل الفصول معًا.")),
        ]},
        "features": [
            {"h": ("Glass to tap, solid to read", "زجاج للمس، وسطح ثابت للقراءة"), "p": ("On iPhone, the tab bar, search and buttons are Apple's Liquid Glass, so they bend the colour of whatever scrolls beneath them. Lessons, marks and messages stay on solid cards, because those have to be readable at a glance.", "على آيفون، شريط التنقل والبحث والأزرار من الزجاج السائل الذي تقدمه Apple، فتلتقط لون ما يمر تحتها. أما الحصص والدرجات والرسائل فتبقى على بطاقات ثابتة، لأنها يجب أن تُقرأ بنظرة واحدة."), "phones": ["taalomy/glass-messages", "taalomy/glass-attendance"]},
            {"h": ("A first minute that makes sense", "دقيقة أولى واضحة"), "p": ("Three short slides, then a short sign-up. The app opens in Arabic unless the student picks English, and the rest of the profile waits until later.", "ثلاث شرائح قصيرة ثم تسجيل مختصر. يفتح التطبيق بالعربية ما لم يختر الطالب الإنجليزية، وتُترك بقية البيانات لوقت لاحق."), "phones": ["taalomy/m-student-ar", "taalomy/m-student"]},
            {"h": ("The student card is in the app", "بطاقة الطالب داخل التطبيق"), "p": ("The timetable shows the week, and the dashboard counts down to the next class. The ID card sits on the same dashboard and carries a QR code that the lecturer scans to take attendance.", "يعرض الجدول الأسبوع كله، وتعدّ الشاشة الرئيسية الوقت حتى الحصة القادمة. والبطاقة في الشاشة نفسها، وتحمل رمز QR يمسحه المحاضر لتسجيل الحضور."), "phones": ["taalomy/glass-timetable", "taalomy/glass-id"]},
            {"h": ("The same day on a laptop", "اليوم نفسه على الحاسوب"), "p": ("On the web the tabs become a sidebar, and the day's classes, quick actions and ID card sit side by side.", "على الويب تتحول التبويبات إلى شريط جانبي، وتظهر حصص اليوم والإجراءات السريعة والبطاقة جنبًا إلى جنب."), "wide": "taalomy/student-home"},
        ],
        "film": None,
    },
    {
        "slug": "taalomy-lecturer", "kind": ("teaching platform", "منصة لإدارة التدريس"), "name": ("Taalomy Lecturer", "تعلمي للمحاضر"), "theme": "lecturer", "logo": "",
        "line": ("Run your classes. Skip the admin.", "أدر فصولك واترك الأعمال الورقية."),
        "summary": (
            "Lecturers and tutors run intakes, timetables, attendance, grading and payments from one place, with an assistant that does the typing.",
            "يدير المحاضرون والمعلمون الدفعات والجداول والحضور والتصحيح والمدفوعات من مكان واحد، مع مساعد يتولى الكتابة.",
        ),
        "status": ("Live", "متاح"), "since": ("Since 2025", "منذ 2025"),
        "platforms": ("Web, iPhone, Android", "الويب، آيفون، أندرويد"),
        "stack": "React Native, Expo, TypeScript, Django, PostgreSQL, Socket.IO",
        "url": "https://lecturer.taalomy.com",
        "role": ("Most of my Taalomy work went here. I was responsible for the design: layouts, colours and animation. I built the front end with the team: timetable, dashboard, chat, QR attendance, subscriptions, the website builder, right-to-left layout and the AI assistant's screens. I also helped with the backend, connected the two, and tuned the app for web, iPhone and Android.",
                 "هنا ذهب معظم عملي في تعلمي. كنت مسؤولًا عن التصميم: التخطيط والألوان والحركة. بنيت الواجهة مع الفريق: الجدول ولوحة البداية والمحادثات والحضور برمز QR والاشتراكات ومنشئ المواقع والتخطيط من اليمين إلى اليسار وشاشات المساعد الذكي. وساعدت أيضًا في الخادم وربطت الاثنين، وحسّنت التطبيق للويب وآيفون وأندرويد."),
        "cover": {"type": "wide", "img": "taalomy/dashboard"},
        "thumb": "taalomy/m-dashboard",
        "why": (("The problem", "المشكلة"),
                ("A private tutor spends the evening on spreadsheets, payment screenshots and group chats. Taalomy has more than 1,600 users, so each chore removed here is removed many times over.",
                 "يقضي المعلم الخاص مساءه بين الجداول وصور التحويلات ومجموعات المحادثة. لدى تعلمي أكثر من 1,600 مستخدم، فكل عبء يُزال هنا يُزال مرات كثيرة.")),
        "diagram": {"title": ("A term in one place", "فصل دراسي في مكان واحد"), "kind": "steps", "items": [
            (("Plan", "التخطيط"), ("Set up the intake and its timetable.", "تجهيز الدفعة وجدولها.")),
            (("Teach", "التدريس"), ("Take attendance with a QR code.", "تسجيل الحضور برمز QR.")),
            (("Grade", "التصحيح"), ("Publish quizzes and return the marks.", "نشر الاختبارات وإعادة الدرجات.")),
            (("Get paid", "التحصيل"), ("Keep payments next to the class they belong to.", "متابعة المدفوعات إلى جانب الفصل الخاص بها.")),
        ]},
        "features": [
            {"h": ("The week, already laid out", "الأسبوع مرتب مسبقًا"), "p": ("Online and in-person sessions share one timetable, marked by type and place.", "تجتمع الحصص الحضورية وعن بُعد في جدول واحد، مع بيان النوع والمكان."), "wide": "taalomy/timetable"},
            {"h": ("The same day on a phone", "اليوم نفسه على الهاتف"), "p": ("The dashboard and the timetable are laid out again for a small screen, so a lecturer can check the next class on the way to it.", "أُعيد ترتيب لوحة البداية والجدول للشاشة الصغيرة، ليطّلع المحاضر على الحصة القادمة وهو في طريقه إليها."), "phones": ["taalomy/m-dashboard", "taalomy/m-timetable"]},
            {"h": ("Arabic is a real layout", "العربية تخطيط حقيقي"), "p": ("The sidebar, the cards and the dates all turn around. Nothing is just translated in place.", "ينقلب الشريط الجانبي والبطاقات والتواريخ. لا شيء يُترجم في مكانه فحسب."), "wide": "taalomy/dashboard-ar"},
        ],
        "film": None,
    },
    {
        "slug": "ig-aim", "kind": ("IGCSE study and marking site", "موقع مذاكرة وتصحيح IGCSE"), "name": ("IG-AIM", "IG-AIM"), "theme": "igaim", "logo": "igaim/logo",
        "line": ("IGCSE study, every mark explained.", "مذاكرة IGCSE، كل درجة لها سبب."),
        "summary": (
            "Students photograph a handwritten answer and get it marked against the mark scheme, with the reason for every point. It also runs mock papers and speaking practice.",
            "يصوّر الطالب إجابته المكتوبة بخط اليد فتُصحَّح وفق نموذج التصحيح مع سبب كل درجة. ويقدّم أيضًا امتحانات تجريبية وتدريبًا على المحادثة.",
        ),
        "status": ("Live", "متاح"), "since": ("2026", "2026"),
        "platforms": ("Web", "الويب"),
        "stack": "React Native, Expo, TypeScript, Django, PostgreSQL",
        "url": "https://ig-aim.com",
        "role": ("I was responsible for the design: layouts, colours and animation. I built most of the front end: the student app, the brand system, the bilingual public site, sign-up, billing screens and the admin console. I also helped with the backend, connected the two, and tuned it for phones and computers.",
                 "كنت مسؤولًا عن التصميم: التخطيط والألوان والحركة. بنيت معظم الواجهة: تطبيق الطالب ونظام الهوية والموقع العام باللغتين والتسجيل وشاشات الاشتراك ولوحة الإدارة. وساعدت أيضًا في الخادم وربطت الاثنين، وحسّنته للهواتف والحواسيب."),
        "cover": {"type": "wide", "img": "igaim/home"},
        "thumb": "igaim/m-home",
        "why": (("The problem", "المشكلة"),
                ("A mark on its own teaches nothing. Students practise past papers, wait days for feedback and still don't know which word cost them the point. IG-AIM is built around one promise: show the reason.",
                 "الدرجة وحدها لا تعلّم شيئًا. يحل الطالب الامتحانات السابقة وينتظر أيامًا ثم لا يعرف أي كلمة كلّفته الدرجة. بُني IG-AIM حول وعد واحد: أن نوضح السبب.")),
        "diagram": {"title": ("From a photo to a next step", "من صورة إلى خطوة تالية"), "kind": "steps", "items": [
            (("Photo", "صورة"), ("The student uploads a handwritten page.", "يرفع الطالب صفحة بخط يده.")),
            (("Mark", "درجة"), ("A score based on the exam's mark scheme.", "درجة وفق نموذج تصحيح الامتحان.")),
            (("Reason", "سبب"), ("Why each point was won or lost.", "لماذا كُسبت كل درجة أو ضاعت.")),
            (("Next step", "خطوة تالية"), ("What to practise, in a report to keep as PDF.", "ما يجب التدرب عليه، في تقرير يُحفظ PDF.")),
        ]},
        "features": [
            {"h": ("Your last mark is waiting", "درجتك الأخيرة في انتظارك"), "p": ("The home screen opens on the last answer marked, so the next attempt is one press away.", "تفتح الشاشة الرئيسية على آخر إجابة صُححت، فتكون المحاولة التالية على بُعد ضغطة."), "wide": "igaim/study-home"},
            {"h": ("The same page, the other way round", "الصفحة نفسها من الجهة الأخرى"), "p": ("The public site is written twice, once in each language, with its own headline set in an Arabic face.", "كُتب الموقع العام مرتين، مرة لكل لغة، وبعنوان مصفوف بخط عربي."), "wide": "igaim/home-ar"},
        ],
        "film": None,
    },
    {
        "slug": "sigma-z-line", "kind": ("3D company website", "موقع شركة ثلاثي الأبعاد"), "name": ("Sigma Z Line", "Sigma Z Line"), "theme": "sigma", "logo": "",
        "line": ("A company site you can disturb with a finger.", "موقع شركة يتموّج تحت إصبعك."),
        "summary": (
            "The website of the software company behind these products. Its backdrop is a sheet of liquid metal that ripples as you move.",
            "موقع شركة البرمجيات التي تقف خلف هذه المنتجات. خلفيته صفحة من معدن سائل تتموج مع حركتك.",
        ),
        "status": ("Live", "متاح"), "since": ("2026", "2026"),
        "platforms": ("Web", "الويب"),
        "stack": "HTML, CSS, JavaScript, Three.js, GSAP",
        "url": "https://www.sigmaz-line.com",
        "role": ("My work from start to finish: design, layout, colours, animation, 3D scene, code, both languages and search setup.",
                 "عملي من البداية إلى النهاية: التصميم والتخطيط والألوان والحركة والمشهد ثلاثي الأبعاد والبرمجة واللغتان وتهيئة البحث."),
        "cover": {"type": "wide", "img": "sigma/home"},
        "thumb": "sigma/m-home",
        "why": (("The problem", "المشكلة"),
                ("People find the company on Google or Maps and decide in seconds whether to write. The site has to be memorable, then get out of the way: what we've built, what we do, how to reach us.",
                 "يجد الناس الشركة على جوجل أو الخرائط ويقررون في ثوانٍ هل يراسلونها. على الموقع أن يبقى في الذاكرة ثم يفسح الطريق: ما بنيناه، وما نقدمه، وكيف تصل إلينا.")),
        "diagram": None,
        "features": [
            {"h": ("Products first", "المنتجات أولًا"), "p": ("The first thing under the headline is work that exists. Each product opens into its own short case study without leaving the page.", "أول ما يلي العنوان هو عمل موجود فعلًا. ويفتح كل منتج دراسة قصيرة دون مغادرة الصفحة."), "wide": "sigma/ecosystem"},
            {"h": ("The same metal on a phone", "المعدن نفسه على الهاتف"), "p": ("The scene follows a thumb as well as a mouse, with a light and a dark theme.", "يتبع المشهد الإبهام كما يتبع الفأرة، بمظهر فاتح وآخر داكن."), "phones": ["sigma/m-home"]},
        ],
        "film": None,
    },
    {
        "slug": "ig-center", "kind": ("platform for IGCSE centres", "منصة لمراكز IGCSE"), "name": ("IG-Center", "IG-Center"), "theme": "igcenter", "logo": "", "indev": True,
        "line": ("A quieter workspace for tutors and centres.", "مساحة عمل أهدأ للمعلمين والمراكز."),
        "summary": (
            "Taalomy's teaching platform, redesigned for IGCSE centres with its own brand, typography and student dashboard.",
            "منصة تعلمي التعليمية بعد إعادة تصميمها لمراكز IGCSE، بهوية وخطوط ولوحة طالب خاصة بها.",
        ),
        "status": ("In development", "قيد التطوير"), "since": ("Since November 2026", "منذ نوفمبر 2026"),
        "platforms": ("Web, iPhone, Android", "الويب، آيفون، أندرويد"),
        "stack": "React Native, Expo, Next.js, Django, PostgreSQL",
        "role": ("I was responsible for the design: the brand system, layouts, colours and animation. I then rebuilt the lecturer, student and admin screens on top of it. I also helped with the backend, connected the two, and am tuning it for web, iPhone and Android.",
                 "كنت مسؤولًا عن التصميم: نظام الهوية والتخطيط والألوان والحركة. ثم أعدت بناء شاشات المحاضر والطالب والإدارة عليه. وساعدت أيضًا في الخادم وربطت الاثنين، وأعمل على تحسينه للويب وآيفون وأندرويد."),
        "cover": {"type": "wide", "img": "igcenter/dashboard-light-en"},
        "thumb": "igcenter/m-dashboard-light-en",
        "why": (("The problem", "المشكلة"),
                ("A busy centre needs a screen that answers one question quickly: what happens next? IG-Center keeps Taalomy's engine and starts the interface again: fewer colours, one typeface for names and grades, and the next class always first.",
                 "يحتاج المركز المزدحم إلى شاشة تجيب بسرعة عن سؤال واحد: ما التالي؟ يُبقي IG-Center على محرّك تعلمي ويبدأ الواجهة من جديد: ألوان أقل، وخط واحد للأسماء والدرجات، والحصة القادمة دائمًا أولًا.")),
        "diagram": {"title": ("The palette", "لوحة الألوان"), "kind": "swatches", "items": [
            ("Obsidian", "#101315"), ("Nile Teal", "#1D5554"), ("Brushed Brass", "#B9955C"), ("Alabaster", "#F2EFEA"), ("Teal Mist", "#DFE8E6")]},
        "features": [
            {"h": ("What's next comes first", "القادم أولًا"), "p": ("The timetable opens on the next class and its room, with the week underneath.", "يفتح الجدول على الحصة القادمة وقاعتها، والأسبوع تحتها."), "wide": "igcenter/timetable-light-en"},
            {"h": ("Intakes you can read across a room", "دفعات تُقرأ من بعيد"), "p": ("Each intake shows its week, its dates and how full it is. No menu to open.", "تعرض كل دفعة أسبوعها وتواريخها ومدى امتلائها، دون فتح أي قائمة."), "wide": "igcenter/intakes-light-en"},
            {"h": ("Dark, and in Arabic", "داكن وبالعربية"), "p": ("Both themes and both languages come from the same set of tokens.", "يأتي المظهران واللغتان من مجموعة القيم نفسها."), "wide": "igcenter/timetable-dark-ar"},
            {"h": ("On a phone between classes", "على الهاتف بين الحصص"), "p": ("Attendance, the timetable and the day's classes, sized for one hand.", "الحضور والجدول وحصص اليوم، بمقاس يناسب يدًا واحدة."), "phones": ["igcenter/m-timetable-light-en", "igcenter/m-attendance-dark-en"]},
        ],
        "film": None,
    },
]
