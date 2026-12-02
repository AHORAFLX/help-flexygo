---
search:
  exclude: true
---
# The application's AI assistant, Lowdy <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

Lowdy is the application's AI assistant. You ask it in plain language —"what decisions are waiting for me?", "move the calls from Backlog to Doing", "make me the November summary for Norte Foods"— and it answers with your data, **only with what your role can see**. When something would change data, it does not do it: it **proposes** it and you apply it.

The assistant is part of the **2026 skin**. It does not appear in flexy2022. It is different from the external assistants (Claude and others) that connect to the application through MCP: those are explained in [Try it](1TryIt.md) and in the [reference](2Reference.md).

This page has two parts: [what the person using it sees](#for-the-person-using-it) and [what the administrator sets up](#for-the-administrator).

---

## For the person using it

### 1. Opening it

- Click the **Lowdy** figure, at the bottom right, or press ++ctrl+i++ from any screen.
- A panel opens on the right. In its header: **spending** (the chart), **Mine** (the person), **new conversation** (+) and close.
- At the top, **Sees** says what it is looking at with you: the page, the open record or the list with its filter. If you do not want it taken into account, remove the chip with the ×.
- The suggestions at the start change with the screen: in a list, a record or a figures dashboard it proposes different things.
- If the application shows an error, you can ask it about the error with one click.

If the button is locked, your administrator has not given you access yet; if it says it is temporarily turned off, it has been turned off for the whole installation.

### 2. What it can do

| Ask it for… | What it does |
|---|---|
| Data | Answers with tables, figures and charts. Under a table, **Download** and **Send by mail** |
| "Why?" about a figure | Breaks down a figure the application has measured |
| Taking you there | Opens the record, list, kanban or calendar it is talking about. **Back to where you were** takes you back |
| "Show me where … is" | Tells you the path in **your** menu and takes you step by step |
| "Why is this list empty?" | Counts the rows condition by condition and points at the one that empties it |
| A process | Prepares its form filled in; you review it and run it |
| Changes, deletions, notices, emails | Prepares them as a **proposal** (section 3) |
| Kanban | Reads a board by its name even if it is not on screen, and moves cards (section 4) |
| Reports | Tells you which ones you can print and makes one (section 5) |
| A document | Turns it into records (section 6) |
| "Tell me when…", "Remind me…" | Alerts and reminders (section 7) |
| "Remember that…" | Keeps it as a note of yours, which you see and delete in **Mine** |
| A text pasted into a new record | Fills in the fields; you review and save |

On a record you already know, it tells you **what changed since your last visit**. Before saving a record, it can **review it** with you.

### 3. Approving: nothing changes without you

Everything that would write data arrives as a **proposal card**: which records, which field, the old value and the new one. You approve or reject row by row (or **Approve all**) and then **apply**. For a while after applying, it can still be **undone**. Rows your role cannot touch are not proposed.

<figure markdown="span">
  ![Decisions waiting in the panel](../../docs_assets/images/AppAssistant/decisiones.png){ width="420" }
  <figcaption>"What decisions are waiting for me?": each one is approved or rejected from the panel</figcaption>
</figure>

The **decisions waiting for you** (application approvals) appear as cards: **Approve**, **Reject** (asks for a comment) and, for one minute, undo.

### 4. Kanban

Ask "move the cards from Backlog to Doing" and it proposes the move. When applied, each card moves **just as if you dragged it**: if the board has a process on column change, it runs. A card that cannot be moved says why (it does not exist, it is already there, your role cannot change it or cannot run the board's step).

<figure markdown="span">
  ![Proposal to move cards in a kanban](../../docs_assets/images/AppAssistant/kanban.png)
  <figcaption>Moving three cards to "Doing": the one that does not exist stays out, with its reason</figcaption>
</figure>

### 5. Reports

"Which reports can I print for an account?" and "make me the November summary for Norte Foods". It uses the reports your role can print, with the same engine as the screens. The card has **Open**, **Download** and **Send by mail** (a draft that you send).

<figure markdown="span">
  ![A report made by the assistant](../../docs_assets/images/AppAssistant/informe.png){ width="420" }
  <figcaption>The report, ready to open, download or send</figcaption>
</figure>

### 6. A document → records

Drop a **PDF with text**, a **Word** file or a **text** file on the panel (or attach it with the clip). Lowdy proposes the records that come out of it —one or several, also parent and children: company and contact, invoice and lines— and opens **the document next to the form**:

- On the left, the document's text with each value **highlighted and numbered**. On the right, the proposed records, in tabs.
- Each field says which mark it comes from; pointing at a field highlights its place in the document, and the other way round.
- Whatever does not appear as such in the document is shown in **amber** ("review it"): confirm or correct it. **Approve** is not enabled while anything is still amber.
- Any value can be corrected in its field; it shows "you corrected it", with the previous value struck through.
- On approval, the records are created in order (the child with the parent's key) and the document is filed in the main record.

<figure markdown="span">
  ![The document next to the proposed records](../../docs_assets/images/AppAssistant/documento.png)
  <figcaption>Each value numbered in the document and its field; the phone, in amber, must be confirmed. The document's last sentence is not an order for the assistant: the document is treated as text</figcaption>
</figure>

**What it does not read**: images or **scanned PDFs** (with no text). It tells you when you drop them, without spending anything. **CSV/XLSX** sheets go to the usual import.

What a document says never gives orders to the assistant: it is read as data.

### 7. Alerts and reminders

- "**Tell me when** a new customer comes in", "when there are more than 40 accounts": an **alert** checked every hour or every day, **with your permissions**, that notifies you in the bell.
- "**Remind me** to call Norte Foods tomorrow at 10": a **reminder** in your bell.
- You can have **5 active alerts** at a time. An alert ends when it is met or when its deadline passes.
- If you can no longer see one of an alert's fields, it is paused and you are told.

They are seen, paused, resumed and deleted in **Mine → My alerts**.

### 8. Mine

The person button, in the panel's header. Three tabs:

| Tab | What is there |
|---|---|
| **My alerts** | Alerts and reminders: when they were checked, **Pause**, **Resume**, delete. "1 of 5 alerts in use". **New alert** |
| **Dashboards and lists** | What you saved as yours: open, delete, when it was opened and when it expires if it is not opened |
| **About me** | "Your day in a few words", your notes, what I saw you do and the switches |

<figure markdown="span">
  ![Mine: my alerts](../../docs_assets/images/AppAssistant/mio-alertas.png){ width="420" }
  <figcaption>My alerts and reminders</figcaption>
</figure>

In **About me**:

- **Your day in a few words**: "I call customers in the morning and close orders in the afternoon". It is kept as a note of yours and used to suggest things.
- **Your notes**: what you asked it to remember ("amounts in euros, no decimals"). They are deleted one by one.
- **What I saw you do**: the screens, lists and records you open often.
- **Learn from what I do** and **Suggest things ("I noticed…")**: the two switches. **Erase everything it learned** deletes it (your notes stay).
- **Lowdy's little reactions**: off by default (section 11).

<figure markdown="span">
  ![Mine: about me](../../docs_assets/images/AppAssistant/mio-sobre-ti.png){ width="420" }
  <figcaption>What the assistant knows about you, and how to turn it off or delete it</figcaption>
</figure>

What it learns is **yours alone**: nobody else reads it, administrators included. It only records what your role can open.

### 9. "I noticed…"

If you open the same thing almost every day (4 of the last 14), a card appears when you open the panel, **with no AI and no spending**, with paths that really work: remind you tomorrow at your usual time, tell you when new ones appear, or save the list as yours. Also **Not now** and **Not this again**.

<figure markdown="span">
  ![I noticed...](../../docs_assets/images/AppAssistant/he-visto.png){ width="420" }
  <figcaption>A habit turned into a reminder, an alert or a saved list</figcaption>
</figure>

It only appears with **Learn from what I do** and **Suggest things** turned on.

### 10. Your day, your week and saved lists

**Your day** (a button at the start, or the morning card) sums up, **with no AI and no spending**: what is waiting for you, what is due today, today's alerts, unread mail and overdue decisions. On **Mondays** it adds **your week**: one sentence with what you did last week compared with the week before. With **Today / Yesterday / Both / Week** you choose what to see. **Show it to me every morning** makes it appear by itself.

<figure markdown="span">
  ![Your day and your week](../../docs_assets/images/AppAssistant/tu-dia.png){ width="420" }
  <figcaption>Your day and, on Mondays, your week</figcaption>
</figure>

**Save as mine**, under a table or a dashboard in the answer, keeps it as yours: it stays in **Mine** and in your menu, and always opens recalculated with your permissions. With **Ask admin to publish** you ask for others to see it.

<figure markdown="span">
  ![Save as mine](../../docs_assets/images/AppAssistant/guardar-mio.png){ width="420" }
  <figcaption>A list saved as yours</figcaption>
</figure>

**My dashboards** gathers all your saved cards (up to 12), calculated when opened with what you can see today. One your role can no longer see is shown in grey with **Remove**.

### 11. The panel and Lowdy

- **Width**: the panel grows with the screen. Drag its left edge (or use the arrows) to widen or narrow it, up to half the window; **double-click** goes back to the usual width. It is remembered for your user. On a tablet it narrows the page without covering it; on a phone it takes the whole screen.
- **Lowdy's reactions**: with **Lowdy's little reactions** on (Mine → About me), Lowdy reacts now and then: curious when a proposal arrives, happy when it is applied. At most one every 30 seconds, never while you type and none if you have reduced motion. With the panel closed, a **dot** on Lowdy tells you there are alerts to look at.

---

## For the administrator

Everything is in **Environment → Artificial intelligence → Assistant (Lowdy)**: the **AI keys and spending** page, with three tabs.

<figure markdown="span">
  ![AI keys and spending](../../docs_assets/images/AppAssistant/clave.png)
  <figcaption>The application's key: switch, this month's usage, level and credits</figcaption>
</figure>

### 12. The key and the level

- **Switch**: turns the assistant on or off for the whole installation. When off, the button says it is temporarily turned off; what was saved keeps working.
- **The key**: the one Ahora gives you. Paste it, **Test** and **Save key**. It is stored encrypted and never shown again.
- **The gateway is always Ahora's**: its address is fixed in the application and is not configured.
- **The level** (fast, balanced, capable) **is bought and changed in Ahora's portal**, not here. The screen shows the level in use, the ones the key has and, as a note, the model behind it. If Ahora's gateway changes the key's levels, the screen says so with the date.
- **Credits bought**: what was bought and spent for each level will appear here when Ahora's portal shares it.
- If the key's budget runs out, the panel tells users: it has to be extended with Ahora.
- **Try the demo**: made-up answers to see what it does, without reading or saving anything and without spending. Administrators only.

### 13. Limits by role and by person

**Limits** tab: who can use the assistant and up to how much. It is the only place where spending is limited: there is no installation-wide monthly cap and no daily cap in the settings.

- **Limit for a role** or **Limit for a person**: a monthly cap, or **no limit**. A role's limit is shared by its people; a person's limit overrides their role's.
- Whoever has no access sees the button locked.
- At the top, how many people have it and how many are **close to their limit** (over 80 %).

### 14. Unusual-use warning

The **`AIAssistant_UnusualDaily`** setting: how much a person can spend in one day, **in credits**, before administrators are warned, if it is also at least three times their usual day. **It limits nothing**, it only warns, once a day. `0` = no warning. Until Ahora's portal shares its own credits, each credit equals 1,000 tokens.

### 15. Topics and pages left out

| Setting | What it does |
|---|---|
| **`AIAssistant_BlockedTopics`** | Topics the assistant does not take, one per line or separated by commas. A question, or the page it is asked from, that names one is stopped **before anything leaves the application**. Bank account numbers are always stopped |
| **`AIAssistant_HiddenPages`** | Pages (their names, separated by commas) where the Lowdy figure does not appear. ++ctrl+i++ still opens the assistant |
| **`AIAssistant_MailConfirmExternal`** | An email with attachments leaving the company asks for one more confirmation before being sent (on by default) |
| **`AIAssistant_SaveViews_Enabled`**, **`_Max`**, **`_Days`** | Whether "save as mine" is allowed, how many per person (10) and after how many days without opening they are deleted (90) |

Alerts and reminders are always available, within each person's permissions: there is no setting to turn them off.

### 16. The question log

**Questions** tab: each question, who asked it, when, how it ended (answered, no steps, stopped, rejected, with an error), what it did (proposals, email drafts and their result: applied, undone, rejected, sent…), the tokens and the time. It can be downloaded as a file.

- Questions and their arguments are stored with sensitive data masked (accounts, identity documents…). Emails, each person's memory and the answers are **not** stored.
- They are kept for the days in **`AIAssistant_LogActiveDays`** (90 by default). Spending is stored separately.
