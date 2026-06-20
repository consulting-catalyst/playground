# Chapter 2. Claude Chat in Practice — Getting Work Done Through Conversation Alone

> This chapter is a guide to applying claude.ai (Claude Chat) directly to your work. No coding required. It covers how to converse efficiently, how to use BCG-only tools (Connectors and Skills), and how to level up your AI on a per-project basis.

## What's in this chapter

| Section | Core message |
| --- | --- |
| **🚀 1. Setup** | "Start in 5 minutes" — install the desktop app, or just SSO in with your BCG account |
| **💬 2. Talk smart** | "2–3x more on the same quota" — six habits to apply the moment you open a new chat |
| **🧰 3. Skills & Connectors** | "Plug straight into BCG-only tools" — internal people, documents, and M365 right from chat |
| **📋 4. Five real-world cases** | "These work right in chat" — finding people, issue trees, slides, Navi, M365 |
| **📂 5. Projects** | "A dedicated AI per project" — set it up once and stop re-explaining the context every time |
| **🔒 Cautions & security** | "Always verify AI output" — the client-confidentiality rule + 5 checks |
| **📚 Appendices A·B** | "The full Skill & Connector catalog" — 13 Skills + internal/M365/public Connectors |

## 1. Setup — getting started

**Install the desktop app (recommended)**

