"""The combined profile: AI ads and graphic design as two current jobs, side by side."""
from profiles import PROFILES, CONDITIONS, COST, START, REMOTE

AI, DE = PROFILES["ai"], PROFILES["design"]
ROLE = "AI Ads Creator &amp; Graphic Designer"
BOTH = {"both": {
  "key": "both", "role": ROLE, "glow": "b", "palette": "home",
  "home": "ai-design.html", "about_page": "ai-design-about.html",
  "title": "Youssef Hussein | " + ROLE,
  "desc": "AI video ads, AI product photography, social media design and brand identity by Youssef Hussein.",
  "about_title": "About Youssef Hussein | " + ROLE,
  "about_desc": "Youssef Hussein, AI ads creator and graphic designer based in Egypt: profile, experience and how I work.",
  "lede": "I make AI video ads and design the posts, logos and identity around them.",
  "wa": "Hi Youssef, I need AI ads and design for my brand",
  "work": "both", "work_title": "Recent AI ads", "svc_title": "What I can do for you",
  "closing": "Let’s build your next campaign",
  "social": ["Instagram", "Behance", "LinkedIn", "WhatsApp"],
  "statement": [
   ["I’m Youssef, an", "*AI ads creator", "and a", "*graphic designer"],
   ["I turn your", "*product photos", "into", "*video ads", "people stop to watch"],
   ["and I design your", "*posts", "*logo", "and", "*brand identity"],
   ["The ad and the design share the same", "*colors", "*type", "and", "*message"],
   ["so your brand looks like", "*one brand", "everywhere"],
   ["and you deal with", "*one person", "for all of it."],
  ],
  "statement_ar": [
   ["أنا يوسف،", "*صانع إعلانات بالذكاء الاصطناعي", "و", "*مصمم جرافيك"],
   ["أحوّل", "*صور منتجك", "إلى", "*إعلانات فيديو", "يتوقف الناس لمشاهدتها"],
   ["وأصمم", "*البوستات", "*الشعار", "و", "*الهوية البصرية"],
   ["الإعلان والتصميم لهما نفس", "*الألوان", "*الخطوط", "و", "*الرسالة"],
   ["فتظهر علامتك التجارية", "*بشكل واحد", "في كل مكان"],
   ["وتتعامل مع", "*شخص واحد", "في كل ذلك."],
  ],
  "jobs": [
   ("AI Ads Creator", "CLEANIC", "Jan 2026 - Present · Full-time, remote"),
   ("Graphic Designer", "Rhythm Express", "Feb 2026 - Present"),
   ("AI Ads &amp; Graphic Design", "Freelance", "Aug 2022 - Present"),
  ],
  "faq": [
   CONDITIONS,
   ("Can you handle the ads and the design together?", "<p>Yes. I can make the video ads, the product images, the posts and the brand identity as one package. You can also ask for only one of them.</p>"),
   ("What do you need from me to start?", "<p>Clear photos of your product, your logo if you have one, and a short brief: what you sell, who buys it, where the work will be used, and any references you like.</p>"),
   AI["faq"][2],
   DE["faq"][2],
   ("How long does a project take?", "<p>It depends on the number of ads and designs, and the revision rounds. We agree on the delivery date before I start.</p>"),
   COST, START, REMOTE,
  ],
  "about": {
   "your": "AI Ads &amp; Design",
   "bio": "<b>I make AI ads and I design brands.</b><br>With AI, I turn product photos into <b>video ads</b>, <b>UGC-style ads</b> and <b>product images</b>. As a graphic designer, I create <b>social media posts</b>, <b>logos</b>, <b>brand identities</b> and <b>print</b>.<br>I do both every day, and each one helps the other: the design keeps the ads true to your brand, and the ads give your designs movement.",
   "sign": "Let’s give your brand ads and design that belong together.",
   "tags": ["AI Video Ads", "AI Product Photography", "AI UGC Ads", "Social Media Design", "Brand Identity", "Print Design"],
   "rows": [("AI Ads Creator", "CLEANIC", "2026"), ("Graphic Designer", "Rhythm Express", "2026"), ("AI Ads &amp; Graphic Design", "Freelance", "2022")],
   "steps": [
    ("Brief &amp; Brand Study", "I start with your product, your customers and your brand: the logo, the colors, past designs and where the work will be used."),
    ("Concept &amp; Direction", "I set one idea and one look for everything. You see the storyboard for the ad and the direction for the design before I go into details."),
    ("AI Production &amp; Design", "I generate and animate the ad from your real product photos, and design the posts or identity in the same style."),
    ("Feedback &amp; Delivery", "I apply your notes, then deliver the final files in the sizes you need, ready to post, run or print."),
   ],
  },
  "cv": {
   "file": "Youssef_Hussein_AI_Ads_and_Design_CV.pdf", "site": "youssefhussein.com/ai-design",
   "lead": "AI video ads, product images, social media design and branding",
   "about": "I am an AI ads creator and graphic designer, working in both fields today. With AI, I produce video ads, UGC-style ads and product photography, from concept and storyboard to the final edit with sound. In design, I create social media content, brand identities, logos and print. Doing both means the ads and the designs of a brand share the same look and message. I deliver on time and keep every product accurate to the real thing.",
   "skills": [
    "AI video ad production: concept, storyboard, image generation, animation and edit.",
    "AI product photography and AI UGC-style ads with talking presenters.",
    "AI tools: Nano Banana Pro, Seedance 2.0, Kling, Seedream and Midjourney.",
    "AI platforms: Higgsfield, Magnific and Google Flow.",
    "Social media design: posts, ad designs and carousels.",
    "Brand identity and logo design.",
    "Print design: company folders, business cards, flyers and menus.",
    "Adobe Photoshop, Illustrator and InDesign.",
    "Video editing, music and sound design in Adobe Premiere Pro."],
   "time": [
    ("work", "Jan 2026 – Present", "CLEANIC", "AI Ads Creator · full-time, remote"),
    ("work", "Feb 2026 – Present", "Rhythm Express", "Graphic Designer"),
    ("work", "Aug 2022 – Present", "Freelance", "AI ads and graphic design for brands and agencies"),
    ("study", "Aug 2024 – Nov 2024", "Diploma in Graphic Design", "Adobe Photoshop, Illustrator, InDesign"),
    ("study", "Jul 2024", "Workshop in Graphic Design", "Adobe After Effects")],
   "courses": ["Social media designs", "Design Formation", "Colors", "Merging images, advanced level", "The secret language of visual communication", "Marketing basics", "Facebook ADS", "Copywriting", "Content creation"],
  },
}}
