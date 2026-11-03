# Clarity Engine TypeUI documentation check

21 October 2026, Pacific/Auckland. Review evidence for CE-S204-TYPEUI-20261021-b6f2. Official public pages opened; no TypeUI account, project, upload, settings, setup or generation tool invoked. Connected TypeUI tools were discovered, but they do not provide a documentation/import-validation tool and several setup tools may mutate a workspace. Public official documentation was the appropriate read-only source.

## Checked sources

- [Design systems](https://www.typeui.sh/docs/creative/design-systems): Markdown ZIP input, editable source, main SKILL.md, brand.md, colors.md and component files. Describes draft review followed by publishing and separately states latest saved state is used by project packages.
- [Getting started](https://www.typeui.sh/docs/overview/getting-started): confirms Markdown ZIP and the same file families. Its creation section says version 1 is published on creation.
- [Introduction](https://www.typeui.sh/docs): separates import, source review and publish in the broad workflow.

The official pages disagree about automatic version-1 publication at creation. Do not promise that importing is private/unpublished or that avoiding a Publish button prevents every workspace release. The operating guide requires checking the live import notice and separate permission before any upload or publication. No anonymous/public visibility claim is inferred from the word publish.

## Package decisions derived from these pages

Use a Markdown-only ZIP with SKILL.md directly at the archive root, brand.md and colors.md alongside it, and component guidance under components/. Internal links use relative paths. The extra pages.md, assets.md and checks.md are referenced by SKILL.md. They describe observed page structure, local file retention and verification.

Root placement, a single entry file, UTF-8 text and no wrapper folder are conservative packaging choices. The checked official pages do not provide a complete normative ZIP validator or a mandatory front-matter schema, filename case policy, maximum file count, nesting depth or upload size. Do not invent limits. Front matter uses a descriptive name and description. The local checks verify text decoding, paths, links, archive integrity and exact source content; they do not prove live TypeUI acceptance.

The import ZIP supplies design instructions, not HTML hosting, artwork upload, a code migration or an automatic faithful rebuild. Keep the complete website separate and make it available to the local coding tool. No theme or Minimal selection is needed for this continuation.

## Limits

No TypeUI live import, account-specific labels/plan check, publication check or MCP package round trip was run because those actions are outside this task's authority. The public llms.txt endpoint failed in the web reader; the two detailed official documentation pages above were accessible. UI wording and import behaviour must be checked immediately before an authorised upload.
