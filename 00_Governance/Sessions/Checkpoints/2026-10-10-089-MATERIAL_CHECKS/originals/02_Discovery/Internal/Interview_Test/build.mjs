import { readFile, writeFile, mkdir } from 'node:fs/promises';
import { newRecord, QUESTIONS, renderReview } from './core.mjs';
import { renderCapture } from './capture.mjs';

const destination = new URL('../../Client-facing/Interview_Test/', import.meta.url);
await mkdir(destination,{recursive:true});
const logo = 'data:image/png;base64,'+(await readFile(new URL('brand.png',destination))).toString('base64');
await writeFile(new URL('START_HERE.html', destination), await renderCapture(undefined,logo));
const record = newRecord(); record.business = 'Kauri Workshop · Fictional example'; record.route = 'example';
const answers = ['We service and repair garden equipment in Auckland.', 'Not yet. One staff member has tried ChatGPT at home.', 'The owner and our office administrator.', 'Outlook and a job spreadsheet. We need to confirm whether shared files are in Google Drive or OneDrive.', '', 'Replying to the same questions about servicing and collecting equipment.'];
QUESTIONS.forEach((q,i) => { record.answers[q.id] = { answer:answers[i], status:i===3?'needs_review':answers[i]?'answered':'missing', note:i===3?'The file tool is not confirmed.':'', evidence:[] }; });
await writeFile(new URL('EXAMPLE_CLIENT_REVIEW.html',destination),renderReview(record,logo));
console.log('Built: START_HERE.html and EXAMPLE_CLIENT_REVIEW.html');
