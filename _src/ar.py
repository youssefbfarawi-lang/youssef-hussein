"""Arabic version: translates the built English pages into right-to-left Arabic pages."""
import re

# ---------- whole text nodes (exact match after trimming) ----------
T = {
 # nav / common
 "Home": "الرئيسية", "Work": "أعمالي", "About": "عنّي", "Experience": "الخبرات", "FAQs": "الأسئلة",
 "Contact": "تواصل", "Available Now": "متاح الآن", "Available for work": "متاح للعمل",
 "Youssef Hussein": "يوسف حسين",
 # hero
 "AI Ads Creator": "صانع إعلانات بالذكاء الاصطناعي", "Graphic Designer": "مصمم جرافيك",
 "Creating marketing content that helps startups and brands stand out.": "أصنع محتوى تسويقيًا يساعد الشركات الناشئة والعلامات التجارية على التميّز.",
 "See my AI ads": "شاهد إعلاناتي", "My CV": "سيرتي الذاتية", "Design work": "أعمال التصميم",
 "Programs": "البرامج", "That I use in my work": "التي أستخدمها في عملي",
 "Scroll down": "مرّر للأسفل", "To See More": "لتشاهد المزيد",
 # services
 "Services": "الخدمات", "What I can do for you": "ماذا أقدّم لك",
 "AI is my main craft. Design is where I started, and it shapes every frame I make.": "الذكاء الاصطناعي هو تخصصي الأساسي، والتصميم هو البداية التي تُشكّل كل لقطة أصنعها.",
 "Contact Me": "تواصل معي", "View AI Ads": "شاهد إعلاناتي", "Design Portfolio": "أعمال التصميم",
 "AI production": "إنتاج بالذكاء الاصطناعي", "Design": "تصميم",
 "AI Video Ads": "إعلانات فيديو بالذكاء الاصطناعي",
 "Cinematic product commercials made with AI: liquids, light, macro textures and slow, luxurious camera moves, from the idea to the final edit with music and sound.":
   "إعلانات سينمائية لمنتجك مصنوعة بالذكاء الاصطناعي: سوائل وإضاءة ولقطات قريبة بتفاصيل دقيقة وحركة كاميرا هادئة وفخمة، من الفكرة حتى المونتاج النهائي بالموسيقى والصوت.",
 "Reels &amp; TikTok": "ريلز وتيك توك", "YouTube": "يوتيوب", "Any format": "أي مقاس",
 "AI Product Photography": "تصوير منتجات بالذكاء الاصطناعي",
 "Studio packshots and campaign scenes for any product, with no photoshoot. Built from your real product photos and accurate down to the label.":
   "صور استوديو ومشاهد حملات لأي منتج بدون جلسة تصوير، مبنية على صور منتجك الحقيقية ودقيقة حتى في تفاصيل الملصق.",
 "Packshots": "صور المنتج", "Lifestyle scenes": "مشاهد لايف ستايل", "Catalogs": "كتالوجات",
 "AI UGC Ads": "إعلانات UGC بالذكاء الاصطناعي",
 "Creator-style ads where an AI presenter talks about your product, with a natural phone-shot look, voiceover and B-roll that feels real.":
   "إعلانات بأسلوب صنّاع المحتوى، يتحدث فيها مقدّم بالذكاء الاصطناعي عن منتجك بشكل طبيعي كأنه مصوَّر بالموبايل، مع تعليق صوتي ولقطات مساندة تبدو حقيقية.",
 "Talking presenters": "مقدّمون يتحدثون", "Voiceover": "تعليق صوتي", "B-roll": "لقطات مساندة",
 "Ad Concepts &amp; Scripts": "أفكار وسكريبتات الإعلانات",
 "Ideas, hooks and shot lists built around what makes people stop and buy, with variations ready to test on Meta and TikTok.":
   "أفكار وجُمل افتتاحية وقوائم لقطات مبنية على ما يجعل الناس تتوقف وتشتري، مع نسخ متعددة جاهزة للاختبار على ميتا وتيك توك.",
 "Hooks": "جُمل افتتاحية", "Storyboards": "ستوري بورد", "Ad variations": "نسخ إعلانية",
 "Social Media Design": "تصميم السوشيال ميديا",
 "Scroll-stopping, on-brand posts and ad designs that help businesses stand out and grow their engagement.":
   "بوستات وتصميمات إعلانية تلفت الانتباه وتعبّر عن هوية البراند، وتساعد الشركات على التميّز وزيادة التفاعل.",
 "Posts": "بوستات", "Ad designs": "تصميمات إعلانية", "Carousels": "كاروسيل",
 "Brand Identity &amp; Logos": "الهوية البصرية والشعارات",
 "Clean, timeless logos and visual identities that stay consistent everywhere, from print to screen.":
   "شعارات وهويات بصرية نظيفة لا تبهت مع الوقت، وتبقى متناسقة في كل مكان من المطبوعات إلى الشاشات.",
 "Logos": "شعارات", "Brand guides": "دليل الهوية", "Print": "مطبوعات",
 # stats
 "Clients": "عميل", "Years in visual work": "سنوات في العمل البصري", "Projects delivered": "مشروع مُنجز", "Client satisfaction": "رضا العملاء",
 # skills
 "Skills": "المهارات", "What I do": "ما أقدّمه", "Tools I use": "الأدوات التي أستخدمها",
 "AI video ads": "إعلانات فيديو بالذكاء الاصطناعي", "AI product photography": "تصوير منتجات بالذكاء الاصطناعي",
 "AI UGC ads": "إعلانات UGC بالذكاء الاصطناعي", "Image-to-video animation": "تحريك الصور إلى فيديو",
 "Prompt engineering": "هندسة البرومبت", "Storyboarding": "الستوري بورد", "Creative direction": "التوجيه الإبداعي",
 "Ad scripts &amp; hooks": "سكريبتات وجُمل افتتاحية", "Video editing": "مونتاج الفيديو",
 "Meta ads creative testing": "اختبار إعلانات ميتا", "Social media design": "تصميم السوشيال ميديا",
 "Brand identity": "الهوية البصرية", "Logo design": "تصميم الشعارات", "Print design": "تصميم المطبوعات",
 # experience (home)
 "AI Ads &amp; Graphic Design": "إعلانات بالذكاء الاصطناعي وتصميم جرافيك",
 "Orbit Advertising Agency": "وكالة أوربت للإعلان", "Defy Advertising Agency": "وكالة ديفاي للإعلان",
 "Waha Nore Al Hayah": "واحة نور الحياة", "Freelance": "عمل حر",
 "Jan 2026 - Present · Full-time, remote": "يناير 2026 - الآن · دوام كامل، عن بُعد",
 # faq
 "Frequently asked questions": "الأسئلة الشائعة",
 "Do you have any conditions before starting a project?": "هل لديك شروط قبل بدء أي مشروع؟",
 "Yes. I don’t create any images of women that aren’t modest, and I don’t advertise haram products such as alcohol, gambling, and similar things.":
   "نعم. لا أصنع أي صور لنساء بملابس غير محتشمة، ولا أُعلن عن منتجات محرّمة مثل الخمور والقمار وما شابهها.",
 "What do you need from me to make an AI ad?": "ماذا تحتاج مني لصناعة إعلان بالذكاء الاصطناعي؟",
 "Clear photos of your product, your logo, and a short brief: who the ad is for, where it will run, and any references you like. I take it from there: concept, storyboard, visuals, animation, edit and sound.":
   "صور واضحة لمنتجك، وشعارك، ونبذة قصيرة: لمن الإعلان، وأين سيُنشر، وأي أمثلة تعجبك. وأتولى أنا الباقي: الفكرة، والستوري بورد، والصور، والأنيميشن، والمونتاج، والصوت.",
 "Will my real product look accurate?": "هل سيظهر منتجي الحقيقي بدقة؟",
 "Yes. Every shot is built from your actual product photos, and I check the label, colors and shape frame by frame. Any shot that drifts from the real product gets fixed before it’s animated.":
   "نعم. كل لقطة مبنية على صور منتجك الحقيقية، وأراجع الملصق والألوان والشكل لقطةً بلقطة. وأي لقطة تختلف عن المنتج الحقيقي أُصلحها قبل تحريكها.",
 "Why AI ads instead of a traditional shoot?": "لماذا إعلانات بالذكاء الاصطناعي بدلًا من التصوير التقليدي؟",
 "You get studio-level, cinematic visuals without booking a crew, a location or props. That means you can test more ideas, move faster, and spend less on every creative.":
   "تحصل على صور سينمائية بمستوى الاستوديو بدون حجز فريق تصوير أو مكان أو ديكورات. وهذا يعني أنك تستطيع تجربة أفكار أكثر، والتحرك أسرع، وإنفاق أقل على كل إعلان.",
 "What’s your usual turnaround time?": "ما المدة المعتادة للتسليم؟",
 "Image sets and short ads can be ready within a day or two. Full campaigns take longer depending on the number of shots and revision rounds.":
   "مجموعات الصور والإعلانات القصيرة تكون جاهزة خلال يوم أو يومين. أما الحملات الكاملة فتأخذ وقتًا أطول حسب عدد اللقطات وجولات التعديل.",
 "How much will it cost me to work with you?": "كم تكلفة العمل معك؟",
 "It depends on the scope and type of project. Once I understand your needs, I’ll send a custom quote that fits your goals and budget, with no hidden costs.":
   "يعتمد ذلك على حجم المشروع ونوعه. بمجرد أن أفهم احتياجاتك، أرسل لك عرض سعر مخصصًا يناسب أهدافك وميزانيتك، بدون أي تكاليف خفية.",
 "Do you still do graphic design?": "هل ما زلت تعمل في التصميم الجرافيكي؟",
 "Yes. Social media designs, brand identities and logos are still part of my work, and they pair well with AI visuals when you need a complete campaign.":
   "نعم. تصميمات السوشيال ميديا والهويات البصرية والشعارات ما زالت جزءًا من عملي، وتتكامل جيدًا مع صور الذكاء الاصطناعي عندما تحتاج إلى حملة متكاملة.",
 "How do we start working together?": "كيف نبدأ العمل معًا؟",
 "Send me a message on WhatsApp or by email, and I’ll get back to you as soon as possible.": "أرسل لي رسالة على واتساب أو عبر البريد الإلكتروني، وسأرد عليك في أقرب وقت ممكن.",
 "Do you work with clients remotely?": "هل تعمل مع العملاء عن بُعد؟",
 "Yes. I work fully remotely with agencies and brands, in Arabic or English.": "نعم. أعمل عن بُعد بالكامل مع الوكالات والعلامات التجارية، بالعربية أو الإنجليزية.",
 # cta / footer
 "Let’s do something together": "لنصنع شيئًا معًا",
 "Youssef Hussein - AI Ads Creator": "يوسف حسين - صانع إعلانات بالذكاء الاصطناعي",
 "Let's Go": "لنبدأ", "Follow me:": "تابعني:",
 "Youssef Hussein · AI Ads Creator &amp; Graphic Designer": "يوسف حسين · صانع إعلانات بالذكاء الاصطناعي ومصمم جرافيك",
 # cv overlay
 "AI Ads Creator · Graphic Designer": "صانع إعلانات بالذكاء الاصطناعي · مصمم جرافيك",
 "Nasr City, Cairo": "مدينة نصر، القاهرة", "Download PDF": "تحميل PDF (بالإنجليزية)",
 "About me": "نبذة عني",
 "AI Ads Creator &amp; Graphic Designer · 3+ years in visual work": "صانع إعلانات بالذكاء الاصطناعي ومصمم جرافيك · أكثر من 3 سنوات في العمل البصري",
 "An AI ads creator with a graphic design background. I produce AI-powered video ads, UGC-style ads and product photography for brands and advertising agencies, handling the full process from concept and storyboard to the final edit with music and sound. Three years of designing social media content, brand identities and logos give my AI work a strong sense of composition, color and brand consistency. I deliver on time, keep every product accurate to the real thing, and keep learning as the tools evolve.":
   "صانع إعلانات بالذكاء الاصطناعي بخلفية في التصميم الجرافيكي. أنتج إعلانات فيديو بالذكاء الاصطناعي وإعلانات بأسلوب UGC وصور منتجات للعلامات التجارية ووكالات الإعلان، وأتولى العملية كاملة من الفكرة والستوري بورد حتى المونتاج النهائي بالموسيقى والصوت. ثلاث سنوات من تصميم محتوى السوشيال ميديا والهويات البصرية والشعارات منحت عملي بالذكاء الاصطناعي حسًّا قويًا بالتكوين والألوان والحفاظ على هوية البراند. ألتزم بالمواعيد، وأحافظ على كل منتج مطابقًا للحقيقة، وأواصل التعلّم مع تطوّر الأدوات.",
 "Technical skills": "المهارات التقنية", "Soft skills": "المهارات الشخصية",
 "AI video ad production: concept, storyboard, image generation, animation and edit.": "إنتاج إعلانات الفيديو بالذكاء الاصطناعي: الفكرة، والستوري بورد، وتوليد الصور، والأنيميشن، والمونتاج.",
 "AI product photography and AI UGC-style ads with talking presenters.": "تصوير المنتجات بالذكاء الاصطناعي وإعلانات UGC بمقدّمين يتحدثون.",
 "AI tools: Nano Banana Pro, Seedance 2.0, Kling, Seedream and Midjourney.": "أدوات الذكاء الاصطناعي: Nano Banana Pro، Seedance 2.0، Kling، Seedream، Midjourney.",
 "Prompt engineering for image and video models, with product accuracy checks.": "هندسة البرومبت لنماذج الصور والفيديو مع مراجعة دقة المنتج.",
 "Video editing, music and sound design in Adobe Premiere Pro.": "مونتاج الفيديو والموسيقى وتصميم الصوت على Adobe Premiere Pro.",
 "Ad scripts, hooks and creative testing for Meta ads.": "سكريبتات الإعلانات والجُمل الافتتاحية واختبار الإعلانات على ميتا.",
 "Adobe Photoshop, Illustrator and InDesign.": "برامج Adobe Photoshop وIllustrator وInDesign.",
 "Basics in motion graphics.": "أساسيات الموشن جرافيك.",
 "Creative Thinking": "التفكير الإبداعي", "Attention to Detail": "الاهتمام بالتفاصيل", "Time Management": "إدارة الوقت",
 "Problem Solving": "حل المشكلات", "Teamwork": "العمل الجماعي", "Open to Feedback": "تقبّل الملاحظات",
 "Effective Communication": "التواصل الفعّال", "Negotiation": "التفاوض", "Flexibility": "المرونة",
 "Experience &amp; training": "الخبرات والتدريب",
 "AI Ads Creator · full-time, remote": "صانع إعلانات بالذكاء الاصطناعي · دوام كامل، عن بُعد",
 "AI ads and graphic design for brands and agencies": "إعلانات بالذكاء الاصطناعي وتصميم جرافيك للعلامات التجارية والوكالات",
 "Diploma in Graphic Design": "دبلومة التصميم الجرافيكي", "Workshop in Graphic Design": "ورشة عمل في التصميم الجرافيكي",
 "Top Clean Company": "شركة توب كلين", "Abo Saddam Automotive": "أبو صدام للسيارات",
 "Graphic Designer &amp; Social Media Manager": "مصمم جرافيك ومدير سوشيال ميديا",
 "Education": "التعليم", "Modern University for Technology and Information (MTI)": "الجامعة الحديثة للتكنولوجيا والمعلومات (MTI)",
 "Faculty of Mass Communication · New Media": "كلية الإعلام · الإعلام الجديد", "Expected graduation: 2026": "التخرج المتوقع: 2026",
 "Courses": "الدورات",
 "Social media designs": "تصميمات السوشيال ميديا", "Colors": "الألوان", "Basics of combining images": "أساسيات دمج الصور",
 "Merge images": "دمج الصور", "The secret language of visual communication": "اللغة السرية للتواصل البصري",
 "Fundamentals of Blender": "أساسيات Blender", "Marketing basics": "أساسيات التسويق", "Content creation": "صناعة المحتوى",
 "Design Formation": "التكوين في التصميم", "The basics of learning social media designs": "أساسيات تعلّم تصميمات السوشيال ميديا",
 "Merging images, advanced level": "دمج الصور، مستوى متقدم", "Facebook ADS": "إعلانات فيسبوك",
 "Copywriting": "كتابة الإعلانات", "Computer maintenance": "صيانة الكمبيوتر",
 "Languages": "اللغات", "Arabic": "العربية", "Native": "اللغة الأم", "English": "الإنجليزية", "Intermediate": "متوسط",
 "German": "الألمانية", "Beginner": "مبتدئ", "Find me": "تجدني على",
 "Instagram": "إنستجرام", "Facebook": "فيسبوك", "LinkedIn": "لينكدإن", "Behance": "بيهانس", "WhatsApp": "واتساب",
 # about page
 "Youssef Hussein at his desk": "يوسف حسين على مكتبه",
 "AI Ads Creator &amp; Graphic Designer, based in Egypt.": "صانع إعلانات بالذكاء الاصطناعي ومصمم جرافيك، مقيم في مصر.",
 "Connect with me": "تواصل معي",
 "Let’s turn your product into an ad people stop for.": "لنحوّل منتجك إلى إعلان يستوقف الناس.",
 "Ad Concepts": "أفكار إعلانية", "Orbit AD Agency": "وكالة أوربت للإعلان",
 "How I Work": "طريقة عملي", "My 4 Stage Process": "مراحل العمل الأربع",
 "Brief &amp; Product Study": "فهم المطلوب ودراسة المنتج",
 "I start with your product, your audience and where the ad will run. I study the product closely, its shape, label, colors and materials, and gather references so the creative direction fits your brand and your goal.":
   "أبدأ بمنتجك وجمهورك والمكان الذي سيُنشر فيه الإعلان. أدرس المنتج عن قرب، شكله وملصقه وألوانه وخاماته، وأجمع أمثلة مرجعية حتى يناسب التوجه الإبداعي علامتك التجارية وهدفك.",
 "Concept &amp; Storyboard": "الفكرة والستوري بورد",
 "I build the idea around what will make people stop and buy, then turn it into a shot-by-shot storyboard with the format, timing and camera moves planned before anything is generated.":
   "أبني الفكرة حول ما يجعل الناس تتوقف وتشتري، ثم أحوّلها إلى ستوري بورد لقطةً بلقطة، مع تحديد المقاس والتوقيت وحركة الكاميرا قبل توليد أي شيء.",
 "AI Production": "الإنتاج بالذكاء الاصطناعي",
 "I generate every still from your real product photos, fix any shot that drifts from the product, then animate the approved frames into smooth, cinematic motion.":
   "أولّد كل صورة من صور منتجك الحقيقية، وأصلح أي لقطة تختلف عن المنتج، ثم أحرّك اللقطات المعتمدة بحركة سينمائية سلسة.",
 "Edit, Sound &amp; Delivery": "المونتاج والصوت والتسليم",
 "I assemble the ad in Premiere with music and sound effects, apply your feedback, and deliver final files in the right sizes for Reels, TikTok, YouTube or your ad account.":
   "أجمّع الإعلان على Premiere مع الموسيقى والمؤثرات الصوتية، وأطبّق ملاحظاتك، ثم أسلّم الملفات النهائية بالمقاسات المناسبة للريلز وتيك توك ويوتيوب أو حسابك الإعلاني.",
 # titles
 "About Youssef Hussein": "عن يوسف حسين",
}

