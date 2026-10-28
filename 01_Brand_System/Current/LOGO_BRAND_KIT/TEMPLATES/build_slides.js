// Builds LOGO_BRAND_KIT/TEMPLATES/clarity-engine-slides.pptx from KIT/examples/slides.html.
// Run: npm install pptxgenjs@3.12.0 jszip in a scratch folder, then NODE_PATH=<that folder>/node_modules SKILL=<pptx skill folder> node build_slides.js
// Units: the HTML is drawn at 1920 x 1080 px. 1 px = 1/144 in on a 13.333 x 7.5 in slide; font px x 0.5 = pt.
const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const JSZip = require("jszip");
const { applyTheme } = require(process.env.SKILL + "/scripts/apply_theme.js");

const KIT = "/Users/admin/Developer/____Clarity Engine Business Setup/01_Brand_System/Current/LOGO_BRAND_KIT";
const PNG = KIT + "/MASTER_FILES/png/";
const OUT = KIT + "/TEMPLATES/clarity-engine-slides.pptx";

const px = (v) => v / 144;      // px to inches
const pt = (v) => v / 2;        // px to points

const HEX = {
  white: "FFFFFF", chalk: "F8FAFD", mist: "EBF1F4", foam: "D7F4F3",
  ink: "051C1F", slate: "445D60", kowhai: "FCBB20", tide: "005860",
  leaf: "276438", red: "8D1B19",
};
const THEME = {
  name: "Clarity Engine",
  headFontFace: "PP Frama",
  bodyFontFace: "PP Neue Montreal",
  colors: {
    dk1: HEX.ink, lt1: HEX.white, dk2: HEX.slate, lt2: HEX.chalk,
    accent1: HEX.tide, accent2: HEX.kowhai, accent3: HEX.mist, accent4: HEX.foam,
    accent5: HEX.leaf, accent6: HEX.red, hlink: HEX.tide, folHlink: HEX.slate,
  },
};

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5 in, 16:9
pres.theme = { headFontFace: "PP Frama", bodyFontFace: "PP Neue Montreal" };
pres.title = "Clarity Engine slides";
pres.company = "Clarity Engine";
pres.author = "Clarity Engine";
const C = pres.SchemeColor;
// SENTENCE_WRAP_RULE.md: the last two words of a sentence never split, so join them with a no-break space.
const nb = (t) => t.replace(/ (\S+[.!?]?)$/, "\u00A0$1");

// Frame, from ex.css: sides 120, top 96, logo 48 tall at 72 from the bottom, page number at 80 from the bottom.
const L = px(120), T = px(96), W = px(1920 - 240);
const LOCKUP_H = px(48), LOCKUP_W = LOCKUP_H * 594 / 144;
const logo = (colour) => ({ image: {
  x: L, y: px(1080 - 72 - 48), w: LOCKUP_W, h: LOCKUP_H,
  path: PNG + `ce-lockup-${colour}-48px@3x.png`, altText: "Clarity Engine",
} });
// Background mark, LOGO_RULES.md section 11: 120% of slide height, runs off the right edge, white at 8% on Tidal ink.
const MARK_H = 7.5 * 1.2, MARK_W = MARK_H * 747 / 768;
const bgmark = () => ({ image: {
  x: 13.333 - MARK_W * 0.64, y: (7.5 - MARK_H) / 2, w: MARK_W, h: MARK_H,
  path: PNG + "ce-mark-white-256px@3x.png", transparency: 92, altText: "",
} });
const pageNo = (colour) => ({
  x: 13.333 - L - 1, y: px(1080 - 80) - 0.3, w: 1, h: 0.3,
  fontFace: "PP Neue Montreal", fontSize: pt(28), color: colour, align: "right", margin: 0, valign: "bottom",
});

