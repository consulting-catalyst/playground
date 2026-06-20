# Chapter 3. Claude Chat vs. Claude Code — Learning When to Use Which, Through Cases

> The point of this chapter: Claude Chat and Claude Code run on the same model, but **the range of what they can do is different.** The goal is to understand the strengths and limits of each precisely, and build the instinct to **pick the right one for the situation.**

## What's in this chapter

| Section | Core message |
| --- | --- |
| **💬 Part 1. Where Claude Chat shines** | "Instant answers, drafts, summaries, brainstorming" — the cases where Chat shines, and its limits |
| **🛠 Setup: getting Claude Code running** | "4 steps in 20 minutes" — VS Code → install Claude Code → log in |
| **⚡ Part 2. Where Claude Code goes beyond Chat** | "Real data and repeatable automation" — DART API financial analysis, dozens of Excel files → an analysis system |
| **🧭 Part 3. When to use what** | "A decision matrix" — the instinct to pick Chat or Code by the nature of the task |
| **📚 Appendix · sources** | The code Claude Code actually wrote + sources cited in the text |

## Why bother distinguishing the two

| | Claude Chat | Claude Code |
|------|----------|-----------|
| Form | Web/app chat window | VS Code / terminal |
| Good at | Instant answers, drafts, summaries, brainstorming | Manipulating files directly, calling external APIs, repeatable automation |
| Data access | What you attach + learned knowledge | Connects directly to real systems, APIs, DBs |
| Numerical accuracy | **Risk of estimation/hallucination** | **Pulled straight from the source** |
| Barrier to start | None (5 min) | Requires install (30 min) |

The point isn't **"Chat is better / Code is better" — the right answer differs by the nature of the task.** This chapter draws that boundary line through cases.

---

## Part 1. Where Claude Chat shines

### 1-1. Chat's strengths

- **Immediacy:** start a conversation right away, no install or setup
- **Thinking partner:** diverging on ideas, framing structure, pressure-testing perspectives
- **Multimodal:** paste in an image, screenshot, or PDF and analyze it on the spot
- **Fast iteration:** follow-ups like "shorter" or "change the tone" come freely

### 1-2. Case A — quick drafts & brainstorming *(TOC)*
> Email drafts, report structure, naming, diverging on strategic options. For turning the thoughts in your head into shape, fast.

### 1-3. Case B — document summary & translation *(TOC)*
> Paste in a long document/paper/meeting transcript to extract the gist, or translate in a way that fits the business context.

### 1-4. Case C — image/screenshot analysis *(TOC)*
> Pull information out of a whiteboard photo, a chart capture, or a handwritten note.

### 1-5. Chat's limits — where it hits a wall

- **No access to real data** you haven't attached (company DBs, external APIs)
- **"Plausibly invents" numbers** (hallucination) — especially risky when you ask for "exact figures"
- **Can't repeat** the same task (manual every time)
- **Work doesn't persist as files** (lost when the session ends)

→ Exactly where these limits begin is **Claude Code's territory.**

---

## Setup — getting Claude Code running

Claude Code also works on the web (claude.ai/code) and in the desktop app. But **it truly shines when used with VS Code.**

| | Web/app alone | VS Code + Claude Code |
|---|---|---|
| File access | Attach directly to the chat (manual every time) | **Reads and writes the whole folder automatically** |
| Work output | Exists only inside the chat | **Saved and edited as real files** |
| External connections | Limited | **Connects directly** to APIs, DBs, systems |
| Repeat work | From scratch every time | **Re-runs instantly** as a script |

The web/app is, in the end, a "smart chat window." Open VS Code and Claude can go all the way to **seeing, creating, and fixing your files directly, and pulling in external data.** This difference is what makes the difference between Chapter 2 (Chat) and Chapter 3 (Code).

Setup goes in the order **VS Code → install Claude Code → log in.** Total time is about 20–25 minutes.