# attribute values (aria-label, title, alt, content, data-type)
A = {
 "Youssef Hussein, home": "يوسف حسين، الرئيسية", "Main": "القائمة الرئيسية", "Open menu": "فتح القائمة",
 "Programs I use": "البرامج التي أستخدمها", "About me": "نبذة عني", "Contact": "تواصل", "Back to top": "العودة للأعلى",
 "Copy number": "نسخ الرقم", "Copy email": "نسخ البريد", "Close CV": "إغلاق السيرة الذاتية",
 "AI Ads Creator|Graphic Designer": "صانع إعلانات بالذكاء الاصطناعي|مصمم جرافيك",
 "AI ads creator and graphic designer: AI video ads, AI UGC ads, AI product photography, social media design and branding.":
   "يوسف حسين، صانع إعلانات بالذكاء الاصطناعي ومصمم جرافيك: إعلانات فيديو، وإعلانات UGC، وتصوير منتجات بالذكاء الاصطناعي، وتصميم سوشيال ميديا وهويات بصرية.",
 "Youssef Hussein, AI ads creator and graphic designer based in Egypt: profile, experience and how I work.":
   "يوسف حسين، صانع إعلانات بالذكاء الاصطناعي ومصمم جرافيك مقيم في مصر: نبذة عني، وخبراتي، وطريقة عملي.",
}

