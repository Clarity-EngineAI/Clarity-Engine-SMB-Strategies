// CE-S307 Stage 2. The four wordmark directions, shared by OPTIONS.html and checks.html.
// Sizes are fractions of the mark's height (H). Fonts are read in place from the Pangram pack copy.
const FL = '../../fonts-local/';
window.CE_FONTS = {
  frama: FL + 'Frama/web/PPFrama-Regular.woff2',
  nmMed: FL + 'Neue%20Montreal%20v3.0%20NEWLY%20ADDED/web/PPNeueMontreal-Medium.woff2',
  nmReg: FL + 'Neue%20Montreal%20v3.0%20NEWLY%20ADDED/web/PPNeueMontreal-Regular.woff2',
  edNew: FL + 'Editorial%20New/PPEditorialNew-Regular.woff2'
};
window.CE_MARK = { black: '../SOURCE_VECTOR/ce-logomark-black-rotated.svg', white: '../SOURCE_VECTOR/ce-logomark-white-rotated.svg', w: 305, h: 314 };
window.CE_OPTIONS = [
  { id: 'A', name: 'Heading voice', family: 'CEframa', file: 'frama', weight: 400, text: 'Clarity Engine',
    size: 0.50, track: -0.01, gap: 0.30, custom: false,
    font: 'PP Frama Regular (locked heading font)',
    idea: 'The name is set in the same font as every heading, so the logo and the pages speak with one voice. It is calm and round, and lets the mark do the talking.' },
  { id: 'B', name: 'Quiet lowercase', family: 'CEnm', file: 'nmMed', weight: 500, text: 'clarity engine',
    size: 0.54, track: -0.025, gap: 0.28, custom: false,
    font: 'PP Neue Montreal Medium (locked reading font)',
    idea: 'All lowercase, a little heavier and set tight, so the name reads as one solid shape beside the dense mark. It feels modern and approachable, like a helpful tool rather than a firm.' },
  { id: 'C', name: 'Editorial', family: 'CEed', file: 'edNew', weight: 400, text: 'Clarity Engine',
    size: 0.60, track: -0.01, gap: 0.30, custom: false,
    font: 'PP Editorial New Regular (new family, not in the locked set)',
    idea: 'A sharp serif with fine hairlines that echo the fine rays of the mark. It reads as considered and senior, closer to an adviser than a software product.' },
  { id: 'D', name: 'Echo dot', family: 'CEnm', file: 'nmMed', weight: 500, text: 'Clarity Engine',
    size: 0.50, track: -0.02, gap: 0.30, custom: true,
    font: 'PP Neue Montreal Medium, two letters customised',
    idea: 'The dots on both letter i are replaced by perfect circles the exact size of the small dot in the mark, so the name repeats the mark. That small change makes the wordmark ownable rather than a font typed in.' }
];
// Mark geometry from ce-logomark-black-rotated.svg (unrotated path coordinates; rotation keeps distances).
// Centre ray: path 6 "M156.72 74.3354 ... L166.91 0.337886 ... 146.531 0.337886 L151.359 74.5156".
// Its left neighbour: path 4 "M144.841 75.1847 L134.141 1.61523 ... 114.198 5.82757 L134.351 77.3998".
// Small dot: path 1, a circle about (156.7, 268.8).
window.CE_GEOM = {
  rayInner: [[151.359, 74.5156], [162.082, 74.5156]],
  rayOuter: [[146.531, 0.337886], [166.91, 0.337886]],
  gapInner: [[144.841, 75.1847], [151.359, 74.5156]],
  gapOuter: [[134.141, 1.61523], [146.531, 0.337886]],
  dotX: [141.445, 172.011]
};
// Draws one lockup as HTML. H = mark height in CSS px (whole number). colour 'black' or 'white'.
window.ceLockup = function (o, H, colour) {
  const mw = Math.round(H * CE_MARK.w / CE_MARK.h);
  const fs = Math.round(H * o.size * 10) / 10;
  const dot = (CE_GEOM.dotX[1] - CE_GEOM.dotX[0]) / CE_MARK.h * H;
  let word = o.text;
  if (o.custom) {
    word = o.text.replace(/i/g, '<span class="ei">ı<i style="width:' + dot.toFixed(2) + 'px;height:' + dot.toFixed(2) + 'px"></i></span>');
  }
  return '<span class="lock" style="gap:' + Math.round(H * o.gap) + 'px">' +
    '<img src="' + CE_MARK[colour] + '" width="' + mw + '" height="' + H + '" alt="">' +
    '<span class="word" style="font-family:' + o.family + ';font-weight:' + o.weight + ';font-size:' + fs + 'px;letter-spacing:' + o.track + 'em;color:' + (colour === 'white' ? '#fff' : '#000') + '">' + word + '</span></span>';
};
