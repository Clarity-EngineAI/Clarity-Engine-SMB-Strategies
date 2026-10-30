# Protecting Clarity Engine's intellectual property (CE-S304-IPPLAN-20261027-d9e3)

27 October 2026. Status: REVIEW. Advice only. Nothing was changed, licensed or published.

**This is not legal advice.** It is a plain-English plan from an AI assistant. A New Zealand intellectual property lawyer must check the parts marked "Lawyer" before you rely on them.

## The short answer

1. Your work is already protected by copyright. You do not have to register anything.
2. The repo is private and has no licence file. That is a safe state for now.
3. Three cheap additions close most of the gap: a copyright notice, an "all rights reserved" file, and client terms about your materials.
4. The name "Clarity Engine" has not been checked for trade mark clashes. Do that before clients see it widely.
5. The safest way to deliver the form is the one where the code never leaves your control. Today that is your Mac. If clients need it later, run it online yourself rather than giving them copies.

## 1. What is protected automatically (NZ copyright)

Under the Copyright Act 1994, copyright starts the moment something is written. No form, fee or registration. It covers:

- The form code (Python and JavaScript). Software counts as a written work.
- The question sets and wording (for example `full-questions.json`).
- Instruction templates, guides, PDFs, website text and layout.
- Your logo and drawings, as artwork.

What copyright does **not** protect:

- Ideas, methods and approaches. Someone can copy your general way of doing discovery without copying your words.
- Short names and slogans.
- The look of a single plain question, such as "What is your business name?".

Two things to settle (Lawyer):

- **Who owns it.** Is the owner Brad personally, or a company? The GitHub owner is the organisation `Clarity-EngineAI`, but I found no record of which legal entity that is. Ownership must be clear before you licence or sell anything.
- **Work by others.** In NZ, a person who makes something for you usually owns it unless a written agreement says otherwise. This matters for any contractor, designer or freelancer. It also matters for AI-written material: the rules on who owns AI output are unsettled. Keep a note that Brad directed and approved the work.

Copyright in NZ lasts the author's life plus 50 years. For a business, the practical risk is copying, not expiry.

## 2. What the repo already does (checked 27 October 2026)

- It is private. Checked with GitHub: `visibility: PRIVATE`, owner `Clarity-EngineAI`, repo `Clarity-Engine-SMB-Strategies`.
- It has no licence file. I searched the tracked file list for LICENSE, LICENCE, NOTICE and COPYING outside the old recovery folder, and found none. The only licence text in the repo is a font licence inside `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S196-OUTPUTFIX-20261016-d2f7/ClarityEngineRecovery/resources/fonts/LICENSE`. It belongs to the font, not to you.
- The website footer already says "© 2026 Clarity Engine" (`01_Brand_System/Website_Mockup_v3/index.html:20`). It also says provider names and logos belong to their owners.
- The form folder has no copyright notice in its own README or code that I could find. I searched it for "copyright" and "all rights". The only matches were font licences and a rights note (`Background/RENDERING_AND_RIGHTS.md`).
- That rights note says logos and fonts of unclear origin were kept out of the saved code, and that no client answers or credentials were saved. Good practice. It also says the saved code cannot be fully rebuilt without those excluded images.
- `AGENTS.md` already says reusable material and client data are kept apart, and that secrets and client material are never committed.

What "no licence file" means: nobody else has permission to use the code. All rights stay with you by default. A private repo plus no licence is the safest starting point. The risk is not the missing file. The risk is sharing a copy with someone without terms.

Weak spots still open:

- Anyone with access to the private repo (including future helpers) can see everything. Keep the list of people with access short.
- GitHub copies and Mac backups also hold the code. Anything shared from them leaves your control.
- Not checked: who currently has access to the GitHub organisation, and whether any deployment or public page exists. Brad should look at the access list.

## 3. What to add (in this order, all low cost)

1. **Copyright notice.** One line at the top of the main files and the README: "Copyright 2026 [owner name]. All rights reserved." The owner name depends on the ownership question above (Lawyer).
2. **An "all rights reserved" licence file** (`LICENSE` at the repo root). It says the material is private, may not be copied, shared or reused, and that nothing is licensed. A lawyer can write a short, proper version. Do not use an open-source licence (MIT, Apache and similar). They give everyone permission to copy.
3. **Client terms that cover your materials.** One clear page or clause in the engagement agreement (Lawyer). It should say:
   - Clarity Engine owns the form, questions, templates, guides and methods.
   - The client gets a limited, personal right to use what they are given, for their own business only.
   - No copying, sharing, reselling or training other tools on it.
   - The client owns their own answers and business information. This is also what makes clients comfortable.
   - What happens when the work ends (return or delete copies).
