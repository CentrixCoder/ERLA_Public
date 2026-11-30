# ERLA — Engineering Research Library Agent

[![CI](https://github.com/CentrixCoder/ERLA_Public/actions/workflows/ci.yml/badge.svg)](https://github.com/CentrixCoder/ERLA_Public/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.0.7-blue)](https://github.com/CentrixCoder/ERLA_Public/releases/latest)
[![Status: production](https://img.shields.io/badge/status-production-brightgreen.svg)](#status)

**Find · Verify · Build.** ERLA is a Claude plugin that brings a growing team of specialized agents
to engineering research. Each agent focuses on a targeted field of engineering, and together they
find, verify and cite engineering data from your own document library and, for gaps, the web.

**[⬇ Download the latest ERLA plugin (erla-plugin.zip)](https://github.com/CentrixCoder/ERLA_Public/releases/latest/download/erla-plugin.zip)**

## What's new

Updated automatically at every release; older versions are listed under
[Releases](https://github.com/CentrixCoder/ERLA_Public/releases).

<!-- release-notes:start -->
### 1.0.7

- **Clearer quote checks:** a quote sent to `verify_packet` with its words in `value` instead of `text` is now
  reported as a malformed call, and the reply names the field to use, so the agent corrects it and the quote is
  actually checked. Such calls no longer count as failed verifications.
- **Answer checks are logged:** each chat answer the answer check looks at adds one line to the site's log (the
  outcome and counts only, never the answer's text), so how often answers reach you unverified can be measured.
- **Smaller logs:** the per-call tool log rolls over at 20 MB instead of growing without limit.
- **Upgrade:** quit and reopen the Claude app. No re-index is needed.

### 1.0.6

- **Correct a document's details:** a document indexed with a weak title, a wrong year or the wrong authority tier
  can be corrected in the site file `config/doc_overrides.yaml` (each entry keyed by the document's path in the
  library and given a reason). Re-indexing keeps the correction; `erla reclassify --overrides-only` applies the
  file to an existing index and changes no other document.
- **Command line outside the desktop app (Windows):** ERLA's runtime and `erla` commands now work from an ordinary
  terminal, not only from inside the Claude app. Installed runtimes are repaired on the next start.
- **Protocol upkeep:** the instructions name every tool and command, review triggers open when the library or
  runtime changes, and evaluation runs are compared only on the same question set.
- **Upgrade:** quit and reopen the Claude app. No re-index is needed.

### 1.0.5

- **Sentence citations:** each factual sentence of an answer carries `[S#]` tags for the sources that support it,
  and code checks that every number and named term in the sentence (alloy, temper, standard, direction, basis,
  property symbol) is printed in those sources. A sentence with a swapped term is sent back.
- **Self-consistency:** an answer whose summary disagrees with its values table, whose table gives two values for
  the same conditions without naming the conflict, or that reports one property's value as another's is sent back.
- **Not checked by code:** a sentence that reverses or negates its source's own words.
- **Upgrade:** quit and reopen the Claude app. No re-index is needed.

<!-- release-notes:end -->

## What ERLA does

- **Searches your engineering library.** ERLA indexes the PDFs, Office files and text in the folders
  you choose: handbooks, standards, test and analysis reports, prior FEA runs.
- **Answers with traceable Result Packets.** Every value comes with its source, page locator,
  authority tier and confidence, so you can check it against the original.
- **Built for specialists.** ERLA is a lead agent that plans the research, checks every value and
  issues the answer. In the full ERLA it hands field-specific work to specialist agents (damage
  tolerance and joints first, with more fields being added) and verifies what they return. This free
  version is the lead agent on its own; see [Free version](#free-version).
- **Keeps your library safe.** ERLA only reads your library folders. It never changes, moves or
  deletes anything in them. Documents marked ITAR, EAR, CUI or proprietary stay local and are never
  used in web searches.

## What you need

| Requirement | Notes |
|---|---|
| Claude | The Claude desktop app, claude.ai, or Claude Code, on a plan that supports plugins. |
| [uv](https://docs.astral.sh/uv/) | Starts ERLA and downloads **Python 3.11+** for it if you don't have Python. |
| Windows, macOS or Linux | |
| An engineering library | One or more folders of PDF, Word, Excel, PowerPoint or text files. |
| Optional | [Tesseract](https://github.com/tesseract-ocr/tesseract) for OCR of scanned PDFs; Microsoft Office on Windows for legacy `.doc` / `.ppt` files. |

## Install

### 1. Install uv (once per computer)

| System | Command |
|---|---|
| Windows (PowerShell) | `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 \| iex"` |
| macOS / Linux | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |

Then fully quit and reopen the Claude app so it finds uv.

### 2. Install ERLA

Pick **one** of these per computer. Two copies of ERLA on the same computer shadow each other.

**Claude app (desktop app or claude.ai)**
1. Download [erla-plugin.zip](https://github.com/CentrixCoder/ERLA_Public/releases/latest/download/erla-plugin.zip).
2. In the Claude app: **Plugins → + Add → Upload**, choose the zip, then **Upload**.
3. On first start ERLA installs its own Python runtime in the background (a few minutes). Ask Claude
   to "check ERLA setup status"; when it reports the runtime installed, turn the ERLA plugin off and
   on (Settings → Plugins).

**Claude Code** (terminal, or the Code tab of the desktop app)
```
/plugin marketplace add CentrixCoder/ERLA_Public
/plugin install erla@erla-tools
```
Then run:
```
/erla:setup
```
Setup installs ERLA's Python runtime (a few minutes the first time). When it asks, turn the ERLA
plugin off and on (desktop app: Settings → Plugins) or run `/mcp` (terminal).

### 3. Choose your library folders

The first time ERLA starts, a folder picker opens (it may be behind other windows). Choose your
library folder; you can add more later by asking "add a library folder", or remove one with
"remove the library folder D:\Old". ERLA reports the folder size and asks before the first index.
A large library can take hours to index, and you can search while it runs.

ERLA keeps its index, settings and logs in your user profile, never inside your library.

## Using ERLA

| Command | What it does |
|---|---|
| `/erla` | Control panel (Claude Code): index status, search, library folders, settings, sources cited this session |
| `/erla:find <question>` | Engineering lookup with cited sources, e.g. `/erla:find 7075-T6 plate Ftu B-basis \| short` |
| `/erla:files <topic>` | Lists the library files related to a topic |
| `/erla:index` | Shows the index state and starts a refresh |
| `/erla:setup` | Installs or repairs ERLA's runtime and library folders |
| `/erla:protocol-review` | Reviews ERLA's protocols |

You can also just ask in plain language, for example "find the Kt for a shoulder fillet, r/d 0.1".

## Free version

This repository publishes the free core of ERLA: the lead agent with its full library search,
verification, guardrails and Result Packets. The specialist agents (damage tolerance, joints and
those still to come) and their calculation tools are not included. When a question falls in a
specialist's field, the free version answers it as the lead agent and says in the Result Packet
that no specialist reviewed it.

## Updating

- **Claude Code:** `/plugin marketplace update erla-tools`, then restart Claude Code or run `/mcp`.
- **Claude app:** download [erla-plugin.zip](https://github.com/CentrixCoder/ERLA_Public/releases/latest/download/erla-plugin.zip)
  again and upload it over the old version.

The download link above always points to the newest release.

<!-- public:begin authority-tiers -->
## Authority tiers (T1 to T6)

Every document in the library and every web page ERLA reads gets an **authority tier**, T1 to T6.
The tier says how much weight a source carries as engineering evidence. T1 is the strongest and T6
the weakest. It is not a judgement of whether a particular value is right: a T1 standard can contain
a misprint, which is why every value is still opened on its page and checked by `verify_packet`.
The definitions are in `rules_and_guidelines.md` §1.

| Tier | Source class | Examples | What ERLA does with it |
|---|---|---|---|
| **T1** | Governing standards, specifications and design-basis data | MMPDS / MIL-HDBK-5, ASTM, SAE AMS, MIL-STD, ISO, EN/Eurocode, ASME BPVC, AWS D1.x, NASA-STD, company design manuals | Design values; confidence can be HIGH |
| **T2** | Authoritative references | Peterson's, Roark's, Shigley, Bruhn, Niu, ASM Handbooks, ESDU, NASA TM/TR/CR, NIST, peer-reviewed journals, solver theory manuals | Design values and methods; confidence can be HIGH |
| **T3** | Validated internal work | Signed analysis and test reports, correlated FEA runs, approved memos | Design values, at most MEDIUM–HIGH confidence; analysis and test documents are never ranked above T3 |
| **T4** | Manufacturer and vendor data | OEM datasheets, catalogue data, application notes | Supporting data, at most MEDIUM; not a design value on its own |
| **T5** | Informal sources | Conference slides, theses, preprints, internal drafts, uncorrelated FEA runs, solver input/output and calculation files | LOW–MEDIUM; reported as a lead or for comparison, not as a design value |
| **T6** | Unvetted web | Forums, blogs, Q&A sites, Wikipedia | A lead only: ERLA follows it to the primary source and cites that, never the T6 page |

How the tiers are used:
- **Ranking:** results are ordered by tier first, then relevance, then date (R1.1).
- **Design values come from T1–T3 only** (R1.3). When only T4–T6 sources exist, the Result Packet
  says so.
- **Confidence follows the tier:** HIGH needs T1–T2 with matching conditions; T3–T4 give MEDIUM;
  T5–T6 give LOW. OCR, chart reading, unit conversion or an unknown revision lowers it one step
  (rules §2).
- **Filtering:** `tier 1,2` in `/erla:find` and `/erla:files`, `--tier T1,T2` on the CLI, or
  `tiers` on the MCP tools.

How a tier is assigned:
- **Library documents** (rules in `source_authority.yaml`):
  1. Start from the folder's tier hint, a known publisher, or the document type: standard T1;
     handbook, textbook or paper T2; test or analysis report T3; datasheet T4; slides, solver files
     and calculations T5.
  2. Raise to T2 when the path or title matches an authoritative reference, and to T1 when a
     standard or handbook matches a standard-ID pattern.
  3. Cap analysis and test documents at T3 and solver and calculation files at T5 (T3 when they sit
     under a signed-report path). Caps always win.
- **Web pages** (`source_tier`, `erla tier <url>`): domains listed in `source_authority.yaml` take
  their listed tier; other `.gov`, `.mil` and `.edu` sites are T2; anything else is T5.
- A site can override the rules with its own copy of `source_authority.yaml` in `<site>/config/`.
  After changing the rules, run `erla reclassify --dry-run` to see the changes, then `erla reclassify`.

The tier is separate from the restricted-document flag (ITAR, EAR, CUI, proprietary). A T1 document
can also be flagged local-only.
<!-- public:end authority-tiers -->

<!-- public:begin kpi-dashboard -->
### Open your KPI dashboard from the control panel

The control panel can keep a link to your own KPI dashboard (for example a claude.ai artifact) and open
it in your browser. The card is off until you turn it on.

1. Type `/erla` to open the control panel.
2. In the **Settings** card, turn on **Show the KPI dashboard card**.
3. In the new **KPI dashboard** card, press **Find my dashboard**. ERLA lists your claude.ai artifacts
   and, when exactly one is named like a dashboard ("KPI" or "dashboard" in its title), saves its link
   on its own. Otherwise the card lists your artifacts: press the one you want. You do this once: the
   link is saved with your panel settings.
4. Press **Open KPI dashboard ↗**. The dashboard opens in your browser.

If the lookup can't run (for example, Claude asks permission to list your artifacts and you decline),
paste the dashboard's `https://` address into the field on the card instead and press **save**. You get
the address by opening the dashboard in your browser and copying it from the address bar. Only
`https://` addresses are accepted.

Next time, `/erla`, then **Open KPI dashboard ↗**. On the same card, **Copy link** copies the address,
**Change link** lets you find or paste a new one, and **Hide** removes the card but keeps the link. No dashboard
address ships with ERLA: each person's link is their own. Like the rest of the panel, the card shows only
in a Claude Code session (desktop app **Code** tab or terminal), not in a claude.ai chat.
<!-- public:end kpi-dashboard -->

<!-- public:begin status -->
## Status

**Production (1.0.6).** ERLA is tested and released through automated gates. Its instructions tell the agent to check
every value it reports against its cited source with `verify_packet`, which re-opens the source and checks
the value in code. The server enforces this where it records a packet: `log_request` and `export_packet`
refuse a packet that reports values unless a passed `verify_packet` check from the same server session
covers them. In the Claude Code plugin, an answer shown in the chat is checked too when the turn ends: a
reported number that no passed check of the session covers sends the answer back once, to verify it or mark
it NOT VERIFIED, and you are warned about any value still unverified. The check cannot withdraw text
already shown, and the desktop extension has no such check. Web requests, including network commands run in
a shell and browser tools, pass a code gate that blocks restricted terms and fails closed. Each release runs
a shipped set of evaluation cases, adversarial ones included, and a search-quality check on a test library.
Handbook tables are indexed with their row and column labels, so table values verify in code (after the
first refresh under 1.0.0).

The latest production-readiness assessment, on 2026-11-30 against 1.0.6, rated both layers Production: the
software (tests, gates, packaging) and the AI (evaluations, code-enforced checks). It found no major defect.
1.0.7 fixes the findings that code could fix; the rest each have an owner. Known limits:

- A value in a table whose headings did not survive extraction is reported NOT VERIFIED, with the page and
  column to read.
- Some long analyses cost more than their targets.
- Two rules (following a link a document asks for, getting around a paywall) rest on the agent's judgment.
- 1.0.6 and 1.0.7 were tested on Windows only: the Linux CI run did not start.

Check a value against its cited source before you rely on it.
<!-- public:end status -->

## About this repository

This is the public release of ERLA. Each ERLA release is copied here automatically: `plugins/erla`
holds the plugin's files (used by the Claude Code install), and every
[release](https://github.com/CentrixCoder/ERLA_Public/releases) carries the same files as
`erla-plugin.zip`. Please report problems and ideas in [Issues](https://github.com/CentrixCoder/ERLA_Public/issues);
changes made directly to `plugins/erla` are overwritten by the next release.

## License and disclaimer

ERLA is released under the [MIT License](LICENSE).

ERLA is a research aid. It does not certify designs or replace engineering judgement. Check every
value against its cited source before you use it.
