// Builds the three Word templates in LOGO_BRAND_KIT/TEMPLATES/ from KIT/examples/letter.html, setup-plan.html and cheat-sheet.html.
// Run: npm install docx@9.5.1 jszip@3.10.1 in a scratch folder, then NODE_PATH=<that folder>/node_modules node build_word.js
// Units: the examples are drawn in mm (1 u = 1 mm on A4). Font mm x 2.835 = pt. Rules come from each page's "Copy this" list.
const fs = require("fs");
const zlib = require("zlib");
const JSZip = require("jszip");
const d = require("docx");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, Header, Footer,
  AlignmentType, BorderStyle, WidthType, ShadingType, TabStopType, PageNumber, LineRuleType,
  HorizontalPositionRelativeFrom, VerticalPositionRelativeFrom, TextWrappingType, VerticalAlign,
  FrameAnchorType, HeightRule, TableLayoutType,
} = d;

const KIT = "/Users/admin/Developer/____Clarity Engine Business Setup/01_Brand_System/Current/LOGO_BRAND_KIT";
const PNG = KIT + "/MASTER_FILES/png/";
const OUT = KIT + "/TEMPLATES/";

// Direction A, from KIT/kit.css. The same values as build_slides.js.
const HEX = {
  white: "FFFFFF", rule: "D0D9DD",
  ink: "051C1F", slate: "445D60", kowhai: "FCBB20", tide: "005860", leaf: "276438", red: "8D1B19",
};

const dxa = (mm) => Math.round(mm * 56.6929);   // mm to twentieths of a point
const tw = dxa;                                  // spacing is also in twips
const pxl = (mm) => mm * 96 / 25.4;              // mm to docx-js image pixels (96 per inch)
const emu = (mm) => Math.round(mm * 36000);
const PAGE = { w: 210, h: 297 };
const TEXT_W = 170;                              // 210 less two 20 mm margins