# raw fragments with inline markup (replaced before the text pass)
RAW = [
 ('Youssef Hussein, <span class="soft">Your AI Ads Creator</span>', 'يوسف حسين، <span class="soft">صانع إعلاناتك بالذكاء الاصطناعي</span>'),
 ('<b>Brief</b> introduction to me, my work and my experience.', '<b>نبذة</b> مختصرة عني وعن عملي وخبراتي.'),
 ('Hi, I’m Youssef <span>Hussein</span>', 'أهلًا، أنا يوسف <span>حسين</span>'),
 ('<b>An AI ads creator with a graphic designer’s eye.</b><br>I spent over <b>three years</b> designing social media content, brand identities and logos. Today I use that eye to produce <b>AI-powered video ads</b> and product visuals for brands and advertising agencies.<br>I handle the whole process: idea, storyboard, AI images, animation, edit, music and sound. The result is ads that look like a premium shoot, made faster and for a fraction of the cost.',
  '<b>صانع إعلانات بالذكاء الاصطناعي بعين مصمم جرافيك.</b><br>قضيت أكثر من <b>ثلاث سنوات</b> في تصميم محتوى السوشيال ميديا والهويات البصرية والشعارات. واليوم أستخدم هذه العين في إنتاج <b>إعلانات فيديو بالذكاء الاصطناعي</b> وصور منتجات للعلامات التجارية ووكالات الإعلان.<br>أتولى العملية كاملة: الفكرة، والستوري بورد، وصور الذكاء الاصطناعي، والأنيميشن، والمونتاج، والموسيقى والصوت. والنتيجة إعلانات تبدو كجلسة تصوير فاخرة، تُنجز أسرع وبجزء بسيط من التكلفة.'),
 ('&nbsp;or&nbsp;', '&nbsp;أو&nbsp;'),
 ('<title>Youssef Hussein</title>', '<title>يوسف حسين | صانع إعلانات بالذكاء الاصطناعي</title>'),
]

