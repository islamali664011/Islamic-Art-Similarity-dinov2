const $ = (selector) => document.querySelector(selector);

const copy = {
  en: {
    navDiscover: "Discover", navApproach: "Our approach", navCollections: "Collections", navStart: "Start exploring",
    heroEyebrow: "A NEW LENS ON ISLAMIC ART", heroTitle: "See the art<br><em>behind the art.</em>",
    heroDescription: "Discover visual connections across centuries of Islamic creativity. One image can open a world of related objects, patterns and cultural conversations.",
    heroButton: "Explore the collection", heroLink: "How it works", heroFootnote: "AI-powered visual research · Curated from six museum collections",
    heroBottom: "A research tool for a connected cultural heritage", trustMuseums: "Museum collections",
    trustGlobal: "Global visual features", trustLocal: "Local visual features", trustEngine: "Vision transformer engine",
    discoverEyebrow: "THE VISUAL DISCOVERY STUDIO", discoverTitle: "Find the <em>connections.</em>",
    discoverDescription: "Upload an artwork image. MIRATH reads its visual features and ranks related objects from six museum collections.",
    studioTitle: "VISUAL SEARCH WORKSPACE", uploadHeading: "01 — Add a reference image", uploadOptional: "JPG · PNG · WEBP",
    dropTitle: "Drop your artwork here", dropOr: "or <u>browse files</u> from your device", dropHint: "Maximum file size: 12 MB",
    uploadPrivacy: "Your image is processed for this search and is not added to the museum index.",
    indexChecking: "Checking search engine…", indexCheckingText: "Connecting to the collection index.",
    prepareButton: "Prepare the search collection", settingsHeading: "02 — Shape your search", settingsOptional: "OPTIONAL FILTERS",
    museumFilter: "Search across museums", selectAll: "Select all", museumLoading: "Museum sources will appear when the index is ready.",
    resultCount: "Number of visual matches", rangeFocused: "Focused", rangeExpanded: "Explore further",
    searchNote: "A combined score balances the overall composition with local visual details. You can refine the museum selection before searching.",
    searchButton: "Find visual connections", searchFootnote: "Your search compares the image with every usable feature vector in the prepared index.",
    searchRunningTitle: "Reading the visual language…", searchRunningText: "DINOv2 is comparing global composition and local details across the collection.",
    resultsEyebrow: "YOUR DISCOVERY", resultsTitle: "Visual <em>matches.</em>", exportButton: "Export results",
    resultsMethod: "Ranked by 60% global + 40% local similarity",
    resultsDisclaimer: "Similarity scores are ranking values, not probabilities. Visual resemblance does not prove common authorship, workshop or historical origin.",
    approachEyebrow: "BEHIND THE INTELLIGENCE", approachTitle: "More than a visual <em>look-alike.</em>",
    approachDescription: "The search is designed to surface visual relationships for researchers and curious minds — while leaving historical interpretation where it belongs: with evidence and expertise.",
    globalTitle: "Global composition", globalDescription: "Compares the broad visual identity of an object — its overall arrangement, structure and visual character.",
    localTitle: "Local visual detail", localDescription: "Examines relationships between smaller image regions, helping surface shared details beyond the overall silhouette.",
    rankTitle: "Research-led ranking", rankDescription: "A vision transformer creates the image representations. The system ranks candidate records for further expert examination.",
    methodCaveat: "MIRATH identifies visual similarity, not historical influence. Similarity is a starting point for research — not a conclusion about date, provenance, authorship or cultural transmission.",
    showcaseEyebrow: "A VISUAL JOURNEY THROUGH TIME", showcaseTitle: "Art that carries<br><em>the memory of centuries.</em>",
    showcaseDescription: "From luminous manuscript pages to the extraordinary craft of ancient Egypt, explore the visual richness of historic collections.",
    showcaseIslamicTag: "ISLAMIC ART", showcaseIslamicPeriod: "HERAT · 15TH CENTURY", showcaseIslamicTitle: "Illuminated manuscript",
    showcaseEgyptTag: "ANCIENT EGYPT", showcaseEgyptPeriod: "NEW KINGDOM · 18TH DYNASTY", showcaseEgyptTitle: "Funerary mask of a woman",
    showcaseStatuettePeriod: "MIDDLE KINGDOM · EARLY NEW KINGDOM", showcaseStatuetteTitle: "Painted wooden statuette",
    showcaseNote: "Editorial visual references from The Met's Open Access collection. Ancient Egyptian objects are featured for visual context only; MIRATH's current similarity index remains dedicated to Islamic art.",
    showcasePolicy: "ABOUT OPEN ACCESS ↗",
    collectionsEyebrow: "A SHARED DIGITAL HERITAGE", collectionsTitle: "Six collections.<br><em>Infinite connections.</em>",
    collectionsDescription: "MIRATH brings together Islamic-art records and available images from six leading museum collections. Each result links back to its institution's original record.",
    collectionsFoot: "Coverage depends on records and images made available by each institution.",
    footerLine: "A new perspective on the visual heritage of the Islamic world.", backTop: "Back to top",
    footerNote: "Built to support inquiry, not replace scholarly judgement.",
    statusReady: "SEARCH ENGINE READY", statusMissing: "INDEX NOT PREPARED", statusWorking: "PREPARING", statusError: "NEEDS ATTENTION",
    indexReadyTitle: "The collection is ready", indexReadyText: "Search is available across {count} indexed records from {museums} museums.",
    indexMissingTitle: "Prepare the search collection", indexMissingText: "The museum feature index must be downloaded once before searching.",
    indexWorkingTitle: "Preparing the search engine", indexErrorTitle: "The index could not be prepared",
    museumRecords: "indexed records", resultMatches: "visual matches", searchedFrom: "Compared against", indexedRecords: "indexed records",
    returnedMatches: "results shown", openMuseum: "Open museum record", noRecord: "Museum record unavailable",
    globalShort: "Global", localShort: "Local", scoreLabel: "MATCH SCORE", noResults: "No results matched this museum selection.",
    selectImageFirst: "Choose an artwork image first.", selectMuseumFirst: "Select at least one museum collection.",
    imageTooLarge: "That image is larger than 12 MB. Please choose a smaller file.",
    invalidImage: "Please choose a JPG, PNG or WebP image.", searching: "Searching…",
    preparing: "Preparing…", exportEmpty: "Run a search before exporting results.",
    searchFailed: "The search could not be completed.", museumCount: "collections",
    indexSetupFailed: "Index preparation failed. Check the server configuration and try again.",
    fileSelected: "Image selected", imageUploaded: "Reference image ready"
  },
  ar: {
    navDiscover: "اكتشف", navApproach: "منهجية العمل", navCollections: "المجموعات", navStart: "ابدأ الاستكشاف",
    heroEyebrow: "رؤية جديدة للفن الإسلامي", heroTitle: "اكتشف العمل الفني<br><em>وما وراءه.</em>",
    heroDescription: "استكشف الروابط البصرية بين إبداعات الفن الإسلامي عبر القرون. صورة واحدة قد تقودك إلى عالم من القطع والأنماط والعلاقات الثقافية.",
    heroButton: "استكشف المجموعات", heroLink: "كيف يعمل النظام", heroFootnote: "بحث بصري بالذكاء الاصطناعي · ست مجموعات متحفية",
    heroBottom: "أداة بحثية لاستكشاف التراث الثقافي المترابط", trustMuseums: "مجموعات متحفية",
    trustGlobal: "الخصائص البصرية العامة", trustLocal: "الخصائص البصرية الموضعية", trustEngine: "محرك الرؤية الحاسوبية",
    discoverEyebrow: "استوديو الاكتشاف البصري", discoverTitle: "اكتشف <em>الروابط البصرية.</em>",
    discoverDescription: "ارفع صورة لقطعة فنية، وسيحلل MIRATH خصائصها البصرية ويرتب القطع الأقرب إليها من ست مجموعات متحفية.",
    studioTitle: "مساحة البحث البصري", uploadHeading: "01 — أضف الصورة المرجعية", uploadOptional: "JPG · PNG · WEBP",
    dropTitle: "أفلت صورة القطعة هنا", dropOr: "أو <u>اختر ملفًا</u> من جهازك", dropHint: "الحد الأقصى لحجم الملف: 12 ميجابايت",
    uploadPrivacy: "تُعالج الصورة لأغراض البحث الحالي ولا تُضاف إلى فهرس المتاحف.",
    indexChecking: "جارٍ فحص محرك البحث…", indexCheckingText: "جارٍ الاتصال بفهرس المجموعات.",
    prepareButton: "تجهيز قاعدة بيانات البحث", settingsHeading: "02 — خصص البحث", settingsOptional: "مرشحات اختيارية",
    museumFilter: "البحث عبر المتاحف", selectAll: "تحديد الكل", museumLoading: "ستظهر مصادر المتاحف بعد تجهيز الفهرس.",
    resultCount: "عدد النتائج المتشابهة", rangeFocused: "محدد", rangeExpanded: "استكشاف أوسع",
    searchNote: "تجمع الدرجة بين التكوين العام والتفاصيل البصرية الموضعية. يمكنك تحديد المتاحف قبل بدء البحث.",
    searchButton: "ابحث عن الروابط البصرية", searchFootnote: "يقارن البحث الصورة بجميع متجهات الخصائص الصالحة في الفهرس المجهز.",
    searchRunningTitle: "جارٍ قراءة اللغة البصرية…", searchRunningText: "يقارن DINOv2 التكوين العام والتفاصيل الموضعية عبر المجموعات.",
    resultsEyebrow: "نتائج الاكتشاف", resultsTitle: "القطع <em>المتشابهة بصريًا.</em>", exportButton: "تصدير النتائج",
    resultsMethod: "الترتيب: 60٪ تشابه عام + 40٪ تشابه موضعي",
    resultsDisclaimer: "درجات التشابه مخصصة لترتيب النتائج وليست احتمالات، ولا تثبت وحدة الفنان أو الورشة أو الأصل التاريخي.",
    approachEyebrow: "كيف يعمل الذكاء البصري", approachTitle: "أكثر من مجرد <em>تشابه في الشكل.</em>",
    approachDescription: "يهدف البحث إلى إظهار العلاقات البصرية التي تفيد الباحثين والمهتمين، مع إبقاء التفسير التاريخي قائمًا على الأدلة والخبرة المتخصصة.",
    globalTitle: "التكوين البصري العام", globalDescription: "يقارن الهوية البصرية العامة للقطعة، بما يشمل التوزيع العام والبنية والطابع البصري.",
    localTitle: "التفاصيل البصرية الموضعية", localDescription: "يفحص العلاقات بين المناطق الصغيرة داخل الصورة، لإظهار تفاصيل مشتركة تتجاوز الشكل العام.",
    rankTitle: "ترتيب يخدم البحث", rankDescription: "ينشئ نموذج الرؤية الحاسوبية تمثيلات للصور، ثم يرتب السجلات المرشحة لمزيد من الفحص المتخصص.",
    methodCaveat: "يحدد MIRATH التشابه البصري ولا يثبت التأثير التاريخي. التشابه نقطة بداية للبحث، وليس حكمًا على التاريخ أو المنشأ أو الفنان أو انتقال الطرز.",
    showcaseEyebrow: "رحلة بصرية عبر الزمن", showcaseTitle: "فن يحمل<br><em>ذاكرة قرون.</em>",
    showcaseDescription: "من صفحات المخطوطات المذهبة إلى براعة الفن المصري القديم، استكشف ثراء المجموعات التاريخية وتنوعها البصري.",
    showcaseIslamicTag: "الفن الإسلامي", showcaseIslamicPeriod: "هراة · القرن الخامس عشر", showcaseIslamicTitle: "مخطوطة مزخرفة ومذهبة",
    showcaseEgyptTag: "مصر القديمة", showcaseEgyptPeriod: "الدولة الحديثة · الأسرة الثامنة عشرة", showcaseEgyptTitle: "قناع جنائزي لسيدة",
    showcaseStatuettePeriod: "الدولة الوسطى · بداية الدولة الحديثة", showcaseStatuetteTitle: "تمثال خشبي ملون",
    showcaseNote: "صور استعراضية من مجموعة الإتاحة المفتوحة بمتحف المتروبوليتان. تظهر القطع المصرية القديمة للسياق البصري فقط؛ أما فهرس البحث الحالي فيظل مخصصًا للفن الإسلامي.",
    showcasePolicy: "سياسة الإتاحة المفتوحة ↗",
    collectionsEyebrow: "تراث رقمي مشترك", collectionsTitle: "ست مجموعات.<br><em>وروابط لا تنتهي.</em>",
    collectionsDescription: "يجمع MIRATH سجلات وصور الفن الإسلامي المتاحة من ست مجموعات متحفية. ويرتبط كل سجل بنتيجته الأصلية لدى المتحف.",
    collectionsFoot: "يتوقف نطاق التغطية على السجلات والصور التي تتيحها كل مؤسسة.",
    footerLine: "رؤية جديدة للتراث البصري للعالم الإسلامي.", backTop: "العودة إلى الأعلى",
    footerNote: "أداة لدعم البحث لا لتحل محل الحكم العلمي المتخصص.",
    statusReady: "محرك البحث جاهز", statusMissing: "الفهرس غير مجهز", statusWorking: "جارٍ التجهيز", statusError: "توجد مشكلة",
    indexReadyTitle: "المجموعات جاهزة للبحث", indexReadyText: "أصبح البحث متاحًا عبر {count} سجل مفهرس من {museums} متاحف.",
    indexMissingTitle: "تجهيز قاعدة بيانات البحث", indexMissingText: "يجب تنزيل فهرس الخصائص المتحفية مرة واحدة قبل بدء البحث.",
    indexWorkingTitle: "جارٍ تجهيز محرك البحث", indexErrorTitle: "تعذر تجهيز الفهرس",
    museumRecords: "سجل مفهرس", resultMatches: "نتيجة متشابهة بصريًا", searchedFrom: "تمت المقارنة مع",
    indexedRecords: "سجل مفهرس", returnedMatches: "نتيجة معروضة", openMuseum: "فتح سجل القطعة بالمتحف",
    noRecord: "رابط سجل المتحف غير متاح", globalShort: "عام", localShort: "موضعي", scoreLabel: "درجة التطابق",
    noResults: "لا توجد نتائج ضمن اختيار المتاحف الحالي.", selectImageFirst: "اختر صورة القطعة أولًا.",
    selectMuseumFirst: "حدد مجموعة متحفية واحدة على الأقل.", imageTooLarge: "حجم الصورة أكبر من 12 ميجابايت. اختر صورة أصغر.",
    invalidImage: "اختر صورة بصيغة JPG أو PNG أو WebP.", searching: "جارٍ البحث…", preparing: "جارٍ التجهيز…",
    exportEmpty: "نفّذ عملية بحث قبل تصدير النتائج.", searchFailed: "تعذر إتمام البحث.", museumCount: "مجموعات متحفية",
    indexSetupFailed: "تعذر تجهيز الفهرس. تحقق من إعدادات الخادم ثم حاول مجددًا.",
    fileSelected: "تم اختيار الصورة", imageUploaded: "الصورة المرجعية جاهزة"
  }
};