4. **A confidentiality clause or short agreement** for anyone who sees the code or the question sets before they are public, such as helpers, testers or contractors.
5. **Marking on handed-over documents.** A short footer on guides, PDFs and instruction templates: "Copyright Clarity Engine. For [client name] use only."
6. **A keep list.** A short record of who has what and when. It makes any later dispute much simpler.

I have not added any of these. Each one needs your say-so, and items 2 and 3 need a lawyer.

## 4. The Clarity Engine name (trade marks)

What I know and do not know:

- A trade mark protects a name or logo used to sell goods or services, so others cannot trade under a confusingly similar name. Copyright does not do this.
- In NZ you can register through the Intellectual Property Office of NZ (IPONZ). Registration is not compulsory. Without it you can still rely on how you have used the name (the law on passing off and misleading trading), but that is harder and slower to prove.
- I have **not** searched the IPONZ register or the wider market for similar names. "Clarity" and "Engine" are both common words, so a clash or a "too descriptive" objection is possible. Do not assume the name is clear.

Questions for Brad and a trade mark lawyer (Lawyer):

1. Is "Clarity Engine" free to register for business consulting, training and software services?
2. Is the name or the logo the more valuable thing to register? They can be registered separately.
3. Which services should be covered (advice, training, software)?
4. Will you work or sell outside NZ? Registration is country by country.
5. Does the name clash with anyone, including businesses in Australia and the US?
6. Who should own the mark: Brad or the company?

Also: the AI company logos on the website belong to those companies. Keep the "no affiliation" line, and use their logos only as their brand rules allow.

## 5. How each delivery route exposes the code

- **A. Brad's Mac only (safest).** Only you can see the code. Clients see the questions and the outputs. Main risk: losing the Mac or a bad backup.
- **B. On the owner's own computer (highest exposure).** The client holds a full working copy, including the question file, templates and code. Main risk: they copy, reuse or pass it on. Contract is the only protection.
- **C. Hosted online by you (middle).** The code stays on your server. The pages and scripts the browser loads can be read, but the question logic and templates stay with you. Main risk: server security and client data.

Notes on each:

- **A.** Today the form runs only on the Mac. Nothing leaves. Clients can still see their finished outputs and the questions as they answer them. Anything you hand over (a PDF, a template) is a copy of that piece.
- **B.** The form is plain Python and JavaScript, and the questions sit in a readable file (`full-questions.json`). Anyone with the folder can read, copy or change all of it. You cannot make that copy-proof. Hiding or scrambling the code is not a real defence. You would rely on a signed licence, a confidentiality clause and trust. Avoid this route unless a lawyer has written the terms.
- **C.** The client only gets a link. The server code, the instruction templates and the saved answers stay on your side. This keeps the IP safest while letting clients use the form. But you become responsible for keeping client answers safe (NZ Privacy Act 2020), for logins, backups and breach handling. That needs its own security review before any client uses it. This plan has not assessed hosting.

**Recommendation:** keep the form on your Mac while it is being fixed. If clients need to use it later, choose route C and run it yourself. Do not ship copies to client computers (route B).

## 6. Where a lawyer is needed

1. Who owns the IP, and what the right owner name is for the notice and licence.
2. Written agreements with anyone who has contributed work.
3. The "all rights reserved" licence wording and the client terms.
4. A confidentiality agreement template.
5. The trade mark search, whether to register, and which classes.
6. Anything about AI-generated work and who owns it.
7. Privacy Act duties if you host client answers online.

Look for a NZ lawyer who works on IP and tech. A first meeting can be short if you bring this file. Ask for a fixed fee for items 3 and 4 together.

## 7. What is not checked

- Whether the copyright owner is a company or Brad personally.
- Who has access to the GitHub organisation.
- Any trade mark register or business-name search.
- Whether the AI company logos and the PDF fonts on the website can be used as they are.
- NZ law points are from general knowledge, not from a fresh read of the Act, and may have changed.
- Nothing here was tested on the form code. I did not open or touch the form folder.

## Recommended next step

Book one short meeting with an NZ IP lawyer. Take this file. Ask for three things: confirm who owns the work, draft the "all rights reserved" file and client terms, and run a trade mark search for "Clarity Engine". Until then, keep the form on your Mac and share no copies of the code or question files.