STATEMENT_AR = [
 ["أنا يوسف،", "*صانع إعلانات بالذكاء الاصطناعي", "بعين", "*مصمم جرافيك"],
 ["ولديّ أكثر من", "*ثلاث سنوات", "من الخبرة في صناعة المحتوى البصري."],
 ["أحوّل", "*صور المنتجات", "البسيطة إلى", "*إعلانات سينمائية", "و", "*صور تخطف الانتباه"],
 ["وأتولى كل خطوة بنفسي، من", "*الفكرة الأولى", "و", "*الستوري بورد"],
 ["إلى", "*صور الذكاء الاصطناعي", "*الأنيميشن", "*المونتاج", "و", "*تصميم الصوت"],
 ["مع الحفاظ على منتجك", "*مطابقًا للحقيقة", "في كل لقطة."],
 ["إعلانات تبدو", "*فاخرة", "وتُشعرك بأنها", "*حقيقية", "وتساعد العلامات التجارية على", "*البيع"],
 ["بجزء بسيط من تكلفة التصوير، وكل ذلك", "*بدون فريق تصوير."],
]

MONTHS = {"Jan": "يناير", "Feb": "فبراير", "Mar": "مارس", "Apr": "أبريل", "May": "مايو", "Jun": "يونيو",
          "Jul": "يوليو", "Aug": "أغسطس", "Sep": "سبتمبر", "Oct": "أكتوبر", "Nov": "نوفمبر", "Dec": "ديسمبر"}
