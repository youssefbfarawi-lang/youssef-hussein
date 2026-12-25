"""Three more profiles: video editing, social media, media buying.
No workplaces, no numbers and no results are claimed here: only services and how he works."""
from profiles import CONDITIONS, COST, START, REMOTE


def ic(d):
    return ('<svg width="24" height="24" viewBox="0 0 256 256" fill="none" stroke="currentColor" stroke-width="16" stroke-linecap="round" stroke-linejoin="round">' + d + '</svg>')


PHONE = ic('<rect x="68" y="28" width="120" height="200" rx="22"/><path d="M114 100v56l44-28z"/>')
SCISSORS = ic('<circle cx="64" cy="72" r="28"/><circle cx="64" cy="184" r="28"/><path d="M88 88l136 88M88 168l136-88"/>')
CAPTION = ic('<rect x="28" y="52" width="200" height="152" rx="18"/><path d="M64 132h52M144 132h48M64 168h84M176 168h16"/>')
SOUND = ic('<path d="M40 104v48M84 64v128M128 88v80M172 48v160M216 104v48"/>')
CALENDAR = ic('<rect x="36" y="48" width="184" height="172" rx="18"/><path d="M36 100h184M84 28v36M172 28v36M84 144h36M84 180h72"/>')
PEN = ic('<path d="M44 212l12-52L172 44a20 20 0 0 1 28 0l12 12a20 20 0 0 1 0 28L96 200zM148 68l40 40"/>')
CHAT = ic('<path d="M44 48h168a12 12 0 0 1 12 12v112a12 12 0 0 1-12 12h-84l-44 36v-36H44a12 12 0 0 1-12-12V60a12 12 0 0 1 12-12zM80 100h96M80 136h60"/>')
CHART = ic('<path d="M36 40v176h184M72 164l44-48 36 28 60-72M172 72h40v40"/>')
SLIDERS = ic('<path d="M40 76h88M184 76h32M40 180h32M128 180h88"/><circle cx="156" cy="76" r="26"/><circle cx="100" cy="180" r="26"/>')
TARGET = ic('<circle cx="128" cy="128" r="96"/><circle cx="128" cy="128" r="52"/><circle cx="128" cy="128" r="8" fill="currentColor"/>')
SPLIT = ic('<rect x="32" y="48" width="80" height="160" rx="14"/><rect x="144" y="48" width="80" height="160" rx="14"/><path d="M164 128l14 16 26-32"/>')

