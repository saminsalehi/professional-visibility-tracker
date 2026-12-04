# Batch 01: Review and Approve (December 4, 2026)

**Status: APPROVED 2026-12-04. GitHub published (commit dcd6297).**

**Source videos:** [9 Rules to Help You Pass the PMP Exam](https://www.youtube.com/watch?v=co35oDTpoIA) (Nov 28) · [PMP in 2027: Is It Worth It?](https://www.youtube.com/watch?v=aDfEZkTyeNI) (Dec 3) · Shorts 01oTT0_S4Xg, qIEl_PCczd8, yoGGy9XovPw
**Built from:** the video descriptions and chapters. Transcripts weren't available (vidIQ credits ran out; they refill Dec 19). Please skim each piece and confirm it matches what you said in the videos.

Reply with, for example: **"Approve all"**, **"Approve GitHub + Medium, change LI-002 to …"**, or **"Reject RD-C"**.

---

## 1. GitHub: `project-management-resources` (I publish on approval)
Staged on a local, unpushed branch; the exact diff is in [`github/batch-01.patch`](github/batch-01.patch).

| ID | Item | File |
|----|------|------|
| GH-003 | Guide 05: The PMP Exam Mindset: 9 Rules for Situational Questions (video embedded, original practice question) | [guides/05](github/guides/05-pmp-exam-mindset-9-rules.md) |
| GH-004 | Guide 06: Is the PMP Worth It? A Decision Framework With Real Numbers | [guides/06](github/guides/06-is-the-pmp-worth-it.md) |
| GH-005 | PMP Application and Exam Readiness Checklist | [checklist](github/checklists/pmp-application-and-exam-readiness-checklist.md) |
| GH-006 | **Excel:** PMP Cost and Payback Calculator | [xlsx](github/tools/pmp-cost-and-payback-calculator.xlsx) |
| GH-007 | **Excel:** Earned Value Calculator (PV/EV/AC, SV/CV, SPI/CPI, EAC/ETC, red flags) | [xlsx](github/tools/earned-value-calculator.xlsx) |
| GH-008 | **Excel:** Risk Register with Automatic Scoring, drop-downs and a heat map | [xlsx](github/tools/risk-register-with-scoring.xlsx) |
| GH-009 | README: new "Tools" and **"Watch the lessons"** sections (each video → its resources); AUTHOR lesson list updated with 5 new videos; guide 03 updated to the video's new title; cross-links | patch |

All 3 workbooks recalculate with 0 formula errors (208 formulas). The relative-link check passes.

## 2. Medium: 2 original articles (you publish; Medium is blocked here)
| ID | Title | Words | File |
|----|-------|-------|------|
| MD-001 | Is the PMP Worth It in 2027? Run the Numbers First | ~1,000 | [medium/01](medium/01-is-the-pmp-worth-it-2027.md) |
| MD-002 | PMP Situational Questions: 9 Rules When 2 Answers Look Right | ~950 | [medium/02](medium/02-pmp-situational-questions-9-rules.md) |
Each one stands alone, links the video once near the end, and links the GitHub tool. Metadata (title, subtitle, tags, keyword) is in the HTML comment at the top. Publish MD-001 in week 1 and MD-002 in week 2.

## 3. LinkedIn (you post; LinkedIn is blocked here)
| ID | Item | When |
|----|------|------|
| LI-001 | Post: "The PMP salary number everyone quotes is real. It just isn't your raise." | Week 1 Tue, 8–10 a.m. ET |
| LI-002 | Post: PMP practice question (A–D) | Week 1 Thu |
| LI-003 | Post: free resource library tour | Week 2, **after GitHub is live** |
| LI-004 | Article: "Three Things Nobody Did: Why Projects Fail Before Day One" | Week 2 |
| — | Comment playbook: search links, rules, 5 sample comments | Ongoing, at most 5 a day |
Files: [posts](linkedin/posts.md) · [article](linkedin/article-01.md) · [comments](linkedin/comments-playbook.md)

## 4. Reddit (you post, in your own words)
[Subreddit research](reddit/subreddit-research.md) · [Answer drafts A–D](reddit/answer-drafts.md)
Answers A–C have no link by default. D includes a disclosed link because it answers a direct request for a template. Start with 2–3 weeks of link-free comments.

---

## ⚠️ Please verify before approving
1. **Your own experience claims.** The Reddit drafts say "what helped me…" and the LinkedIn sample comments say "where I've seen…". Edit anything that isn't true for you.
2. **Exam fee:** the calculator uses $575 as an *example* and tells readers to check pmi.org. Sources conflict on the current 2026 fee ($405–$445 for members, $555–$675 for non-members).
3. **Salary figures** ($135,000 vs. $109,157, U.S.) were verified against PMI's November 13, 2025 press release.
4. **Channel metadata issues found (read-only; not changed):**
   - The co35oDTpoIA and ZPpq8Pobk5g descriptions say "**Sami** Salehi".
   - co35oDTpoIA says "over **seven** years"; everything else says about 8.
   - The 01oTT0_S4Xg description runs the PMI notice into the share link ("…?si=Rva1hM-Gc36QZm84MI are registered marks…").

## What happens after you approve
1. I merge the GitHub batch into `main`, push it, and check every new file for HTTP 200.
2. I update `content-ledger.md` to `approved` / `published`.
3. You post the Medium, LinkedIn and Reddit items and paste the URLs back; I record them.