// Placeholder styles. Never bold.
const REG = {}; let cur = null; // layout name -> [{name, valign}] in order, for the XML fix-up below
const ph = (name, type, x, y, w, h, o) => (REG[cur].push({ name, valign: (o && o.valign) || "top" }), { placeholder: {
  options: Object.assign({ name, type, x, y, w, h, bold: false, margin: 0, valign: "top", align: "left", fontFace: (type === "title" || / head$/.test(name)) ? "PP Frama" : "PP Neue Montreal" }, o),
  text: o.prompt || "",
} });
const KICK = { fontSize: pt(32), charSpacing: 1.5, prompt: "LABEL IN CAPITALS" };
const H2 = { fontSize: pt(64), lineSpacingMultiple: 0.95, prompt: "Slide heading" };
const BODY = { fontSize: pt(40), lineSpacingMultiple: 1.2, paraSpaceAfter: 9, prompt: "No more than three points" };

const kicker = (colour) => () => ph("kicker", "body", L, T, W, 0.3, Object.assign({}, KICK, { color: colour }));
const heading = (o) => () => ph("title", "title", L, T + 0.5, W, 1.0, Object.assign({}, H2, { color: C.text1, valign: "top" }, o));

cur = "CE Title"; REG[cur] = [];
pres.defineSlideMaster({
  title: "CE Title",
  background: { color: HEX.ink },
  objects: [
    bgmark(),
    ph("kicker", "body", L, 3.1, 9.6, 0.3, Object.assign({}, KICK, { color: C.background2, prompt: "CLIENT OR EVENT NAME" })),
    ph("title", "title", L, 3.55, 9.6, 2.7, { fontSize: pt(104), lineSpacingMultiple: 0.9, color: C.background2, prompt: "Talk title, one idea" }),
    logo("white"),
  ],
});
cur = "CE Section"; REG[cur] = [];
pres.defineSlideMaster({
  title: "CE Section",
  background: { color: HEX.mist },
  objects: [
    ph("number", "body", L, 2.9, 6, 1.6, { fontSize: pt(200), lineSpacingMultiple: 0.85, color: C.text1, valign: "bottom", prompt: "02" }),
    ph("title", "title", L, 4.65, W, 1.6, { fontSize: pt(64), lineSpacingMultiple: 0.95, color: C.text1, prompt: "Section name" }),
    logo("black"),
  ],
  slideNumber: pageNo(C.text2),
});
cur = "CE Content"; REG[cur] = [];
pres.defineSlideMaster({
  title: "CE Content",
  background: { color: HEX.white },
  objects: [
    kicker(C.text2)(), heading()(),
    ph("body", "body", L, T + 1.75, 10.5, 3.7, Object.assign({}, BODY, { color: C.text1 })),
    logo("black"),
  ],
  slideNumber: pageNo(C.text2),
});
const COLW = (W - px(80)) / 2;
cur = "CE Two columns"; REG[cur] = [];
pres.defineSlideMaster({
  title: "CE Two columns",
  background: { color: HEX.white },
  objects: [
    kicker(C.text2)(), heading()(),
    ph("left head", "body", L, T + 1.75, COLW, 0.5, { fontSize: pt(48), color: C.text1, prompt: "Short heading" }),
    ph("left body", "body", L, T + 2.4, COLW, 3.0, Object.assign({}, BODY, { color: C.text1, prompt: "A few words" })),
    ph("right head", "body", L + COLW + px(80), T + 1.75, COLW, 0.5, { fontSize: pt(48), color: C.text1, prompt: "Short heading" }),
    ph("right body", "body", L + COLW + px(80), T + 2.4, COLW, 3.0, Object.assign({}, BODY, { color: C.text1, prompt: "A few words" })),
    logo("black"),
  ],
  slideNumber: pageNo(C.text2),
});
cur = "CE Big number"; REG[cur] = [];
pres.defineSlideMaster({
  title: "CE Big number",
  background: { color: HEX.kowhai },
  objects: [
    ph("number", "body", L, 1.2, W, 2.6, { fontSize: pt(280), lineSpacingMultiple: 0.85, color: C.text1, valign: "bottom", prompt: "40" }),
    ph("caption", "body", L, 4.05, 9, 1.4, { fontSize: pt(44), lineSpacingMultiple: 1.1, color: C.text1, prompt: "What the number means" }),
    logo("black"),
  ],
  slideNumber: pageNo(C.text1),
});
cur = "CE Quote"; REG[cur] = [];
pres.defineSlideMaster({
  title: "CE Quote",
  background: { color: HEX.white },
  objects: [
    ph("quote", "body", L, 1.2, W, 3.6, { fontSize: pt(88), lineSpacingMultiple: 0.95, color: C.text1, valign: "bottom", prompt: "Words someone really said" }),
    ph("source", "body", L, 5.0, W, 0.4, { fontSize: pt(40), color: C.text2, prompt: "Who said it, or where it comes from" }),
    logo("black"),
  ],
  slideNumber: pageNo(C.text2),
});
const HALF = 13.333 / 2;
cur = "CE Image"; REG[cur] = [];
pres.defineSlideMaster({
  title: "CE Image",
  background: { color: HEX.white },
  objects: [
    kicker(C.text2)(),
    ph("title", "title", L, T + 0.5, px(1680 * 0.44), 1.6, Object.assign({}, H2, { color: C.text1 })),
    ph("body", "body", L, T + 2.25, px(1680 * 0.44), 2.6, Object.assign({}, BODY, { color: C.text1, prompt: "One or two sentences" })),
    ph("photo", "pic", HALF, 0, HALF, 7.5, { color: C.text2, fontSize: pt(40), prompt: "Photo from the image library" }),
    logo("black"),
  ],
  slideNumber: pageNo(C.text2),
});
cur = "CE Chart"; REG[cur] = [];
pres.defineSlideMaster({
  title: "CE Chart",
  background: { color: HEX.white },
  objects: [
    kicker(C.text2)(),
    heading({ h: 0.6, prompt: "What the chart shows" })(),
    ph("chart", "chart", L, T + 1.3, W, px(1080 - 168) - (T + 1.3), { color: C.text1 }),
  ],
  slideNumber: pageNo(C.text2),
});
cur = "CE Closing"; REG[cur] = [];
pres.defineSlideMaster({
  title: "CE Closing",
  background: { color: HEX.ink },
  objects: [
    bgmark(),
    ph("title", "title", L, 3.3, 9.6, 1.4, { fontSize: pt(64), lineSpacingMultiple: 0.95, color: C.background2, valign: "bottom", prompt: "Questions, and the next step" }),
    ph("body", "body", L, 4.9, 9.6, 1.2, { fontSize: pt(40), lineSpacingMultiple: 1.2, color: C.background2, prompt: "Contact details" }),
    logo("white"),
  ],
});

