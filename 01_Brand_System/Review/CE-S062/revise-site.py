# One-off CE-S062 revision record. Do not rerun against the finished site.
# Subsequent final corrections are in the maintained HTML/CSS and CHECKS.json.
from pathlib import Path
import base64, re

site = Path('01_Brand_System/Website_Mockup_v3')
mark = (site/'assets/clarity-engine-logomark.png').read_bytes()
# The supplied pixels stay intact. A light backing keeps the small browser icon
# visible on both light and dark browser chrome; the image ratio is unchanged.
(site/'assets/favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 40 40"><rect width="40" height="40" rx="5" fill="#fafbf8"/><image x="4.4765625" y="4" width="31.046875" height="32" href="data:image/png;base64,'+base64.b64encode(mark).decode()+'"/></svg>\n')

for p in site.rglob('*.html'):
    prefix = '../' if p.parent != site else './'
    s = p.read_text()
    s = s.replace('<span class="brand-mark" aria-hidden="true">c<span>e</span></span>', f'<img class="brand-mark" src="{prefix}assets/clarity-engine-logomark.png" width="1987" height="2048" alt="">')
    s = s.replace('<span>clarity engine', '<span>Clarity Engine')
    s = s.replace('<span class="mini-mark" aria-hidden="true">ce</span>', '<img class="mini-mark" src="assets/clarity-engine-logomark.png" width="1987" height="2048" alt="">')
    s = s.replace('V3.2 · Review concept', 'V3.3 · Review concept')
    s = s.replace('What does your business do, and where would help be useful?', 'What does your business do, and what would you like AI to do better?')
    p.write_text(s)

def revise(name, changes):
    p = site/name
    s = p.read_text()
    for old, new in changes:
        assert old in s or new in s, (name, old)
        s = s.replace(old, new)
    p.write_text(s)

revise('index.html', [
    ('AI set up around your business.<br>Help to use it well.', 'AI that knows your business.<br>Sounds like you. Works your way.'),
    ('For owners and teams of 1–30 people. We set up AI around your business, teach useful everyday tasks and help you keep improving.', 'We set up and optimise your AI around your knowledge, voice and ways of working. Connect the tools you use. Give your team an assistant briefed on your business.'),
    ('Talk business with Brad. No AI expertise needed.', 'For owners and teams of 1–30 people. Auckland & New Zealand.'),
    ('Same AI.<br>Different<br><span>potential.</span>', 'Your business.<br>Your voice.<br><span>Your AI.</span>'),
    ('Your know-how', 'Your knowledge'), ('Your AI</strong>', 'Your standards</strong>'), ('Your people</strong>', 'Your tools</strong>'),
    ('A stronger way to work.</div>', 'An assistant briefed for your business.</div>'),
    ('Built around your business.<br>Put to work by your people.', 'Set up for your business.<br>Refined as you grow.'),
    ('The value is in how you use it. We connect what your business knows with what AI can do, and give your team a clear way to put it to work.', 'Stop explaining your business from scratch. We build your offer, knowledge, tone and working rules into the setup, so your team has a shared starting point for better work.'),
    ('Already have a favourite? Let’s make it work harder. Starting fresh? We’ll help you choose a sensible place to begin.', 'Already using AI? Make it reflect your business. Starting fresh? We’ll recommend the right tool and set it up for the work you need.'),
    ('Your business setup, practical teaching and continued support. Start with useful work and a clear way to check it.', 'A tailored AI setup, agreed business connections and practical team training. Then ongoing refinement as your business changes.'),
    ('Business knowledge, clear instructions and reusable task briefs. Agreed with you before changes.', 'Build in your business knowledge, voice and rules. Set up agreed connections to the tools your team uses.'),
    ('A useful start.<br>Help to keep going.', 'Set up to fit.<br>Refined to keep pace.'),
    ('You know your business.<br>We help put that knowledge to work with AI.', 'You know your business.<br>We set up your AI to reflect it.'),
    ('That means a setup shaped around your offer, your voice and your ways of working. Practical training helps your team use it with confidence and know when to check.', 'Think of it as briefing a new team member: what you do, how you speak and how work gets done. We turn that brief into AI instructions, selected business knowledge and agreed connections, then train your people to use and check the results.'),
    ('We help you choose useful work for AI, set up the tool around your business and train your team to use and check it. Clarity Engine’s focus is business performance: better work, more consistent processes and informed decisions.', 'We set up and optimise AI to reflect your business: its knowledge, voice, standards and ways of working. We also set up agreed connections to your business tools, train your team and refine the setup as you use it.'),
    ('The next step may be clearer business context, better task briefs or practical training.', 'The next step may be business instructions, organised reference files, agreed tool connections or practical training.'),
])