Install the app from [claude.ai/download](https://claude.ai/download). It supports both Mac and Windows. It won't get buried under browser tabs, and you can run it side by side with PowerPoint and Excel, which is handy for real work.

**Web version**

Just SSO in with your BCG email account at [claude.ai](https://claude.ai) and you're ready to go. The features are identical to the app.

---

## 2. Talk smart — from the moment you open a new chat

Log in to claude.ai, hit "New chat" in the top left, and you can get to work. But **how you use it** decides whether you get 2–3x more out of the same quota. Here are six habits you can apply the moment you open a new conversation.

### Use Opus 4.8 as your default model

You can pick the model at the bottom right of the chat input box. Released May 28, 2026, **Opus 4.8** is a major step up over its predecessor in reasoning, judgment, and the ability to carry out long tasks autonomously.

| Model | Strength | When to use |
|------|------|---------|
| **Opus 4.8** | Top-tier reasoning and judgment; runs long tasks autonomously | **The default for BCG work.** Strategy analysis, reports, complex reasoning |
| **Sonnet** | Fast, well-balanced performance | Research drafts, simple write-ups, emails — **work where speed comes first** |
| **Haiku** | Fastest and lightest | Simple summaries, classification, translation — **light tasks** |

**Use Opus 4.8 as your default, but switch to Sonnet for simple tasks** — that's the approach that fits real work.

> **When the latest model "feels like it got dumber"**
>
> That feeling can be right. The model itself (its weights) doesn't change after release, but on a handful of occasions, problems in the settings or infrastructure wrapped around the model **temporarily** lowered quality — and Anthropic acknowledged it in public postmortems (an infrastructure bug in August 2025; Claude Code config changes in March–April 2026). Anthropic stated it "does not intentionally degrade quality due to demand or server load"; the confirmed causes were bugs and config changes.
>
> So if a result doesn't seem up to par, first re-run the same task in a new chat, and compare the result against another model or the previous version. If it was a temporary issue, it'll return to normal soon.
>
> (Sources: Anthropic official postmortems, [September 2025](https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues), [April 2026](https://www.anthropic.com/engineering/april-23-postmortem))

### Keep an eye on your token usage

On BCG Enterprise, each person gets a **$3,000/month** token quota (as of May 2026). You can check your current usage under **⚙ Settings → Usage** at the bottom left.

Opus consumes more tokens than Sonnet, so check Usage regularly and adjust your model choice and conversation length accordingly. If you've burned through more than half your quota by mid-month, it's a good idea to move simple tasks to Sonnet.

### Effort — dial the depth of the response

Next to the model selector is the **Effort** setting. It controls how deeply Claude thinks.

| Effort | Description | When to use |
|--------|------|---------|
| **Low** | Fast response, answers straight from memory | Simple questions, translation |
| **Medium** | Moderate reasoning | Routine write-ups and summaries |
| **High** (default) | Solid reasoning, multi-angle review | **Most BCG work** |
| **Extra** | Deep exploration, complex analysis | Hard strategy analysis, multi-step tasks |
| **Max** | Maximum thinking power | Only for genuinely hard problems |

The default (High) is plenty for most cases. For C-level reporting or complex strategy design, try bumping it to Extra. Max burns a lot of time and tokens, so use it only when you truly need to.

### Adaptive Thinking — see the reasoning

At the bottom right of the chat input box you can toggle **Adaptive Thinking** on and off. Turn it on and Claude **shows you its reasoning** — forming and testing hypotheses before it answers.

- **On:** the reasoning is transparent. Great for verifying Claude's logical flow on complex analysis.
- **Off:** Claude still thinks internally. You just don't see the process.

For complex strategy analysis or C-level prep, leaving it on lets you check Claude's reasoning directly, which is useful.

### Start a new chat when the topic changes

If you go from research to slides to email all in one conversation, by the time you reach the email everything before it has piled up and consumes 2–3x the tokens. **When the topic or workstream changes, open a new conversation.**

When you carry a long conversation over to a new one, have Claude build a "handoff summary" for you. Type something like this:

```
This context window is getting too long and I want to continue the work in a new chat.
Write me a handoff prompt — one I can paste straight into a new chat so the context
carries over seamlessly — covering the goal, the decisions made so far,
the current status, and the next steps.
```

Copy that output and paste it as the first message of a new conversation, and you keep almost all of the context while saving a lot of tokens. claude.ai will warn you and suggest a new conversation when a chat gets too long or **when attached files exceed the limit** — but if you hand the context over yourself before that, you can keep one topic going much longer.

When the context is long, **handing it off as a file** is also convenient instead of pasting. Say "summarize the context so far as a handoff document (.md)" and Claude produces a clean handoff doc; upload that file to a new conversation and you pick up right where you left off. Just like handing over to a teammate you're already in sync with, the new session starts already knowing your context.

### Ask specifically, and all at once

```
❌ "Analyze this."
   → "Analyze what?" → re-ask → re-re-ask (3x the tokens)

✅ "Analyze the monthly revenue trend in this Excel file.
    Top 5 segments by share, change vs. prior month, three So What's.
    In table format, with sources cited."
   → result in one shot
```

Specify the format, length, audience, and So What from the start, and you cut the back-and-forth while raising quality.

---

## 3. Skills & Connectors — using BCG-only tools

### What's a Skill?

It's like handing the AI a **professional work manual.** Say the trigger phrase and it follows a pre-designed workflow to **automatically generate a deliverable (a file).**

There are two ways to use a Skill:

- The **+ button** at the bottom left of the chat input box → pick the Skill you want
- Or type **`/`** in the chat box to see the list of available Skills

BCG deploys these at the Organization level, so all 13 are **already enabled.** No extra setup. You can also see the full list under **Customize → Skills tab** on the left of the screen.

> Note: some Skills require a specific Connector to be connected. For example, `earnings-intel-deepdive` needs the CapIQ Connector, which general consultants don't have access to — so it's effectively hard to use.

> If you're curious: under the **Customize → Skills tab** you can open each Skill's markdown (.md) file. You can check, at the source, which Connectors it was built on and how its workflow was designed.

**Core Skills (2):**

| Skill | What it does | Trigger example |
|-------|--------|-----------|
| **deckster-slide-generator** | Auto-generates BCG-standard slides (PPTX) | "Make me some slides" |
| **hypothesis-builder** | Builds a MECE hypothesis tree | "Build me a hypothesis tree" |

> See **Appendix B** for the full list of Skills (13).

### What's a Connector?

It's a feature that gives the AI **access to data in an external system.** Connect it once, and whenever you ask a related question, the AI **pulls the data from that system on its own.**

**Difference from a Skill:**

| | Skill | Connector |
|---|-------|-----------|
| What it does | Pulls data and **produces a deliverable** | **Pulls** data |
| Result | "I've made this PPTX/report" | "Here's what exists" |

The first time, a Connector isn't enabled. There are two ways to connect it:

- The **+ button** at the bottom left of the chat input box → pick a Connector → in **Manage Connectors**, **Connect → BCG SSO login**
- Or go to **Customize** on the left → Connectors tab and connect the same way

You only do this once; after that it works automatically.

**Core Connectors (3):**

| Connector | What it does |
|-----------|--------|
| **Navi** | Searches the BCG knowledge base (past cases, best practices) |
| **Microsoft 365** | Outlook email, calendar, SharePoint, Teams |
| **CapIQ** | S&P Capital IQ financial data |

> See **Appendix A** for the full Connector list (9 BCG internal, 7 M365, 6 collaboration, 21 public data).

---

## 4. Five real-world cases

Each case uses a **different Connector/Skill.** We focused on showing "say this, get that."

---

### Case 1: "Find me an internal expert" — bcg-people-finder `Skill`

**Situation:** You urgently need a partner's EA contact, or you have to find an expert with a specific background. You can work through it step by step with `/bcg-people-finder`.

**Step 1 — find a contact:**

```
/bcg-people-finder Who is Partner Taehee Ahn's EA?
```

**Step 2 — search by criteria:**

```
/bcg-people-finder Find MDPs who came from Samsung Electronics.
List their name, office, and relevant background. And their EA's contact if available.
```

**Step 3 — compound-criteria search:**

```
/bcg-people-finder Find partner-level and above across six countries —
Singapore, Hong Kong, Japan, Korea, India, Indonesia — in the FI practice
with real case experience in digital assets / web3 / blockchain.
Search country by country across the digital-assets, blockchain, and crypto-payments
angles, dedupe, then organize into an Excel with columns for
name, level, office, email, and an experience summary.
```

| Before | After |
|--------|-------|
| Searching People Finder directly + writing the email: 20–30 min | 3–5 min |

---

### Case 2: "Frame the issue tree" — hypothesis-builder `Skill`

**Situation:** Early in a project, internal-thinking stage with no RFP yet. You need to build an issue tree for the core question and design the approach.

**Do this:**

```
/hypothesis-builder We're at the internal-thinking stage (no RFP yet).
I want to work through how a Korean securities firm should respond
to the shift to 24-hour trading.
KRX (Korea Exchange) is phasing it in, targeting 24-hour trading by end-2027,
and in the U.S., Nasdaq and the NYSE are on a similar timeline.
Frame the approach with an issue tree first, and fill in the Context with web research.
No slides yet.
```

**What happens behind the scenes:** the `hypothesis-builder` Skill activates. Its core principle is **"Retrieve First, Draft Second"** — find BCG internal materials first, then build hypotheses on top of them.

| Stage | What happens | What you do |
|------|----------------|------------|
| **Input check** | Organizes the sector, topic, and required sections and asks you to confirm | Confirm the options, then "go ahead" |
| **Retrieve** | Searches Navi for similar past projects/frameworks, researches market status on the web | Review the search results |
| **Output** | Generates a draft of Context (market status) + Perspectives (BCG-angle hypotheses) | Review and adjust direction |

Upload an RFP or client brief if you have one, and the result gets more accurate. Without one, you can proceed on web research as in the example above.

| Before | After |
|--------|-------|
| 2–3 hours | 15–30 min |

---

### Case 3: "Make me the slides" — deckster-slide-generator `Skill`

**Situation:** Prepping for a steering committee. You have the content, but 70% of your time goes into structuring it and building the slides.

**Do this:**

```
Make me a steering committee presentation.
Audience: client CEO + C-level
Time: 30 minutes
Goal: share the Phase 1 analysis results + align on the Phase 2 direction
Contents:
- Market overview summary (bar chart)
- Competitor comparison (table)
- Recommendation A (conservative) vs. B (aggressive)
- Execution roadmap (timeline)
```

**What happens behind the scenes:** the `deckster-slide-generator` Skill activates automatically and runs a 3-stage workflow.

| Stage | What happens | What you do |
|------|----------------|------------|
| **Plan** | Designs the storyline, picks layouts, writes action titles | Review, then "looks good, go ahead" |
| **Build** | Renders the slides (charts, tables, frameworks) | Wait (automatic) |
| **QA** | OOXML validation, visual review, fixes | Download the final PPTX |

Rules applied automatically: every title is an **action title** (a complete sentence carrying the So What), BCG brand colors, the font hierarchy (Title 24pt → Body 14pt).

| Before | After |
|--------|-------|
| 3–5 hours | 20–30 min |

---

### Case 4: "Do we have BCG internal materials?" — Navi `Connector`

**Situation:** New project kickoff. You want to check whether BCG has done a project in a similar industry/topic before.

**Do this:**

```
Find me BCG internal materials on Southeast Asia market-entry strategy.

Goal: I want to reference past BCG cases for a Korean consumer-goods company's
      Southeast Asia market-entry strategy project.
Criteria:
- Materials from the last 5 years
- Prioritize Asia-market projects (Southeast Asia, India)
- Centered on consumer goods / retail, including adjacent industries (F&B, beauty)
Output:
- A 2–3 line summary of the key insight for each material
- The frameworks / approaches applicable to our project
- Include links to the original materials
```

**What happens behind the scenes:** the `Navi` Connector automatically searches the BCG knowledge base, and the `internal-knowledge-first` Skill prioritizes internal materials over external search.

**Follow on with:** "Based on these materials, draft a market-research report" — and you build new analysis on top of BCG internal knowledge.

| Before | After |
|--------|-------|
| Searching Navi directly + reading + organizing: half a day | 10–20 min |

---

### Case 5: "Connect to M365 and find it" — Microsoft 365 `Connector`

**Situation:** Have the AI access your Outlook calendar, email, and SharePoint documents directly to search and organize. M365 auto-connects via Enterprise SSO, so **no separate authentication is needed.**

**Step 1 — find a meeting slot in the calendar:**

```
Can you find a slot between 2–6pm Korea time on Monday
when Partner Taehee Ahn and I can meet?
```

**Step 2 — find a past email in Outlook:**

```
Among the emails Partner Jiyeon Song sent me,
can you find the ones about demand space or demand generation?
```

**Step 3 — find a slide in SharePoint:**

```
Open every PPT in the XX Securities project folder on SharePoint, all the way into the body,
and find the slides covering Web3/blockchain business models for securities firms
(offerings, revenue models, and value-chain structure by customer segment).
Skip listing candidates; organize the filename, page number, and key content into a table.
```

**What happens behind the scenes:** the `M365` Connector accesses your Outlook calendar, email, and SharePoint directly to search.

| Before | After |
|--------|-------|
| 10–30 min (checking the calendar + searching email + browsing SharePoint) | 2–3 min |

---

### The cases at a glance

| # | Case | Core tool | Type | Before | After |
|---|--------|----------|------|--------|-------|
| 1 | Find an internal expert | bcg-people-finder | Skill | 20–30 min | 3–5 min |
| 2 | Issue tree + hypothesis design | hypothesis-builder | Skill | 2–3 hours | 15–30 min |
| 3 | Generate BCG-standard slides | deckster-slide-generator | Skill | 3–5 hours | 20–30 min |
| 4 | Search BCG internal materials | Navi | Connector | half a day | 10–20 min |
| 5 | Calendar · email · SharePoint | Microsoft 365 | Connector | 10–30 min | 2–3 min |

---

## 5. Projects — building a dedicated AI per project

The five cases above are already plenty useful. But as a project runs on, an inefficiency creeps in: **you re-explain the same background every single time.** Typing "the client is a top-3 domestic retailer, this project is an omnichannel strategy, the audience is the CEO…" into every conversation is a waste of time.

The **Projects** feature solves this. Create a dedicated AI for each project, and **set it up once to have it apply automatically to every conversation thereafter.**

You create one via **📁 Projects → + New Project** in the left sidebar, and there are two essentials: **Instructions** and **Files.**

---

### Instructions — setting the project guidelines

Click the **+ button (Edit instructions)** on the project screen and you can write guidelines that apply to every conversation in this project. Think of it as the onboarding doc you'd hand a new AC joining the case team.

**What good Instructions contain:**

```markdown
# [Project name] workspace

## Project background
- Client: [industry, size — exclude confidential info such as the company name]
- Project goal: [core goal in 1–2 lines]
- Timeline: [start–end]
- Current phase: [Phase 1 diagnostic / Phase 2 strategy design / ...]

## My role
- [Consultant / PM / MDP, etc.]
- Workstream I own: [specific area]
- Reporting to: [PM name, MDP name, etc.]

## Deliverable rules
- Slides: conclusion first (Pyramid Principle), So What explicit
- Reports: bullet-led, use tables
- Data: always cite sources, reconcile figures against the originals
- C-level reporting: 1-page executive summary, formal tone
- Working-team sharing: casual tone OK

## Key terms / abbreviations
- [definitions of terms used often in this project]

## Cautions
- Never enter client confidential information (company name, revenue, internal data) directly into the AI
- Cross-verify every figure and fact against the original
```

**Key points:**
- With **project background** in place, even just "research this industry's market" returns a context-aware result
- With **deliverable rules** in place, you stop repeating "use the Pyramid Principle, include the So What" every time
- With **term definitions** in place, the AI correctly understands abbreviations and project-specific jargon

---

### Files — building the project knowledge base

Click the **+ button (Add files)** on the project screen to upload files. Whatever you put here becomes a **knowledge base** the AI can reference across every conversation in this project.

**Which files are worth uploading?**

| File type | Why upload it | What the AI can then do |
|----------|---------|----------------------|
| **RFP (request for proposal)** | The client's wants in their own words | "Which RFP requirements haven't we addressed yet?" |
| **Proposal** | The scope/approach we committed to | "List the deliverables we promised in the proposal" |
| **Client materials** | IR reports, internal status materials, etc. (mind confidentiality) | "Draft a current-state diagnostic based on the client materials" |
| **Client meeting notes** | Feedback and decisions from meetings | "Pull together the issues that came up repeatedly across the last 3 meetings" |
| **Internal CTM notes** | Case Team Meeting discussions | "List the action items decided at this week's CTM" |
| **Internal LTM notes** | Leadership Team Meeting direction | "Revise the storyline to reflect the LTM feedback" |
| **Past similar-case slides** | A reference BCG deliverable format/structure | "Use this format as a reference to structure this report" |
| **Industry reports / benchmarks** | External research | "Pull the points from this report that apply to our client" |

**Example — with Files vs. without:**

| Situation | Without Files | With Files |
|------|-----------|-----------|
| "Frame the storyline" | A generic structure | A structure **fit to our project context,** based on the RFP + proposal |
| "Reflect the client feedback" | "Which feedback?" (re-asks) | Reads the meeting notes and reflects it **point by point** |
| "Prep this week's CTM" | Hands you an empty template | A **context-rich agenda** reflecting the last CTM notes + LTM direction |
| "Make a competitor comparison" | Generic web-search take | A comparison on **accurate data** from the uploaded industry report |

**Tips for using Files:**

- **Mind confidentiality:** don't upload originals containing client company names or specific revenue/profit figures. Anonymize them, or upload a version with those parts removed.
- **Only what's needed:** rather than a whole 100-page report, pulling out just the relevant sections is better for both AI performance and token efficiency.
- **Accumulation is the power:** as the project runs and meeting notes and CTM notes pile up, the AI's grasp of the context deepens. **Comprehensive questions** become possible, like "What did the client worry about repeatedly over the last 4 weeks?"

---

### The difference Instructions + Files make

Set Projects up well and a conversation like this becomes possible:

```
Me: Make the slides for next week's steering committee.

AI: (reading the project background and deliverable rules from Instructions)
    (referencing the RFP, the latest CTM notes, and the LTM feedback from Files)

    I've organized the Phase 1 diagnostic results and the Phase 2 direction.
    - Progress against the RFP's three core requirements
    - Built around Recommendation A, agreed at last week's CTM
    - Reflecting the "feasibility" angle the MDP emphasized at the LTM
    - Includes a slide pre-empting the cost concern the CEO raised last meeting

    Please review the storyline plan.
```

**Background explanation every time, 5–10 min → 0 min.** That's the power of Projects.

### One level further — connect a SharePoint folder instead of uploading

An uploaded file is **a snapshot from the moment you uploaded it.** If the original changes, you have to upload it again, and there's a limit on how many files you can attach directly to one conversation (20 at a time for a regular conversation), so you can get blocked partway through when there's a lot of material.

There's a more convenient way for this. **Instead of uploading files, write your team's shared SharePoint folder name into the Instructions.** With the M365 connector connected, Claude **opens that folder directly and reads the latest files** whenever it needs them mid-conversation. The originals stay in SharePoint and it pulls only the parts a question needs, so you can keep a conversation going much longer without worrying about capacity.

You don't even need to write much. **One uncommon folder name** is enough for Claude to find the folder in SharePoint. You don't need the Site ID or URL. This much in your Instructions is enough:

```
## Project materials (SharePoint)
Our team's shared materials live in the SharePoint folder "[our project's shared-folder name]".
Open it with the Microsoft 365 connector when you need it. The folder structure:
- 01. Working deck — slides in progress
- 02. Client materials — materials the client provided
- 03. BCG Credentials — past similar projects
- 05. Script - meeting notes — meeting recordings/notes

For any question that involves meeting discussions or decisions, check "05. Script - meeting notes" first,
and cite the filename(s) you used as the source. If you can't find it, don't guess — say so.
```

A single folder name is the minimum, and adding the **structure and a "for this kind of question, this folder" mapping** like above makes it find things more accurately.

| | File upload (Files) | SharePoint folder connection |
|---|---|---|
| Freshness | Fixed at upload time; re-upload when it changes | Reads the latest version on the spot each time |
| Capacity/count | Hits the file-count/size limit | Leaves originals in place, pulls only what's needed |
| Best for | A few core docs that rarely change | A shared folder that's updated often or is large |

> **Good to know**
> - **Connect the M365 connector first** (see Case 5). Turning it on as a recommended tool at the bottom of the project Instructions screen makes every conversation easier.
> - Claude reads **only the materials it can see in SharePoint.** It can't open folders outside your permissions.
> - The connector opens a folder **only when you ask.** Even if you say "always reference it," it doesn't read the whole thing every time — it looks when the question is relevant.
> - If the folder name is too common to find, just add the site name on one more line to narrow it down.

---

## Cautions & security

### The client-confidentiality rule

**Never do:**
- Enter client company names, specific revenue/profit figures, or internal strategy documents directly into the AI
- Upload data containing personal information (names, contacts, salaries, etc.)
- Use AI output directly in a client deliverable without verification

**You can:**
- Request research based on general industry/market information
- Demonstrate an analysis methodology with anonymized data
- Verify and build on an AI draft yourself

### Verifying AI output — 5 checks

| Item | How to verify |
|------|---------|
| **Figures/statistics** | Cross-check against the original source. AI can invent "plausible" numbers |
| **Sources/URLs** | Check that the URL the AI gives actually exists and contains the content |
| **Facts** | Verify proper nouns — company names, dates, events — separately |
| **Logical structure** | Build the habit of asking "are you sure about this?" one more time |
| **Recency** | AI training data has a time lag. Information from the last 1–2 weeks may not be reflected |

> The `bcg-cc-safeguards` Skill always runs in the background to automatically prevent client confidential information from leaking.

---

## Appendix A. Full Skill list (13)

BCG deploys these at the Organization level. All are already enabled, with no setup required.

| # | Skill | Category | Trigger example | Output |
|---|-------|---------|-----------|--------|
| 1 | **deckster-slide-generator** | Deliverable | "Make me some slides" | BCG-standard PPTX |
| 2 | **bcg-output-style** | Deliverable | Always on (background) | Auto-applies BCG tone/format |
| 3 | **earnings-intel-deepdive** | Research | "Analyze the earnings" | HTML earnings report |
| 4 | **company-intelligence** | Research | "Do a full analysis of [company]" | Company intelligence report |
| 5 | **executive-intel** | Research | "Pull a profile on [executive]" | Executive analysis |
| 6 | **internal-knowledge-first** | Research | Always on | Internal-materials-first search |
| 7 | **internal-insight-brief** | Research | "Brief me from internal materials" | Structured insight brief |
| 8 | **hypothesis-builder** | Strategy | "Build me a hypothesis tree" | MECE hypothesis tree |
| 9 | **value-prop** | Strategy | "Design a value proposition" | VP framework |
| 10 | **inbox-triage** | Productivity | "Sort my email" | Priority-based classification |
| 11 | **bcg-people-finder** | Productivity | "Find me a [field] expert" | Internal expert list |
| 12 | **bcg-upskilling-coach** | Productivity | "Teach me how to use Claude" | Step-by-step coaching |
| 13 | **bcg-cc-safeguards** | Security | Always on (background) | Confidential-info protection |

---

## Appendix B. Full Connector list

### BCG internal tools (8)

| Connector | Function | Consulting use |
|-----------|------|-----------|
| **Navi** | BCG knowledge-base search, document viewer, download | Past cases, best practices, benchmarks |
| **People & Experts Finder** | Internal expert search by expertise/region/skill | Staffing, expert advice, networking |
| **CapIQ** | S&P Capital IQ financial data | Financial statements, valuation, M&A, industry comps |
| **caseOS** | BCG case management system | Project lookup, case history |
| **BCG Marketplace** | Internal marketplace | Exploring internal tools/services |
| **Knowledge Search (Beta)** | Vantage-based knowledge search | Complements Navi (different index/algorithm) |
| **Transcript Library** | Interview/meeting transcripts | Searching past interviews, referencing meeting records |
| **Apollo** | Company/contact data (Apollo.io) | Decision-maker info at target companies |

### Microsoft 365 (7 functions — no auth needed)

| Function | Example use |
|------|---------|
| **Email search** | "Emails from [client] last week" |
| **Calendar search** | "What's on my calendar tomorrow" |
| **Meeting availability** | "A 1-hour slot when A and B are both free" |
| **SharePoint document search** | "Find the pptx files about 'strategy'" |
| **SharePoint folder search** | "Find the Project X folder" |
| **Teams message search** | "Search messages about 'deliverables'" |
| **Resource read** | View email bodies, file contents, meeting transcripts |

### Collaboration & productivity (6)

| Connector | Function | When to use |
|-----------|------|---------|
| **Notion** | Workspace search, page/DB create/edit (14 functions) | Notion-based project management |
| **BCG MS Teams** | BCG-only Teams integration | Team communication |
| **BCG Trello** | Trello board access | Kanban-based task management |
| **Figma** | Design file access | Digital product projects |
| **Zoom** | Meeting data integration | Transcript/summary access |
| **Atlassian Rovo** | Jira/Confluence search/lookup | Digital build / agile projects |

### Public data (21)

U.S. labor market (BLS, 7), U.S. economy/industry (US Census etc., 9), international data (World Bank, WITS, FAO, etc., 5). For projects in the relevant region/industry, the AI accesses and queries the data directly.