DATE_RE = re.compile(r"^(?:(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{4}|Present|\s|[-–])+$")

# Latin text that is fine to keep in the Arabic pages (tool and brand names)
KEEP = re.compile(r"^(CLEANIC|Rhythm Express|Nano Banana Pro|Seedance 2\.0|Kling|Seedream|Midjourney|Adobe [A-Za-z ]+|Adobe Photoshop, Illustrator, InDesign|\(\+20\) 1007249310|youssefbfarawi@gmail\.com|EN|PDF|\d+|20\d\d|©|Step \d+)$")


def _date(s):
    for k, v in MONTHS.items():
        s = re.sub(rf"\b{k}\b", v, s)
    return s.replace("Present", "الآن")


def _text(m):
    raw = m.group(1)
    s = raw.strip()
    if not s:
        return m.group(0)
    lead, trail = raw[:len(raw) - len(raw.lstrip())], raw[len(raw.rstrip()):]
    if s in T:
        out = T[s]
    elif DATE_RE.match(s):
        out = _date(s)
    elif re.match(r"^Step (\d+)$", s):
        out = "الخطوة " + s.split()[1]
    else:
        return m.group(0)
    return ">" + lead + out + trail + "<"


def _attr(m):
    name, val = m.group(1), m.group(2)
    return f'{name}="{A.get(val, T.get(val, val))}"'


def translate(page, statement_en, statement_ar, lang_href_en):
    for a, b in RAW:
        page = page.replace(a, b)
    page = page.replace(statement_en, statement_ar)
    # protect scripts and styles, translate everything else
    parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>)", page, flags=re.S)
    for i in range(0, len(parts), 2):
        seg = re.sub(r">([^<>]+)<", _text, parts[i])
        seg = re.sub(r'\b(aria-label|title|alt|content|data-type)="([^"]*)"', _attr, seg)
        parts[i] = seg
    page = "".join(parts)
    page = page.replace('<html lang="en">', '<html lang="ar" dir="rtl">')
    # assets live one folder up
    page = re.sub(r'(src|href)="assets/', r'\1="../assets/', page)
    page = page.replace('download="Youssef_Hussein_CV.pdf"', 'download="Youssef_Hussein_CV.pdf"')
    return page


def leftovers(page):
    """Latin text nodes left in the Arabic page (to review)."""
    parts = re.split(r"<script\b.*?</script>|<style\b.*?</style>", page, flags=re.S)
    out = set()
    for seg in parts:
        for t in re.findall(r">([^<>]+)<", seg):
            s = t.strip()
            if s and re.search(r"[A-Za-z]", s) and not KEEP.match(s) and not re.search(r"[؀-ۿ]", s):
                out.add(s)
    return sorted(out)