connections = '''<section class="connections-section" id="connections"><div class="wrap"><div class="section-heading"><div><p class="eyebrow">CONNECTED TO YOUR WORK</p><h2>Your email. Your files.<br>Your everyday tools.</h2></div><p class="section-lead">Put the information your team already uses within reach. We set up agreed AI connections, so less time goes into finding files and repeating context.</p></div><div class="connection-platforms"><article><div class="platform-logo"><img src="assets/microsoft-365.png" alt="Microsoft 365" width="1871" height="308"></div><p>Outlook email and calendars, OneDrive, SharePoint and Teams.</p></article><article><div class="platform-logo"><img src="assets/google-workspace.svg" alt="Google Workspace" width="300" height="36"></div><p>Gmail, Google Calendar, Google Drive and your shared documents.</p></article><article><div class="platform-name">Xero & your other apps</div><p>Accounting, customer management and the other tools your business runs on.</p></article></div><div class="connection-outcomes"><div><h3>Prepare with context.</h3><p>Bring permitted emails, meeting details and files into a useful brief.</p></div><div><h3>Use what you know.</h3><p>Work from selected business documents and current reference information.</p></div><div><h3>Keep control.</h3><p>Agree what AI may read and what a person must approve before anything changes.</p></div></div><p class="connection-note">Connections are scoped and quoted for your chosen AI, apps, plans and permissions. We check what is supported before promising a connection. Sending, spending and changes to business records need your approval.</p><a class="underlink" href="services.html#connections">Explore business connections</a></div></section>'''
p = site/'index.html'
s = p.read_text()
if 'id="connections"' not in s:
    s = s.replace('<section class="section wrap worked-example"', connections+'\n<section class="section wrap worked-example"')
s = s.replace('<details><summary>Do you work outside Auckland?', '<details><summary>Can you connect our email, files and business apps?</summary><p>Yes. We scope connections for Microsoft 365, Google Workspace, Xero and other tools you use. What we can connect depends on your AI product, software plans and permissions. We agree access, cost and approval steps before setup.</p></details><details><summary>Do you work outside Auckland?')
p.write_text(s)

revise('services.html', [
    ('Your business.<br><span class="muted">A useful AI setup.</span>', 'Your business,<br><span class="muted">built into your AI.</span>'),
    ('For owners and teams of 1–30 people who want more consistent work from the AI they already use, or a sensible place to start.', 'AI set up to know your business, sound like you and follow your ways of working. Business knowledge, tool connections and team training, brought together in one agreed setup.'),
    ('Set up. Practise. Improve.', 'Know the business.<br>Connect the work. Equip the team.'),
    ('Your business setup</h3><p>Agreed business facts, writing examples, current references and clear rules about what information may be used. Account changes wait for the right person’s permission.', 'AI shaped around your business</h3><p>Your offer, customers, voice, standards and selected knowledge built into reusable AI instructions and reference material. Less re-explaining. A clearer starting point for your team.'),
    ('Useful work and teaching</h3><p>Selected tasks with reusable instructions. Practise with your team, compare results with the source and learn what to do when an answer is wrong.', 'Connections to your everyday tools</h3><p>Agreed connections to email, calendars, files and business apps. We check the supported route, permissions and costs, then configure and test the connections in scope.'),
    ('Support that keeps it useful</h3><p>Review real use, improve agreed work and update the personal guide. Agree the time allowance, contacts and support term in your quote.', 'Training and ongoing refinement</h3><p>Practise your selected tasks, learn what to check and keep the setup current. Ongoing support reviews real use, improves agreed work and updates your guide. Scope and cost are agreed in your quote.'),
    ('Your approved instructions, reference list and reusable task briefs.', 'Your business instructions, selected knowledge, reusable task briefs and agreed connection details.'),
    ('Extra providers, complex connections, automation and specialist work need their own scope and permission.', 'Your quote names the AI tools, connections, training and support included. Additional apps, custom connections, automation and specialist work are quoted separately.'),
])
p=site/'services.html';s=p.read_text()
service_connections=connections.replace('id="connections"','id="connections"').replace('Explore business connections','Talk about your tools').replace('href="services.html#connections"','href="contact.html"')
if 'id="connections"' not in s:
    s=s.replace('<section class="detail-inclusions">', service_connections+'<section class="detail-inclusions">',1)
