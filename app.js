// Prices in USD. Change them here and in index.html (#planAmount, JSON-LD).
const PRICES = { monthly: 15, yearly: 129 };

// The page is written in Arabic; this is the English. Arabic is read back from the page on load.
const EN = {
  skip: 'Skip to content',
  nav_features: 'Features', nav_new: "What's new", nav_screens: 'Screens', nav_pricing: 'Pricing', nav_faq: 'FAQ',
  nav_download: 'Download', nav_privacy: 'Privacy',
  cta_trial: 'Try free for 14 days', cta_pricing: 'See pricing', cta_buy: 'Subscribe now',
  hero_pill: 'Version 1.0.1 — opens PDF, CAD and images on double-click',
  oa_eyebrow: 'One app for all your files', oa_title: 'Make it your default app for PDF, CAD and images', oa_sub: 'Double-click any of these files and it opens in PDF Zero Pro.',
  oa1_t: 'One window, many tabs', oa1_d: 'A file opened while the app is running becomes a new tab, not a second copy of the app.',
  oa2_t: 'PDFs with many sheets', oa2_d: 'Choose: all pages in one tab, or each page in a tab of its own. The original file is not touched.',
  oa3_t: 'Default in two steps', oa3_d: 'Help → Set as default app, or right-click the file → Open with → Always.',
  hero_title: 'Draw on PDFs like a CAD file',
  hero_lead: 'Walls, doors, windows, dimensions and rooms on PDF and DWG files, at real millimetre sizes and drawing scale. Edit the text, stamp data from Excel, and export hundreds of sheets in one batch.',
  trust_1: 'No card needed', trust_2: 'Works offline', trust_3: 'Windows 10 & 11',
  alt_hero: 'PDF Zero Pro with an architectural drawing open',
  float_wall: 'Wall length', float_scale: 'Drawing scale',
  stat1_l: 'Files it opens', stat2_l: 'Real sizes at drawing scale',
  stat3_n: 'Offline', stat3_l: 'Your files never leave your computer',
  stat4_n: 'عربي · EN', stat4_l: 'Arabic and English text',
  features_eyebrow: 'Features', features_title: 'Built for shop drawings, not just a PDF editor',
  features_sub: 'Tools that think like CAD software, working on the file you already received.',
  f1_t: 'Walls with real thickness', f1_d: 'Millimetre thickness, fills and hatch, straight and curved walls, and connected walls that stretch together.',
  f2_t: 'Doors & windows on walls', f2_d: 'Hosted on the wall with a preview before placing, plus a ready library.',
  f3_t: 'Dimensions & CAD snaps', f3_d: 'Linear, Angle, Radius and Area, with END, MID, INT, CEN, ORTHO and POLAR snapping to PDF geometry.',
  f4_t: 'Open DWG & DXF', f4_d: 'Open the model, a sheet or a single view of a CAD file, with its colours, layers and true scale.',
  f5_t: "Edit the PDF's own lines", f5_d: 'The app recognises the drawing, so you can pick any line, block or hatch and move, delete or restyle it.',
  f6_t: 'Sheets & true-size plotting', f6_d: 'A boundless Grid Canvas, sheets at real paper size, and plot one sheet or all of them at once.',
  pro_eyebrow: 'The strongest features', pro_title: 'What saves you days of work',
  pro_sub: 'Edit the text in the file, stamp data from Excel on every sheet, and export hundreds of sheets in one batch.',
  pro1_tag: 'Text editing', pro1_t: 'Edit text directly inside the PDF',
  pro1_d: 'Click any text on the page and change it. The app matches the original font, size and colour, and uses the closest font if it is missing.',
  pro1_b1: 'Find & replace in one file or across all selected files',
  pro1_b2: 'Move text and change its size and colour',
  pro1_b3: 'Undo PDF restores the original if you make a mistake',
  pro1_cap: 'Edit Text Mode: text is highlighted, with find & replace beside the page',
  pro2_tag: 'New · Excel Stamp', pro2_t: "Stamp each sheet's data from Excel",
  pro2_d: 'Link your Excel file, pick the key column (the villa number, say) and the columns you want, and place each field on the sheet. Every sheet gets the values of its own row.',
  pro2_b1: 'Any sheet, any column, two fields or more',
  pro2_b2: 'Size, font, colour, bold and italic per field',
  pro2_b3: 'Dates come out as dates, and in batch export each sheet takes its own row',
  pro2_cap: 'Excel Stamp: owner, plot and zone written from row V205',
  pro3_tag: 'Batch export', pro3_t: 'Export hundreds of sheets in one batch',
  pro3_d: 'Select the files, choose the discipline or list, and export. Every file gets your changes and lands in its own folder or a tidy ZIP.',
  pro3_b1: 'Pick the folder and path template; each list line gets its own folder',
  pro3_b2: 'Organise by discipline or list, with a prefix and suffix for file names',
  pro3_b3: 'Apply Overwrite to write changes straight into the originals',
  pro3_cap: 'Batch Export: selected files, discipline and target path',
  cmp_eyebrow: 'Comparison', cmp_title: 'Why not just a PDF editor?',
  cmp_sub: 'A PDF editor writes and marks up. PDF Zero Pro draws and measures like CAD software.',
  cmp_col1: 'Typical PDF editor',
  cmp_r1: 'Walls and doors at real thickness and size', cmp_r2: 'Snapping to drawing geometry (END · MID · INT)',
  cmp_r3: 'Open DWG and DXF by sheet and view', cmp_r4: "Move and delete the drawing's original lines",
  cmp_r5: 'Stamp data from Excel on every sheet', cmp_r6: 'Export hundreds of sheets into a folder tree',
  cmp_r7: 'Edit text in the same font', cmp_r8: 'Works offline, files stay on your computer', cmp_some: 'Sometimes',
  new_eyebrow: 'Version 1.0.1', new_title: "What's new in this release",
  n1_t: 'Faster DWG import', n1_d: 'Open the model, a sheet or one view, with dashes scaled to paper, in about half the time.',
  n2_t: 'Excel Stamp Mode', n2_d: 'Any Excel file, any key column, fields with their own size, font and colour, and dates read correctly.',
  n3_t: 'Auto-save & recovery', n3_d: 'Unsaved work is copied every two minutes. If the app crashes, it offers to bring it back when you open it.',
  n4_t: 'Recent files & updates', n4_d: 'The last 8 files in the File menu, Check for updates in Help, and updates install themselves.',
  n5_t: 'More fonts', n5_d: 'The app finds Windows fonts and installed AutoCAD fonts, so text keeps the look of the drawing.',
  n7_t: 'Open with a double-click', n7_d: 'PDF Zero Pro shows in Open with and can be the default app for PDF, DWG, DXF and images.',
  n8_t: 'One window', n8_d: 'A file opened while the app is running becomes a new tab in the same window.',
  n9_t: 'A tab per page', n9_d: 'A PDF with several sheets? Open it in one tab or each page on its own; the original stays as it is.',
  n6_t: 'Report a problem', n6_d: 'One click makes a file with what we need to fix your issue, without your drawings.',
  wf_eyebrow: 'Workflow', wf_title: 'From file to print in four steps',
  wf1_t: 'Open the file', wf1_d: 'PDF, DWG, DXF or an image. DWG needs the free ODA File Converter or AutoCAD.',
  wf2_t: 'Set the scale', wf2_d: 'Choose the drawing scale and units, and dimensions show real values.',
  wf3_t: 'Draw and edit', wf3_d: 'Walls, doors, dimensions, rooms and text, with snapping to everything.',
  wf4_t: 'Print or export', wf4_d: 'Apply writes your changes into the file. Plot at true paper size, or batch-export many files.',
  screens_eyebrow: 'Inside the app', screens_title: 'See it for yourself',
  screens_sub: 'Real screenshots of the interface. Click any image to enlarge.',
  s_wall: 'Wall tool and its settings', s_dim: 'Dimensions', s_layers: 'Layers & groups', s_sheets: 'Sheets', s_plot: 'Plot',
  pricing_eyebrow: 'Pricing', pricing_title: 'One price, every feature',
  pricing_sub: 'In US dollars. Start with the free trial, then subscribe when you are ready.',
  billing_monthly: 'Monthly', billing_yearly: 'Yearly', save_tag: 'Save $51',
  currency: 'USD', per_month: 'per month', per_year: 'per year', save_note: 'Save ${x} compared to monthly',
  plan_trial_t: 'Trial', plan_trial_per: '14 days',
  plan_trial_1: 'All features', plan_trial_2: 'No card or key needed', plan_trial_3: 'Afterwards it stays a free viewer',
  plan_pro_t: 'Full subscription', plan_best: 'Most popular',
  plan_pro_1: 'All features, no limits', plan_pro_2: 'Free updates while subscribed', plan_pro_3: 'Works on 2 devices (desktop and laptop)', plan_offer: 'Launch offer: $99 for the first year, first 50 subscribers', plan_egypt: 'In Egypt? Message us on WhatsApp for a price in EGP.', plan_pro_4: 'Support by email and WhatsApp',
  download_title: 'Ready to start?', download_sub: 'Version 1.0.3 · Windows 10 & 11 (64-bit) · about 300 MB',
  download_btn: 'Download the free trial', manual_btn: 'User manual (PDF)',
  dl_step1: 'Install the app. If Windows shows a blue screen, choose More info, then Run anyway.',
  dl_step2: 'The trial lasts 14 days from first launch. After that the app still opens, views and searches files for free; editing tools need activation (Device ID in Help → Activate / License…).',
  dl_step3: 'Send us the Device ID and receive your activation key.',
  faq_eyebrow: 'FAQ', faq_title: 'Got a question?',
  faq1_q: 'Does it work offline?', faq1_a: 'Yes. Your files are opened and saved only on your computer; the internet is used for updates and licence checks.',
  faq2_q: 'Does it open DWG files?', faq2_a: 'Yes. It needs the free ODA File Converter or AutoCAD on the computer, and shows you the link if neither is there. DXF files open directly.',
  faq3_q: 'If the app closes suddenly, is my work lost?', faq3_a: 'No. Unsaved work is copied every two minutes and offered back the next time you open the app. Your original file is only written when you save.',
  faq4_q: 'Does it work on more than one computer?', faq4_a: 'Yes, a subscription covers two devices (for example a desktop and a laptop). Send us both device codes from the activation screen and you get a key for each.',
  faq5_q: 'What happens when the subscription ends?', faq5_a: 'The app becomes a free viewer: you can still open, zoom and search your files, while editing and saving lock until you renew. Your files stay as they are, and renewing gives you a new key.',
  faq7_q: 'Can I make it the app that opens my PDF files?', faq7_a: 'Yes. Help → Set as default app opens the Windows Default apps page, where you pick PDF Zero Pro for PDF, images and DWG. Or right-click a file → Open with → Choose another app → PDF Zero Pro → Always.',
  faq8_q: 'Windows says "Smart App Control blocked an app" and will not install it. What do I do?', faq8_a: 'Smart App Control in Windows 11 blocks any new app that is not signed with a certificate, however safe it is. Open Windows Security → App & browser control → Smart App Control settings, choose Off, then run the installer again (if the blue screen appears, choose More info, then Run anyway). Note: on most Windows 11 versions, Smart App Control cannot be turned back on without reinstalling Windows. Microsoft Defender keeps protecting the PC.',
  faq6_q: 'Windows says "Windows protected your PC". What do I do?', faq6_a: 'This shows for new apps. Click More info, then Run anyway, and the installation continues.',
  contact_title: 'Get in touch', contact_sub: 'To subscribe, ask a question or request an activation key.',
  contact_wa: 'WhatsApp', contact_email: 'Send an email',
  footer_tag: 'Shop-drawing software for PDF and DWG files, for engineers and technical offices.',
  tut_eyebrow: "Learn the app",
  tut_title: "Video tutorials",
  tut_sub: "8 short videos, each under a minute and a half, with Arabic captions on screen.",
  manual_line: "Want every detail? The user guide covers every feature, with pictures.",
  manual_read: "Read the guide",
  nav_tutorials: "Videos",
  v_open_t: "Opening files",
  v_open_d: "PDFs, pages in tabs, DWG/DXF, and making it your default app.",
  v_walls_t: "Scale and walls",
  v_walls_d: "Set the drawing scale and draw walls with real thickness in millimetres.",
  v_doors_t: "Doors, windows and dimensions",
  v_doors_d: "Doors and windows that sit on the wall, and dimensions that follow the scale.",
  v_edit_t: "Editing the drawing",
  v_edit_d: "Recognize, then move, copy and delete anything in the PDF.",
  v_text_t: "Editing text",
  v_text_d: "Change any word on the sheet in its own font, or in every file at once.",
  v_stamp_t: "Excel Stamp",
  v_stamp_d: "Stamp each villa's data from an Excel file onto its sheets.",
  v_batch_t: "Batch Export and watermark",
  v_batch_d: "Export many files at once, with folders and a watermark.",
  v_plot_t: "Plot and print",
  v_plot_d: "Plot at a paper size and a true scale.",
  footer_note: 'Prices in US dollars.',
};
const AR = { per_month: 'في الشهر', per_year: 'في السنة', save_note: 'وفّر {x} دولار مقارنة بالشهري' };
const TITLE = { ar: document.title, en: 'PDF Zero Pro — Shop-drawing software for PDF and DWG' };

