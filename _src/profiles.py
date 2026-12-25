"""All the copy that differs between the two profiles (AI ads / graphic design)."""

REACH = ('<p>Send me a message on WhatsApp or by email, and I’ll get back to you as soon as possible.</p>'
         '<p><button class="copy" data-copy="+201007249310" title="Copy number">(+20) 1007249310</button> &nbsp;or&nbsp; '
         '<button class="copy" data-copy="youssefbfarawi@gmail.com" title="Copy email">youssefbfarawi@gmail.com</button></p>')
CONDITIONS = ("Do you have any conditions before starting a project?",
              "<p>Yes. I don’t create any images of women that aren’t modest, and I don’t advertise haram products such as alcohol, gambling, and similar things.</p>")
COST = ("How much will it cost me to work with you?",
        "<p>It depends on the scope and type of project. Once I understand your needs, I’ll send a custom quote that fits your goals and budget, with no hidden costs.</p>")
START = ("How do we start working together?", REACH)
REMOTE = ("Do you work with clients remotely?", "<p>Yes. I work fully remotely with agencies and brands, in Arabic or English.</p>")

PROFILES = {
 "ai": {
  "key": "ai", "role": "AI Ads Creator", "glow": "", "home": "ai.html", "about_page": "ai-about.html",
  "lede": "I turn your product photos into video ads people stop to watch.",
  "wa": "Hi Youssef, I want an AI ad for my product",
  "work_title": "Recent AI ads", "svc_title": "What I can make for you",
  "tools_title": "AI tools I use",
  "tools": ["Higgsfield", "Magnific", "Google Flow", "Nano Banana Pro", "Seedance 2.0", "Kling", "Seedream", "Midjourney", "Adobe Premiere Pro"],
  "closing": "Let’s make your next ad",
  "social": ["Instagram", "Facebook", "LinkedIn", "WhatsApp"],
  "statement": [
   ["I’m Youssef, an", "*AI ads creator"],
   ["I turn your", "*product photos", "into", "*video ads", "people stop to watch."],
   ["Every ad starts with", "*one clear idea", "and a", "*storyboard"],
   ["then comes the", "*AI visuals", "*animation", "*editing", "and", "*sound"],
   ["I check your product", "*frame by frame", "so its label, colors and shape", "*stay real"],
   ["You get the look of a", "*studio shoot", "without booking", "*a crew", "or", "*a location"],
  ],
  "statement_ar": [
   ["أنا يوسف،", "*صانع إعلانات بالذكاء الاصطناعي"],
   ["أحوّل", "*صور منتجك", "إلى", "*إعلانات فيديو", "يتوقف الناس لمشاهدتها."],
   ["كل إعلان يبدأ من", "*فكرة واحدة واضحة", "و", "*ستوري بورد"],
   ["ثم تأتي", "*صور الذكاء الاصطناعي", "*الأنيميشن", "*المونتاج", "و", "*الصوت"],
   ["أراجع منتجك", "*لقطةً بلقطة", "ليبقى الملصق واللون والشكل", "*مطابقًا للحقيقة"],
   ["تحصل على مستوى", "*تصوير الاستوديو", "بدون حجز", "*فريق تصوير", "أو", "*موقع تصوير"],
  ],
  "jobs": [
   ("AI Ads Creator", "CLEANIC", "Jan 2026 - Present · Full-time, remote"),
   ("Ads &amp; Visual Content", "Freelance", "Aug 2022 - Present"),
  ],
  "faq": [
   CONDITIONS,
   ("What do you need from me to make an AI ad?", "<p>Clear photos of your product, your logo, and a short brief: who the ad is for, where it will run, and any references you like. I take it from there: concept, storyboard, visuals, animation, edit and sound.</p>"),
   ("Will my real product look accurate?", "<p>Yes. Every shot is built from your actual product photos, and I check the label, colors and shape frame by frame. Any shot that drifts from the real product gets fixed before it’s animated.</p>"),
   ("Why AI ads instead of a traditional shoot?", "<p>You get studio-level, cinematic visuals without booking a crew, a location or props. That means you can test more ideas, move faster, and spend less on every creative.</p>"),
   ("What’s your usual turnaround time?", "<p>Image sets and short ads can be ready within a day or two. Full campaigns take longer depending on the number of shots and revision rounds.</p>"),
   COST, START, REMOTE,
  ],
  "about": {
   "your": "Your AI Ads Creator",
   "bio": "<b>I make ads with AI, built around your real product.</b><br>Brands and advertising agencies send me product photos. I turn them into <b>video ads</b>, <b>UGC-style ads</b> and <b>product images</b> ready to post or run.<br>I do every step myself: the idea, the storyboard, the AI visuals, the animation, the edit and the sound. You talk to one person from the first message to the final file.",
   "sign": "Let’s turn your product into an ad people stop for.",
   "tags": ["AI Video Ads", "AI Product Photography", "AI UGC Ads", "Ad Concepts", "Storyboards"],
   "rows": [("AI Ads Creator", "CLEANIC", "2026"), ("Ads &amp; Visual Content", "Freelance", "2022")],
   "steps": [
    ("Brief &amp; Product Study", "I start with your product, your audience and where the ad will run. I study the product closely, its shape, label, colors and materials, and gather references so the creative direction fits your brand and your goal."),
    ("Concept &amp; Storyboard", "I build the idea around what will make people stop and buy, then turn it into a shot-by-shot storyboard with the format, timing and camera moves planned before anything is generated."),
    ("AI Production", "I generate every still from your real product photos, fix any shot that drifts from the product, then animate the approved frames into smooth, cinematic motion."),
    ("Edit, Sound &amp; Delivery", "I assemble the ad in Premiere with music and sound effects, apply your feedback, and deliver final files in the right sizes for Reels, TikTok, YouTube or your ad account."),
   ],
  },
  "cv": {
   "file": "Youssef_Hussein_AI_Ads_CV.pdf", "site": "youssefhussein.com/ai",
   "lead": "AI video ads, UGC-style ads and product photography",
   "about": "I produce video ads, UGC-style ads and product photography with AI for brands and advertising agencies. I handle the full process: concept, storyboard, image generation, animation, and the final edit with music and sound. Every shot is built from the client’s real product photos and checked for accuracy before it is animated. I deliver on time and keep learning as the tools change.",
   "skills": [
    "AI video ad production: concept, storyboard, image generation, animation and edit.",
    "AI product photography and AI UGC-style ads with talking presenters.",
    "AI platforms: Higgsfield, Magnific and Google Flow.",
    "AI tools: Nano Banana Pro, Seedance 2.0, Kling, Seedream and Midjourney.",
    "Prompt engineering for image and video models, with product accuracy checks.",
    "Video editing, music and sound design in Adobe Premiere Pro.",
    "Ad scripts, hooks and creative testing for Meta ads."],
   "time": [
    ("work", "Jan 2026 – Present", "CLEANIC", "AI Ads Creator · full-time, remote"),
    ("work", "Aug 2022 – Present", "Freelance", "Ads and visual content for brands and agencies")],
   "courses": ["Marketing basics", "Facebook ADS", "Copywriting", "Content creation", "The secret language of visual communication", "Colors", "Fundamentals of Blender"],
  },
 },
 "design": {
  "key": "design", "role": "Graphic Designer", "glow": "m", "home": "design.html", "about_page": "design-about.html",
  "lede": "I design social media posts, logos and brand identities people remember.",
  "wa": "Hi Youssef, I need a design for my brand",
  "work_title": "Recent design work", "svc_title": "What I can design for you",
  "tools_title": "Design tools I use",
  "tools": ["Adobe Photoshop", "Adobe Illustrator", "Adobe InDesign", "Adobe After Effects"],
  "closing": "Let’s design something together",
  "social": ["Behance", "LinkedIn", "WhatsApp"],
  "statement": [
   ["I’m Youssef, a", "*graphic designer", "with over", "*three years", "of experience."],
   ["I design", "*social media posts", "*logos", "and", "*brand identities"],
   ["Before I open a file, I learn", "*who you sell to", "and", "*what you want to say"],
   ["then I choose the", "*layout", "*type", "and", "*colors", "that say it clearly."],
   ["Every piece looks like it came from", "*the same brand"],
   ["on a", "*phone screen", "or on a", "*printed card"],
  ],
  "statement_ar": [
   ["أنا يوسف،", "*مصمم جرافيك", "بخبرة أكثر من", "*ثلاث سنوات"],
   ["أصمم", "*بوستات السوشيال ميديا", "*الشعارات", "و", "*الهويات البصرية"],
   ["قبل أن أبدأ التصميم أفهم", "*لمن تبيع", "و", "*ما الذي تريد قوله"],
   ["ثم أختار", "*التكوين", "*الخطوط", "و", "*الألوان", "التي توصّل الرسالة بوضوح."],
   ["وكل تصميم يبدو من", "*البراند نفسه"],
   ["على", "*شاشة الموبايل", "أو على", "*كارت مطبوع"],
  ],
  "jobs": [
   ("Graphic Designer", "Rhythm Express", "Feb 2026 - Present"),
   ("Graphic Designer", "Orbit Advertising Agency", "Jun 2025 - Dec 2025"),
   ("Graphic Designer", "Defy Advertising Agency", "May 2025 - Nov 2025"),
   ("Graphic Designer", "Waha Nore Al Hayah", "Nov 2024 - Jun 2025"),
   ("Graphic Designer", "Top Clean Company", "Jun 2023 - Nov 2024"),
   ("Graphic Designer", "Freelance", "Aug 2022 - Present"),
  ],
  "faq": [
   CONDITIONS,
   ("What do you need from me to start a design?", "<p>Your logo if you have one, the text that goes on the design, where it will be used, and a few designs you like. If you’re starting a new brand, tell me what you sell and who buys it.</p>"),
   ("Which files will I receive?", "<p>Ready-to-post images for social media, and print-ready files for anything that gets printed. If you also need the editable source files, tell me before we start.</p>"),
   ("How long does a design take?", "<p>It depends on the number of designs and revision rounds. We agree on the delivery date before I start.</p>"),
   COST, START, REMOTE,
  ],
  "about": {
   "your": "Your Graphic Designer",
   "bio": "<b>I design for brands that want to be recognized.</b><br>For over <b>three years</b> I’ve designed <b>social media content</b>, <b>brand identities</b>, <b>logos</b> and <b>print</b> for companies and advertising agencies.<br>I start from what you sell and who buys it, then make every piece clear, readable and true to your brand, from a single post to a full identity.",
   "sign": "Let’s make your brand easy to recognize.",
   "tags": ["Social Media Design", "Brand Identity", "Logo Design", "Print Design", "Photo Manipulation"],
   "rows": [("Graphic Designer", "Rhythm Express", "2026"), ("Graphic Designer", "Orbit AD Agency", "2025"), ("Graphic Designer", "Defy AD Agency", "2025")],
   "steps": [
    ("Brief &amp; Brand Study", "I start with what you sell, who you sell to and where the design will be used. I go through your logo, colors and past designs, so the new work fits what people already know about you."),
    ("Direction &amp; References", "I collect references and choose the direction: layout, type, colors and image style. You see it early, before I spend time on details."),
    ("Design", "I build the design around one clear message, then check that it reads well at its real size, on a phone screen or on paper."),
    ("Feedback &amp; Delivery", "I apply your notes, then deliver the final files in the sizes you need, ready to post or ready to print."),
   ],
  },
  "cv": {
   "file": "Youssef_Hussein_Graphic_Design_CV.pdf", "site": "youssefhussein.com/design",
   "lead": "Social media design, brand identity, logos and print · 3+ years",
   "about": "I am a graphic designer with over three years of experience in social media content, brand identities, logos and print for companies and advertising agencies. I start from the brand and its audience, then build clear layouts with strong type and color that stay consistent across every piece. I deliver on time, take feedback well, and prepare files properly for screen and print.",
   "skills": [
    "Social media design: posts, ad designs and carousels.",
    "Brand identity and logo design.",
    "Print design: company folders, business cards, flyers and menus.",
    "Photo manipulation and image merging.",
    "Layout, typography and color.",
    "Adobe Photoshop, Illustrator and InDesign.",
    "Basics in motion graphics."],
   "time": [
    ("work", "Feb 2026 – Present", "Rhythm Express", "Graphic Designer"),
    ("work", "Aug 2022 – Present", "Freelance", "Graphic design for brands and agencies"),
    ("work", "Jun 2025 – Dec 2025", "Orbit Advertising Agency", "Graphic Designer"),
    ("work", "May 2025 – Nov 2025", "Defy Advertising Agency", "Graphic Designer"),
    ("work", "Nov 2024 – Jun 2025", "Waha Nore Al Hayah", "Graphic Designer"),
    ("study", "Aug 2024 – Nov 2024", "Diploma in Graphic Design", "Adobe Photoshop, Illustrator, InDesign"),
    ("study", "Jul 2024", "Workshop in Graphic Design", "Adobe After Effects"),
    ("work", "Jun 2023 – Nov 2024", "Top Clean Company", "Graphic Designer"),
    ("work", "Oct 2022 – May 2023", "Abo Saddam Automotive", "Graphic Designer &amp; Social Media Manager")],
   "courses": ["Social media designs", "The basics of learning social media designs", "Design Formation", "Colors", "Basics of combining images", "Merge images", "Merging images, advanced level", "The secret language of visual communication", "Marketing basics"],
  },
 },
}