let language = "en";
let selectedFile = null;
let latestResults = [];
let knownMuseums = [];
let indexPoller = null;

function tr(key) {
  return (copy[language] && copy[language][key]) || copy.en[key] || key;
}

function applyLanguage(nextLanguage) {
  language = nextLanguage;
  document.documentElement.lang = language;
  document.documentElement.dir = language === "ar" ? "rtl" : "ltr";
  document.querySelectorAll("[data-i18n]").forEach((node) => {
    const key = node.dataset.i18n;
    if (copy[language][key]) node.textContent = copy[language][key];
  });
  document.querySelectorAll("[data-i18n-html]").forEach((node) => {
    const key = node.dataset.i18nHtml;
    if (copy[language][key]) node.innerHTML = copy[language][key];
  });
  $("#language-toggle").textContent = language === "en" ? "AR" : "EN";
  $("#language-toggle").setAttribute("aria-label", language === "en" ? "Switch to Arabic" : "Switch to English");
  $("#dropzone").setAttribute("aria-label", language === "en" ? "Choose an artwork image" : "اختر صورة لقطعة فنية");
  if (knownMuseums.length) renderMuseums(knownMuseums);
  if (window.lastIndexStatus) updateIndexDisplay(window.lastIndexStatus);
  if (latestResults.length) renderResults(latestResults, window.latestStats || {});
  refreshSearchButton();
}

