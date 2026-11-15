"""Prototype of the redesigned training plan (CE-TRAININGREDESIGN-20261115): the start page and lesson 1 only, for Brad's review.
Layout follows DESIGN_BRIEF.md in this folder. It reuses training.py's gates, data and brand styles, and swaps only training.render,
so training.py and its tests stay as they are until Brad approves. Run from the LOCALBUILD folder:
    .venv/bin/python revisions/CE-TRAININGREDESIGN-20261115/prototype.py"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))

import pack  # noqa: E402
import training  # noqa: E402
import training_lessons as lessons  # noqa: E402

_e = training._e

# Lesson 1 content in the new shape. Moves into training_lessons.py after approval.
PRIVACY = dict(
    title='How to use AI and meet the privacy rules in our AI policy',
    goal='After this lesson, you can get a useful draft from {ai} without putting anything private into it.',
    example_before='Write to Sarah Jones at 14 Kauri Road, 021 555 0147. She has not replied to our $2,400 quote. Ask her to get back to us.',
    example_after='Write a polite follow-up to a customer who has not replied to a quote from last week. Under 80 words.',
    example_note='The After prompt has no name, address, phone number or price. It still gets a useful draft. You read the draft and send it yourself.',
    ready=[('payment-reminder-email', 'Write a short, friendly payment reminder to a customer whose payment did not go through. Ask them to try again. Under 80 words.'),
           ('running-late-text', 'Write a short, friendly text to a customer saying I will be 30 minutes late today. Under 40 words.'),
           ('job-finished-thank-you', 'Write a short thank-you email to a customer after a finished job. Ask for a review. Under 60 words.')],
    blanks='Write a [kind of message] to the customer about [the job, in general words]. Under [number] words.',
    needs=['What you want written.', 'Who it is for, in general words, like "the customer".', 'How long it should be.'],
    come_back='Name three things your AI policy keeps out of the AI. What do you do when you are not sure?',
)
NEW_CHAT = 'Open a new chat in your work account.'
CHECK_LIST = 'Check it against the What stays out list.'


def _actions(rows):
    """Numbered actions, one each, with a tick box (reuses the existing .steps style)."""
    return training._do(rows).replace('<p class="label do">Do this</p>', '')


def _result(check, fix):
    return (f'<div class="result"><p><strong>Check:</strong> {check}</p>'
            f'<p><strong>Not right?</strong> {fix}</p></div>')


def _copybox(name, text):
    return (f'<div class="copy"><p class="cmd"><code>{_e(name)}</code></p>'
            f'<p class="prompt">{_e(text)}</p><button type="button" class="copybtn">Copy</button></div>')


def _step(number, title, body, open_=False):
    return (f'<details class="step"{" open" if open_ else ""}><summary><span class="no">Step {number} of 4</span> {_e(title)}</summary>'
            f'<div class="inner">{body}</div></details>')


def render_privacy(number, previous, record, inputs, ai):
    L = PRIVACY
    contact = inputs['policy']['contact'] or training.POLICY_FALLBACK_CONTACT
    named = '' if contact == training.POLICY_FALLBACK_CONTACT else ', the person named in your AI policy'
    html = [f'<p class="lessonno">Lesson {number}</p><p class="goal">{_e(L["goal"].replace("{ai}", ai))}</p>']
    recap = ('<p>This is your first lesson.</p>' if previous is None else
             f'<p><strong>Quick recap:</strong> {_e(previous["come_back"])}<br>Answer: {_e(previous["answer"])}</p>')
    html.append('<details class="before"><summary>Read this before you begin</summary><div class="inner">'
                '<p><strong>You need:</strong></p><ul><li>Your work account, signed in.</li><li>Your AI policy, open or printed.</li></ul>'
                + recap +
                '<p><strong>Done this before?</strong> Go straight to step 3.</p>'
                '<p><strong>Time:</strong> about 20 minutes, with a break between steps if you like.</p>'
                '</div></details>')
    html.append('<h3 class="sec">See a finished example</h3>'
                f'<div class="ex bad"><p class="tag">Before</p><p>“{_e(L["example_before"])}”</p></div>'
                f'<div class="ex good"><p class="tag">After</p><p>“{_e(L["example_after"])}”</p></div>'
                f'<p>{_e(L["example_note"])}</p>')
    items = training.policy_items(record, inputs['policy'])
    html.append('<h3 class="sec" id="stays-out">What stays out of the AI</h3><p class="sub">From your AI policy, section 3.</p><ul class="out">'
                + ''.join(f'<li>{_e(t if not mine or t.endswith((".", "!", "?")) else t + ".")}{" <em>(your business)</em>" if mine else ""}</li>' for t, mine in items)
                + f'</ul><p>{_e(training.CUSTOMER_LINE)}</p><p><strong>Not sure?</strong> Leave it out and ask {_e(contact)}{named}.</p>')
    html.append('<h3 class="sec">Do it, one step at a time</h3><p class="sub">Open the next step only when the one before worked.</p>')
    # A prompt is the new word: explained where it first appears.
    s1 = ('<p>A prompt is the message you send to the AI. Each one below has a name, so you can find it again.</p>'
          + ''.join(_copybox(n, t) for n, t in L['ready'])
          + _actions([NEW_CHAT, 'Copy one prompt from above.', 'Paste it into the chat.', 'Send it.'])
          + _result(f'{_e(ai)} writes a short draft. Your prompt has no name, address, phone number or money detail.',
                    'Start a new chat. Copy the prompt again exactly, then send it.'))
    s2 = (_actions([NEW_CHAT, 'Copy the prompt you used in step 1.', 'Change one or two words to fit a real job this week.', CHECK_LIST, 'Send it.'])
          + _result('Nothing from the list is in your prompt. The draft fits the job.',
                    'Swap the private detail for a plain word, like "the customer". Send it again.'))
    s3 = (_copybox('fill-in-the-blanks', L['blanks'])
          + _actions([NEW_CHAT, 'Copy the prompt above.', 'Replace each [blank] with your own words.', CHECK_LIST, 'Send it.'])
          + _result('Nothing from the list is in your prompt. The draft fits the job.',
                    'Swap the private detail for a plain word, like "the customer". Send it again.'))
    s4 = ('<div class="copy"><p class="cmd">Your prompt needs</p><ul>' + ''.join(f'<li>{_e(n)}</li>' for n in L['needs']) + '</ul></div>'
          + _actions([NEW_CHAT, 'Type a prompt for a real job this week.', 'Check it has the three things above.', CHECK_LIST, 'Send it.'])
          + _result('Nothing from the list is in your prompt. The draft fits the job.',
                    'Swap the private detail for a plain word, like "the customer". Send it again.'))
    html.append(_step(1, 'Send a ready prompt', s1, open_=True) + _step(2, 'Change it to fit a real job', s2)
                + _step(3, 'Fill in the blanks', s3) + _step(4, 'Write your own', s4))
    html.append('<details class="stuck"><summary>Stuck? What to do</summary><div class="inner"><ol class="plain">'
                '<li>Do the step again, with the What stays out list beside you.</li>'
                f'<li>Do a shorter check: {_e(lessons.SHORT["privacy"])}</li>'
                '<li>Still stuck? Tick Stuck below, write what happened, and bring it to your next check-in.</li></ol>'
                '<p>If a check fails twice, that counts as stuck too.</p></div></details>')
    key = 'privacy'
    html.append('<h3 class="sec">Finish the lesson</h3>'
                f'<p class="q"><strong>For your next check-in:</strong> {_e(L["come_back"])} Answer it without looking.</p>'
                '<fieldset class="field"><legend>Step you reached</legend><div class="picks">' + ''.join(f'<label class="pick"><input type="radio" name="{key}-step" data-f="{key}-step" value="{n}"> {n}</label>' for n in range(1, 5)) + '</div></fieldset>'
                f'<div class="field picks"><label class="pick"><input type="checkbox" data-f="{key}-done" value="yes"> Done</label>'
                f'<label class="pick"><input type="checkbox" data-f="{key}-stuck" value="yes"> Stuck</label></div>'
                f'<p class="field"><label for="{key}-box">What happened</label><textarea id="{key}-box" rows="3" data-f="{key}-box"></textarea></p>')
    return ''.join(html)


def render(code, record, card, svc, inputs, today, out_dir, no_card=()):
    name = pack._value(record, 'business.name') or 'Business name not recorded'
    shown, out = training.plan_for(record, card, svc, inputs, today)
    ai = card['provider'].split()[0]
    titles = [PRIVACY['title'] if l['key'] == 'privacy' else l['title'] for l in shown]
    wish = pack._value(record, training.OPEN)
    ready = set(lessons.SETUP) <= set(inputs['setup_checked'])
    start = (f'<p class="goal">This plan teaches you to use {_e(ai)} at work, one short lesson at a time.</p>'
             '<h3 class="sec">Your lessons</h3><ol class="plain">' + ''.join(f'<li>{_e(t)}</li>' for t in titles) + '</ol>'
             + (f'<p class="wish">You asked in your form: “{_e(str(wish).rstrip("."))}.” We will go over it at your first check-in.</p>' if wish else '')
             + '<h3 class="sec">How it works</h3><ol class="plain">'
             '<li>Do one lesson at a time, in order.</li>'
             '<li>Do each step in order. Move on when its check works.</li>'
             '<li>At the end, tick Done or Stuck and write what happened.</li></ol>'
             '<details class="before"><summary>Read this before you begin</summary><div class="inner">'
             '<p><strong>Your ticks and notes are kept for you.</strong> They stay in this web browser on this computer, even after you close it, ready for your check-in.</p>'
             '<p class="warn" id="nosave" hidden>This web browser is not saving what you write. Write it on paper instead, and bring it to your next check-in.</p>'
             '<p><strong>There is no deadline.</strong> Take a break between steps if you need one.</p>'
             '<p><strong>Done</strong> means the step worked once, today. <strong>Can do it alone</strong> means that at your next check-in you answer the lesson\'s question and do the task without the lesson in front of you. We record that with you.</p>'
             + ('<p>Clarity Engine setup has already done the settings these lessons need.</p>' if ready else '<p>Some settings are still being set up. Lessons that need them are listed at the end.</p>')
             + (f'<p><strong>Not in this plan:</strong> {_e(", ".join(no_card))}. Clarity Engine has no checked card for {"it" if len(no_card) == 1 else "them"} yet.</p>' if no_card else '')
             + '</div></details>')
    pages = [pack._page(code, [card], 'Start here', start)]
    first = shown[0] if shown else None
    if first and first['key'] == 'privacy':
        pages.append(pack._page(code, [card], PRIVACY['title'], render_privacy(1, None, record, inputs, ai)))
    pages.append(pack._page(code, [card], 'Prototype note', '<p>This prototype shows the start page and lesson 1 only. The other lessons get the same layout after Brad approves it.</p>'))
    style = pack.page_style(code, out_dir, training.EXTRA_STYLE + STYLE)
    doc = (f'<!doctype html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           f'<title>{_e(code)} AI training plan</title><style>{style}</style></head><body><main>{training._head(name)}{"".join(pages)}</main>'
           f'{training.SCRIPT.replace("CODE", code + "-" + card["card"])}{SCRIPT}</body></html>')
    return doc, [], shown, out


# Colours: only the brand tokens and the approved guide colours already in pack.STYLE (lilac #cec8f4, mint #c5e5cb, yellow #ffd64e).
STYLE = """
.goal{font-size:1.15rem;margin:.25rem 0 1.25rem}
.page h3.sec{display:block;font-size:1.35rem;margin:2.25rem 0 .5rem;padding:0;border:0}
.page h3.sec::before{content:none}
.sub{color:var(--slate);margin:0 0 .75rem}
details{border:1px solid var(--rule);margin:1rem 0}
details>summary{cursor:pointer;padding:.85rem 1rem;font-weight:600;list-style:none;display:flex;gap:.5rem;align-items:baseline}
details>summary::-webkit-details-marker{display:none}
details>summary::before{content:'+';font-weight:600;width:1rem;flex-shrink:0}
details[open]>summary::before{content:'\\2013'}
details>summary:focus-visible{outline:3px solid var(--ink);outline-offset:2px}
details.before>summary{background:#ffd64e}
details.step>summary{background:#c5e5cb}
details.stuck>summary{background:#ebe9ef}
details .inner{padding:.5rem 1rem 1rem}
.no{font-weight:400;white-space:nowrap}
.ex{border:1px solid var(--rule);padding:0;margin:.75rem 0}
.ex .tag{padding:.3rem .9rem}.ex p:not(.tag){padding:0 .9rem .5rem}
.ex.bad .tag{background:#ebe9ef}.ex.good .tag{background:#c5e5cb}
.steps li:has(input:checked) span{color:var(--ink)}
.ex .tag{font-weight:600;margin:0}.ex p{margin:.25rem 0}
ul.out{padding-left:1.5rem}ul.out li{margin:.3rem 0}
.copy{background:var(--white);border:1px solid var(--rule);border-left:4px solid #cec8f4;padding:.75rem 1rem;margin:.75rem 0}
.copy .cmd{margin:0 0 .35rem;font-weight:600}
.copy code{font:600 .95rem ui-monospace,Menlo,Consolas,monospace;background:#cec8f4;padding:.1rem .4rem}
.copy .prompt{margin:0 0 .5rem;user-select:all}
.copy ul{margin:.25rem 0 0;padding-left:1.25rem}
.copybtn{font:inherit;font-weight:600;padding:.35rem .9rem;border:2px solid var(--ink);background:var(--white);color:var(--ink);cursor:pointer;min-height:2.5rem}
.result{border-top:1px solid var(--rule);margin-top:1rem;padding-top:.5rem}
.result p{margin:.4rem 0}
ol.plain{padding-left:1.5rem}ol.plain li{margin:.4rem 0}
.wish{border-left:4px solid #cec8f4;padding:.25rem .75rem;margin:1.25rem 0}
.q{font-size:1.05rem}
.field{margin:.75rem 0}.field label[for]{display:block;font-weight:600;margin-bottom:.25rem}
.field textarea{width:100%;box-sizing:border-box;font:inherit}
.pick{display:inline-flex;align-items:center;gap:.35rem;min-height:2.75rem}
.picks{display:flex;flex-wrap:wrap;gap:0 .75rem}.picks .pick{margin-right:0}
fieldset.field{border:0;padding:0}fieldset.field legend{font-weight:600;padding:0}
@media print{.copybtn{display:none}details>summary::before{content:none}}
"""

# Copy buttons, and every closed section opens before printing so paper shows the whole lesson (NN/g warning, RESEARCH_NOTE section 6).
SCRIPT = """<script>
(function(){
document.querySelectorAll('.copybtn').forEach(function(b){b.addEventListener('click',function(){
var t=b.parentNode.querySelector('.prompt').textContent;
function done(){b.textContent='Copied';setTimeout(function(){b.textContent='Copy'},2000)}
if(navigator.clipboard){navigator.clipboard.writeText(t).then(done,function(){sel(b)})}else{sel(b)}})});
function sel(b){var r=document.createRange();r.selectNodeContents(b.parentNode.querySelector('.prompt'));var s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Selected: now copy'}
var shut=[];
window.addEventListener('beforeprint',function(){shut=[].filter.call(document.querySelectorAll('details:not([open])'),function(d){d.open=true;return true})});
window.addEventListener('afterprint',function(){shut.forEach(function(d){d.open=false})});
})();
</script>"""


if __name__ == '__main__':
    src = HERE.parent / 'CE-TRAININGPLAN-COPY-20261115/samples/CE-DEMO-01'
    dest = HERE / 'samples/CE-DEMO-01'
    dest.mkdir(parents=True, exist_ok=True)
    for f in ('record.json', 'training_inputs.json'):
        shutil.copy(src / f, dest / f)
    training.render = render
    for path, *_ in training.build(dest):
        print(path)
