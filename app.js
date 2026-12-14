// Prices in SAR. Change them here only.
const PRICES = { monthly: 60, yearly: 600 };

const T = {
  ar: {
    nav_features: 'المميزات', nav_workflow: 'طريقة الشغل', nav_screens: 'صور البرنامج', nav_pricing: 'الأسعار', nav_pay: 'الدفع', nav_faq: 'الأسئلة', nav_download: 'التحميل',
    pay_eyebrow: 'الدفع', pay_title: 'ادفع بـSTC Pay وفعّل برنامجك',
    pay_sub: 'الدفع اليدوي متاح دلوقتي: حوّل على رقم STC Pay وابعت الإيصال، وهنبعتلك مفتاح التفعيل.',
    pay1_t: 'حوّل المبلغ', pay1_d: '60 ريال للشهري أو 600 ريال للسنوي، على رقم STC Pay اللي تحت.',
    pay2_t: 'ابعت الإيصال', pay2_d: 'لقطة شاشة من التحويل، ومعاها الـDevice ID بتاع جهازك.',
    pay3_t: 'استلم مفتاحك', pay3_d: 'هنرد عليك بالإيميل بمفتاح التفعيل المرتبط بجهازك.',
    pay_number_label: 'رقم STC Pay', pay_cta: 'ابعت الإيصال بالإيميل',
    cta_trial: 'جرّب مجانًا 7 أيام', cta_pricing: 'شوف الأسعار', cta_buy: 'اشترك الآن',
    hero_pill: 'جديد: تحديث تلقائي + Grid Canvas + شيتات',
    hero_title: 'ارسم فوق الـPDF كأنه ملف CAD',
    hero_lead: 'حوائط، أبواب وشبابيك، أبعاد، غرف، طباعة وشيتات — كل ده فوق ملفات PDF وDWG، بمقاسات حقيقية بالمليمتر وسكيل الرسم.',
    trust_1: 'تجربة 7 أيام بدون بطاقة', trust_2: 'يشتغل أوفلاين', trust_3: 'عربي وإنجليزي',
    float_wall: 'طول الحائط', float_scale: 'سكيل الرسم',
    stat1_n: '7 أيام', stat1_l: 'تجربة كاملة قبل الاشتراك',
    stat2_n: 'PDF · DWG · DXF', stat2_l: 'الملفات المدعومة',
    stat3_n: 'mm', stat3_l: 'مقاسات حقيقية بالمليمتر',
    stat4_n: 'أوفلاين', stat4_l: 'الشغل كله على جهازك',
    features_eyebrow: 'المميزات', features_title: 'مصمم لشغل الشوب دروينج، مش مجرد محرر PDF',
    features_sub: 'أدوات بتفكر زي برامج الـCAD والـBIM، بس شغالة فوق الملف اللي إنت أصلًا مستلمه.',
    f1_t: 'حوائط زي Revit', f1_d: 'سمك بالمليمتر الحقيقي، تعبئة وهاتش، حوائط مستقيمة ومقوسة، والحوائط المتصلة بتتمدد مع بعض.',
    f2_t: 'أبواب وشبابيك على الحائط', f2_d: 'بتتركب على الحائط مع معاينة قبل التثبيت، ومكتبة جاهزة بتفاصيلها الكاملة.',
    f3_t: 'أبعاد ذكية', f3_d: 'Linear وAngle وRadius وArea بتلتقط على هندسة الـPDF، وتعديل الطول بيحرّك الحائط المرتبط.',
    f4_t: 'سناب CAD حقيقي', f4_d: 'END وMID وINT وCEN مع ORTHO وPOLAR، وشبكة بتتكبّر مع الزوم.',
    f5_t: 'Grid Canvas وشيتات', f5_d: 'مساحة رسم من غير حدود، وشيتات بمقاس حقيقي، وكل شيت بيتطبع لوحده.',
    f6_t: 'طبقات وجروبات', f6_d: 'جروبات مسماة، تحديد فرعي للنقط والأضلاع، ونسخ ومرايا للمجموعة كوحدة واحدة.',
    vid_eyebrow: 'فيديوهات تعليمية', vid_title: 'شوف الشغل بيتم إزاي',
    vid_sub: 'فيديوهات قصيرة مسجلة من البرنامج نفسه.',
    vid1_t: 'أول خطوات: التنقل في الرسم', vid1_d: 'الزوم بالعجلة، وFit page، وفتح الدرج الجانبي.',
    vid2_t: 'تعديل النص جوه الـPDF', vid2_d: 'تفعيل Edit Text Mode والبحث عن النص واستبداله.',
    vid3_t: 'التصدير الجماعي بالمسار اللي تحدده', vid3_d: 'اختيار الفولدر، وقالب المسار، وقائمة الدفعات.',
    pro_eyebrow: 'الميزات الأقوى', pro_title: 'اللي بيفرّق البرنامج عن أي محرر PDF',
    pro_sub: 'تعديل نصوص الملف، قراءة وتعديل الصور، وتصدير عدد كبير من اللوحات في دفعة واحدة.',
    pro1_tag: 'تعديل النص', pro1_t: 'عدّل النص جوه الـPDF مباشرة',
    pro1_d: 'اضغط على أي نص في الصفحة وعدّله. البرنامج بيحاول يطابق الخط الأصلي والحجم واللون، ولو الخط مش متاح بيستخدم أقرب خط.',
    pro1_b1: 'بحث واستبدال في ملف واحد أو في كل الملفات المحددة',
    pro1_b2: 'تحريك النص لمكان تاني، وتغيير الحجم واللون',
    pro1_b3: 'Undo PDF بيرجّع الملف الأصلي لو غلطت',
    pro1_cap: 'وضع تعديل النص: النصوص المحددة بتتظلل والبحث والاستبدال جنب الصفحة',
    pro2_tag: 'قراءة الصور', pro2_t: 'اقرا النص من الصور وعدّله',
    pro2_d: 'صورة ممسوحة أو صورة مستوردة من الملف؟ البرنامج بيقرا النص عربي وإنجليزي، وتعدّل كل سطر لوحده مع الحفاظ على شكل الصورة.',
    pro2_b1: 'تعرّف على النص عربي وإنجليزي',
    pro2_b2: 'Clone Stamp وSpot Healing لإزالة العلامات',
    pro2_b3: 'النتيجة طبقة قابلة للتعديل بتتحرق في الملف عند الحفظ',
    pro2_cap: 'OCR للصور · Clone · Healing',
    pro3_tag: 'تصدير جماعي', pro3_t: 'صدّر مئات اللوحات في دفعة واحدة',
    pro3_d: 'حدّد الملفات، واختار التخصص أو القائمة، واضغط تصدير. كل الملفات بتتحرق بالتعديلات وبتتجمع في ZIP مرتب.',
    pro3_b1: 'تختار أي فولدر تصدّر فيه، وتكتب المسار بالترتيب اللي تحتاجه، وكل سطر في القائمة ياخد مكانه',
    pro3_b2: 'تنظيم حسب التخصص أو القائمة، وبادئة ولاحقة لأسماء الملفات',
    pro3_b3: 'Apply Overwrite لو عايز تكتب التعديلات في نفس الملفات مباشرة',
    pro3_cap: 'Batch Export: الملفات المحددة + التخصص + المسار قبل التصدير',
    wf_eyebrow: 'طريقة الشغل', wf_title: 'من الملف لحد الطباعة في 4 خطوات',
    wf_sub: 'البرنامج مبني على طريقة شغل المهندس، مش على قوائم معقدة.',
    wf1_t: 'افتح الملف', wf1_d: 'PDF أو DWG أو صورة. الـDWG بيتحول تلقائيًا لو AutoCAD متثبت.',
    wf2_t: 'حدد السكيل', wf2_d: 'اختار سكيل الرسم والوحدة، والأبعاد بتطلع بالقيم الحقيقية.',
    wf3_t: 'ارسم وقيس', wf3_d: 'حوائط وأبواب وأبعاد وغرف، والسناب بيلقط على كل حاجة.',
    wf4_t: 'اطبع أو صدّر', wf4_d: 'Apply يكتب التعديلات في الملف، والطباعة بمقاس الورق الحقيقي، أو تصدير ZIP لعدة ملفات.',
    screens_eyebrow: 'من داخل البرنامج', screens_title: 'شوف البرنامج بعينك',
    screens_sub: 'لقطات حقيقية من الواجهة. اضغط على أي صورة للتكبير.',
    s_wall: 'أداة الحائط مع إعداداتها', s_dim: 'الأبعاد', s_layers: 'الطبقات والجروبات', s_grid: 'Grid Canvas', s_sheets: 'تبويب الشيتات', s_plot: 'الطباعة',
    pricing_eyebrow: 'الأسعار', pricing_title: 'اختار الاشتراك اللي يناسبك',
    pricing_sub: 'بالريال السعودي. ابدأ بالتجربة المجانية، ولما تكون جاهز اشترك.',
    billing_monthly: 'شهري', billing_yearly: 'سنوي', save_tag: 'وفّر شهرين',
    currency: 'ريال', per_month: 'في الشهر', per_year: 'في السنة',
    save_note: 'وفّر {x} ريال مقارنة بالشهري',
    plan_trial_t: 'تجربة', plan_trial_per: '7 أيام',
    plan_trial_1: 'كل المميزات', plan_trial_2: 'من غير بطاقة ولا مفتاح', plan_trial_3: 'بعدها يلزم اشتراك',
    plan_pro_t: 'الاشتراك الكامل', plan_best: 'الأكثر طلبًا',
    plan_pro_1: 'كل المميزات بدون حدود', plan_pro_2: 'تحديثات مجانية أثناء الاشتراك', plan_pro_3: 'مفتاح مرتبط بجهازك', plan_pro_4: 'دعم عبر الإيميل',
    download_title: 'جاهز تبدأ؟', download_sub: 'الإنستالر بيشتغل على ويندوز 10 وويندوز 11 (64 بت).',
    download_btn: 'حمّل التجربة المجانية', manual_btn: 'تحميل المانوال (PDF)',
    dl_step1: 'ثبّت البرنامج. لو ظهر تحذير ويندوز اختار More info ← Run anyway.',
    dl_step2: 'التجربة 7 أيام من أول تشغيل، وبعدها تظهر نافذة التفعيل فيها Device ID.',
    dl_step3: 'ابعت الـDevice ID واستلم مفتاح التفعيل.',
    faq_eyebrow: 'الأسئلة الشائعة', faq_title: 'عندك سؤال؟',
    faq1_q: 'البرنامج بيشتغل أوفلاين؟', faq1_a: 'أيوه، بعد التفعيل الشغل كله على جهازك. النت بس للتحديثات وفحص الترخيص.',
    faq2_q: 'المفتاح بيشتغل على أكتر من جهاز؟', faq2_a: 'لأ، كل مفتاح مرتبط بجهاز واحد (Device ID). لو محتاج تنقل الترخيص لجهاز تاني كلمنا.',
    faq3_q: 'إيه اللي بيحصل لو الاشتراك خلص؟', faq3_a: 'البرنامج بيتقفل بعد انتهاء الاشتراك، وملفاتك محفوظة. التجديد بيصدر مفتاح جديد.',
    faq4_q: 'بيقرأ ملفات DWG؟', faq4_a: 'أيوه، لو AutoCAD متثبت على جهازك. وبيقرأ PDF وDXF والصور.',
    faq5_q: 'فيه دعم فني؟', faq5_a: 'أيوه، عن طريق الإيميل، وبنرد في أقرب وقت.',
    contact_title: 'محتاج تتواصل معانا؟', contact_sub: 'للاشتراك أو الاستفسار أو طلب مفتاح التفعيل.',
    contact_email: 'ابعت إيميل', contact_faq: 'واتساب',
    footer_tag: 'برنامج رسم تنفيذي على ملفات PDF وDWG، للمهندسين والمكاتب الفنية.',
    footer_note: 'الأسعار بالريال السعودي. الضرائب تظهر عند الدفع.',
  },
  en: {
    nav_features: 'Features', nav_workflow: 'Workflow', nav_screens: 'Screenshots', nav_pricing: 'Pricing', nav_pay: 'Payment', nav_faq: 'FAQ', nav_download: 'Download',
    pay_eyebrow: 'Payment', pay_title: 'Pay with STC Pay and activate',
    pay_sub: 'Manual payment is available now: transfer to the STC Pay number below, send the receipt, and we will send your activation key.',
    pay1_t: 'Transfer the amount', pay1_d: '60 SAR monthly or 600 SAR yearly, to the STC Pay number below.',
    pay2_t: 'Send the receipt', pay2_d: 'A screenshot of the transfer, plus the Device ID of your computer.',
    pay3_t: 'Receive your key', pay3_d: 'We reply by email with the activation key bound to your device.',
    pay_number_label: 'STC Pay number', pay_cta: 'Send the receipt by email',
    cta_trial: 'Try free for 7 days', cta_pricing: 'See pricing', cta_buy: 'Subscribe now',
    hero_pill: 'New: auto-updates, Grid Canvas & sheets',
    hero_title: 'Draw on PDFs like a CAD file',
    hero_lead: 'Walls, doors and windows, dimensions, rooms, plotting and sheets — on PDF and DWG files, with real millimetre sizes and drawing scale.',
    trust_1: '7-day trial, no card', trust_2: 'Works offline', trust_3: 'Arabic & English',
    float_wall: 'Wall length', float_scale: 'Drawing scale',
    stat1_n: '7 days', stat1_l: 'Full trial before you subscribe',
    stat2_n: 'PDF · DWG · DXF', stat2_l: 'Supported file types',
    stat3_n: 'mm', stat3_l: 'Real millimetre sizes',
    stat4_n: 'Offline', stat4_l: 'All work stays on your computer',
    features_eyebrow: 'Features', features_title: 'Built for shop-drawing work, not just a PDF editor',
    features_sub: 'Tools that think like CAD and BIM software, running on the file you already received.',
    f1_t: 'Revit-style walls', f1_d: 'Real millimetre thickness, fills and hatch, straight and curved walls, and connected walls that stretch together.',
    f2_t: 'Doors & windows on walls', f2_d: 'Hosted on the wall with a preview before placing, plus a ready library with full details.',
    f3_t: 'Smart dimensions', f3_d: 'Linear, Angle, Radius and Area dimensions snap to PDF geometry; editing a length moves the linked wall.',
    f4_t: 'Real CAD snapping', f4_d: 'END, MID, INT and CEN snaps with ORTHO and POLAR, and a grid that scales with zoom.',
    f5_t: 'Grid Canvas & sheets', f5_d: 'A boundless drawing space with true-size sheets, and each sheet plotted on its own.',
    f6_t: 'Layers & groups', f6_d: 'Named groups, sub-selection of points and segments, and copy/mirror of a group as one unit.',
    vid_eyebrow: 'Video tutorials', vid_title: 'See how it works',
    vid_sub: 'Short videos recorded from the app itself.',
    vid1_t: 'First steps: moving around the drawing', vid1_d: 'Zooming with the wheel, Fit page, and opening the side panel.',
    vid2_t: 'Editing text inside the PDF', vid2_d: 'Turning on Edit Text Mode, searching for text and replacing it.',
    vid3_t: 'Batch export to the path you choose', vid3_d: 'Picking the folder, the sub-folder template and the batch list.',
    pro_eyebrow: 'The strongest features', pro_title: 'What sets it apart from any PDF editor',
    pro_sub: 'Edit the text inside the PDF, read and edit images, and export many sheets in one batch.',
    pro1_tag: 'Text editing', pro1_t: 'Edit text directly inside the PDF',
    pro1_d: 'Click any text on the page and change it. The app tries to match the original font, size and colour; if the font is not available, it uses the closest one.',
    pro1_b1: 'Find & replace in one file or across all selected files',
    pro1_b2: 'Move the text, and change its size and colour',
    pro1_b3: 'Undo PDF restores the original file if you make a mistake',
    pro1_cap: 'Edit Text Mode: highlighted text, with search and replace beside the page',
    pro2_tag: 'Image reading', pro2_t: 'Read text from images and edit it',
    pro2_d: 'Scanned image or an image imported from the PDF? The app reads Arabic and English text, and lets you edit each line while keeping the image look.',
    pro2_b1: 'Recognises Arabic and English text',
    pro2_b2: 'Clone Stamp and Spot Healing to remove marks',
    pro2_b3: 'The result is an editable layer that is burned into the file on save',
    pro2_cap: 'Image OCR · Clone · Healing',
    pro3_tag: 'Batch export', pro3_t: 'Export hundreds of sheets in one batch',
    pro3_d: 'Select the files, choose the discipline or list, and export. Every file gets your changes applied and is packed into a tidy ZIP.',
    pro3_b1: 'Pick any destination folder and write the path in the order you need. Each list line fills its own place in it',
    pro3_b2: 'Organise by discipline or by list, with a prefix and suffix for file names',
    pro3_b3: 'Apply Overwrite if you want changes written straight into the originals',
    pro3_cap: 'Batch Export: selected files, discipline and target path before export',
    wf_eyebrow: 'Workflow', wf_title: 'From file to print in four steps',
    wf_sub: 'Built around how engineers actually work, not around complicated menus.',
    wf1_t: 'Open the file', wf1_d: 'PDF, DWG or image. DWG converts automatically when AutoCAD is installed.',
    wf2_t: 'Set the scale', wf2_d: 'Choose the drawing scale and units, and dimensions show real values.',
    wf3_t: 'Draw and measure', wf3_d: 'Walls, doors, dimensions and rooms, with snapping to everything.',
    wf4_t: 'Print or export', wf4_d: 'Apply writes your changes into the file. Plot at true paper size, or export many files as a ZIP.',
    screens_eyebrow: 'Inside the app', screens_title: 'See it for yourself',
    screens_sub: 'Real screenshots from the interface. Click any image to enlarge.',
    s_wall: 'Wall tool with its settings', s_dim: 'Dimensions', s_layers: 'Layers & groups', s_grid: 'Grid Canvas', s_sheets: 'Sheets tab', s_plot: 'Plot dialog',
    pricing_eyebrow: 'Pricing', pricing_title: 'Choose the plan that fits you',
    pricing_sub: 'In Saudi riyals. Start with the free trial, then subscribe when you are ready.',
    billing_monthly: 'Monthly', billing_yearly: 'Yearly', save_tag: 'Save 2 months',
    currency: 'SAR', per_month: 'per month', per_year: 'per year',
    save_note: 'Save {x} SAR compared to monthly',
    plan_trial_t: 'Trial', plan_trial_per: '7 days',
    plan_trial_1: 'All features', plan_trial_2: 'No card or key needed', plan_trial_3: 'A subscription is needed afterwards',
    plan_pro_t: 'Full subscription', plan_best: 'Most popular',
    plan_pro_1: 'All features, no limits', plan_pro_2: 'Free updates while subscribed', plan_pro_3: 'Key bound to your device', plan_pro_4: 'Email support',
    download_title: 'Ready to start?', download_sub: 'The installer runs on Windows 10 and Windows 11 (64-bit).',
    download_btn: 'Download the free trial', manual_btn: 'Download the manual (PDF)',
    dl_step1: 'Install the app. If Windows shows a SmartScreen warning, choose More info ← Run anyway.',
    dl_step2: 'The trial lasts 7 days from first launch. After that, an activation window shows your Device ID.',
    dl_step3: 'Send us the Device ID and receive your activation key.',
    faq_eyebrow: 'FAQ', faq_title: 'Got a question?',
    faq1_q: 'Does it work offline?', faq1_a: 'Yes. After activation, all work happens on your computer. Internet is only used for updates and licence checks.',
    faq2_q: 'Can one key work on several computers?', faq2_a: 'No. Each key is bound to one device (Device ID). If you need to move your licence, contact us.',
    faq3_q: 'What happens when the subscription ends?', faq3_a: 'The app locks after the subscription ends, and your files stay safe. Renewing issues a new key.',
    faq4_q: 'Does it open DWG files?', faq4_a: 'Yes, if AutoCAD is installed on your computer. It also opens PDF, DXF and images.',
    faq5_q: 'Is there support?', faq5_a: 'Yes, by email. We reply as soon as possible.',
    contact_title: 'Get in touch', contact_sub: 'For subscribing, questions or requesting an activation key.',
    contact_email: 'Send an email', contact_faq: 'WhatsApp',
    footer_tag: 'Shop-drawing software for PDF and DWG files, for engineers and technical offices.',
    footer_note: 'Prices in Saudi riyals. Taxes are shown at checkout.',
  },
};

