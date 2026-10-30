from pathlib import Path
p=Path('02_Discovery/Internal/Full_Discovery/build.mjs');s=p.read_text()
s=s.replace("ownerRuntime,OWNER_STYLE", "ownerRuntime,OWNER_STYLE,ownerDisplay,OWNER_REVIEW_STYLE")
s=s.replace("const root=new URL", "import {HANDLING_HTML} from './owner-handling.mjs';\nconst root=new URL")
s=s.replace("const logo=", "let logo=")
needle="const AGREEMENT=FORM.agreement;"
s=s.replace(needle,"if(variant==='owner'){FORM.handlingHtml=HANDLING_HTML;logo='data:image/png;base64,'+(await readFile(new URL('Clarity_Engine_Transfer/01_Brand_Sources/Logomark_Black_MASTER.png',root))).toString('base64');}\n"+needle)
s=s.replace("date:'2026-10-09'", "date:variant==='owner'?'2026-10-10':'2026-10-09'")
s=s.replace("const extraStyle=(variant==='owner'?OWNER_STYLE:'')+`", "const extraStyle=(variant==='owner'?OWNER_STYLE:'')+`")
# Owner overrides after shared CSS so selectors win.
s=s.replace("function runtime(){", "const cssStyle=STYLE+extraStyle+(variant==='owner'?OWNER_REVIEW_STYLE:'');\nfunction runtime(){")
s=s.replace("CSS=${JSON_SAFE(STYLE+extraStyle)}", "CSS=${JSON_SAFE(cssStyle)}")
s=s.replace("ownerActive.toString()+'\\n'+ownerRow.toString()", "ownerActive.toString()+'\\n'+ownerRow.toString()+'\\n'+ownerDisplay.toString()")
s=s.replace("<style>${STYLE}${extraStyle}</style>","<style>${cssStyle}</style>")
s=s.replace("<p class=\"lede\">${ESC(FORM.intro)}</p>","<p class=\"lede\">${ESC(FORM.intro)}</p>${variant==='owner'?'<p class=\"review-label\">Review only. Use fictional answers until handling terms are confirmed.</p>':''}")
s=s.replace('<details class="note-agreement"><summary>Before you start</summary><p class="small">Agree what may be discussed and how answers will be kept. Recording, document collection, AI use and tool changes need separate permission.</p>', '<details class="note-agreement" ${variant===\'owner\'?\'open\':\'\'}><summary>Before you start</summary>${variant===\'owner\'?HANDLING_HTML:\'<p class="small">Agree what may be discussed and how answers will be kept. Recording, document collection, AI use and tool changes need separate permission.</p>\'}')
s=s.replace('<nav class="section-nav no-print"', '${variant===\'owner\'?\'<datalist id="known-tools"></datalist><p id="owner-guidance" role="status"></p>\':\'\'}<nav class="section-nav no-print"')
# Clear review notice accompanies permission rows and persists independently in correction copy.
s=s.replace("for(const section of [...(AGREEMENT.length?[{title:'Note handling',questions:AGREEMENT}]:[])", "if(FORM.kind==='ce-owner-discovery')rows.push('<section class=\"handling-review\">'+FORM.handlingHtml+'</section>');\n for(const section of [...(AGREEMENT.length?[{title:'Proposed permissions (Review only)',questions:AGREEMENT}]:[])")
s=s.replace("safe(record.answers[key]||(skipped?", "safe((FORM.kind==='ce-owner-discovery'?ownerDisplay(q,record.answers[key]):record.answers[key])||(skipped?")
start=s.index(" if(FORM.kind==='ce-owner-discovery'&&Object.keys(record.legacyAnswers||{}).length)")
end=s.index("\n if(FORM.kind==='ce-owner-discovery'){for",start)
s=s[:start]+''' if(FORM.kind==='ce-owner-discovery'&&record.legacyEntries?.length){rows.push('<section class="review-panel"><h2>Answers from your earlier form</h2><p class="small">Original wording and answers, kept for reference. Earlier permissions do not accept these draft terms or approve new work.</p>');for(const item of record.legacyEntries){rows.push(`<h3>${safe(item.title)} (v${safe(item.sourceVersion)}${item.id.includes('--')?', additional account '+safe(item.id.split('--')[1]):''})</h3><p class="original">${safe(item.value)}</p>`);}rows.push('</section>');}''' +s[end:]
s=s.replace("${safe(value)}</p>`);}rows.push('</section>');}}", "${safe(ownerDisplay(q,value))}</p>`);}rows.push('</section>');}}")
p.write_text(s)