// Nine example slides, wording copied from slides.html.
pres.addSection({ title: "Opening" });
let s = pres.addSlide({ masterName: "CE Title", sectionTitle: "Opening" });
s.addText(nb("HARBOUR AND HILL ELECTRICAL"), { placeholder: "kicker" });
s.addText(nb("Getting your team set up with AI"), { placeholder: "title" });
s.addNotes("Title layout. Tidal ink, white background mark at 92% transparency (8% strength), white lockup. Keep the title to one idea.");

pres.addSection({ title: "What we found" });
s = pres.addSlide({ masterName: "CE Section", sectionTitle: "What we found" });
s.addText(nb("02"), { placeholder: "number" });
s.addText(nb("What we will set up first"), { placeholder: "title" });
s.addNotes("Section layout. Mist, a large section number and the section name.");

s = pres.addSlide({ masterName: "CE Content", sectionTitle: "What we found" });
s.addText(nb("WHAT WE HEARD"), { placeholder: "kicker" });
s.addText(nb("A busy office doing a lot of writing"), { placeholder: "title" });
s.addText([
  { text: nb("Quotes, job follow-ups and supplier emails take most of the writing time."), options: { bullet: { indent: 18 }, breakLine: true } },
  { text: nb("Two people already use free AI accounts to speed this up."), options: { bullet: { indent: 18 }, breakLine: true } },
  { text: nb("Nobody has set rules for what goes into AI."), options: { bullet: { indent: 18 } } },
], { placeholder: "body" });
s.addNotes("Content layout. A heading and no more than three points, each one line if possible. The details go in what you say.");