// SENTENCE_WRAP_RULE.md, rules 2 and 3: join set pairs and the last two words of every sentence with a no-break space.
const NB = " ";
const PHRASES = ["Kia ora", "Ngā mihi", "Clarity Engine", "AI setup plan", "NZ English"];
const nb = (t) => {
  let s = t;
  PHRASES.forEach((p) => { s = s.split(p).join(p.replace(/ /g, NB)); });
  s = s.replace(/(\d[\d.,]*) (?=(mm|minutes|minute|words|weeks|months|days)\b)/g, "$1" + NB);
  // a sentence of four words or fewer stays whole, so it never starts at the end of a line ("It does not mind.")
  s = s.replace(/(?<=^|[.!?]["”]? )(?:[^ .!?]+ ){1,3}[^ .!?]+[.!?]["”]?(?= |$)/g, (m) => m.replace(/ /g, NB));
  // the space before the last word of each sentence (a sentence ends at . ! ? or the end of the text)
  return s.replace(/ (\S+[.!?]["”]?)(?=\s|$)/g, NB + "$1").replace(/ (\S+)$/, NB + "$1");
};
const run = (text, o) => new TextRun(Object.assign({ text: nb(text) }, o));
const P = (style, text, o) => new Paragraph(Object.assign({ style, children: [run(text)] }, o));
const lines = (style, list, o) => new Paragraph(Object.assign({ style,
  children: list.map((t, i) => new TextRun({ text: nb(t), break: i ? 1 : 0 })) }, o));

// A solid colour PNG, so a full-page Tidal ink ground can sit behind the cover text.
function solidPng(hex) {
  const crcTable = Array.from({ length: 256 }, (_, n) => {
    let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; return c >>> 0;
  });
  const crc = (buf) => { let c = 0xffffffff; for (const b of buf) c = crcTable[(c ^ b) & 0xff] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; };
  const chunk = (type, data) => {
    const len = Buffer.alloc(4); len.writeUInt32BE(data.length);
    const td = Buffer.concat([Buffer.from(type), data]);
    const c = Buffer.alloc(4); c.writeUInt32BE(crc(td));
    return Buffer.concat([len, td, c]);
  };
  const N = 8, rgb = [0, 2, 4].map((i) => parseInt(hex.slice(i, i + 2), 16));
  const raw = Buffer.alloc(N * (1 + N * 3));
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) rgb.forEach((v, i) => { raw[y * (1 + N * 3) + 1 + x * 3 + i] = v; });
  const ihdr = Buffer.alloc(13); ihdr.writeUInt32BE(N, 0); ihdr.writeUInt32BE(N, 4); ihdr[8] = 8; ihdr[9] = 2;
  return Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk("IHDR", ihdr), chunk("IDAT", zlib.deflateSync(raw)), chunk("IEND", Buffer.alloc(0))]);
}

// Logo: lockup 3x PNG, 11 mm tall (LOGO_RULES.md section 10). 594 x 144 px.
const lockup = (colour) => new ImageRun({
  type: "png", data: fs.readFileSync(PNG + `ce-lockup-${colour}-48px@3x.png`),
  transformation: { width: pxl(11 * 594 / 144), height: pxl(11) },
  altText: { name: "Clarity Engine", description: "Clarity Engine", title: "Clarity Engine" },
});

// Background mark, LOGO_RULES.md section 11 and KIT/kit.css .bgmark: centred top to bottom, right edge pushed off the page
// by x percent of its own width. Strength (8% or 6%) is set in the XML fix-up below, keyed on the name.
const bgmark = (colour, hPct, xPct, strength, z) => {
  const h = PAGE.h * hPct, w = h * 747 / 768;
  return new ImageRun({
    type: "png", data: fs.readFileSync(PNG + `ce-mark-${colour}-256px@3x.png`),
    transformation: { width: pxl(w), height: pxl(h) },
    altText: { name: `ce-bgmark-${strength}`, description: "", title: "" },
    floating: {
      horizontalPosition: { relative: HorizontalPositionRelativeFrom.PAGE, offset: emu(PAGE.w - w + w * xPct) },
      verticalPosition: { relative: VerticalPositionRelativeFrom.PAGE, offset: emu((PAGE.h - h) / 2) },
      behindDocument: true, allowOverlap: true, lockAnchor: true, layoutInCell: false, zIndex: 251658240 + z * 1024,
      wrap: { type: TextWrappingType.NONE },
    },
  });
};
// A solid block of colour placed on the page, behind the text: the Tidal ink cover ground and the Kōwhai band.
const block = (hex, name, yMm, hMm, z) => new ImageRun({
  type: "png", data: solidPng(hex),
  transformation: { width: pxl(PAGE.w), height: pxl(hMm) },
  altText: { name, description: "", title: "" },
  floating: {
    horizontalPosition: { relative: HorizontalPositionRelativeFrom.PAGE, offset: 0 },
    verticalPosition: { relative: VerticalPositionRelativeFrom.PAGE, offset: emu(yMm) },
    behindDocument: true, allowOverlap: true, lockAnchor: true, layoutInCell: false, zIndex: 251658240 + z * 1024,
    wrap: { type: TextWrappingType.NONE },
  },
});
const inkGround = () => block(HEX.ink, "ce-ink-ground", 0, PAGE.h, 0);

const shade = (hex) => ({ type: ShadingType.CLEAR, color: "auto", fill: hex });

// Named styles. Never bold: every style says so, because Word's own headings are bold by default.
const R = (pt, color, o) => Object.assign({ font: "PP Neue Montreal", size: Math.round(pt * 2), color, bold: false }, o);
const HF = { font: "PP Frama" }; // headings: PP Frama Regular, never bold
const st = (id, name, run, para, basedOn) => ({ id, name, basedOn: basedOn || "Normal", next: "Normal", quickFormat: true, run, paragraph: para });
const line = (mult) => ({ line: Math.round(240 * mult), lineRule: LineRuleType.AUTO });
const rule = { style: BorderStyle.SINGLE, size: 6, color: HEX.rule, space: 8 };
const STYLES = {
  default: {
    document: { run: R(10.5, HEX.ink, { language: { value: "en-NZ" } }), paragraph: { spacing: { after: tw(2.6), line: 310, lineRule: LineRuleType.AT_LEAST } } },
  },
  paragraphStyles: [
    st("Title", "Title", R(35, HEX.ink, Object.assign({ characterSpacing: -7 }, HF)), { spacing: Object.assign({ before: 0, after: tw(5) }, line(1.05)) }),
    st("Heading1", "heading 1", R(20, HEX.ink, Object.assign({ characterSpacing: -4 }, HF)), { spacing: Object.assign({ before: 0, after: tw(4) }, line(1.15)), keepNext: true, outlineLevel: 0 }),
    st("Heading2", "heading 2", R(13, HEX.ink, HF), { spacing: Object.assign({ before: tw(6), after: tw(2) }, line(1.25)), keepNext: true, outlineLevel: 1 }),
    st("CEKicker", "CE Label", R(8, HEX.slate, { allCaps: true, characterSpacing: 13 }), { spacing: { after: tw(3) }, keepNext: true }),
    st("CESection", "CE Section", R(8, HEX.slate, { allCaps: true, characterSpacing: 13 }), { spacing: { after: tw(3) }, keepNext: true }),
    st("CELede", "CE Lede", R(14, HEX.slate), { spacing: Object.assign({ after: tw(2.6) }, line(1.4)) }),
    st("CESmall", "CE Small", R(10, HEX.slate), { spacing: { after: tw(2.6) } }),
    st("CELogo", "CE Logo", R(10.5, HEX.ink), { spacing: { after: tw(5.5) } }),
    st("CECoverTitle", "CE Cover Title", R(35, HEX.white, Object.assign({ characterSpacing: -7 }, HF)), { spacing: Object.assign({ before: tw(46), after: tw(5) }, line(1.05)) }, "Title"),
    st("CECoverLede", "CE Cover Lede", R(14, HEX.white), { spacing: Object.assign({ after: tw(2.6) }, line(1.4)) }, "CELede"),
    st("CECoverSmall", "CE Cover Small", R(10, HEX.white), { spacing: { before: tw(8), after: 0 } }, "CESmall"),
    st("CEBand", "CE Band", R(12, HEX.ink), { spacing: { after: 0 } }),
    st("CEEndHeading", "CE End Heading", R(28, HEX.ink, Object.assign({ characterSpacing: -6 }, HF)), { spacing: Object.assign({ before: 0, after: tw(4) }, line(1.05)), outlineLevel: 0 }, "Heading1"),
    st("CENoteLabel", "CE Notice Label", R(8, HEX.ink, { allCaps: true, characterSpacing: 10 }), { spacing: { after: tw(1) }, keepNext: true }),
    st("CENoteText", "CE Notice Text", R(10.5, HEX.ink), { spacing: { after: 0 } }),
    st("CEFigure", "CE Figure", R(31, HEX.ink, { characterSpacing: -12 }), { spacing: Object.assign({ after: tw(1) }, line(1)) }),
    st("CEFigureLabel", "CE Figure Label", R(10, HEX.slate), { spacing: { after: 0 } }),
    st("CEStepNumber", "CE Step Number", R(25.5, HEX.ink), { spacing: Object.assign({ after: 0 }, line(1)) }),
    st("CEStepHeading", "CE Step Heading", R(13, HEX.ink, HF), { spacing: Object.assign({ before: 0, after: tw(1.5) }, line(1.25)), keepNext: true }, "Heading2"),
    st("CEStepText", "CE Step Text", R(10.5, HEX.ink), { spacing: { after: 0 } }),
    st("CEHabitNumber", "CE Habit Number", R(22.5, HEX.ink), { spacing: Object.assign({ after: tw(2) }, line(1)) }),
    st("CETableHead", "CE Table Head", R(10, HEX.ink), { spacing: { before: tw(2), after: tw(2) } }),
    st("CETableText", "CE Table Text", R(10, HEX.ink), { spacing: { before: tw(2), after: tw(2) } }),
    st("CEPrompt", "CE Prompt", R(10, HEX.ink), {
      spacing: { before: tw(2), after: tw(1) }, indent: { left: dxa(3), right: dxa(3) }, shading: shade(HEX.white),
      border: ["top", "left", "bottom", "right"].reduce((o, k) => Object.assign(o, { [k]: Object.assign({}, rule, { space: 6 }) }), {}),
    }),
    st("CEContents", "CE Contents", R(12, HEX.ink), {
      spacing: { before: tw(3), after: tw(3) },
      tabStops: [{ type: TabStopType.LEFT, position: dxa(12) }, { type: TabStopType.RIGHT, position: dxa(TEXT_W) }],
      border: { bottom: rule, between: rule },
    }),
    st("TOC1", "toc 1", R(12, HEX.ink), {
      spacing: { before: tw(3), after: tw(3) },
      tabStops: [{ type: TabStopType.RIGHT, position: dxa(TEXT_W) }],
      border: { bottom: rule, between: rule },
    }),
    st("CEFrom", "CE Contact Details", R(10, HEX.slate), { alignment: AlignmentType.RIGHT, spacing: Object.assign({ after: 0 }, line(1.25)) }),
    st("CESubject", "CE Subject", R(14, HEX.ink), { spacing: { before: tw(4), after: tw(6) }, keepNext: true }),
    st("Footer", "footer", R(8, HEX.slate), {
      spacing: { after: 0 }, border: { top: Object.assign({}, rule, { space: 6 }) },
      tabStops: [{ type: TabStopType.RIGHT, position: dxa(TEXT_W) }],
    }),
    st("Header", "header", R(10.5, HEX.ink), { spacing: { after: 0 } }),
  ],
  characterStyles: [
    { id: "CEQuiet", name: "CE Quiet", basedOn: "DefaultParagraphFont", run: { color: HEX.slate } },
  ],
};

// Tables: no borders unless asked, fixed widths in DXA on the table and on every cell (docx skill rule).
const NONE = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
const noBorders = { top: NONE, bottom: NONE, left: NONE, right: NONE, insideHorizontal: NONE, insideVertical: NONE };
const cell = (mm, children, o) => new TableCell(Object.assign({
  width: { size: dxa(mm), type: WidthType.DXA }, children,
  borders: { top: NONE, bottom: NONE, left: NONE, right: NONE },
}, o));
const pad = (t, r, b, l) => ({ marginUnitType: WidthType.DXA, margins: { top: dxa(t), right: dxa(r), bottom: dxa(b), left: dxa(l) } });
const table = (cols, rows, o) => new Table(Object.assign({
  width: { size: dxa(cols.reduce((a, b) => a + b, 0)), type: WidthType.DXA },
  columnWidths: cols.map(dxa), layout: TableLayoutType.FIXED, borders: noBorders, rows,
}, o));
const gap = (mm) => new Paragraph({ spacing: { before: 0, after: 0, line: Math.max(20, tw(mm)), lineRule: LineRuleType.EXACT }, children: [] });

// Panels have no pale fill (D-COLOURREC-338-5e1b): white, a Rule line round the edge and a 4 pt Tide bar on the left.
const PANEL = { shading: shade(HEX.white), borders: {
  top: { style: BorderStyle.SINGLE, size: 6, color: HEX.rule }, bottom: { style: BorderStyle.SINGLE, size: 6, color: HEX.rule },
  right: { style: BorderStyle.SINGLE, size: 6, color: HEX.rule }, left: { style: BorderStyle.SINGLE, size: 24, color: HEX.tide } } };

// A notice: a small capital label, then the words. Colour is never the only signal (setup plan "Notices").
const notice = (label, body) => [
  gap(3),
  table([TEXT_W], [new TableRow({ children: [cell(TEXT_W, [P("CENoteLabel", label), ...body], Object.assign({}, PANEL, pad(4, 4, 4, 4)))] })]),
  gap(3),
];

// Footer: Clarity Engine and the document name on the left, page number or website on the right, a rule above.
const footer = (left, right) => new Footer({ children: [new Paragraph({ style: "Footer", children: [
  run(left), new TextRun({ text: "\t" }), right === "page" ? new TextRun({ children: [PageNumber.CURRENT] }) : run(right),
] })] });
const emptyHeader = () => new Header({ children: [new Paragraph({ style: "Header", children: [] })] });
const emptyFooter = () => new Footer({ children: [new Paragraph({ style: "Footer", border: {}, children: [] })] });

const A4 = (top, bottom, extra) => ({ page: Object.assign({
  size: { width: dxa(PAGE.w), height: dxa(PAGE.h) },
  margin: { top: dxa(top), bottom: dxa(bottom), left: dxa(20), right: dxa(20), header: dxa(20), footer: dxa(10) },
}, extra) });

const docProps = (title) => ({
  creator: "Clarity Engine", lastModifiedBy: "Clarity Engine", title, description: "Clarity Engine template. Fields in {{double braces}} are filled in for each client.",
  styles: STYLES,
});

// ---------- Letter ----------
function letter() {
  const head = new Header({ children: [
    table([110, 60], [new TableRow({ children: [
      cell(110, [new Paragraph({ style: "Header", children: [lockup("black")] })]),
      cell(60, [lines("CEFrom", ["Clarity Engine", "{{clarity.email}}", "{{clarity.phone}}"])]),
    ] })]),
    new Paragraph({ style: "Header", spacing: { before: 0, after: 0, line: tw(18), lineRule: LineRuleType.EXACT }, children: [] }),
  ] });
  const body = [
    lines("Normal", ["{{date}}", "", "{{business.owner_name}}", "{{business.name}}", "{{business.address}}"], { spacing: { after: tw(10) } }),
    P("Normal", "Kia ora {{business.owner_first_name}},"),
    P("CESubject", "{{letter.subject}}"),
    P("Normal", "{{letter.paragraph_1}}"),
    P("Normal", "{{letter.paragraph_2}}"),
    P("Normal", "{{letter.paragraph_3}}"),
    lines("Normal", ["Ngā mihi,", "", "{{sender.name}}", "Clarity Engine"], { spacing: { before: tw(8) } }),
  ];
  return new Document(Object.assign(docProps("Clarity Engine letter"), { sections: [{
    properties: Object.assign(A4(20, 20), { titlePage: true }),
    headers: { first: head, default: emptyHeader() },
    footers: { first: footer("Clarity Engine", "{{clarity.website}}"), default: footer("Clarity Engine", "page") },
    children: body,
  }] }));
}

// ---------- Setup plan ----------
function setupPlan() {
  const foot = footer("Clarity Engine · Your AI setup plan", "page");
  // Cover band: Kōwhai, full page width, on the bottom edge. A colour block behind the text, and the words in a frame
  // fixed to the page, so Word cannot push either to a new page. Room for two lines.
  const BAND_H = 26;
  const band = new Paragraph({ style: "CEBand", frame: {
    type: "absolute", position: { x: dxa(20), y: dxa(PAGE.h - BAND_H + 7) }, width: dxa(TEXT_W), height: dxa(14),
    anchor: { horizontal: FrameAnchorType.PAGE, vertical: FrameAnchorType.PAGE }, rule: HeightRule.AT_LEAST,
  }, children: [run("Your first step: {{plan.first_step}}")] });

  const cover = [
    new Paragraph({ style: "CELogo", children: [inkGround(), bgmark("white", 0.72, 0.42, 8, 2), block(HEX.kowhai, "ce-kowhai-band", PAGE.h - 26, 26, 3), lockup("white")] }),
    P("CECoverTitle", "Your AI setup plan"),
    P("CECoverLede", "What we heard, what we will set up first, and how your team will learn to use it."),
    P("CECoverSmall", "Prepared for {{business.name}}, {{business.town}}"),
    band,
  ];

  const facts = table([54, 4, 54, 4, 54], [new TableRow({ children: [1, 0, 2, 0, 3].map((n) => n
    ? cell(54, [P("CEFigure", `{{n${n}}}`), P("CEFigureLabel", `{{n${n}.words}}`)], Object.assign({}, PANEL, pad(4, 4, 4, 4)))
    : cell(4, [new Paragraph({ children: [] })])) })]);

  const tHead = { bottom: { style: BorderStyle.SINGLE, size: 12, color: HEX.ink } };
  const tRow = { bottom: { style: BorderStyle.SINGLE, size: 4, color: HEX.rule } };
  const tc = (mm, style, text, borders) => cell(mm, [P(style, text)], Object.assign({ borders: Object.assign({ top: NONE, left: NONE, right: NONE }, borders) }, pad(0, 3, 0, 0)));
  const tools = table([45, 65, 60], [
    new TableRow({ tableHeader: true, children: [tc(45, "CETableHead", "Tool", tHead), tc(65, "CETableHead", "What it does for you", tHead), tc(60, "CETableHead", "Change in this plan", tHead)] }),
    ...[1, 2, 3, 4].map((n) => new TableRow({ children: [
      tc(45, "CETableText", `{{tool${n}.name}}`, tRow), tc(65, "CETableText", `{{tool${n}.job}}`, tRow), tc(60, "CETableText", `{{tool${n}.change}}`, tRow),
    ] })),
  ]);

  const step = (n, title, text) => new TableRow({ cantSplit: true, children: [
    cell(18, [P("CEStepNumber", String(n))], Object.assign({ borders: { top: rule, bottom: NONE, left: NONE, right: NONE } }, pad(4, 4, 4, 0))),
    cell(152, [P("CEStepHeading", title), P("CEStepText", text)], Object.assign({ borders: { top: rule, bottom: NONE, left: NONE, right: NONE } }, pad(4, 0, 4, 0))),
  ] });

  // The contents is a Word TOC field over every "CE Section" paragraph. The entries below are its saved result for the
  // empty template; in a filled plan, right-click the contents and choose Update Field to refresh the page numbers.
  // The two marker runs are swapped for the field start and end in fixUp().
  const contents = (n, title, pg, mark) => new Paragraph({ style: "TOC1", children: [
    ...(mark === "start" ? [new TextRun({ text: "§TOCSTART§" })] : []),
    new TextRun({ text: nb(`${n} · ${title}`) + "\t" }), new TextRun({ text: String(pg), style: "CEQuiet" }),
    ...(mark === "end" ? [new TextRun({ text: "§TOCEND§" })] : []),
  ] });

  const body = [
    // Page 2: contents and summary
    P("CEKicker", "Contents"),
    P("Heading1", "In this plan"),
    gap(1),
    contents(1, "What we heard", 3, "start"), contents(2, "What we will set up first", 4), contents(3, "The first six weeks", 4),
    contents(4, "What stays with people", 4), contents(5, "Next step", 5, "end"),
    gap(5),
    ...notice("In short", [P("CENoteText", "{{plan.summary}}")]),
    P("Heading2", "How to read this plan"),
    P("Normal", "Each section starts with what we found, then what we suggest. Anything that needs your yes is marked Check this. You can say no to any part."),

    // Page 3: what we heard
    P("CESection", "1 · What we heard", { pageBreakBefore: true }),
    P("Heading1", "{{heard.heading}}"),
    gap(3), facts, gap(6),
    P("Normal", "{{heard.summary}}"),
    gap(2), tools, gap(3),
    ...notice("Check this", [P("CENoteText", "{{heard.check_this}}")]),

    // Page 4: what we set up first, the first six weeks, what stays with people
    P("CESection", "2 · What we will set up first", { pageBreakBefore: true }),
    P("Heading1", "{{setup.heading}}"),
    P("Normal", "{{setup.summary}}"),
    gap(4),
    P("CESection", "3 · The first six weeks"),
    P("Heading2", "One job at a time"),
    table([18, 152], [
      step(1, "Set up the business account", "One account for the team, with the privacy settings checked together. About 60 minutes."),
      step(2, "Write your house style", "A short guide to how {{business.name}} sounds, tested on five real emails you choose."),
      step(3, "{{first_job.title}}", "{{first_job.detail}} A person always checks the result."),
      step(4, "Check in and adjust", "We look at what worked, what did not, and what to learn next."),
    ]),
    gap(2),
    P("CESection", "4 · What stays with people"),
    ...notice("People decide", [P("CENoteText", "Prices, promises to customers, anything sent in your name, and any change in {{business.systems}}.")]),
  ];

  const end = [
    new Paragraph({ style: "CELogo", children: [bgmark("black", 0.70, 0.40, 6, 1), lockup("black")] }),
    P("CESection", "5 · Next step", { spacing: { before: tw(30), after: tw(3) } }),
    P("CEEndHeading", "Ready when you are"),
    P("CELede", "Reply to say yes, or tell us what to change. We will book the first session around your busiest days."),
    lines("Normal", ["{{clarity.email}}", "{{clarity.phone}}"], { spacing: { before: tw(10) } }),
  ];

  return new Document(Object.assign(docProps("Your AI setup plan"), { sections: [
    // Cover: no bottom margin, so the floating Kōwhai band can sit on the bottom edge without Word pushing it to a new page.
    { properties: A4(20, 0, {}), headers: { default: emptyHeader() }, footers: { default: emptyFooter() }, children: cover },
    { properties: A4(20, 16), headers: { default: emptyHeader() }, footers: { default: foot }, children: body },
    { properties: A4(20, 16), headers: { default: emptyHeader() }, footers: { default: foot }, children: end },
  ] }));
}

// ---------- Cheat sheet ----------
function cheatSheet() {
  const habit = (n, title, text) => cell(81, [P("CEHabitNumber", String(n)), P("CEStepHeading", title), P("CEStepText", text)], pad(0, 0, 6, 0));
  const spacer = () => cell(8, [new Paragraph({ children: [] })]);
  const H = [
    [1, "Say what the job is", "“Write a reply to a customer asking about a late job.” One job at a time."],
    [2, "Give it the facts", "Paste only what it needs. Take out names, numbers and addresses."],
    [3, "Say who will read it", "A worried customer reads differently from a supplier."],
    [4, "Ask for a short answer", "“Under 100 words, friendly, plain NZ English.”"],
    [5, "Check before you send", "Read every fact and number. You are sending it, not the AI."],
    [6, "Ask it to try again", "“Shorter.” “Warmer.” “Take out the apology.” It does not mind."],
  ];
  const rows = [0, 2, 4].map((i) => new TableRow({ cantSplit: true, children: [habit(...H[i]), spacer(), habit(...H[i + 1])] }));
  const head = new Header({ children: [new Paragraph({ style: "Header", children: [lockup("black")] })] });
  const body = [
    P("CEKicker", "Cheat sheet · {{tool.name}}"),
    P("CECheatTitle", "Get a better first draft"),
    P("CELede", "Six habits that work for any writing job. Keep this next to your screen."),
    gap(4),
    table([81, 8, 81], rows),
    gap(1),
    gap(3),
    table([TEXT_W], [new TableRow({ children: [cell(TEXT_W, [
      P("CENoteLabel", "Try this"),
      P("CENoteText", "Copy this into {{tool.name}}, then add your own notes at the end.", { spacing: { after: tw(2) } }),
      P("CEPrompt", "{{prompt.text}}"),
    ], Object.assign({}, PANEL, pad(4, 4, 4, 4)))] })]),
    gap(3),
    ...notice("Check this", [P("CENoteText", "Never paste passwords, bank details or anything about someone's health.")]),
  ];
  const styles = JSON.parse(JSON.stringify(STYLES));
  // Cheat sheet title is 10 mm (28 pt), smaller than the plan's 35 pt Title.
  styles.paragraphStyles.push(st("CECheatTitle", "CE Sheet Title", R(28, HEX.ink, Object.assign({ characterSpacing: -6 }, HF)), { spacing: Object.assign({ before: 0, after: tw(5) }, line(1.05)) }, "Title"));
  // The header holds the lockup: 20 mm from the top, then 5.5 mm to the label.
  return new Document(Object.assign(docProps("Clarity Engine cheat sheet"), { styles, sections: [{
    properties: Object.assign(A4(20 + 11 + 5.5, 16)),
    headers: { default: head },
    footers: { default: footer("Clarity Engine · {{tool.name}} cheat sheet", "{{clarity.website}}") },
    children: body,
  }] }));
}

// ---------- XML fix-ups docx-js cannot express ----------
const THEME_COLOURS = `<a:clrScheme name="Clarity Engine">` +
  `<a:dk1><a:srgbClr val="${HEX.ink}"/></a:dk1><a:lt1><a:srgbClr val="${HEX.white}"/></a:lt1>` +
  `<a:dk2><a:srgbClr val="${HEX.slate}"/></a:dk2><a:lt2><a:srgbClr val="${HEX.white}"/></a:lt2>` +
  `<a:accent1><a:srgbClr val="${HEX.tide}"/></a:accent1><a:accent2><a:srgbClr val="${HEX.kowhai}"/></a:accent2>` +
  `<a:accent3><a:srgbClr val="${HEX.rule}"/></a:accent3><a:accent4><a:srgbClr val="${HEX.slate}"/></a:accent4>` +
  `<a:accent5><a:srgbClr val="${HEX.leaf}"/></a:accent5><a:accent6><a:srgbClr val="${HEX.red}"/></a:accent6>` +
  `<a:hlink><a:srgbClr val="${HEX.tide}"/></a:hlink><a:folHlink><a:srgbClr val="${HEX.slate}"/></a:folHlink></a:clrScheme>`;

async function fixUp(buf) {
  const zip = await JSZip.loadAsync(buf);
  // 1. Theme: Direction A colours and the PP fonts, so Word's colour and font pickers offer the brand.
  // docx-js writes no theme, so take the one in the PowerPoint template (same DrawingML format) and set its colours again here.
  const themePath = "word/theme/theme1.xml";
  let theme = await (await JSZip.loadAsync(fs.readFileSync(OUT + "clarity-engine-slides.pptx"))).file("ppt/theme/theme1.xml").async("string");
  const rels = "word/_rels/document.xml.rels";
  zip.file(rels, (await zip.file(rels).async("string")).replace("</Relationships>",
    '<Relationship Id="rIdCETheme" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/></Relationships>'));
  const ct = "[Content_Types].xml";
  zip.file(ct, (await zip.file(ct).async("string")).replace("</Types>",
    '<Override PartName="/word/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/></Types>'));
  theme = theme.replace(/<a:clrScheme[\s\S]*?<\/a:clrScheme>/, THEME_COLOURS)
    .replace(/(<a:majorFont>\s*<a:latin typeface=")[^"]*"/, '$1PP Frama"')
    .replace(/(<a:minorFont>\s*<a:latin typeface=")[^"]*"/, '$1PP Neue Montreal"')
    .replace(/<a:clrScheme name="[^"]*"/, '<a:clrScheme name="Clarity Engine"');
  zip.file(themePath, theme);
  // 2. Background mark strength: picture transparency 92% (8% strength) or 94% (6%), LOGO_RULES.md section 11.
  const docPath = "word/document.xml";
  let doc = await zip.file(docPath).async("string");
  let marks = 0;
  doc = doc.replace(/<w:drawing>[\s\S]*?<\/w:drawing>/g, (dr) => {
    const m = dr.match(/name="ce-bgmark-(\d+)"/);
    if (!m) return dr;
    marks++;
    return dr.replace(/<a:blip ([^>]*?)\/>/, `<a:blip $1><a:alphaModFix amt="${Number(m[1]) * 1000}"/></a:blip>`);
  });
  // Contents field: turn the two marker runs into the start and end of a Word TOC field.
  const fld = (t) => `<w:r><w:fldChar w:fldCharType="${t}"/></w:r>`;
  doc = doc.replace(/<w:r>(?:(?!<w:r>)[\s\S])*?§TOCSTART§<\/w:t><\/w:r>/,
    fld("begin") + '<w:r><w:instrText xml:space="preserve"> TOC \\t "CE Section,1" </w:instrText></w:r>' + fld("separate"))
    .replace(/<w:r>(?:(?!<w:r>)[\s\S])*?§TOCEND§<\/w:t><\/w:r>/, fld("end"));
  if (/§TOC(START|END)§/.test(doc)) throw new Error("contents field markers not replaced");
  // Every picture needs its own drawing number (docx-js numbers them all 1). Count on through the headers and footers.
  let drawingNo = 0;
  const renumber = (xml) => xml.replace(/<wp:docPr id="\d+"/g, () => `<wp:docPr id="${++drawingNo}"`);
  doc = renumber(doc);
  zip.file(docPath, doc);
  for (const f of Object.keys(zip.files).filter((f) => /^word\/(header|footer)\d*\.xml$/.test(f))) {
    zip.file(f, renumber(await zip.file(f).async("string")));
  }
  // 3. docx-js writes paragraph borders as top, bottom, left, right; the schema order is top, left, bottom, right.
  const stylesPath = "word/styles.xml";
  const order = ["top", "left", "bottom", "right", "between", "bar"];
  let styles = await zip.file(stylesPath).async("string");
  // 4. docx-js adds its own default styles. Drop the first copy of any style id defined twice (ours come second), and
  // bring the rest into the brand: headings 3 to 6 in Tidal ink, links in Tide, Strong not bold (never bold).
  const seen = new Set(), ids = (styles.match(/w:styleId="([^"]+)"/g) || []).map((m) => m.slice(11, -1));
  const twice = new Set(ids.filter((id, i) => ids.indexOf(id) !== i));
  styles = styles.replace(/<w:style [^>]*w:styleId="([^"]+)"[\s\S]*?<\/w:style>/g, (m, id) => {
    if (twice.has(id) && !seen.has(id)) { seen.add(id); return ""; }
    return m;
  }).replace(/w:color w:val="(1F4D78|2E74B5)"/g, `w:color w:val="${HEX.ink}"`).replace(/w:color w:val="0563C1"/g, `w:color w:val="${HEX.tide}"`)
    .replace(/(w:styleId="Strong"[\s\S]*?)<w:b\/><w:bCs\/>/, "$1").replace(/(w:styleId="Heading\d"[\s\S]*?)<w:i\/>/g, "$1");
  zip.file(stylesPath, styles.replace(/<w:pBdr>([\s\S]*?)<\/w:pBdr>/g, (m, inner) =>
    "<w:pBdr>" + (inner.match(/<w:\w+ [^>]*\/>/g) || []).sort((a, b) => order.indexOf(a.match(/<w:(\w+)/)[1]) - order.indexOf(b.match(/<w:(\w+)/)[1])).join("") + "</w:pBdr>"));
  return { buf: await zip.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }), marks };
}

(async () => {
  for (const [name, make, expectMarks] of [
    ["clarity-engine-letter.docx", letter, 0],
    ["clarity-engine-setup-plan.docx", setupPlan, 2],
    ["clarity-engine-cheat-sheet.docx", cheatSheet, 0],
  ]) {
    const { buf, marks } = await fixUp(await Packer.toBuffer(make()));
    if (marks !== expectMarks) throw new Error(`${name}: expected ${expectMarks} background marks, found ${marks}`);
    fs.writeFileSync(OUT + name, buf);
    console.log(`${name}  ${buf.length} bytes  background marks: ${marks}`);
  }
})();