function safeUrl(value) {
  try {
    const parsed = new URL(value, window.location.origin);
    return parsed.protocol === "https:" || parsed.protocol === "http:" ? parsed.href : "";
  } catch (_error) {
    return "";
  }
}

function refreshSearchButton() {
  const anyMuseum = $("#museum-options").querySelectorAll("input[type=checkbox]:checked").length > 0;
  $("#search-button").disabled = !(selectedFile && window.indexReady && anyMuseum);
}

function showError(message) {
  const box = $("#search-error");
  box.textContent = message;
  box.hidden = false;
}

function setImage(file) {
  if (!file) return;
  if (!["image/jpeg", "image/png", "image/webp"].includes(file.type)) {
    showError(tr("invalidImage"));
    return;
  }
  if (file.size > 12 * 1024 * 1024) {
    showError(tr("imageTooLarge"));
    return;
  }
  $("#search-error").hidden = true;
  selectedFile = file;
  const previewUrl = URL.createObjectURL(file);
  $("#preview-image").src = previewUrl;
  $("#preview-name").textContent = file.name;
  $("#dropzone-content").hidden = true;
  $("#image-preview").hidden = false;
  refreshSearchButton();
}

function clearImage(event) {
  if (event) event.stopPropagation();
  if ($("#preview-image").src.startsWith("blob:")) URL.revokeObjectURL($("#preview-image").src);
  selectedFile = null;
  $("#preview-image").removeAttribute("src");
  $("#image-preview").hidden = true;
  $("#dropzone-content").hidden = false;
  refreshSearchButton();
}