# ---------- sections (hub, AI page, design page) ----------
T.update({
 "Brand Identity": "الهوية البصرية", "Design": "التصميم", "AI Ads": "إعلانات الذكاء الاصطناعي",
 "01 · AI production": "01 · إنتاج بالذكاء الاصطناعي", "02 · Design": "02 · التصميم",
 "Graphic Design": "التصميم الجرافيكي",
 "Video ads, UGC ads and product photos made with AI.": "إعلانات فيديو وإعلانات UGC وصور منتجات بالذكاء الاصطناعي.",
 "Social media designs, brand identities and logos.": "تصميمات سوشيال ميديا وهويات بصرية وشعارات.",
 "See AI work": "شاهد أعمال الذكاء الاصطناعي", "See design work": "شاهد أعمال التصميم",
 "Ads that stop the scroll": "إعلانات تستوقف المشاهد",
 "Cinematic product ads, UGC-style ads and product photos, made with AI from your real product photos.":
   "إعلانات سينمائية للمنتجات، وإعلانات بأسلوب UGC، وصور منتجات، مصنوعة بالذكاء الاصطناعي من صور منتجك الحقيقية.",
 "Start a project": "ابدأ مشروعك", "See the work": "شاهد الأعمال",
 "Selected work": "أعمال مختارة", "Recent AI ads": "أحدث إعلاناتي بالذكاء الاصطناعي",
 "AI Video Ad": "إعلان فيديو بالذكاء الاصطناعي", "AI UGC Ad": "إعلان UGC بالذكاء الاصطناعي", "Product Photography": "تصوير منتجات",
 "Watch on Instagram": "شاهده على إنستجرام", "More on Instagram": "المزيد على إنستجرام",
 "What I can make for you": "ماذا أصنع لك", "What I can design for you": "ماذا أصمم لك",
 "Pick a service and send me a message. I reply on WhatsApp.": "اختر الخدمة وأرسل لي رسالة، وسأرد عليك على واتساب.",
 "Ask about this": "اسأل عن هذه الخدمة",
 "AI tools I use": "أدوات الذكاء الاصطناعي التي أستخدمها", "Design tools I use": "أدوات التصميم التي أستخدمها",
 "Designs that make brands look the part": "تصميمات تليق بعلامتك التجارية",
 "Social media designs, brand identities and print, built on three years of design work.":
   "تصميمات سوشيال ميديا وهويات بصرية ومطبوعات، مبنية على ثلاث سنوات من العمل في التصميم.",
 "Recent design work": "أحدث أعمالي في التصميم",
 "Logo Design": "تصميم الشعارات", "Print Design": "تصميم المطبوعات",
 "View on Behance": "شاهده على بيهانس", "More on Behance": "المزيد على بيهانس",
 "Company folders, business cards, flyers and menus, ready for print.": "فولدرات الشركات وكروت البزنس والفلايرز والمنيوهات، جاهزة للطباعة.",
 "Folders": "فولدرات", "Business cards": "كروت بزنس", "Flyers": "فلايرز",
 "AI Ads | Youssef Hussein": "إعلانات الذكاء الاصطناعي | يوسف حسين",
 "Graphic Design | Youssef Hussein": "التصميم الجرافيكي | يوسف حسين",
})
A.update({
 "AI video ads, AI UGC ads and AI product photography made from your real product photos.":
   "إعلانات فيديو وإعلانات UGC وتصوير منتجات بالذكاء الاصطناعي، مصنوعة من صور منتجك الحقيقية.",
 "Social media design, brand identity, logos and print design by Youssef Hussein.":
   "تصميم سوشيال ميديا وهويات بصرية وشعارات ومطبوعات من يوسف حسين.",
})
KEEP = re.compile(KEEP.pattern[:-2] + r"|Higgsfield|Magnific|Google Flow)$")

import urllib.parse as _u
WA_T = {
 "Hi Youssef, I want an AI ad for my product": "أهلًا يوسف، أريد إعلانًا بالذكاء الاصطناعي لمنتجي",
 "Hi Youssef, I need a design for my brand": "أهلًا يوسف، أحتاج تصميمًا لعلامتي التجارية",
}
def arabic_whatsapp(page):
    def sub(m):
        msg = _u.unquote(m.group(1))
        if msg in WA_T:
            out = WA_T[msg]
        elif msg.startswith("Hi Youssef, I am interested in "):
            svc = msg[len("Hi Youssef, I am interested in "):]
            out = "أهلًا يوسف، مهتم بخدمة " + T.get(svc.replace("&", "&amp;"), T.get(svc, svc))
        else:
            return m.group(0)
        return "?text=" + _u.quote(out)
    return re.sub(r"\?text=([^\"']+)", sub, page)
T.update({
 "Luxury skincare": "عناية فاخرة بالبشرة", "Wireless earbuds": "سماعات لاسلكية", "Arabian perfume": "عطر عربي",
 "Soda drink": "مشروب غازي", "Headphones": "سماعات رأس", "Health app": "تطبيق صحي", "Luxury mascara": "ماسكرا فاخرة",
 "Tumbler cup": "كوب حراري", "Oud perfume": "عطر عود", "Gaming mouse": "ماوس ألعاب",
 "AI video ad": "إعلان فيديو بالذكاء الاصطناعي", "AI UGC ad": "إعلان UGC بالذكاء الاصطناعي",
})
for _en, _ar in list(T.items()):
    pass
_KINDS = {"AI video ad": "إعلان فيديو بالذكاء الاصطناعي", "AI UGC ad": "إعلان UGC بالذكاء الاصطناعي"}
def _combo_attr(page):
    """aria-label 'Product, kind' and data-title on the video cards."""
    def sub(m):
        name, val = m.group(1), m.group(2)
        if ", " in val:
            a, b = val.split(", ", 1)
            if a in T and b in _KINDS:
                return f'{name}="{T[a]}، {_KINDS[b]}"'
        if name == "data-title" and val in T:
            return f'{name}="{T[val]}"'
        return m.group(0)
    return re.sub(r'\b(aria-label|data-title)="([^"]*)"', sub, page)