MORE = {
 "video": {
  "key": "video", "role": "Video Editor", "glow": "b", "palette": "video", "tone": "ai",
  "home": "video-editing.html", "about_page": "video-editing-about.html",
  "title": "Youssef Hussein | Video Editor",
  "desc": "Video editing for Reels, TikTok and product ads: cutting, captions, sound and color by Youssef Hussein.",
  "about_title": "About Youssef Hussein | Video Editor",
  "about_desc": "Youssef Hussein, video editor based in Egypt: profile and how I work.",
  "lede": "I cut raw footage into short videos people watch to the end.",
  "wa": "Hi Youssef, I need a video edited",
  "work": None, "svc_title": "What I can edit for you",
  "services": [
   (PHONE, "Reels &amp; Short Videos", "Vertical videos for Reels, TikTok and Shorts, with a strong opening and no slow moments in between.", ["Reels", "TikTok", "Shorts"]),
   (SCISSORS, "Ad Editing", "Product and brand ads cut from your footage, with one clear message and extra versions when you want to test.", ["Product ads", "Hooks", "Ad versions"]),
   (CAPTION, "Captions &amp; Titles", "Clean, readable captions and on-screen text in Arabic or English, timed to the voice.", ["Arabic", "English", "On-screen text"]),
   (SOUND, "Sound &amp; Color", "Music, sound effects, balanced voice levels and color correction, so the video feels finished.", ["Music", "Sound effects", "Color"]),
  ],
  "closing": "Let’s edit your next video", "social": ["LinkedIn", "WhatsApp"],
  "statement": [
   ["I’m Youssef, a", "*video editor"],
   ["I take your", "*raw footage", "and find", "*the story", "inside it."],
   ["The", "*first seconds", "give people a reason to stay"],
   ["then every", "*cut", "*caption", "and", "*sound", "keeps them watching."],
   ["If a shot doesn’t help", "*the message", "it goes", "*out"],
  ],
  "statement_ar": [
   ["أنا يوسف،", "*مونتير فيديو"],
   ["آخذ", "*اللقطات الخام", "وأستخرج منها", "*القصة"],
   ["*الثواني الأولى", "تعطي المشاهد سببًا للبقاء"],
   ["ثم يأتي كل", "*قطع", "*نص", "و", "*صوت", "ليكمل المشاهدة."],
   ["وأي لقطة لا تخدم", "*الرسالة", "تخرج من", "*الفيديو"],
  ],
  "faq": [
   CONDITIONS,
   ("What do you need from me to start editing?", "<p>Your footage in its original quality, your logo, where the video will be posted, and one or two videos you like the style of.</p>"),
   ("Can you edit footage filmed on a phone?", "<p>Yes. Clear light and clean sound matter more than the camera. Send me the original files, not copies from WhatsApp, because it lowers the quality.</p>"),
   ("How long does an edit take?", "<p>It depends on the length of the footage and the number of revision rounds. We agree on the delivery date before I start.</p>"),
   COST, START, REMOTE,
  ],
  "about": {
   "your": "Your Video Editor",
   "bio": "<b>I edit short videos and ads that hold attention.</b><br>I work in <b>Adobe Premiere Pro</b>: cutting, pacing, captions, music, sound effects and color.<br>I start from the message, then choose the opening that makes people stop. After that I remove everything that slows the video down, until only what matters is left.",
   "sign": "Let’s turn your footage into a video people finish.",
   "tags": ["Reels &amp; Short Videos", "Ad Editing", "Captions", "Sound Design", "Color Correction"],
   "steps": [
    ("Brief &amp; Footage", "I watch all your footage, and learn who the video is for, where it will be posted and what people should do after watching."),
    ("Structure &amp; Hook", "I choose the opening and put the best moments in order, so the video has a clear start, middle and end."),
    ("Edit &amp; Sound", "I cut for pace, then add captions, music, sound effects and color correction."),
    ("Feedback &amp; Delivery", "I apply your notes, then deliver the final video in the sizes you need for each platform."),
   ],
  },
  "cv": {
   "file": "Youssef_Hussein_Video_Editor_CV.pdf", "site": "youssefhussein.com/video-editing",
   "lead": "Short videos and ads for social media",
   "about": "I am a video editor working on short videos and ads for social media. I handle the edit from raw footage to the final file: structure, cutting, pacing, captions, music, sound effects and color correction. I pay close attention to the first seconds and remove anything that slows the video down. I deliver on time and take feedback well.",
   "skills": ["Editing Reels, TikTok videos and Shorts.", "Editing product and brand ads, with several versions for testing.", "Hooks, structure and pacing for short videos.",
              "Captions and on-screen text in Arabic and English.", "Music, sound effects and voice levels.", "Color correction.", "Adobe Premiere Pro."],
   "time": [], "courses": ["Content creation", "The secret language of visual communication", "Colors", "Marketing basics", "Copywriting"],
  },
 },
 "social": {
  "key": "social", "role": "Social Media Specialist", "glow": "m", "palette": "home", "tone": "design",
  "home": "social-media.html", "about_page": "social-media-about.html",
  "title": "Youssef Hussein | Social Media Specialist",
  "desc": "Social media planning, content ideas, captions and page management by Youssef Hussein.",
  "about_title": "About Youssef Hussein | Social Media Specialist",
  "about_desc": "Youssef Hussein, social media specialist based in Egypt: profile and how I work.",
  "lede": "I plan, write and manage social media pages for brands.",
  "wa": "Hi Youssef, I need help with my social media pages",
  "work": "social", "work_title": "Recent social media work", "svc_title": "What I can do for your pages",
  "services": [
   (CALENDAR, "Content Plan", "A monthly calendar that says what to post, when to post it and why, built around your goals.", ["Monthly calendar", "Content pillars", "Offers"]),
   (PEN, "Post Ideas &amp; Captions", "Ideas, hooks and captions in Arabic or English that sound like your brand.", ["Hooks", "Captions", "Reel scripts"]),
   (CHAT, "Page Management", "Publishing on time and keeping your pages active, organized and consistent.", ["Facebook", "Instagram", "Publishing"]),
   (CHART, "Performance Review", "A clear look at which posts worked and which didn’t, and what we change next month.", ["Reach", "Engagement", "Next steps"]),
  ],
  "closing": "Let’s get your pages moving", "social": ["LinkedIn", "WhatsApp"],
  "statement": [
   ["I’m Youssef, a", "*social media specialist"],
   ["I learn", "*who your customers are", "and", "*what they care about"],
   ["then I build a", "*monthly plan", "of", "*posts", "*reels", "and", "*offers"],
   ["I write the", "*ideas", "and", "*captions", "in your brand’s voice"],
   ["and we keep", "*what works", "and drop", "*what doesn’t"],
  ],
  "statement_ar": [
   ["أنا يوسف،", "*أخصائي سوشيال ميديا"],
   ["أفهم", "*من هم عملاؤك", "و", "*ما الذي يهمهم"],
   ["ثم أبني", "*خطة شهرية", "من", "*البوستات", "*الريلز", "و", "*العروض"],
   ["وأكتب", "*الأفكار", "و", "*الكابشن", "بصوت علامتك التجارية"],
   ["ونكمل على", "*ما ينجح", "ونترك", "*ما لا ينجح"],
  ],
  "faq": [
   CONDITIONS,
   ("What do you need from me to start?", "<p>Access to your pages, your logo and photos, what you sell, and what you want from social media: more messages, more sales or more people knowing you.</p>"),
   ("Do you approve posts with me before publishing?", "<p>Yes. You see the monthly plan and the captions first, and nothing is published before you approve it.</p>"),
   ("How long until I see results?", "<p>It depends on your market, your offer and how often you post. I don’t promise numbers. I review the performance every month and we adjust the plan.</p>"),
   COST, START, REMOTE,
  ],
  "about": {
   "your": "Your Social Media Specialist",
   "bio": "<b>I help brands post with a plan.</b><br>I handle the <b>content calendar</b>, <b>post ideas</b>, <b>captions</b> and <b>publishing</b>, so your pages stay active and speak in one voice.<br>I start from your customers and your goals, then decide what is worth posting. Every month we look at the numbers and improve the next plan.",
   "sign": "Let’s give your pages a clear plan.",
   "tags": ["Content Plan", "Captions", "Hooks", "Reel Ideas", "Page Management"],
   "steps": [
    ("Brand &amp; Audience", "I study what you sell, who buys it and what your competitors post, then agree with you on one clear goal."),
    ("Monthly Plan", "I build a calendar with the topics, formats and dates, and you approve it before we start."),
    ("Create &amp; Publish", "I write the ideas and captions, prepare the posts and publish them on time."),
    ("Review &amp; Improve", "At the end of the month I show you what worked, what didn’t, and what we do next."),
   ],
  },
  "cv": {
   "file": "Youssef_Hussein_Social_Media_CV.pdf", "site": "youssefhussein.com/social-media",
   "lead": "Content planning, captions and page management",
   "about": "I am a social media specialist who plans, writes and manages content for brands. I build monthly calendars, write ideas, hooks and captions in Arabic and English, and publish on time. I start from the customer and the goal, then review the numbers every month to improve the next plan. I stay organized, communicate clearly and take feedback well.",
   "skills": ["Monthly content plans and calendars.", "Post ideas, hooks and captions in Arabic and English.", "Short video ideas and scripts for Reels and TikTok.",
              "Publishing and managing Facebook and Instagram pages.", "Reviewing reach and engagement, and improving the plan.", "Preparing social media posts in Adobe Photoshop."],
   "time": [], "courses": ["Content creation", "Copywriting", "Marketing basics", "Facebook ADS", "Social media designs", "The secret language of visual communication"],
  },
 },
 "media": {
  "key": "media", "role": "Media Buyer", "glow": "", "palette": "about", "tone": "ai",
  "home": "media-buying.html", "about_page": "media-buying-about.html",
  "title": "Youssef Hussein | Media Buyer",
  "desc": "Meta ads campaigns on Facebook and Instagram: setup, targeting, creative testing and reports by Youssef Hussein.",
  "about_title": "About Youssef Hussein | Media Buyer",
  "about_desc": "Youssef Hussein, media buyer based in Egypt: profile and how I work.",
  "lede": "I run Facebook and Instagram ads, and test until we know what sells.",
  "wa": "Hi Youssef, I want to run ads for my business",
  "work": None, "svc_title": "What I can run for you",
  "services": [
   (SLIDERS, "Campaign Setup", "Meta campaigns built around one goal: messages, leads or sales, with a clear structure and budget.", ["Messages", "Leads", "Sales"]),
   (TARGET, "Audience &amp; Targeting", "Choosing who sees the ad: new people, similar audiences, and people who already know you.", ["New audiences", "Lookalike", "Retargeting"]),
   (SPLIT, "Creative Testing", "Testing different hooks, visuals and offers against each other, so the budget goes to the ad that works.", ["Hooks", "Visuals", "Offers"]),
   (CHART, "Tracking &amp; Reports", "Simple reports that show what you spent, what came back and what we change next.", ["Cost per result", "Spend", "Next steps"]),
  ],
  "closing": "Let’s launch your next campaign", "social": ["LinkedIn", "WhatsApp"],
  "statement": [
   ["I’m Youssef, a", "*media buyer"],
   ["I run ads on", "*Facebook", "and", "*Instagram", "for the Egyptian market."],
   ["Before I spend, I look at", "*your offer", "*your margin", "and", "*your customer"],
   ["then I test", "*hooks", "*visuals", "and", "*audiences"],
   ["I stop", "*what wastes money", "and grow", "*what brings customers"],
  ],
  "statement_ar": [
   ["أنا يوسف،", "*ميديا باير"],
   ["أدير الإعلانات على", "*فيسبوك", "و", "*إنستجرام", "في السوق المصري."],
   ["قبل أن أصرف الميزانية أراجع", "*عرضك", "*هامش ربحك", "و", "*عميلك"],
   ["ثم أختبر", "*الجُمل الافتتاحية", "*التصميمات", "و", "*الجمهور"],
   ["أوقف", "*ما يهدر المال", "وأكبّر", "*ما يجلب العملاء"],
  ],
  "faq": [
   CONDITIONS,
   ("What do you need from me to start a campaign?", "<p>Access to your page and ad account, what you sell and its price, your monthly budget, and the results of any ads you ran before.</p>"),
   ("Is the ad budget included in your price?", "<p>No. You pay the ad budget directly to Meta from your own account, and my fee is separate.</p>"),
   ("Can you guarantee results?", "<p>No. Results depend on the product, the price, the offer and the market. What I do is test in an organized way, show you the numbers clearly, and stop what isn’t working.</p>"),
   COST, START, REMOTE,
  ],
  "about": {
   "your": "Your Media Buyer",
   "bio": "<b>I run Meta ads with clear goals and clear numbers.</b><br>I’ve managed <b>paid campaigns on Facebook and Instagram</b> and <b>creative testing</b> for the Egyptian market.<br>I look at the offer and the profit margin first, because a good campaign can’t save a weak offer. Then I test, read the numbers and move the budget to what works.",
   "sign": "Let’s make your ad budget work harder.",
   "tags": ["Meta Ads", "Campaign Setup", "Targeting", "Creative Testing", "Reports"],
   "steps": [
    ("Offer &amp; Numbers", "I look at your product, price, margin and past results, then agree with you on a goal and a budget."),
    ("Campaign Plan", "I choose the campaign type and audiences, and list the hooks and visuals we test first."),
    ("Launch &amp; Test", "I launch the ads, follow the results, and give each test enough time before I judge it."),
    ("Optimize &amp; Report", "I stop the weak ads, move the budget to the strong ones, and send you a report you can understand."),
   ],
  },
  "cv": {
   "file": "Youssef_Hussein_Media_Buyer_CV.pdf", "site": "youssefhussein.com/media-buying",
   "lead": "Facebook and Instagram ads for the Egyptian market",
   "about": "I am a media buyer working with Meta ads on Facebook and Instagram. I have managed paid campaigns and creative testing for the Egyptian market. I start from the offer, the margin and the customer, then plan the campaign, test hooks, visuals and audiences, and move the budget to what works. I report clearly and don’t hide weak results.",
   "skills": ["Setting up Meta campaigns for messages, leads and sales.", "Audience research, lookalike audiences and retargeting.", "Creative testing: hooks, visuals and offers.",
              "Reading results and moving the budget to what works.", "Product data files for Meta catalog ads.", "Ad copy in Arabic and English.", "Clear reports for clients."],
   "time": [], "courses": ["Facebook ADS", "Marketing basics", "Copywriting", "Content creation", "The secret language of visual communication"],
  },
 },
}