// localStorage can throw (blocked storage); the page must still work.
const store = {
  get(k) { try { return localStorage.getItem(k); } catch { return null; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch { /* not kept */ } },
};

document.querySelectorAll('[data-i18n]').forEach((el) => { AR[el.dataset.i18n] = el.textContent; });
document.querySelectorAll('[data-i18n-alt]').forEach((el) => { AR[el.dataset.i18nAlt] = el.alt; });

let lang = store.get('pzp_site_lang') === 'en' ? 'en' : 'ar';
let billing = 'monthly';
const t = (key) => (lang === 'en' ? EN : AR)[key] ?? AR[key] ?? key;

function renderPrices() {
  document.getElementById('planAmount').textContent = PRICES[billing];
  document.getElementById('planPer').textContent = t(billing === 'monthly' ? 'per_month' : 'per_year');
  const save = PRICES.monthly * 12 - PRICES.yearly;
  document.getElementById('saveNote').textContent = billing === 'yearly' && save > 0 ? t('save_note').replace('{x}', save) : '';
  document.querySelectorAll('[data-billing]').forEach((b) => {
    const on = b.dataset.billing === billing;
    b.classList.toggle('on', on);
    b.setAttribute('aria-pressed', on);
  });
}

function applyLang() {
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === 'ar' ? 'rtl' : 'ltr';
  document.title = TITLE[lang];
  document.querySelectorAll('[data-i18n]').forEach((el) => { el.textContent = t(el.dataset.i18n); });
  document.querySelectorAll('[data-i18n-alt]').forEach((el) => { el.alt = t(el.dataset.i18nAlt); });
  const btn = document.getElementById('langToggle');
  btn.textContent = lang === 'ar' ? 'EN' : 'عربي';
  btn.setAttribute('aria-label', lang === 'ar' ? 'Switch to English' : 'التبديل للعربي');
  renderPrices();
  showVersion();
}

// The version shown on the page follows the latest GitHub release (the download
// buttons already serve it); without a network answer the number in the HTML stays.
let latestVersion = null;
function showVersion() {
  if (!latestVersion) return;
  document.querySelectorAll('[data-ver]').forEach((el) => { el.textContent = el.textContent.replace(/\d+\.\d+\.\d+/, latestVersion); });
}
fetch('https://api.github.com/repos/A7medMonir7/pdfzero-licenses/releases/latest', { headers: { Accept: 'application/vnd.github+json' } })
  .then((r) => (r.ok ? r.json() : null))
  .then((rel) => {
    const v = /^v?(\d+\.\d+\.\d+)$/.exec(rel?.tag_name || '');
    if (v) { latestVersion = v[1]; showVersion(); }
  })
  .catch(() => {});

document.getElementById('langToggle').addEventListener('click', () => {
  lang = lang === 'ar' ? 'en' : 'ar';
  store.set('pzp_site_lang', lang);
  applyLang();
});

document.querySelectorAll('[data-billing]').forEach((b) => b.addEventListener('click', () => {
  billing = b.dataset.billing;
  renderPrices();
}));

// Mobile menu
const menuBtn = document.getElementById('menuBtn');
const setMenu = (open) => { document.body.classList.toggle('menu-open', open); menuBtn.setAttribute('aria-expanded', open); };
menuBtn.addEventListener('click', () => setMenu(!document.body.classList.contains('menu-open')));
document.querySelectorAll('#navLinks a').forEach((a) => a.addEventListener('click', () => setMenu(false)));

// Scroll reveal (everything shows at once without IntersectionObserver)
if ('IntersectionObserver' in window) {
  document.documentElement.classList.add('js-reveal');
  const io = new IntersectionObserver((entries) => entries.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: 0.12 });
  document.querySelectorAll('.reveal').forEach((el, i) => { el.classList.add(['', 'd1', 'd2'][i % 3] || 'd0'); io.observe(el); });
}

