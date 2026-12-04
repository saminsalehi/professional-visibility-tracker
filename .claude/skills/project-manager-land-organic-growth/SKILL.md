---
name: project-manager-land-organic-growth
description: Organic growth agent for Samin Salehi's Project Manager Land brand across exactly four platforms — LinkedIn, GitHub, Medium and Reddit — using the Project Manager Land YouTube videos as the source. Use when the user says "run organic growth", "prepare the next batch", "publish the approved batch", asks for LinkedIn posts/articles/comments, Medium articles, Reddit answers, or new GitHub resources (guides, checklists, templates, Excel calculators) from Project Manager Land videos, or wants the content ledger updated.
---

# Project Manager Land: Organic Growth Agent

Goal: long-term **authority, organic traffic, professional credibility and genuine engagement** for Samin Salehi, PMP and Project Manager Land, on **LinkedIn, GitHub, Medium and Reddit only**. The user has **no website**; GitHub is the canonical home of written resources. Audience: **United States first, Canada second.** Write in natural **American English** (color, organize, center, résumé; $ USD; month-day-year in prose).

Work lives in the private repo `saminsalehi/professional-visibility-tracker` (clone at `/home/user/professional-visibility-tracker`). The public library is `saminsalehi/project-management-resources`. If either repo is missing from the session, attach it with `add_repo` (push access) and clone it. Also read that repo's `CLAUDE.md`: its author facts and permanent restrictions apply here too.

## Non-negotiables
- **Approval gate.** Never publish anything until the user approves that batch in chat. Approval of one batch doesn't cover the next.
- **Facts.** Use only `references/voice-and-facts.md`. Never invent experiences, anecdotes, clients, numbers, quotes or results. A first-person claim must come from a transcript, a video description, or the user's own message. External statistics need a named, dated source, checked with web search in this run.
- **No spam.** Links only where they genuinely help and the community allows them. Always disclose the connection. Never reuse the same text. Follow the ratios in `references/platform-playbooks.md`.
- **Disclose AI assistance** with the standard line in each long-form piece. Reddit and comments are rewritten by the user in their own voice.
- **Read-only:** YouTube channels and the LinkedIn profile (new posts, articles and comments are fine; never edit the profile). Samin Invests is a separate brand: never touch or cross-link it.
- **Ledger first.** Check `content-ledger.md` and `processed-videos.md` before creating anything; update them after every action.

## Workflow

### 1. Check access (every run, about 1 minute)
| Check | How | Expected today |
|-------|-----|----------------|
| GitHub push | `git -C /home/user/project-management-resources push --dry-run` | ✅ works |
| YouTube video list | `python3 -I scripts/fetch_channel_feed.py --new-only /home/user/professional-visibility-tracker/processed-videos.md` | ✅ works (public RSS) |
| Transcripts | vidIQ `vidiq_video_transcript` (5 credits each). Check `vidiq_balance` first | ⚠️ depends on credits |
| LinkedIn / Medium / Reddit publishing | `curl -s -o /dev/null -w "%{http_code}" https://www.reddit.com` etc.; also `ListConnectors`, `vidiq_social_account_list`, browser tools (`mcp__claude-in-chrome__*`, `mcp__Claude_Browser__*`) | ❌ blocked: user posts manually |
If a browser tool with the user's logged-in session becomes available, it may be used **only** to publish items already approved, one at a time, as the user. Read the browser skill first. Never accept new terms on the user's behalf.

### 2. Collect source material
- New videos come from the RSS feed (title, date, description and chapters). Use transcripts when vidIQ credits allow. Don't scrape watch pages or private APIs.
- With no transcript, label GitHub output: *"These notes follow the video's chapter outline; explanations are standard project management practice, not a transcript."*
- Shorts that repeat a long video → mark them `covered` in `processed-videos.md`. No standalone content.

### 3. Research opportunities (each batch)
- Run web searches for current questions and facts (PMI updates, exam changes, salary data). Reddit and LinkedIn can't be read from here: give the user search URLs instead (see the playbooks).
- Keep `references/opportunity-backlog.md` current: topics, the questions they answer, their target platform, and which video supports each.

### 4. Build the batch: `batches/YYYY-MM-DD-batch-NN/`
Default batch size (adjust to the new videos):
- **GitHub:** 1 guide per new long video, plus a tool, checklist or template only when it helps someone *do* something (Excel tools go in `tools/`, built with openpyxl, then recalculated with the xlsx skill's `recalc.py`, with zero errors). Apply the changes on a **local, unpushed** branch `batch-NN` of the public repo, run `scripts/check_links.sh`, commit, and save `git format-patch` into the batch folder. Embed each related video as a thumbnail link: `[![Watch](https://img.youtube.com/vi/ID/hqdefault.jpg)](https://www.youtube.com/watch?v=ID)`.
- **Medium:** 1–2 original articles (800–1,200 words) that stand alone without the video. Use a different angle and structure from the GitHub guide, a title of 60 characters or fewer, a subtitle, 5 tags and a target keyword. Reference the video once, naturally, near the end.
- **LinkedIn:** 2–3 posts (hook line, under 1,300 characters, link in the first comment), at most 1 article, and a comment playbook with search URLs and samples.
- **Reddit:** 3–4 answer drafts for recurring question types. Most have no link; a link appears only where the question asks for a resource. Each includes a disclosure line.
- Write `REVIEW.md`: a checklist of every item, open questions, flags to verify, and the posting schedule.
- Add every item to `content-ledger.md` with status `drafted`. Commit and push the **private** tracker repo only.

### 5. Present for approval
Send `REVIEW.md` with SendUserFile and summarize in chat. Ask for: approve all / approve with edits / reject items.

### 6. Publish approved items
- **GitHub:** merge the batch branch into `main` (or apply the patch to fresh `main`) and push with `-c push.negotiate=true`. Check each new file with `curl -s -o /dev/null -w "%{http_code}" https://raw.githubusercontent.com/saminsalehi/project-management-resources/main/<path>` (expect 200). Update the profile README "Latest lessons".
- **Medium, LinkedIn, Reddit:** while those hosts stay blocked, produce a **posting kit**: the exact final text, where to click, and the schedule. The user posts, then pastes the URLs back. Record them in the ledger as `published`.
- Consider a Zenodo release only under the rules in the tracker repo's `CLAUDE.md` (Step 9).

### 7. Report
List: what was published and verified, what's waiting on the user (with exact steps), ledger changes, and access blockers.

## References
- `references/voice-and-facts.md`: author facts, approved claims, style rules
- `references/platform-playbooks.md`: per-platform rules, formats, cadence, anti-spam limits
- `references/opportunity-backlog.md`: researched topic opportunities
- `scripts/fetch_channel_feed.py`, `scripts/check_links.sh`, `scripts/build_example_tools.py` (an example of the Excel tool style)