assert s.count('id="connections"')==1
p.write_text(s)

revise('about.html', [
    ('The service brings together business setup, practical teaching and continued improvement.', 'We set up and optimise AI around your business knowledge, voice and working rules, connect agreed tools and train your team to use it.'),
    ('Let’s put that knowledge to work.', 'Your AI should know it too.'),
])
revise('pricing.html', [('Discovery, selected instructions and references, agreed tasks, practical teaching, checking and your three-part handover.', 'Business discovery, tailored AI instructions and knowledge, the connections named in your quote, team training, testing and your three-part handover.')])

for p in (site/'setups').glob('*.html'):
    s=p.read_text()
    s=s.replace('Your offer, audience, voice and selected information, with permission and source checks.', 'Your offer, audience, voice, standards and selected knowledge, built into reusable instructions and reference material.')
    s=s.replace('<div><h3>Practical team training</h3>', '<div><h3>Business tool connections</h3><p>We scope connections to your email, calendar, files and business apps. Exact support, access and cost are checked for your chosen products before setup. <a class="underlink" href="../services.html#connections">See the connection service</a>.</p></div><div><h3>Practical team training</h3>')
    p.write_text(s)

p=site/'style.css';s=p.read_text()
s=re.sub(r'\.brand-mark\{[^}]*\}', '.brand-mark{display:block;width:44px;height:auto;flex-shrink:0;object-fit:contain}', s)
s=re.sub(r'\.brand-mark span\{[^}]*\}', '', s)
s=re.sub(r'\.mini-mark\{[^}]*\}', '.mini-mark{display:block;width:32px;height:auto;flex-shrink:0}', s)
s+='''
/* Original Clarity Engine mark, matching the supplied document template. */
.footer .brand-mark{filter:invert(1)}
.connections-section{padding:88px 0;background:#fff;border-block:1px solid var(--line)}
.connection-platforms{display:grid;grid-template-columns:1fr 1fr 1fr;gap:44px;padding:8px 0 42px;border-bottom:1px solid var(--line)}
.platform-logo{height:72px;display:flex;align-items:center}
.platform-logo img{display:block;width:224px;height:auto;max-height:42px;object-fit:contain;object-position:left center}
.platform-name{height:72px;display:flex;align-items:center;font:700 1.5rem/1.2 var(--heading);letter-spacing:-.04em}
.connection-platforms p{font-size:.9375rem;max-width:320px}
.connection-outcomes{display:grid;grid-template-columns:1fr 1fr 1fr;gap:44px;padding-top:34px}
.connection-outcomes h3{font-size:1.3rem;margin-bottom:12px}
.connection-outcomes p{font-size:.9375rem;max-width:320px}
.connection-note{font-size:.8125rem;max-width:860px;color:var(--muted);margin:32px 0 20px}
@media(max-width:767px){.connections-section{padding:64px 0}.connection-platforms,.connection-outcomes{grid-template-columns:1fr;gap:24px}.connection-platforms{padding-bottom:28px}.platform-logo,.platform-name{height:64px}.connection-outcomes{padding-top:28px}}
'''
p.write_text(s)
print('Website logo and messaging revisions saved.')
