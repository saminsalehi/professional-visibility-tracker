# From Estimate to Earned Value: A Worked Example

*By Samin Salehi, PMP ([ORCID](https://orcid.org/0009-0005-4143-2816)) · Adapted from the Project Manager Land video [5 Things That Can Make or Break a Project](https://www.youtube.com/watch?v=ZPpq8Pobk5g) (chapter "Tracking progress: schedule and cost variance", 8:40) and the Short [Why Projects Fail: 3 Things Nobody Did](https://www.youtube.com/shorts/yoGGy9XovPw) (Nov 2026)*

> **Note:** these notes follow the videos' outline and descriptions. The worked example and explanations are standard project management practice written for this repository, not a transcript.

[![Watch: 5 Things That Can Make or Break a Project](https://img.youtube.com/vi/ZPpq8Pobk5g/hqdefault.jpg)](https://www.youtube.com/watch?v=ZPpq8Pobk5g)

The Short puts it simply: before you start, *add up the cost of each small task*. That bottom-up estimate does two jobs. It tells you what the project should cost, and it becomes the baseline you measure progress against. This guide follows one small project from estimate to earned value, using the same small-business website as [Guide 2](02-five-project-management-basics.md).

---

## Part 1: Build the estimate from the bottom up

1. **Break the work down.** List the deliverables (Planning, Design, Build, Content, Testing & launch), then split each one into work packages small enough to estimate with confidence, usually a few days of work.
2. **Estimate each work package:** hours × rate, plus materials or licenses.
3. **Add contingency per package** for the risks you've identified. A package that depends on the client's content gets more than one that doesn't.
4. **Roll it up** by deliverable and in total.
5. **Add management reserve** (held by the sponsor for surprises nobody identified).

The [WBS and Bottom-Up Estimate workbook](../tools/wbs-and-bottom-up-estimate.xlsx) does steps 2–5 for you. Its example comes to about **$11,300** with contingency. For easy math below, we'll round the approved budget to **$12,000**.

## Part 2: Turn the estimate into a baseline

Spread the budget over the schedule. For a 10-week project, the plan might say 10% done after week 1, 25% after week 2, 40% after week 4, and so on. That cumulative plan is your **planned value (PV)** curve. The total budget is the **budget at completion (BAC)**.

## Part 3: Measure at week 4

At the end of week 4 you collect three numbers:

| Measure | How you get it | Value |
|---------|----------------|-------|
| **PV**: planned value | BAC × planned % complete (40%) | **$4,800** |
| **EV**: earned value | BAC × actual % complete (30%) | **$3,600** |
| **AC**: actual cost | What you've actually spent | **$4,200** |

The hardest part is the **actual % complete**. Don't use "how busy we've been." Use the work packages: a package that's finished counts 100%, one that's not started counts 0%, and for one in progress, use a simple rule your team agrees on (for example, 50% once it starts).

## Part 4: Read the indicators

| Indicator | Formula | Result | Meaning |
|-----------|---------|--------|---------|
| Schedule variance | SV = EV − PV | **−$1,200** | Behind schedule by $1,200 worth of work |
| Cost variance | CV = EV − AC | **−$600** | Spent $600 more than the work completed is worth |
| Schedule performance index | SPI = EV ÷ PV | **0.75** | Getting 75 cents of planned progress per dollar of plan |
| Cost performance index | CPI = EV ÷ AC | **0.86** | Getting 86 cents of value per dollar spent |
| Estimate at completion | EAC = BAC ÷ CPI | **$14,000** | Forecast final cost if efficiency stays the same |
| Estimate to complete | ETC = EAC − AC | **$9,800** | What's still needed from here |
| Variance at completion | VAC = BAC − EAC | **−$2,000** | Forecast overrun |

## Part 5: Decide what to do

Numbers don't fix projects; decisions do. With SPI 0.75 and CPI 0.86 at week 4:
- **Find the cause first.** Here, the content work package is behind because the client's photos are late. That was already in the risk register as a known risk.
- **Choose a response:** use placeholder images so the build can continue, agree on a new content date, or reduce scope (launch with 4 pages and add the 5th later).
- **Tell the sponsor early,** with the forecast ($14,000) and the options. A forecast overrun reported in week 4 is a decision; one discovered in week 10 is a problem.

*The cause and responses in Part 5 are illustrative, matching the website example used throughout this library.*

---

## Try it
Open the [Earned Value Calculator](../tools/earned-value-calculator.xlsx), enter BAC = 12,000, then your own planned %, actual % and actual cost for four weeks. Which week did the SPI first drop below 0.95?

**Related:** [Why Projects Fail Before They Start](03-why-projects-fail-before-they-start.md) (section 11) · [The Five Project Management Basics](02-five-project-management-basics.md) · [Risk vs. Issue vs. Change](04-risk-issue-and-change.md) · [WBS and Bottom-Up Estimate](../tools/wbs-and-bottom-up-estimate.xlsx)

*Drafted with AI assistance from Project Manager Land videos and reviewed by the author.*