let lang = localStorage.getItem('pzp_site_lang') || 'ar';
let billing = 'monthly';

function t(key) {
  return (T[lang] && T[lang][key]) || key;
}

function renderPrices() {
  document.getElementById('planAmount').textContent = PRICES[billing];
  document.getElementById('planPer').textContent = billing === 'monthly' ? t('per_month') : t('per_year');
  const save = PRICES.monthly * 12 - PRICES.yearly;
  document.getElementById('saveNote').textContent =
    billing === 'yearly' && save > 0 ? t('save_note').replace('{x}', save) : '';
  document.querySelectorAll('[data-billing]').forEach((b) => b.classList.toggle('on', b.dataset.billing === billing));
}

function applyLang() {
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === 'ar' ? 'rtl' : 'ltr';
  document.title = lang === 'ar'
    ? 'PDF Zero Pro — برنامج رسم تنفيذي على PDF'
    : 'PDF Zero Pro — Shop-drawing software for PDF';
  document.querySelectorAll('[data-i18n]').forEach((el) => {
    el.textContent = t(el.dataset.i18n);
  });
  document.getElementById('langToggle').textContent = lang === 'ar' ? 'EN' : 'عربي';
  renderPrices();
  localStorage.setItem('pzp_site_lang', lang);
}

document.getElementById('langToggle').addEventListener('click', () => {
  lang = lang === 'ar' ? 'en' : 'ar';
  applyLang();
});

document.querySelectorAll('[data-billing]').forEach((b) => {
  b.addEventListener('click', () => {
    billing = b.dataset.billing;
    renderPrices();
  });
});

// Scroll reveal
const io = new IntersectionObserver((entries) => {
  entries.forEach((e) => {
    if (e.isIntersecting) {
      e.target.classList.add('in');
      io.unobserve(e.target);
    }
  });
}, { threshold: 0.12 });
document.querySelectorAll('.reveal').forEach((el, i) => {
  if (i % 3 === 1) el.classList.add('d1');
  if (i % 3 === 2) el.classList.add('d2');
  io.observe(el);
});

// Topbar border on scroll
const topbar = document.getElementById('topbar');
const onScroll = () => topbar.classList.toggle('scrolled', window.scrollY > 10);
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

// Screenshot lightbox
const lb = document.getElementById('lightbox');
const lbImg = lb.querySelector('img');
document.querySelectorAll('figure[data-full]').forEach((f) => {
  f.addEventListener('click', () => {
    lbImg.src = f.dataset.full;
    lb.hidden = false;
  });
});
lb.addEventListener('click', () => { lb.hidden = true; });
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') lb.hidden = true; });

applyLang();