s = pres.addSlide({ masterName: "CE Two columns", sectionTitle: "What we found" });
s.addText(nb("WHAT CHANGES"), { placeholder: "kicker" });
s.addText(nb("People and AI, side by side"), { placeholder: "title" });
s.addText(nb("AI drafts"), { placeholder: "left head" });
s.addText(nb("First drafts of quotes, replies and job notes, in your house style."), { placeholder: "left body" });
s.addText(nb("People decide"), { placeholder: "right head" });
s.addText(nb("Prices, promises, and anything sent in your name."), { placeholder: "right body" });
s.addNotes("Two columns layout. A short heading over each column.");

s = pres.addSlide({ masterName: "CE Big number", sectionTitle: "What we found" });
s.addText(nb("40"), { placeholder: "number" });
s.addText(nb("quotes written each month, most of them after 5 pm"), { placeholder: "caption" });
s.addNotes("Big number layout. The one kōwhai slide in a section. Ink text, black lockup. Never a gold chart bar on the same slide.");

s = pres.addSlide({ masterName: "CE Quote", sectionTitle: "What we found" });
s.addText(nb("Clear light on everyday work."), { placeholder: "quote" });
s.addText(nb("The idea behind Clarity Engine"), { placeholder: "source" });
s.addNotes("Quote layout. Large words and a plain line saying where they come from. Never an invented testimonial.");

s = pres.addSlide({ masterName: "CE Image", sectionTitle: "What we found" });
s.addText(nb("ON SITE"), { placeholder: "kicker" });
s.addText(nb("Notes from the van become a quote"), { placeholder: "title" });
s.addText(nb("Voice notes on the drive back turn into a first draft before the office closes."), { placeholder: "body" });
s.addShape(pres.shapes.RECTANGLE, { x: HALF, y: 0, w: HALF, h: 7.5, fill: { color: C.accent3 }, line: { type: "none" }, objectName: "Photo stand-in" });
s.addNotes("Image layout. Words on the left half; the photo fills the right half to the edges. Click the picture icon on the right half to add a photo, then delete the grey stand-in.");

s = pres.addSlide({ masterName: "CE Chart", sectionTitle: "What we found" });
s.addText(nb("WHERE THE WRITING TIME GOES"), { placeholder: "kicker" });
s.addText(nb("Hours each week"), { placeholder: "title" });
s.addChart(pres.charts.BAR, [{ name: "Hours each week", labels: ["Quotes", "Follow-ups", "Supplier emails", "Other"], values: [6, 4, 3, 2] }], {
  placeholder: "chart", barDir: "col", barGapWidthPct: 60,
  chartColors: [HEX.kowhai, HEX.tide, HEX.tide, HEX.tide],
  showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: pt(40), dataLabelColor: HEX.ink, dataLabelFontFace: "+mn-lt",
  catAxisLabelFontSize: pt(36), catAxisLabelColor: HEX.slate, catAxisLabelFontFace: "+mn-lt",
  catAxisLineShow: true, catAxisLineColor: HEX.ink, catAxisLineSize: 1.5,
  valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, valAxisMinVal: 0, valAxisMaxVal: 7.5,
  showLegend: false, showTitle: false, objectName: "Hours chart",
});
s.addNotes("Chart layout. Tide bars, the one that matters in kōwhai, numbers on the bars. No logo when the chart needs the room.");

pres.addSection({ title: "Closing" });
s = pres.addSlide({ masterName: "CE Closing", sectionTitle: "Closing" });
s.addText(nb("Questions, and the next step"), { placeholder: "title" });
s.addText([
  { text: nb("{{clarity.email}}"), options: { breakLine: true } },
  { text: nb("{{clarity.phone}}") },
], { placeholder: "body" });
s.addNotes("Closing layout. Same as the title slide, with contact details. Replace the two fields with real details once confirmed.");

