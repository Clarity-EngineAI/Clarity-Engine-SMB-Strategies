# Form delivery decision

27 October 2026 Pacific/Auckland. Decision ID: D-DELIVERY-303-f1a3. Status: APPROVED for the scope below.

## Brad's words

"can we get it working on my mac to start with, iron out all the bugs and then work towards considering lettign a client run it? I also need to protect the IP of the overall solution too."

Then, on the fix plan: "Yes, go. Fix B1 and B2 as planned, including the private Python setup in the project folder."

## What this means

- The discovery form runs on Brad's Mac only, from its place in this project folder.
- Owners answer through an owner view that Brad opens on his Mac, in person or on a screen-share call. They never use Brad's admin view.
- Fix all known bugs on Brad's Mac first.
- Letting a client run the form (on their own computer or online) is a later, separate decision. Not approved.
- IP protection is wanted. The plan is a separate Review file on branch `claude/magical-wu-ae9b18` (`00_Governance/Reviews/CE-S304-IPPLAN-20261027-d9e3/IP_PROTECTION_PLAN.md`). Not approved.

## Fix scope approved

- B1: the start page becomes Brad's guide: open the admin view, create an owner view, open its link for the owner.
- B2: a private Python inside the form folder (`.venv`, not backed up) with ReportLab, Pillow and pypdf, plus the Liberation Sans fonts it needs. Launchers use it first and say plainly when something is missing. The form may keep reading the S232 templates in this project.

## Still not approved

Release check result, account instruction text, client release, publication, client-run delivery.
