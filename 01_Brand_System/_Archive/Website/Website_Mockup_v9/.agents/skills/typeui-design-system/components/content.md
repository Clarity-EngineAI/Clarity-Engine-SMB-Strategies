# Clarity Engine supporting content

Retain every existing supporting page and download. The complete route and dependency map is in pages.md. Setup pages, pricing, about, contact, guides, the blog and resource sheets are part of the continuation starting point.

Shared content uses editorial sections, horizontal rules, restrained columns and larger article type. Native `details`/`summary` elements provide FAQ disclosure where present. Keep native keyboard behaviour and the existing open/closed content.

Contact form: labelled fields, required checks, privacy consent and local-only submission message. Its fieldset stays disabled until the script is attached. With JavaScript it checks values and shows that nothing was sent or saved. Do not connect it to email, logging or storage.

Guide request: provider selection updates the reading link. A valid `provider` query value preselects a supported guide. Email delivery remains unavailable. Submission tells the reader that the request, email and newsletter choice were not saved. Keep the existing five reading pages and PDF downloads accessible without email delivery. Do not add a mailing service.

Fields: minimum height 48 px, 4 px corners, 13 px 14 px padding, Chalk background, 1 px Slate border, label above and help line under the label. A problem gets a 2 px Deep red border and words that say what to do. Tick boxes are 24 px inside a row at least 44 px tall. Status feedback receives focus. Keep consent wording and optional newsletter choice. Test only with harmless local values.

Copy remains plain NZ English. Preserve necessary scope and human-review messages. Changing a visual example does not authorise a business claim, connection, price, commitment or working feature.

## Blog

The blog list (`blog/index.html`) is a set of plain rows: a short topic label, the title, one line and the reading time. New articles start from `blog/_article-template.html`: one H1, a centred reading column up to 760 px, H2 sections and the shared footer. No sample, draft or review labels on reader pages (AGENTS presentation rule).
