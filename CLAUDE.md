# CLAUDE.md: Samin Salehi Professional Presence

This private repository is the control center for Samin Salehi's professional content and visibility work. It holds the **Project Manager Land Content Pipeline** and its processing ledger.

When the user says **"run the content pipeline"** (or similar), run the workflow below for every unprocessed video, without asking for the instructions again.

**Organic growth (LinkedIn, GitHub, Medium, Reddit):** when the user says "run organic growth", "prepare the next batch" or "publish the approved batch", use the skill `project-manager-land-organic-growth` (`.claude/skills/project-manager-land-organic-growth/SKILL.md`). It extends this pipeline to the four platforms, adds the approval gate, and keeps `content-ledger.md`. Focus only on those four platforms; the user has no website. Audience: U.S. first, Canada second; write in American English.

---

## Author information (use exactly; never embellish)

| Field | Value |
|-------|-------|
| Name | Samin Salehi, PMP |
| ORCID | https://orcid.org/0009-0005-4143-2816 (iD `0009-0005-4143-2816`) |
| Background | PMP-certified Project Manager, approximately 8 years of experience, including commercial construction, architectural millwork, interior fit-outs and healthcare projects |
| Location | Greater Toronto Area, Ontario, Canada |
| Brand | Project Manager Land: https://www.youtube.com/@ProjectManagerLand (channel ID `UCYvrKyS3qh8A0xY3yD5rUVA`) |
| LinkedIn | https://www.linkedin.com/in/saminsalehi-pmp/ |
| Public repo | https://github.com/saminsalehi/project-management-resources |
| Profile repo | https://github.com/saminsalehi/saminsalehi |

Never publish: employer name, certification dates, Procore/INNERGY certifications (unverified), client names, project figures, or anything confidential. Never use the Persian name in published content.

## Permanent restrictions
- English is the primary language: American English for all new content.
- **Never modify** the user's YouTube channels (Project Manager Land, Samin Invests) or the LinkedIn **profile**. New LinkedIn posts, articles and comments are allowed once the user approves them, and the user posts them.
- Samin Invests is a separate brand. Never cross-link it or process its videos.
- LinkedIn profile `samin-salehi-16a64320` is **not** the user. Ignore it.
- No websites, no GitHub Pages, no domains. Spend no money; use no paid tiers or trials.
- Don't accept terms, agreements or legal commitments on the user's behalf. Signups and terms acceptance are the user's steps.
- Don't fabricate facts, experiences, quotes, achievements or sources. Quote the user only from transcripts or descriptions, with a timestamp or source.
- Don't publish confidential information. Disclose AI assistance.
- Genuinely useful content over SEO tactics. No spam, no duplicate articles, no artificial backlinks.

---

## Project Manager Land Content Pipeline

### Step 1: Find unprocessed videos
0. Free and fast: `python3 -I .claude/skills/project-manager-land-organic-growth/scripts/fetch_channel_feed.py --new-only processed-videos.md` lists unprocessed videos with descriptions and chapters (no vidIQ credits).
1. Load the vidIQ tools with ToolSearch (`select:mcp__vidIQ_for_Claude__vidiq_channel_videos,mcp__vidIQ_for_Claude__vidiq_get_videos_by_ids,mcp__vidIQ_for_Claude__vidiq_video_transcript`).
2. Call `vidiq_channel_videos` for channel `UCYvrKyS3qh8A0xY3yD5rUVA` twice: `videoFormat: "long"` and `videoFormat: "short"`.
3. Compare the video IDs with `processed-videos.md`. Anything not listed is **unprocessed**. Process them oldest first.

### Step 2: Collect source material
- `vidiq_get_videos_by_ids` for the full title, description, chapters and tags.
- `vidiq_video_transcript` for each video.
  - If a video has no captions, use the description and chapters only, and label the output: *"These notes follow the video's chapter outline; explanations are standard project management practice, not a transcript."*
  - **Ask the user** before using `vidiq_video_watch` or `vidiq_watch_shortform_content`, because they cost extra credits.
  - Ignore garbage auto-captions (for example, music-only Shorts).
- LinkedIn and other blocked pages: use search snippets only, and treat them as unverified.

### Step 3: Decide what to produce (anti-duplication gate)
Before writing, read the existing `guides/`, `checklists/` and `templates/` in the public repo.
- **New topic** → a new guide (Step 4).
- **Overlaps an existing guide** → extend that guide with a new section and add the video to its "Based on" sources. Don't create a near-duplicate.
- **Short (under 60 s) that repeats a long video** → record it as covered by that guide in the ledger. No new file.
- **Low educational value** (trailer, announcement) → record it as `skipped` with the reason.
- Add a checklist, template or worked example **only** if the video teaches a repeatable process that one would help with. Never pad.

### Step 4: Write the guide
Path: `guides/NN-kebab-case-title.md` (NN = next number). Required header:

```markdown
# <Clear, specific title>

*By Samin Salehi, PMP ([ORCID](https://orcid.org/0009-0005-4143-2816)) · Adapted from the Project Manager Land video [<exact video title>](https://www.youtube.com/watch?v=<ID>) (<Mon YYYY>)*
```

Content rules:
- Restate the video's teaching in clear, original prose. Keep the user's examples and structure, and fix transcript grammar without changing meaning.
- Keep a short **"Try it"** exercise at the end, and add **"Related:"** links to other guides, checklists and templates.
- Mark clearly which parts are **general PM practice** added beyond the video.
- Direct quotes must be verbatim (light grammar cleanup only) and attributed to Samin Salehi.
- Checklists and templates go in `checklists/` and `templates/`. Use the byline `*Samin Salehi, PMP ([ORCID](...)) · Project Manager Land · ...*`. CSV templates need sensible example rows.
- PMI marks: write PMP®, PMBOK® and CAPM® with ® on first use. Keep the non-affiliation notice in the README.