function renderMuseums(items) {
  knownMuseums = items || [];
  const container = $("#museum-options");
  const existingBoxes = Array.from(container.querySelectorAll("input[type=checkbox]"));
  const preserveSelection = existingBoxes.length > 0;
  const selectedBefore = new Set(existingBoxes.filter((box) => box.checked).map((box) => box.value));
  container.replaceChildren();
  if (!knownMuseums.length) {
    const empty = document.createElement("div");
    empty.className = "museum-loading";
    empty.textContent = tr("museumLoading");
    container.append(empty);
    return;
  }
  knownMuseums.forEach((museum, index) => {
    const label = document.createElement("label");
    label.className = "museum-option";
    const input = document.createElement("input");
    input.type = "checkbox";
    input.value = museum.name;
    input.checked = !preserveSelection || selectedBefore.has(museum.name);
    input.name = "museum-filter";
    input.id = "museum-" + index;
    input.addEventListener("change", refreshSearchButton);
    const text = document.createElement("span");
    const name = document.createElement("b");
    name.textContent = museum.name;
    const count = document.createElement("small");
    count.textContent = Number(museum.records).toLocaleString() + " " + tr("museumRecords");
    text.append(name, count);
    label.append(input, text);
    container.append(label);
  });
  refreshSearchButton();
}