(async () => {
  fs.mkdirSync(path.dirname(OUT), { recursive: true });
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  // pptxgenjs cannot write placeholder names, zero insets or vertical anchors: set them on each layout here.
  // Kicker placeholders also get capitals, so labels typed in lower case still show in capitals.
  const zip = await JSZip.loadAsync(fs.readFileSync(OUT));
  const anchor = { top: "t", middle: "ctr", bottom: "b" };
  for (const f of Object.keys(zip.files).filter((f) => /slideLayouts\/slideLayout\d+\.xml$/.test(f))) {
    let x = await zip.file(f).async("string");
    const list = REG[(x.match(/<p:cSld name="([^"]+)"/) || [])[1]];
    if (!list) continue;
    let i = 0;
    x = x.replace(/<p:sp>[\s\S]*?<\/p:sp>/g, (sp) => {
      if (!/<p:ph[\s>]/.test(sp)) return sp;
      const d = /type="sldNum"/.test(sp) ? { name: "Page number", valign: "bottom" } : list[i++];
      sp = sp.replace(/(<p:cNvPr id="\d+" name=")[^"]*"/, `$1${d.name}"`)
        .replace(/<a:bodyPr([^>]*?)\/?>(<\/a:bodyPr>)?/, (m, a) => `<a:bodyPr${a.replace(/ (lIns|tIns|rIns|bIns|anchor)="[^"]*"/g, "")} lIns="0" tIns="0" rIns="0" bIns="0" anchor="${anchor[d.valign]}"></a:bodyPr>`);
      if (d.name === "kicker") sp = sp.replace(/<a:(defRPr|rPr) /g, '<a:$1 cap="all" ');
      return sp;
    });
    if (i !== list.length) throw new Error(`${f}: ${i} placeholders found, ${list.length} expected`);
    // The background mark is decoration: pptxgenjs writes the file path when the description is empty, so replace it and flag it decorative.
    x = x.replace(/(<p:cNvPr [^>]*?) descr="\/[^"]*"([^>]*?)>\s*<\/p:cNvPr>/g, (m, a, b) => `${a} descr=""${b}><a:extLst><a:ext uri="{C183D7F6-B498-43B3-948B-1728B52AA6E4}"><adec:decorative xmlns:adec="http://schemas.microsoft.com/office/drawing/2017/decorative" val="1"/></a:ext></a:extLst></p:cNvPr>`);
    zip.file(f, x);
  }
  // Bullet dots follow the text font (not Arial); the chart's default text is the theme body font.
  const master = "ppt/slideMasters/slideMaster1.xml";
  zip.file(master, (await zip.file(master).async("string")).replace(/<a:buFont typeface="Arial"[^>]*\/>/g, "<a:buFontTx/>"));
  for (const f of Object.keys(zip.files).filter((f) => /ppt\/charts\/chart\d+\.xml$/.test(f))) {
    zip.file(f, (await zip.file(f).async("string")).replace(/<a:latin typeface="Arial"\/>/g, '<a:latin typeface="+mn-lt"/>'));
  }
  // Drop the empty "DEFAULT" layout pptxgenjs adds ahead of the CE layouts.
  for (const f of Object.keys(zip.files).filter((f) => /slideLayouts\/slideLayout\d+\.xml$/.test(f))) {
    if (!/<p:cSld name="DEFAULT"/.test(await zip.file(f).async("string"))) continue;
    const base = path.basename(f);
    const mr = "ppt/slideMasters/_rels/slideMaster1.xml.rels";
    let rels = await zip.file(mr).async("string");
    const rid = (rels.match(new RegExp(`Id="(rId\\d+)"[^>]*Target="\\.\\./slideLayouts/${base}"`)) || [])[1];
    if (!rid) throw new Error("DEFAULT layout relationship not found");
    zip.file(mr, rels.replace(new RegExp(`<Relationship [^>]*Id="${rid}"[^>]*/>`), ""));
    zip.file(master, (await zip.file(master).async("string")).replace(new RegExp(`<p:sldLayoutId [^>]*r:id="${rid}"/>`), ""));
    const ct = "[Content_Types].xml";
    zip.file(ct, (await zip.file(ct).async("string")).replace(new RegExp(`<Override PartName="/ppt/slideLayouts/${base}"[^>]*/>`), ""));
    zip.remove(f); zip.remove(`ppt/slideLayouts/_rels/${base}.rels`);
  }
  fs.writeFileSync(OUT, await zip.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
  console.log("Wrote " + OUT);
})();