### Step 5: Update the indexes and links
In `project-management-resources`:
- `README.md`: add the new row to the Guides table ("Based on" column = the video link), plus any new checklists or templates.
- `AUTHOR.md`: add the video to the "Published lessons" table (date, linked title).
- Cross-link: add "Related:" links to the new guide from 1–2 existing guides where it's relevant.
- Run the relative-link check:
  ```bash
  cd /home/user/project-management-resources && grep -roE '\]\([^)#h][^)]*\)' --include=*.md . | while IFS= read -r l; do f=${l%%:*}; p=$(echo "$l" | sed -E 's/.*\]\(([^)]*)\)/\1/'); [ -e "$(dirname "$f")/$p" ] || echo "BROKEN $f -> $p"; done
  ```
- In the profile repo `saminsalehi/README.md`, update "Latest lessons" so the 3 most recent videos are shown.

### Step 6: Commit and push
- Commit as `git -c user.name="Samin Salehi" -c user.email="saminsalehi@users.noreply.github.com" commit`. The message is `Add guide: <title> (from video <ID>)` plus the session attribution trailers.
- Push to `main` on `project-management-resources` and `saminsalehi`. These are the user's own content repos, and pushing there is authorized.

### Step 7: Prepare external adaptations
For each new guide, write `drafts/medium/<NN-slug>.md` in this tracker repo containing:
- a title of 60 characters or fewer, a one-sentence subtitle, and 5 Medium tags;
- an opening line: *"Originally published at <GitHub guide URL>."*;
- the adapted text: more narrative and less list-heavy than the GitHub version, with the same facts;
- a footer: author bio (Short bio below), ORCID, a video link and a GitHub link;
- the AI-disclosure line: *"Drafted with AI assistance from my Project Manager Land video and reviewed by the author."*

Medium's **Import a story** (https://medium.com/p/import) keeps the GitHub canonical link. **The user publishes it.** Medium, ProjectManagement.com, Stack Exchange and Reddit all need the user's own account and terms acceptance. ProjectManagement.com and Stack Exchange reject AI-written content, so for those, prepare only an outline or talking points for the user to write.

### Step 8: Publish externally (only where technically possible and authorized)
This session can push to the user's GitHub repos. It can't create GitHub releases, change repo settings, or post to any third-party platform. List every external step in the run report with its exact URL and the text to paste.

### Step 9: Release and Zenodo (consolidate, don't spam)
Propose a new release **only** when at least one of these holds since the last release:
- 2 or more new guides; or
- 1 new guide plus new checklists or templates; or
- a major correction.

And no more than once every 30 days, unless it's a correction.
- Version numbers: new content → minor (`v1.1.0`); fixes → patch (`v1.0.1`).
- Before proposing, bump `version` and `date-released` in `CITATION.cff` and `version` and `publication_date` in `.zenodo.json`, then commit.
- This session can't create releases, so give the user the exact steps: https://github.com/saminsalehi/project-management-resources/releases/new, the tag, the title, and release notes listing the new guides.
- After the user releases, check Zenodo (allowed in the "Professional presence (Zenodo/ORCID)" environment):
  ```bash
  curl -s "https://zenodo.org/api/records?q=%22Samin%20Salehi%22&sort=mostrecent&size=5"
  ```
  - Record the **version DOI** and the **concept DOI**. The concept DOI always resolves to the latest version.
  - Use the **concept DOI** for the README badge and in CITATION.cff `identifiers`, so they don't need updating each release. Record each version DOI in the ledger.

### Step 10: ORCID
- Check works with `curl -s -H "Accept: application/json" https://pub.orcid.org/v3.0/0009-0005-4143-2816/works`.
- If a new Zenodo version isn't listed (and DataCite auto-update isn't linking it), tell the user: ORCID → Works → Add → Search & link → DataCite. The concept record normally covers later versions.

### Step 11: Update the ledger and report
- Add or update the row for each video in `processed-videos.md`, add public URLs and pending actions, and update the status tables in `README.md`.
- Commit and push this tracker repo.
- **Run report to the user (short):** videos processed or skipped and why; files created; URLs verified with HTTP 200 (`curl -s -o /dev/null -w "%{http_code}" <raw.githubusercontent URL>`); actions needed from the user (Medium import, release); and anything uncertain.

---

## Copy bank
- **One-liner:** Samin Salehi, PMP | Project Manager | ~8 years in commercial construction, millwork, fit-outs & healthcare projects | Toronto, Canada | Project Manager Land
- **Short bio:** Samin Salehi is a PMP-certified Project Manager based in the Greater Toronto Area, Canada, with approximately 8 years of project management experience in commercial construction, architectural millwork, interior fit-outs and healthcare-related projects. Samin created Project Manager Land, a YouTube channel that teaches practical project management to beginners, project coordinators and PMP candidates.
- **AI disclosure (repo):** The written adaptations were drafted with help from an AI assistant (Claude, by Anthropic) and reviewed against the original videos.

## Environment notes
- Use the cloud environment **"Professional presence (Zenodo/ORCID)"**. It allows `zenodo.org`, `pub.orcid.org` and `doi.org`, and has the four repos saved.
- Work in clones at `/home/user/<repo>`. If a repo is missing from the session, attach it with `add_repo` (push access) and clone it.
- These are blocked in this environment, so don't retry them: linkedin.com, x.com, instagram.com, archive.org, and GitHub settings, releases and webhooks APIs.