function updateIndexDisplay(status) {
  window.lastIndexStatus = status;
  window.indexReady = Boolean(status.ready);
  const card = $("#index-status-card");
  const title = $("#index-status-title");
  const message = $("#index-status-message");
  const pill = $("#index-status-pill");
  const icon = $("#index-status-icon");
  const progress = $("#index-progress");
  const progressBar = $("#index-progress-bar");
  const prepare = $("#prepare-index-button");

  progress.hidden = status.phase !== "downloading";
  progressBar.style.width = Math.max(0, Math.min(100, status.progress || 0)) + "%";
  if (status.ready) {
    title.textContent = tr("indexReadyTitle");
    message.textContent = tr("indexReadyText").replace("{count}", Number(status.records).toLocaleString()).replace("{museums}", status.museums);
    pill.textContent = tr("statusReady");
    pill.className = "status-pill ready";
    icon.textContent = "✓";
    prepare.hidden = true;
    if (!knownMuseums.length) loadMuseums();
  } else if (status.phase === "downloading") {
    title.textContent = tr("indexWorkingTitle");
    message.textContent = language === "ar" ? tr("preparing") : (status.message || tr("preparing"));
    pill.textContent = tr("statusWorking");
    pill.className = "status-pill";
    icon.textContent = "↻";
    prepare.hidden = true;
  } else if (status.phase === "error") {
    title.textContent = tr("indexErrorTitle");
    message.textContent = status.error || tr("indexSetupFailed");
    pill.textContent = tr("statusError");
    pill.className = "status-pill error";
    icon.textContent = "!";
    prepare.hidden = false;
    prepare.disabled = false;
  } else {
    title.textContent = tr("indexMissingTitle");
    message.textContent = tr("indexMissingText");
    pill.textContent = tr("statusMissing");
    pill.className = "status-pill";
    icon.textContent = "✳";
    prepare.hidden = false;
    prepare.disabled = false;
  }
  refreshSearchButton();
}

async function readIndexStatus() {
  const response = await fetch("/api/index/status");
  if (!response.ok) throw new Error("Could not read index status.");
  const state = await response.json();
  updateIndexDisplay(state);
  return state;
}