> 📌 **The official BCG internal guide (reference it alongside this as you set up and use the tool):** the Amplify Impact team's **"Claude Code for Enterprise — User Guide"** is BCG's official reference document. It covers the install procedure, key use cases, the Responsible AI (RAI) policy, and the support channel for install issues. As you set up with this chapter, check that official document for company policy and security standards.
>
> 🔗 [Claude Code for Enterprise — User Guide (SharePoint)](https://bcgcloud.sharepoint.com/:p:/s/CTProductivityTeam/IQCmeWgxd4s_SYQ3OShsZHwOAXW0D4iN5VF8PQZSqcOhJlM?e=ammVqH) (BCG account login required)

> 💡 **What's VS Code?**
>
> **VS Code** (Visual Studio Code) is a free editor made by Microsoft. The name has "Code" in it, but it isn't a coding-only tool. Think of it as a "workspace" where you open a folder, view files, and talk with AI. Just as Word is a workspace for documents, VS Code is the space where AI reads and writes files.

### Step 1. Install VS Code (~5 min)

**Windows (Lenovo)**

1. Go to [code.visualstudio.com](https://code.visualstudio.com)
2. Click **"Download for Windows"**
3. Run the downloaded `VSCodeUserSetup-x64-*.exe`
4. Keep the defaults in the installer, **confirm "Add to PATH" is checked,** and finish the install

**Mac**

1. Go to [code.visualstudio.com](https://code.visualstudio.com)
2. Click **"Download for Mac"**
3. The `.zip` file unzips automatically
4. **Drag `Visual Studio Code.app` into the Applications folder**
5. If a security warning appears on first launch, click "Open"

### Step 2. Install Claude Code (~10 min)

There are two methods. **Try Method A first,** and if it doesn't work, go to Method B.

**Method A: terminal install (recommended)**

Launch VS Code and open a terminal (top menu **Terminal → New Terminal**).

Type the command below and press **Enter.** It installs without any separate Node.js or admin rights.

- **Windows** (PowerShell):

```powershell
irm https://claude.ai/install.ps1 | iex
```

- **Mac**:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Once installed, type `claude` in the terminal to run it.

> 💡 **Windows users:** to run Claude Code in the terminal you need **Git for Windows.** Without it, running `claude` may throw a `"Git is required for local sessions"` error. Install it from [git-scm.com/downloads/win](https://git-scm.com/downloads/win). (Mac usually ships with Git included.)

> 💡 **If `claude` gives "command not found" or a PATH warning**
>
> It installed, but the executable's location isn't registered on your PATH. First, **close and reopen the terminal (or VS Code).** If that doesn't fix it, on Windows (PowerShell) add it to PATH with the command below and restart VS Code. The executable installs to `%USERPROFILE%\.local\bin`.
>
> ```powershell
> $currentPath = [Environment]::GetEnvironmentVariable('PATH', 'User')
> [Environment]::SetEnvironmentVariable('PATH', "$currentPath;$env:USERPROFILE\.local\bin", 'User')
> ```

> **If you used to install via npm:** the old way, `npm install -g @anthropic-ai/claude-code`, still works. But that method alone requires installing **Node.js (LTS)** from [nodejs.org](https://nodejs.org), and on company PCs it sometimes fails due to permissions or an internal npm mirror — so we recommend the native install above first. (Don't use `sudo` when installing via npm.)

**Method B: VS Code extension install (if Method A doesn't work)**

If Method A doesn't work because of company policy or the like, install via the extension.

1. Click the **Extensions icon** in the left sidebar of VS Code (the four-squares shape), or use the shortcut:
   - Windows: `Ctrl + Shift + X`
   - Mac: `Cmd + Shift + X`
2. Type **"Claude Code"** in the search box
3. **"Claude Code for VS Code"** (by Anthropic) → click **Install**
4. When it finishes, a **Claude icon** appears in the left sidebar

> Method A is used via the `claude` command in the terminal; Method B is used by clicking the Claude icon in the left sidebar. Both are the same Claude Code.

### Step 3. Open a project folder (~3 min)

You need to open a space (folder) for Claude Code to work in. Claude reads, creates, and edits the files inside this folder. You can make a new folder, or open an existing one that already has files to analyze.

**Windows (Lenovo)**

1. From the VS Code top menu, click **File → Open Folder**
2. Go to your Desktop or Documents folder
3. Right-click → **New folder** → name it `my-workspace`
4. Select that folder and click **Select Folder**
5. At the "Do you trust the authors of this folder?" pop-up → click **"Yes, I trust the authors"**

**Mac**

1. From the VS Code top menu, click **File → Open Folder**
2. Go to your Documents folder
3. Bottom-left **New Folder** → name it `my-workspace` → **Create**
4. With that folder selected, click **Open**
5. At the "Do you trust the authors?" pop-up → click **"Yes, I trust the authors"**

> When the folder appears in the left sidebar (the explorer), you're ready.
>
> **💡 Opening an existing folder:** if you already have a folder with Excel/PDF files to analyze, there's no need to make a new one — just pick it in **File → Open Folder.** Claude can read and work on the files inside right away.

### Step 4. Log in & first conversation (~5 min)

**If you installed via Method A (terminal):**

1. Open a terminal from the VS Code top menu, **Terminal → New Terminal** (with the project folder open).
2. Type `claude` and press **Enter.** On first run you may get a theme choice (Dark / Light). Pick whichever you like.
3. When it asks how you want to log in, choose **log in with your subscription account** (`Claude account with subscription`).
4. **A browser window opens automatically.** If it doesn't, follow the terminal prompt and press the **`c` key** to copy the login link (URL), then paste it into your browser's address bar.
5. In the browser, **SSO in** with your BCG email (e.g., `xxx@bcg.com`) → click **Authorize.**
6. On authorizing, the browser shows an **authentication code.** (In the BCG environment, a code usually appears like this.)
7. Copy that code, paste it into the terminal at the `Paste code here if prompted` spot, and press **Enter** to finish logging in. (Depending on the environment, it sometimes returns to the terminal automatically with no code — in which case it's done, no extra input needed.)

> 💡 To check that login worked, type `/status` in the terminal. To log in again, `/login`; to log out, `/logout`.

**If you installed via Method B:**

1. Click the **Claude icon** in the left sidebar
2. Choose **"Claude.ai Subscription"**
3. When the browser opens, enter your BCG email (e.g., `xxx@bcg.com`)
4. Proceed through **SSO authentication** (enter your BCG account password)
5. Click "Allow" / "Authorize" and it returns to VS Code automatically

Once logged in, you can start talking right away. Try typing this as a test:

```
Hi — create a file called "hello.md" in this folder.
Write "My first file with AI" as the content.
```

When Claude asks to create the file, press **Accept.** When `hello.md` appears in the left file explorer, setup is complete.

> 💡 **If a Python install prompt appears?**
>
> On Windows, a Python install pop-up may appear mid-task. We're currently testing Python use on Windows via VS Code + Claude Code. A related guide is coming in a future update.

### If something goes wrong

| Symptom | Fix |
|------|------|
| Install script gets blocked (company policy) | Install via Method B (extension), or try the npm method after installing Node.js |
| `claude` gives "command not found" | Close and reopen the terminal, or restart VS Code → if still failing, add to PATH (Windows) as above and restart |
| Windows `"Git is required for local sessions"` | Confirm Git for Windows is installed. If it already is, add the user environment variable `CLAUDE_CODE_GIT_BASH_PATH` set to `C:\Users\<username>\AppData\Local\Programs\Git\bin\bash.exe` and restart the terminal/VS Code |
| npm-method install fails | Check Node.js is installed: see whether `node --version` prints (don't use `sudo`) |
| Doesn't return from browser to VS Code after login | Click the "Return to VS Code" link, or switch to VS Code manually |
| "Unauthorized" error | Log out of claude.ai → log back in → try again |
| Python install pop-up appears | Under testing — guide update coming |

---

## Part 2. Where Claude Code goes beyond Chat

### 2-0. Code's strengths

| Strength | Description |
|------|------|
| **Calls external APIs directly** | Pulls real data from DART, public data, internal APIs |
| **Manipulates the file system** | Reads/writes/organizes dozens of files |
| **Repeatable automation** | Re-runs a workflow you built once, every time |
| **Multi-step processing** | "Retrieve → transform → verify → save" in one reliable pass |
| **Accuracy** | Doesn't estimate numbers — pulls them **straight from the source** |

---

### 2-1. Case 1 — precise financial analysis via the DART Open API ★

> **Situation:** "Tell me how Hyundai BNG Steel's fees-and-commissions expense changed over the last 3 years, and why."
>
> A question like this is **risky to ask Chat.** Let's see why it's risky, and how Claude Code solves it, step by step.

#### ① Why Chat won't do

Throw the question above at Claude Chat as is, and a plausible answer comes back:

```
Me: Tell me the 3-year trend of Hyundai BNG Steel's fees-and-commissions expense.

Chat: Hyundai BNG Steel's fees-and-commissions expense rose steadily, from
      about KRW 18B in 2022 to about KRW 21B in 2023 and about KRW 24B in 2024.
      This reflects expanded operating activity on the back of revenue growth...
```

**The problem: these numbers are almost certainly wrong.**

- The odds that Claude's training data contains a specific company's specific-year SG&A sub-account, to the exact figure, are low.
- "Fees and commissions paid" (지급수수료) isn't a line on the face of the income statement — it's a sub-account in the **SG&A note,** which makes it even less likely.
- The model tends to **generate a statistically plausible number** rather than say "I don't know" (hallucination).
- With no source, it's **impossible to verify.**

In financial analysis, a wrong number isn't a simple error — it's **a critical risk that misleads the decision.**

#### ② The solution — DART Open API + Claude Code

**DART (the Data Analysis, Retrieval and Transfer system)** is Korea's electronic corporate-disclosure platform, run by the Financial Supervisory Service — roughly Korea's equivalent of the SEC's EDGAR in the U.S. It provides the raw financial-statement data through an **Open API.** Claude Code calls this API directly to pull **exact numbers from the original filing.**

> 💡 **Quick aside — what's an API? (no dev knowledge needed)**
>
> **Think of an API as a "self-service ordering counter for data."**
>
> Picture a restaurant kiosk. You order from the menu (the available items) in a set format, and the kitchen makes exactly that dish. The DART API is the same — request in a set format, like "Hyundai BNG Steel / fiscal year 2023 / annual report," and the DART server hands back **the original disclosure data, as is.**
>
> | | By hand | Via API |
> |---|---|---|
> | Method | Go to the DART site, click, search, copy | A program requests automatically in the exact format |
> | Speed | Minutes per company/year | Dozens of records in seconds |
> | Accuracy | Copy errors possible | The original, as is — no mistakes |
>
> **You'll never write the code yourself.** Say "go get me this data" and Claude Code writes and sends this "order form" on its own.

#### ③ Getting a DART Open API key (one time, ~5 min)

1. Go to [opendart.fss.or.kr](https://opendart.fss.or.kr)
2. Click the top menu **Apply for / manage API key → Apply for API key**
3. Enter your email, name, etc. and apply (free)
4. Receive a **40-character API key** at the email you registered
5. Store the key somewhere safe (don't write it into the code directly — use an environment variable)

> Usage limits: there's a per-minute call cap, but it's plenty for personal or team analysis.

#### ④ Now one prompt is all it takes

Here's the crux. The corp_code lookup, the year-by-year report search, parsing the note, sorting out units and consolidated vs. separate… **you don't have to direct any of this step by step.** Say what you want to know in **one sentence,** and Claude Code **handles the whole process behind the scenes.**

**🧑 The single prompt you throw:**

> "Using the DART Open API, find the SG&A line item 'fees and commissions paid' (지급수수료) in Hyundai BNG Steel's 2022–2024 annual reports, and lay out the year-by-year trend and growth rates in a table. Use the `DART_API_KEY` from `.env` for the auth key, pull the numbers from the original filings, and cite the source (the receipt number) alongside."

**🤖 What Claude Code does behind the scenes from that one sentence:**

| Step | If you did it by hand | Claude Code |
|------|---------------|-----------|
| ① Load the auth key | — | Auto, from `.env` |
| ② corp_code lookup | Search the DART site | Auto (`004560` → `00125743`) |
| ③ Annual-report receipt numbers by year | 3 manual searches | Auto |
| ④ Download & parse the original report | Open the report and eyeball it | Auto |
| ⑤ Extract fees-and-commissions from the SG&A note | Hunt for it by hand in the table | Auto |
| ⑥ Sort units / consolidated vs. separate / current vs. prior year | Easy to mix up | Auto-verified |
| ⑦ Compute growth rates, build the table | Manual in Excel | Auto |

> You **don't need to know** ①–⑦. Say precisely "what you want to know" in one sentence, and Claude Code handles the rest. (The actual code that ran this analysis is in the appendix at the very end — but **you don't need to open it.**)

**📊 The actual result Claude Code returned (extracted from the original DART filings):**

Hyundai BNG Steel, **fees and commissions paid** within SG&A (consolidated basis):

| Fiscal year | Fees and commissions paid | YoY | Source (receipt no.) |
|---|---|---|---|
| 2022 | about **KRW 8.85B** (8,851,908 thousand won) | — | 20230317000757 |
| 2023 | about **KRW 9.18B** (9,175,449 thousand won) | +3.6% | 20240318000828 |
| 2024 | about **KRW 7.39B** (7,388,776,543 won) | **−19.5%** | 20250321001499 |

> The separate (standalone) financial statements show the same pattern: KRW 8.48B in 2022 → KRW 8.81B in 2023 → KRW 6.99B in 2024.

**Interpretation — including "why it changed":**
- **Fact:** fees and commissions edged up through 2023 (+3.6%), then **dropped about 19.5% in 2024.** That's **completely different in both direction and magnitude** from Chat's answer ("rising every year, KRW 18B → 21B → 24B").
- Claude Code can pull not just the numbers but also **the qualitative narrative in the report's notes and "Business Overview,"** so it interprets **which fee category (advisory, outsourcing, import/export, etc.) shrank — with the evidence.**
- Chat, by contrast, offers only sourceless generalities, and gets even the direction of the numbers wrong.

#### ⑤ Result — Chat vs. Code

Same question, completely different trustworthiness. **Even the direction of the numbers diverges:**

| Item | Claude Chat | Claude Code (DART API) |
|------|----------|---------------------|
| Number source | **Estimated** from training data | DART filing **original** |
| Accuracy | Hallucination possible (unverifiable) | 100% match with the filing |
| 2022 fees & commissions | "~KRW 18B" *(estimate)* | **KRW 8.85B** (filing original) |
| 2023 fees & commissions | "~KRW 21B" *(estimate)* | **KRW 9.18B** (filing original) |
| 2024 fees & commissions | "~KRW 24B" *(estimate)* | **KRW 7.39B** (filing original) |
| 3-year trend | Rising every year *(wrong)* | Up, then a **sharp 2024 drop** *(fact)* |
| Verifiability | None | Traceable via receipt number / filing link |
| Reuse | Manual every time | Re-run instantly as a script |

**Note this:** Chat confidently answered "up and to the right every year (18B → 21B → 24B)," but the actual filing shows a **19.5% drop in 2024.** The numbers aren't slightly off — **the direction of the trend is reversed.** Put an answer like that into a report unverified and the whole analysis collapses.

> **The lesson of this case:** "analysis that needs exact numbers" isn't Chat's territory — it's Code's. Use Chat to form hypotheses and frame structure, and **pull the numbers with Code, straight from the source, and verify them.**

#### ⑥ Cautions

- Manage the auth key as an **environment variable** (`.env`); don't put it directly into the code or Git.
- Even the numbers the API returns — always confirm the **unit (won / thousand won / million won) and consolidated vs. separate (CFS/OFS).**
- For sub-accounts in the notes, like fees and commissions paid, the account name can be labeled differently by company and year, so **review the account-name matching logic.**

---

### 2-2. Case 2 — turning dozens of Excel files into one analysis system ★

> **Situation:** A top-3 domestic convenience-store operator ran a **shelf-optimization PoC** across 54 pilot stores. The program pulls slow-moving inventory onto a separate shelf to discount it, and puts fast-selling products in the freed-up space. The PoC is over, and you need to answer three core questions.
>
> 1. **Did it work?** (did revenue actually rise, vs. the same period last year)
> 2. **What's the success pattern?** (the difference between stores that did well and those that didn't)
> 3. **Which product changes drove the result?** (SKU swaps, shelf rearrangement)

#### ① This is what the data looks like

The data the client gave you is **dozens of Excel files scattered across a folder.**

| File type | Count | Content |
|----------|------|------|
| Monthly product sales | 10 | Jan–Jun '24 + Jan–Jun '25, sales units/amount by store × product |
| Store KPIs | 1 | Daily sales, YoY%, SKU turnover rate, slow-moving-inventory ratio for 54 stores |
| Planogram (POG) | 1 | March close vs. May close — which product on which shelf |
| Operating days | 1 | Operating days by store and period |
| ROI analysis | 1 | Sales impact vs. write-off budget |

A single monthly sales file alone has a complex structure. One sheet holds 54 stores × 3 sections (sales units, amount incl. VAT, amount excl. VAT) = **162 columns** in a single row, and the rows run to 13,000+ products (SKUs). Ten files like this. **The sales data alone is over 950,000 records.**

#### ② Why Chat won't do

| Limit | Description |
|------|------|
| **Exceeds the attachment limit** | A single Excel file is tens of MB. You can't paste 10 into Chat |
| **Can't grasp the structure** | Chat can't accurately read the section breaks and header positions of a 162-column Excel |
| **Can't join across files** | To see "the correlation between this store's SKU turnover rate and its revenue growth," you have to join data across several files. Chat looks at one file at a time |
| **Can't repeat the analysis** | Compare "top 10 vs. bottom 10 stores," change the criteria and look again, split by category and look once more… doing this manually in Chat every time takes days |

#### ③ Hand it to Claude Code and

One prompt does it:

```
This folder has the Excel files for the convenience-store PoC analysis.
It's monthly product sales, store KPIs, and planogram (POG) data for 54 pilot stores.

Read all of these Excel files and consolidate them into a single analytical database.
Then build me an analysis tool that can answer these three questions:

1. How did revenue change before vs. after the PoC (2024 vs. 2025)?
2. What's the difference between successful and unsuccessful stores? (SKU turnover rate, slow-moving-inventory ratio, etc.)
3. Which categories/products changed the most?
```

**What Claude Code does behind the scenes:**

| Step | If you did it by hand | Claude Code |
|------|---------------|-----------|
| ① Grasp the Excel structure | Open each file and check headers, sections, columns | Auto-discovery |
| ② Clean the data | Extract the needed parts from 162 columns, handle missing/outlier values | Auto |
| ③ Build the integrated DB | 10 files + KPIs + POG → one database | Auto (6 tables, 950,000+ records) |
| ④ Design the indexes | Optimize the structure for fast lookups by store/product/month | Auto |
| ⑤ Generate analysis tools | 12 analysis functions (impact validation, success patterns, product shifts, etc.) | Auto |

> All you have to do is **type the prompt in ③.** You don't need to understand ①–⑤ or read any code.

#### ④ Once the analysis system is built

Once the database and analysis tools exist, from then on you **just ask in natural language.**

```
Me: Compare the revenue change before vs. after the PoC (2024 vs. 2025).
    What's the average monthly revenue growth per store?

AI: (querying 950,000 sales records)

    For the 54 PoC stores, same-month 2024 vs. 2025:
    - Avg. monthly revenue per store: KRW OO → KRW OO (+X.X%)
    - Avg. growth of the top 10 stores: +XX%
    - Avg. growth of the bottom 10 stores: -X%
    [detailed monthly table]
```

```
Me: Compare the top 10 vs. bottom 10 stores by YoY growth.
    Is there a difference in SKU turnover rate or slow-moving-inventory ratio?

AI: (joining store KPIs with sales data)

    Top 10 stores:
    - Avg. SKU turnover rate: XX%
    - Avg. slow-moving-inventory ratio: X.X%
    Bottom 10 stores:
    - Avg. SKU turnover rate: X%
    - Avg. slow-moving-inventory ratio: XX%

    → Successful stores swapped SKUs aggressively and
      share a low slow-moving-inventory ratio.
```

```
Me: Show me revenue growth by category at the mid-category level.
    Which category grew the most after the PoC?

AI: (aggregating product master + monthly revenue by category)

    Top 5 by growth:
    1. OOO (+XX%)
    2. OOO (+XX%)
    ...
    Bottom 3 by decline:
    1. OOO (-XX%)
    ...
```

The point is that you can **look at the same data from many angles, repeatedly.** Changing the criteria, splitting the groups, slicing the periods — you do it with **a single line of question** rather than reopening Excel every time.

#### ⑤ Result — Chat vs. Code

| Item | Claude Chat | Claude Code |
|------|----------|-----------|
| Data handling | 1–2 files, manual attach | The whole folder, auto-consolidated |
| Analysis scale | Thousands of rows | **950,000+ records** |
| Cross-file joins | Not possible | Auto-join (store × product × month) |
| Repeat analysis | From scratch every time | Just change the question, instantly |
| Time | Tens of minutes per file × dozens of files | **30 min initial build, then seconds per analysis** |

> **The lesson of this case:** if "the data is scattered across many files, there's a lot of it, and you need repeated analysis," it's not Chat's territory — it's Code's. Claude Code figures out the Excel structure on its own and handles cleaning, consolidation, and analysis-tool generation in one pass. You just say "what you want to know."

---

## Part 3. When to use what — a decision guide

### Decision matrix

| Question | Recommendation |
|------|------|
| Need an answer/draft within 5 minutes? | **Chat** |
| Diverging on ideas / framing structure? | **Chat** |
| Analyzing an image/document on the spot? | **Chat** |
| **Are exact numbers the crux?** | **Code** |
| Need to connect to an external API/DB/system? | **Code** |
| Going to repeat the same task? | **Code** |
| Going to keep the result as a file and reuse it? | **Code** |
| Data too large for the attachment limit? | **Code** |

### Core principles

1. **Chat is "thinking," Code is "execution."** Hypotheses, structure, drafts in Chat; exact data, repetition, automation in Code.
2. **Numbers come from the source.** When you need "exact figures," don't lean on Chat's estimates — pull them with Code, straight from the API/original.
3. **Connect the two.** Frame the analysis design in Chat → pull and verify the data with Code → interpret and communicate back in Chat. The most powerful workflow is **the combination of the two.**

---

## Appendix: the code Claude Code wrote internally *(no need to read this at all)*

> ⚠️ The code below is what Claude Code **auto-generated and ran behind the scenes** in response to the **single prompt** in ④. **You don't need to read any of it.** Just take it as "ah, this is what ran on its own." All you actually do is type the prompt in ④.

```python
"""Hyundai BNG Steel — 3-year trend of the SG&A line 'fees and commissions paid' (지급수수료),
   extracted from the original DART filings.
   (Auto-generated and run by Claude Code. You never need to write this yourself.)"""
import re, io, zipfile, requests
import xml.etree.ElementTree as ET

# 1) Load the auth key (DART_API_KEY from .env)
API_KEY = next(l.split("=", 1)[1].strip()
               for l in open(".env") if l.startswith("DART_API_KEY"))
clean = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()

# 2) Ticker → corp_code lookup
def get_corp_code(stock_code):
    r = requests.get("https://opendart.fss.or.kr/api/corpCode.xml",
                     params={"crtfc_key": API_KEY})
    zf = zipfile.ZipFile(io.BytesIO(r.content))
    root = ET.fromstring(zf.read(zf.namelist()[0]))
    for c in root.iter("list"):
        if c.findtext("stock_code") == stock_code:
            return c.findtext("corp_code")          # 004560 → 00125743

# 3) Annual-report receipt numbers by year (prefer amended filings)
def get_report_nos(corp):
    r = requests.get("https://opendart.fss.or.kr/api/list.json",
        params={"crtfc_key": API_KEY, "corp_code": corp,
                "bgn_de": "20230101", "end_de": "20250601",
                "pblntf_ty": "A", "page_count": 100})
    nos = {}
    for it in r.json().get("list", []):
        if "사업보고서" in it["report_nm"]:          # "사업보고서" = annual business report
            yr = re.search(r"\((\d{4})", it["report_nm"]).group(1)
            nos.setdefault(yr, it["rcept_no"])
    return nos

# 4) Extract the SG&A 'fees and commissions paid' row from the report
def extract_fee(rcept_no):
    r = requests.get("https://opendart.fss.or.kr/api/document.xml",
                     params={"crtfc_key": API_KEY, "rcept_no": rcept_no})
    zf = zipfile.ZipFile(io.BytesIO(r.content))
    full = "".join(zf.read(n).decode("utf-8", "ignore") for n in zf.namelist())
    rows = []
    for m in re.finditer("지급수수료", full):         # "지급수수료" = fees and commissions paid
        pos = m.start()
        if "판매비와관리비" not in clean(full[max(0, pos-2500):pos]):  # "판매비와관리비" = SG&A; must sit under that note
            continue                                 # skip occurrences outside the SG&A note
        tr = clean(full[full.rfind("<TR", 0, pos): full.find("</TR>", pos)])
        nums = [int(x.replace(",", "")) for x in re.findall(r"[\d,]{4,}", tr)]
        if nums:
            rows.append(nums)                        # captures both consolidated & separate series
    return rows

# --- run ---
corp = get_corp_code("004560")
reports = get_report_nos(corp)
for year in ("2022", "2023", "2024"):
    print(year, extract_fee(reports[year]))
# Units (won / thousand won), consolidated vs. separate, and current vs. prior year
# are auto-verified by matching the 'prior-year value = previous year's current value'
# series, then laid out in a table.
```

---

## Sources

- [BCG official internal guide — Claude Code for Enterprise · User Guide (SharePoint, BCG account required)](https://bcgcloud.sharepoint.com/:p:/s/CTProductivityTeam/IQCmeWgxd4s_SYQ3OShsZHwOAXW0D4iN5VF8PQZSqcOhJlM?e=ammVqH)
- [OpenDART developer guide — single-company full financial statements](https://opendart.fss.or.kr/guide/detail.do?apiGrpCd=DS003&apiId=2019020)
- [OpenDART API key application](https://opendart.fss.or.kr/uss/umt/EgovMberInsertView.do)
- [OpenDART Open API introduction](https://opendart.fss.or.kr/intro/main.do)