const topbar = document.getElementById('topbar');
const onScroll = () => topbar.classList.toggle('scrolled', window.scrollY > 10);
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

// Screenshot lightbox
const lb = document.getElementById('lightbox');
const lbImg = lb.querySelector('img');
let lastFocus = null;
const closeLb = () => { lb.hidden = true; lastFocus?.focus(); };
document.querySelectorAll('figure[data-full]').forEach((f) => {
  f.tabIndex = 0;
  const open = () => { lastFocus = f; lbImg.src = f.dataset.full; lbImg.alt = f.querySelector('img').alt; lb.hidden = false; lb.querySelector('.lb-close').focus(); };
  f.addEventListener('click', open);
  f.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); } });
});
lb.addEventListener('click', closeLb);
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') { if (!lb.hidden) closeLb(); setMenu(false); } });

// Recorded WebM files carry no duration: find it once so the seek bar works
document.querySelectorAll('video').forEach((v) => v.addEventListener('loadedmetadata', () => {
  if (v.duration !== Infinity) return;
  const back = () => { v.removeEventListener('durationchange', back); v.currentTime = 0; };
  v.addEventListener('durationchange', back);
  v.currentTime = 1e7;
}));
// one video at a time
document.addEventListener('play', (e) => document.querySelectorAll('video').forEach((v) => { if (v !== e.target) v.pause(); }), true);

if (lang !== 'ar') applyLang(); else renderPrices();