async function loadMuseums() {
  try {
    const response = await fetch("/api/museums");
    if (!response.ok) return;
    const payload = await response.json();
    renderMuseums(payload.museums || []);
  } catch (_error) {
    // The search workspace remains available; museum filters appear after the next refresh.
  }
}

async function monitorIndex() {
  if (indexPoller) clearInterval(indexPoller);
  indexPoller = setInterval(async () => {
    try {
      const state = await readIndexStatus();
      if (state.phase !== "downloading") {
        clearInterval(indexPoller);
        indexPoller = null;
      }
    } catch (_error) {
      // A transient polling error should not interrupt index preparation.
    }
  }, 1800);
}

async function prepareIndex() {
  const button = $("#prepare-index-button");
  button.disabled = true;
  button.querySelector("span").textContent = tr("preparing");
  try {
    const response = await fetch("/api/index/prepare", { method: "POST" });
    const state = await response.json();
    if (!response.ok) throw new Error(state.detail || tr("indexSetupFailed"));
    updateIndexDisplay(state);
    if (!state.ready) monitorIndex();
  } catch (error) {
    showError(error.message || tr("indexSetupFailed"));
    button.disabled = false;
  }
}

function makeElement(tag, className, value) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (value !== undefined && value !== null) element.textContent = value;
  return element;
}

function renderResults(items, stats) {
  latestResults = items || [];
  window.latestStats = stats || {};
  const grid = $("#results-grid");
  grid.replaceChildren();
  $("#results-section").hidden = false;
  $("#result-count-label").textContent = items.length.toLocaleString() + " " + tr("resultMatches");
  $("#results-summary").textContent =
    tr("searchedFrom") + " " + Number(stats.compared || 0).toLocaleString() + " " +
    tr("indexedRecords") + " · " + Number(stats.returned || 0).toLocaleString() + " " + tr("returnedMatches");

  if (!items.length) {
    grid.append(makeElement("div", "no-results", tr("noResults")));
    return;
  }

  items.forEach((item) => {
    const card = makeElement("article", "result-card");
    const imageWrap = makeElement("div", "result-image-wrap");
    const imageUrl = safeUrl(item.image_url);
    if (imageUrl) {
      const image = makeElement("img", "result-image");
      image.src = imageUrl;
      image.alt = item.title || "Museum artwork";
      image.loading = "lazy";
      image.referrerPolicy = "no-referrer";
      image.addEventListener("error", () => {
        image.remove();
        if (!imageWrap.querySelector(".result-image-fallback")) imageWrap.append(makeElement("div", "result-image-fallback", "✳"));
      });
      imageWrap.append(image);
    } else {
      imageWrap.append(makeElement("div", "result-image-fallback", "✳"));
    }
    imageWrap.append(makeElement("span", "result-rank", String(item.rank).padStart(2, "0")));
    const score = Number(item.combined_similarity || 0) * 100;
    imageWrap.append(makeElement("span", "result-score", tr("scoreLabel") + " · " + score.toFixed(1)));

    const body = makeElement("div", "result-card-body");
    body.append(makeElement("div", "result-museum", item.museum));
    body.append(makeElement("h3", "result-title", item.title));
    const details = makeElement("div", "result-details");
    const detailParts = [item.date, item.place_of_origin, item.category].filter(Boolean);
    details.textContent = detailParts.length ? detailParts.join(" · ") : "—";
    body.append(details);

    const scores = makeElement("div", "result-scores");
    const global = Number(item.global_similarity || 0) * 100;
    const local = Number(item.local_similarity || 0) * 100;
    const globalLabel = makeElement("span", "", tr("globalShort") + " ");
    globalLabel.append(makeElement("b", "", global.toFixed(1)));
    const localLabel = makeElement("span", "", tr("localShort") + " ");
    localLabel.append(makeElement("b", "", local.toFixed(1)));
    scores.append(globalLabel, localLabel);
    body.append(scores);

    const objectUrl = safeUrl(item.object_url);
    if (objectUrl) {
      const link = makeElement("a", "result-open");
      link.href = objectUrl;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      link.append(makeElement("span", "", tr("openMuseum")), makeElement("span", "", "↗"));
      body.append(link);
    } else {
      body.append(makeElement("div", "result-open is-disabled", tr("noRecord")));
    }
    card.append(imageWrap, body);
    grid.append(card);
  });
  $("#results-section").scrollIntoView({ behavior: "smooth", block: "start" });
}