_old_translate = translate
def translate(page, statement_en, statement_ar, lang_href_en):
    return _combo_attr(_old_translate(page, statement_en, statement_ar, lang_href_en))
T.update({
 "The Man and Dinosaur": "الرجل والديناصور", "Dawar Sah": "دوار صح", "Tools": "الأدوات", "Saudi Bonyan": "بنيان السعودية", "Trovo Travel": "تروفو للسياحة",
 "Advertising Agency": "وكالة إعلانات", "BAKESTAR Bakery": "مخبز بيك ستار", "SUKARA Sweets": "سكرة للحلويات", "Bakery": "مخبز",
 "Photo manipulation": "دمج صور", "Social media ads": "إعلانات سوشيال ميديا",
})

# ---------- two separate profiles ----------
T.update({
 "I turn your product photos into video ads people stop to watch.": "أحوّل صور منتجك إلى إعلانات فيديو يتوقف الناس لمشاهدتها.",
 "I design social media posts, logos and brand identities people remember.": "أصمم بوستات السوشيال ميديا والشعارات والهويات البصرية التي يتذكرها الناس.",
 "Where I’ve worked": "أين عملت", "Ads &amp; Visual Content": "إعلانات ومحتوى بصري",
 "Let’s make your next ad": "لنصنع إعلانك القادم", "Let’s design something together": "لنصمم شيئًا معًا",
 "Youssef Hussein - Graphic Designer": "يوسف حسين - مصمم جرافيك",
 "Youssef Hussein · AI Ads Creator": "يوسف حسين · صانع إعلانات بالذكاء الاصطناعي",
 "Youssef Hussein · Graphic Designer": "يوسف حسين · مصمم جرافيك",
 "AI Ads Creator, based in Egypt.": "صانع إعلانات بالذكاء الاصطناعي، مقيم في مصر.",
 "Graphic Designer, based in Egypt.": "مصمم جرافيك، مقيم في مصر.",
 "Defy AD Agency": "وكالة ديفاي للإعلان", "Logo Design": "تصميم الشعارات", "Print Design": "تصميم المطبوعات", "Photo Manipulation": "دمج الصور",
 "Let’s make your brand easy to recognize.": "لنجعل علامتك التجارية سهلة التمييز.",
 "What do you need from me to start a design?": "ماذا تحتاج مني لبدء التصميم؟",
 "Your logo if you have one, the text that goes on the design, where it will be used, and a few designs you like. If you’re starting a new brand, tell me what you sell and who buys it.":
   "شعارك إن وُجد، والنص الذي سيُكتب على التصميم، ومكان استخدامه، وبعض التصميمات التي تعجبك. وإذا كنت تبدأ علامة تجارية جديدة، أخبرني ماذا تبيع ومن يشتري منك.",
 "Which files will I receive?": "ما الملفات التي سأستلمها؟",
 "Ready-to-post images for social media, and print-ready files for anything that gets printed. If you also need the editable source files, tell me before we start.":
   "صور جاهزة للنشر على السوشيال ميديا، وملفات جاهزة للطباعة لأي شيء سيُطبع. وإذا كنت تحتاج أيضًا إلى الملفات المفتوحة القابلة للتعديل، أخبرني قبل أن نبدأ.",
 "How long does a design take?": "كم يستغرق التصميم؟",
 "It depends on the number of designs and revision rounds. We agree on the delivery date before I start.":
   "يعتمد ذلك على عدد التصميمات وجولات التعديل. ونتفق على موعد التسليم قبل أن أبدأ.",
 "Brief &amp; Brand Study": "فهم المطلوب ودراسة البراند",
 "I start with what you sell, who you sell to and where the design will be used. I go through your logo, colors and past designs, so the new work fits what people already know about you.":
   "أبدأ بما تبيعه ولمن تبيعه وأين سيُستخدم التصميم. أراجع شعارك وألوانك وتصميماتك السابقة، حتى يتماشى العمل الجديد مع ما يعرفه الناس عنك.",
 "Direction &amp; References": "الاتجاه والأمثلة المرجعية",
 "I collect references and choose the direction: layout, type, colors and image style. You see it early, before I spend time on details.":
   "أجمع أمثلة مرجعية وأحدد الاتجاه: التكوين والخطوط والألوان وأسلوب الصور. وتراه مبكرًا قبل أن أدخل في التفاصيل.",
 "I build the design around one clear message, then check that it reads well at its real size, on a phone screen or on paper.":
   "أبني التصميم حول رسالة واحدة واضحة، ثم أتأكد أنه مقروء بمقاسه الحقيقي، على شاشة الموبايل أو على الورق.",
 "Feedback &amp; Delivery": "الملاحظات والتسليم",
 "I apply your notes, then deliver the final files in the sizes you need, ready to post or ready to print.":
   "أطبّق ملاحظاتك، ثم أسلّم الملفات النهائية بالمقاسات التي تحتاجها، جاهزة للنشر أو للطباعة.",
 # CVs
 "AI video ads, UGC-style ads and product photography": "إعلانات فيديو وإعلانات UGC وصور منتجات بالذكاء الاصطناعي",
 "I produce video ads, UGC-style ads and product photography with AI for brands and advertising agencies. I handle the full process: concept, storyboard, image generation, animation, and the final edit with music and sound. Every shot is built from the client’s real product photos and checked for accuracy before it is animated. I deliver on time and keep learning as the tools change.":
   "أنتج إعلانات فيديو وإعلانات بأسلوب UGC وصور منتجات بالذكاء الاصطناعي للعلامات التجارية ووكالات الإعلان. أتولى العملية كاملة: الفكرة، والستوري بورد، وتوليد الصور، والأنيميشن، والمونتاج النهائي بالموسيقى والصوت. كل لقطة مبنية على صور منتج العميل الحقيقية، وأراجع دقتها قبل تحريكها. ألتزم بالمواعيد وأواصل التعلّم مع تطوّر الأدوات.",
 "AI platforms: Higgsfield, Magnific and Google Flow.": "منصات الذكاء الاصطناعي: Higgsfield، Magnific، Google Flow.",
 "Ads and visual content for brands and agencies": "إعلانات ومحتوى بصري للعلامات التجارية والوكالات",
 "Social media design, brand identity, logos and print · 3+ years": "سوشيال ميديا وهويات بصرية وشعارات ومطبوعات · أكثر من 3 سنوات",
 "I am a graphic designer with over three years of experience in social media content, brand identities, logos and print for companies and advertising agencies. I start from the brand and its audience, then build clear layouts with strong type and color that stay consistent across every piece. I deliver on time, take feedback well, and prepare files properly for screen and print.":
   "مصمم جرافيك بخبرة أكثر من ثلاث سنوات في محتوى السوشيال ميديا والهويات البصرية والشعارات والمطبوعات للشركات ووكالات الإعلان. أبدأ من البراند وجمهوره، ثم أبني تكوينات واضحة بخطوط وألوان قوية تبقى متناسقة في كل تصميم. ألتزم بالمواعيد، وأتقبّل الملاحظات، وأجهّز الملفات بشكل صحيح للشاشة والطباعة.",
 "Social media design: posts, ad designs and carousels.": "تصميم السوشيال ميديا: بوستات وتصميمات إعلانية وكاروسيل.",
 "Brand identity and logo design.": "تصميم الهوية البصرية والشعارات.",
 "Print design: company folders, business cards, flyers and menus.": "تصميم المطبوعات: فولدرات الشركات وكروت البزنس والفلايرز والمنيوهات.",
 "Photo manipulation and image merging.": "دمج الصور ومعالجتها.", "Layout, typography and color.": "التكوين والخطوط والألوان.",
 "Graphic design for brands and agencies": "تصميم جرافيك للعلامات التجارية والوكالات",
 "Youssef Hussein | AI Ads Creator": "يوسف حسين | صانع إعلانات بالذكاء الاصطناعي",
 "Youssef Hussein | Graphic Designer": "يوسف حسين | مصمم جرافيك",
 "About Youssef Hussein | AI Ads Creator": "عن يوسف حسين | صانع إعلانات بالذكاء الاصطناعي",
 "About Youssef Hussein | Graphic Designer": "عن يوسف حسين | مصمم جرافيك",
})
A.update({
 "Youssef Hussein, AI ads creator based in Egypt: profile, experience and how I work.": "يوسف حسين، صانع إعلانات بالذكاء الاصطناعي مقيم في مصر: نبذة عني، وخبراتي، وطريقة عملي.",
 "Youssef Hussein, graphic designer based in Egypt: profile, experience and how I work.": "يوسف حسين، مصمم جرافيك مقيم في مصر: نبذة عني، وخبراتي، وطريقة عملي.",
})
RAW += [
 ('Youssef Hussein, <span class="soft">Your Graphic Designer</span>', 'يوسف حسين، <span class="soft">مصمم الجرافيك الخاص بك</span>'),
 ("<b>I make ads with AI, built around your real product.</b><br>Brands and advertising agencies send me product photos. I turn them into <b>video ads</b>, <b>UGC-style ads</b> and <b>product images</b> ready to post or run.<br>I do every step myself: the idea, the storyboard, the AI visuals, the animation, the edit and the sound. You talk to one person from the first message to the final file.",
  "<b>أصنع إعلانات بالذكاء الاصطناعي مبنية على منتجك الحقيقي.</b><br>ترسل لي العلامات التجارية ووكالات الإعلان صور المنتج، فأحوّلها إلى <b>إعلانات فيديو</b> و<b>إعلانات بأسلوب UGC</b> و<b>صور منتجات</b> جاهزة للنشر أو للإعلان الممول.<br>أنفّذ كل خطوة بنفسي: الفكرة، والستوري بورد، وصور الذكاء الاصطناعي، والأنيميشن، والمونتاج، والصوت. تتعامل مع شخص واحد من أول رسالة حتى الملف النهائي."),
 ("<b>I design for brands that want to be recognized.</b><br>For over <b>three years</b> I’ve designed <b>social media content</b>, <b>brand identities</b>, <b>logos</b> and <b>print</b> for companies and advertising agencies.<br>I start from what you sell and who buys it, then make every piece clear, readable and true to your brand, from a single post to a full identity.",
  "<b>أصمم للعلامات التجارية التي تريد أن يميّزها الناس.</b><br>منذ أكثر من <b>ثلاث سنوات</b> أصمم <b>محتوى السوشيال ميديا</b> و<b>الهويات البصرية</b> و<b>الشعارات</b> و<b>المطبوعات</b> للشركات ووكالات الإعلان.<br>أبدأ بما تبيعه ومن يشتريه، ثم أجعل كل تصميم واضحًا ومقروءًا ومعبّرًا عن علامتك، من بوست واحد إلى هوية كاملة."),
]