async function runSearch() {
  if (!selectedFile) {
    showError(tr("selectImageFirst"));
    return;
  }
  const chosen = Array.from($("#museum-options").querySelectorAll("input:checked")).map((input) => input.value);
  if (!chosen.length) {
    showError(tr("selectMuseumFirst"));
    return;
  }
  const button = $("#search-button");
  button.disabled = true;
  button.querySelector("[data-i18n]").textContent = tr("searching");
  $("#search-error").hidden = true;
  $("#search-running").hidden = false;
  $("#results-section").hidden = true;

  const form = new FormData();
  form.append("image", selectedFile);
  form.append("top_k", $("#top-k").value);
  form.append("museums_filter", chosen.join("||"));

  try {
    const response = await fetch("/api/search", { method: "POST", body: form });
    const payload = await response.json();
    if (!response.ok) throw new Error(payload.detail || tr("searchFailed"));
    renderResults(payload.results || [], payload.stats || {});
  } catch (error) {
    showError(error.message || tr("searchFailed"));
  } finally {
    $("#search-running").hidden = true;
    button.querySelector("[data-i18n]").textContent = tr("searchButton");
    refreshSearchButton();
  }
}

function exportResults() {
  if (!latestResults.length) {
    showError(tr("exportEmpty"));
    return;
  }
  const columns = ["rank", "museum", "title", "category", "date", "place_of_origin", "combined_similarity", "global_similarity", "local_similarity", "image_url", "object_url"];
  const escapeCsv = (value) => '"' + String(value == null ? "" : value).replace(/"/g, '""') + '"';
  const lines = [columns.join(",")].concat(latestResults.map((row) => columns.map((column) => escapeCsv(row[column])).join(",")));
  const blob = new Blob(["\uFEFF" + lines.join("\r\n")], { type: "text/csv;charset=utf-8;" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "mirath-visual-similarity-results.csv";
  document.body.append(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(url);
}

function setup() {
  window.indexReady = false;
  $("#language-toggle").addEventListener("click", () => applyLanguage(language === "en" ? "ar" : "en"));
  $("#menu-toggle").addEventListener("click", () => {
    const open = $("#menu-toggle").getAttribute("aria-expanded") !== "true";
    $("#menu-toggle").setAttribute("aria-expanded", String(open));
    $(".main-nav").classList.toggle("open", open);
  });
  document.querySelectorAll(".main-nav a").forEach((link) => link.addEventListener("click", () => {
    $(".main-nav").classList.remove("open");
    $("#menu-toggle").setAttribute("aria-expanded", "false");
  }));

  $("#dropzone").addEventListener("click", (event) => {
    if (event.target.closest("#remove-image")) return;
    $("#file-input").click();
  });
  $("#dropzone").addEventListener("keydown", (event) => {
    if (event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      $("#file-input").click();
    }
  });
  $("#file-input").addEventListener("change", (event) => setImage(event.target.files[0]));
  $("#remove-image").addEventListener("click", clearImage);
  ["dragenter", "dragover"].forEach((name) => $("#dropzone").addEventListener(name, (event) => {
    event.preventDefault();
    $("#dropzone").classList.add("is-dragging");
  }));
  ["dragleave", "drop"].forEach((name) => $("#dropzone").addEventListener(name, (event) => {
    event.preventDefault();
    $("#dropzone").classList.remove("is-dragging");
  }));
  $("#dropzone").addEventListener("drop", (event) => setImage(event.dataTransfer.files[0]));

  $("#top-k").addEventListener("input", () => { $("#top-k-value").textContent = $("#top-k").value; });
  $("#select-all-museums").addEventListener("click", () => {
    const boxes = $("#museum-options").querySelectorAll("input[type=checkbox]");
    const shouldCheck = Array.from(boxes).some((box) => !box.checked);
    boxes.forEach((box) => { box.checked = shouldCheck; });
    $("#select-all-museums").textContent = shouldCheck ? (language === "en" ? "Clear all" : "إلغاء التحديد") : tr("selectAll");
    refreshSearchButton();
  });
  $("#search-button").addEventListener("click", runSearch);
  $("#export-button").addEventListener("click", exportResults);
  $("#prepare-index-button").addEventListener("click", prepareIndex);

  readIndexStatus().then((state) => {
    if (state.phase === "downloading") monitorIndex();
  }).catch(() => {
    updateIndexDisplay({ ready: false, phase: "error", error: "The API is not responding.", message: "Could not connect to the backend." });
  });
}

document.addEventListener("DOMContentLoaded", setup);
