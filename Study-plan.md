# When Do STAR and Instant Runoff Disagree?

**Candidate count, equal scores, and the stability of winners**

Research plan and exploratory results • 22 December 2026 • Working draft

## 1. A puzzle about agreement

How often can an election change its winner while the overall agreement rate barely moves? This is the question I would build the paper around.

[STAR Voting](https://masiarek.github.io/star-voting-library/01_STAR/01_Learn/STAR_start_here.html) means Score Then Automatic Runoff. Voters give each candidate 0 to 5 stars. The two highest totals advance. The finalist scored higher on more ballots wins. Equal scores for the finalists give neither a runoff vote.

[RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html) means the instant runoff form of ranked choice voting. In this study, voters rank every candidate in strict order. If nobody has a majority, the candidate with the fewest first choices leaves. Each affected ballot transfers to its highest remaining choice. Repeat until someone has a majority.

### An opening result for the paper

Take seven candidates and 101 simulated voters whose preferences are independent. First count STAR with rounded scores and RCV-IRV with the original rankings. Now keep every score fixed. For each voter, shuffle only candidates with equal scores and count RCV-IRV again.

| What happened to the RCV-IRV winner? | Paired comparisons |
|---|---:|
| Stayed the same | 16,228 |
| Changed from STAR’s winner to another candidate | 5,652 |
| Changed from another candidate to STAR’s winner | 6,079 |
| Switched between two other candidates | 4,041 |
| Total across 1,000 elections × 32 shuffles | 32,000 |

**49.29% of comparisons changed the ranked winner.** Yet agreement with STAR moved from 56.80% to 58.13%. Gains and losses partly canceled. Switching between two other winners left agreement unchanged. The paired change was +1.33 percentage points, with an approximate 95% simulation interval of −1.38 to +4.05.

The study measures agreement and sensitivity. A claim about which voting rule selects a better winner would need a separate definition of quality. These simulations describe the specified models. They provide no estimate of how often people change their minds.

## 2. How to handle 20 candidates

### A star ballot leaves some comparisons open

Consider one synthetic ballot with 20 candidates. The groups below run from most to least stars. Within a row, the letters are just labels.

| Stars | Candidates with this score | Positions in a strict ranking |
|---|---|---|
| 5 | A, B, C, D | 1–4 |
| 4 | E, F, G, H | 5–8 |
| 3 | I, J, K | 9–11 |
| 2 | L, M, N | 12–14 |
| 1 | O, P, Q | 15–17 |
| 0 | R, S, T | 18–20 |

D must precede E. Either A or D could come first. One compatible ranking is **D A C B / G F H E / K I J / N L M / P Q O / S T R**. Slashes show boundaries between scores.

This one ballot allows 4! × 4! × 3! × 3! × 3! × 3! = **746,496** rankings. A factorial counts the possible orders of a group. This is the minimum for 20 names. Moving a name from a group of size a to one of size b reduces the number of rankings by a factor of a/(b+1) whenever a exceeds b+1. Repeating this gives the balanced group sizes above.

### Three comparisons, with separate interpretations

1. **Original rankings.** Generate preferences first. RCV-IRV sees each voter’s order before rounding. STAR sees the scores after rounding. This is the main comparison under the simulated behavior.
2. **Random completion.** For every voter independently, shuffle each equal-score group uniformly and join the groups from 5 to 0. Repeat for 32 complete sets of ballots per election. A completion supplies information missing from the scores. It makes a modeling assumption about a voter’s choice.
3. **Common priority.** Use one randomly drawn order for everyone inside all tied groups. This tests the effect of a shared ballot order. Alphabetical ordering would also impose a shared priority.

If an actual voter means “I like these equally,” retain that as a separate interpretation. A rule that accepts tied ranks can be studied separately. A 0-star score is still an observed score here. All 20 names remain ranked and no ballots run out of choices.

## 3. When and why the methods agree

### Start with two candidates

If every voter gives the candidates different scores, both counts ask which candidate each voter prefers. With an odd number of voters, they must agree. The same reasoning applies if RCV-IRV reaches exactly the STAR finalists and every voter gives those finalists different scores.

Equal scores break that guarantee. Imagine three ballots for A and B with scores (5, 4), (5, 5), and (3, 3). STAR elects A by 1–0 with two equal-support ballots. If both tied voters rank B first, RCV-IRV elects B by 2–1. Run the test named `within_ballot_ties_can_change_two_candidate_result` to check it.

### Strength of preference in one score

A score gives the number of stars. A rank gives the position in an order. Consider three voters and candidates A, B and C. Their scores are **(2, 1, 0), (3, 2, 1), (0, 4, 5)**. B and C advance with 7 and 6 stars, ahead of A with 5. B beats C by 2–1. Two voters rank A first, so RCV-IRV elects A immediately.

Now the first voter gives A five stars instead of two. A has 8 stars and beats B by 2–1. Every ranking stayed fixed. The score gap measures a reported difference. It cannot tell us how different voters use the scale or how the gap translates into happiness.

### Then ask why a small field differs

With three candidates and 101 voters in the tighter groups, the methods agreed in **845 of 1,000** elections. RCV-IRV had an immediate majority in 563. STAR elected that same person in 518 of those cases. Of the 45 remaining majority favorites, 18 missed the STAR runoff and 27 reached it but lost.

| Candidates | Agreement | Winner changes after shuffling |
|---|---:|---:|
| 2, separate check | 93.5% | 9.3% |
| 3–6, small fields | 71.1% | 23.5% |
| 7–10, intermediate fields | 45.5% | 40.8% |
| 11–20, larger fields | 26.0% | 59.1% |

Each row averages candidate counts equally in this one model with 101 voters. The second outcome compares the ranked winner before and after shuffling. Plot all 19 counts before using the summaries.

### Is seven special?

Every ballot must repeat a score at seven. Repetition is already common below seven. In our independent model, rounding gives the two end scores probabilities of 0.1 each and the four middle scores 0.2 each. At six candidates the probability of a repeat is 1 − 6! × 0.1² × 0.2⁴ = **98.848%**.

In the tighter groups, disagreement rose by 8.8, 4.3 and 6.5 percentage points at 5→6, 6→7 and 7→8 respectively. At 6→7, 94 trials gained a disagreement and 51 lost one. The pilot gives no clear reason to assume a jump at seven. Eleven is a reading aid. All cutoffs and local contrasts are exploratory.

## 4. Simulate groups with individual differences

### Four ways to generate preferences

Each simulated voter gets a numerical preference for each candidate. A higher value means stronger preference. The original ranking sorts these values. To generate stars, limit the preference value to the range 0–1, multiply by five and round to the nearest integer. Keep the scale fixed when a candidate enters.

| Model | How preferences arise | What it tests |
|---|---|---|
| Independent | Draw a separate uniform value from 0 to 1 for each voter and candidate. | A reference case with an analytic prediction. |
| One line | Draw candidates and voters uniformly on a line from 0 to 1. Preference is one minus distance. | One shared issue. |
| Tighter groups | Place people near three centers on two issue axes. | Shared interests within groups. |
| Overlapping groups | Widen the voter groups around those same centers. Keep candidates fixed. | A paired change in voter spread. |

For the group models, draw a group separately for each voter and candidate with probabilities 50%, 30% and 20%. Centers are (−0.55, −0.30), (0.55, −0.30) and (0, 0.60). Add independent normal offsets on both axes. Candidate spread stays at 0.18. Widen voter spread from 0.18 to 0.42 by rescaling the same offsets. Preference is one minus Euclidean distance divided by two. These are hypothetical parameters.

### What changed when groups overlapped?

With 20 candidates and 101 voters, agreement fell from 20.1% to 18.7%. The paired change in disagreement was +1.4 points, with a pointwise 95% interval of −2.1 to +4.9. Sensitivity to shuffling equal scores rose from 66.3% to 78.7%, a change of **+12.47 points** with interval +10.61 to +14.33.

Widening the groups also changes the distribution of distances and rounded scores. This experiment cannot attribute the difference to overlap alone. Compare score frequencies, equal top scores and the gap between the two highest preferences before interpreting it.

### A helpful visual

A [Yee diagram](https://votingmethods.net/yee/) colors each location by the winner when a group of voters is centered there. See the accompanying Explore.html for fixed layouts with 3, 5, 6, 7 and 20 candidates. The maps move one cloud of 101 voters. They illustrate individual cases. Their areas and jagged edges do not establish population frequencies or mathematical chaos.

## 5. What is being measured?

### Keep two kinds of ties separate

**On a ballot**, multiple candidates may receive the same stars. In the completion experiment, we vary only their internal order. **During counting**, two candidates may tie in a tally. We use a preselected random candidate order to settle remaining count ties. It stays fixed for both methods, all sizes and all shuffles within the same trial. A second independently drawn order repeats the comparison.

In the tighter groups at 20 candidates and 101 voters, all 1,000 original RCV-IRV counts encountered a tie for last at a positive total. Changing the count draw changed 95 winners. With the original draw, shuffling equal scores changed 21,209 of 32,000 ranked winners. With the second draw, it changed 21,153. A count that uses a draw can still give the same winner under another draw.

**Always give the denominator.** In the [existing study](https://masiarek.github.io/election-search/candidate-count.html), 17 voters with distinct scores produced 593 disagreements among 8,881 decided three-candidate comparisons and 442 among 1,698 decided six-candidate comparisons. The rates conditional on a decision are 6.68% and 26.03%. Of all 10,000 attempts at each size, confirmed differences were 5.93% and 4.42%. The unresolved counts leave the remaining outcomes unknown.

### A prediction that can be checked

When preference values are independent and identically distributed across candidates and voters, positions within each score group are exchangeable. Given the scores and a fixed counting draw, each order within a group is equally likely. The original and randomly completed rankings therefore have the same conditional distribution. They must give the same expected agreement with STAR. They can select different winners in individual elections.

For two candidates, the probability of equal scores on an independent ballot is 18%. Conditioning on the number of equal ballots gives exact theoretical disagreement rates of 13.535% for 17 voters and 13.881% for 101 voters. Simulated rates were 12.5% and 13.8%. See `controls.py` for the calculation. Shared candidate locations can break the independence behind this check.

### What the intervals cover

One family contains the same people and a fixed pool of 20 candidates. Use the first two candidates, then the first three, and so on. Compute each contrast within a family. For a proportion based on 1,000 families, use a Wilson interval. For a mean paired difference, use the standard deviation of 1,000 family differences divided by √1,000 and a multiplier of 1.96. All intervals are pointwise, exploratory and conditional on model choices.

## 6. What to test next

### A proposed study to register before a new run

**Primary question.** Does a wider spread of voters within groups change the sensitivity of RCV-IRV winners to completing equal scores? For each election, average the fraction of changed winners across shuffles and count draws, using the same draw for the original and shuffled ballots. Compare wider and tighter groups within the same family. Use 101 voters and equal weight for each field size from 3 to 20. Report the corresponding change in agreement with STAR as a secondary outcome.

1. **Freeze the reference experiment.** Specify the generator, scale, tabulators, tie rules, family-level outcome, exclusions, uncertainty and seed list before running. Use new seed streams and label this first run exploratory. Keep the two-candidate calculation and independent model as controls.
2. **Plan precision.** Start with 10,000 new families per primary model setting, in ten separately seeded batches. Choose the final number before seeing the new outcomes. For a paired change bounded between −1 and 1, about 40,000 independent families give a conservative 95% half-width near one percentage point. Estimate computing time and the variance from the pilot first.
3. **Test the explanation.** Generate ranking completions from four, six and eight score levels. Keep the original STAR count on 0–5 stars throughout. If a jump tracks the first forced tie, the location should move with the number of levels. This is a test of information loss in ranking reconstruction.
4. **Probe alternative assumptions.** Compare 17, 101 and 501 voters, different group sizes, independent candidate recruitment, a 50–50 polarized electorate and a cohesive majority. Vary one assumption at a time. Measure how many ballots tie at the top and the distribution of score gaps. Compare fixed scoring with a separate treatment where voters stretch their own scale.
5. **Check exact cases.** Enumerate all compatible rankings for small profiles where the product of permutations is manageable. Report “same winner in all completions” only after an exhaustive check. For larger profiles give estimated frequencies, with separate convergence checks at 32, 128 and 512 shuffles.

**Stop rule.** Pick one primary comparison and a precision target. Report all planned settings including reversals and null findings. Treat additional comparisons as exploratory or prespecify a correction for multiple comparisons. Make the protocol date and deviations visible. See the [Center for Open Science guide](https://www.cos.io/initiatives/prereg).

## 7. Discussion and related work

### Which ideas belong in the first paper?

Include the score-gap example, the two-candidate guarantee and a single paragraph on majority favorites. Explain how candidate entry, tied scores and count ties differ. Keep broader welfare and vote-splitting results in separate notes.

[FairVote’s comparison](https://fairvote.org/resources/electoral-systems/comparing-voting-methods/) discusses **later-no-harm**, the protection an earlier choice has when a voter adds a later choice, and **majority cohesion**. A majority favorite has more than half of first choices. A mutual majority ranks every member of a set above every outsider, even if voters disagree within that set. The present study uses full rankings and never appends a backup choice to a truncated ballot. It does not test later-no-harm. Geographic clusters alone do not establish a mutual majority.

### Prior work to read and cite

- [Wolk, Quinn and Ogren, 2023](https://link.springer.com/article/10.1007/s10602-022-09389-3) compare voting methods using voter satisfaction and strategic incentives. This study asks when different ways to encode the same preferences change a winner.
- [Calia and Sivek](https://sites.temple.edu/sivek/files/2023/10/Election_Simulation_Survey.pdf) examine disagreement across ranked methods under multiple simulation strategies. [Mousseau, Surugue and Wilczynski, 2025](https://ac.tuwien.ac.at/comsoc2025/comsoc2025-papers/107.pdf) study agreement under structured preferences. These papers motivate model sensitivity.
- [Xia and Conitzer, 2011](https://scholars.duke.edu/publication/766117) distinguish who could win from who must win under incomplete preferences. The [Handbook of Computational Social Choice](https://procaccia.info/wp-content/uploads/2020/03/comsoc.pdf#page=251) discusses sampling completions. The uniform assumption needs justification.
- [Delemazure and Peters](https://arxiv.org/abs/2404.11407) consider a generalization of instant runoff that accepts indifference. It offers a different interpretation of ties for a later comparison.

### Search terms and reviewer questions

Search for “voting rule agreement”, “weak orders”, “linear extensions”, “possible and necessary winners”, “random completion”, “ordinal versus cardinal ballots”, “utility quantization”, “spatial voting models”, “paired Monte Carlo” and “elimination ties”. Track whether each paper compares matched profiles, separates completion from counting draws and measures individual changes alongside net agreement. The literature scan is preliminary.

A reviewer may ask why voters share a scale, whether rounding or crowding explains the trend, how close a candidate must be to count as similar, or whether near ties decide the result. Show alternative scales and candidate placement, report both draws and distinguish genuine indifference from lost information.

## 8. Appendix for two follow-up questions

### Do different winners matter to voters?

For each simulated voter, subtract the winner’s unrounded preference value from the value of their favorite in that field. A smaller gap means the voter was closer to their favorite. Average the gaps within each election. Separately average the largest 10% of gaps, weighting a fractional voter at the boundary. The people in this group can differ between methods.

| Tighter groups, 101 voters, 3 candidates | STAR | RCV-IRV |
|---|---:|---:|
| Average gap in all 1,000 elections | 0.119 | 0.123 |
| Average gap in 155 disagreements | 0.117 | 0.143 |
| Worst-served tenth in those disagreements | 0.372 | 0.441 |

These gaps use model units. The values depend on the distance formula and how much a unit of preference means across voters. The analysis measures modeled loss. It cannot establish anyone’s feelings. Keep the all-election comparison visible. Conditioning on different winners selects a special subset. See [the earlier voter satisfaction replication](https://masiarek.github.io/election-search/vse.html) for a separate measure.

### Does a newcomer divide first choices?

Use the same voters and retain all existing scores. Require the two methods to elect the same person before entry. Add a candidate drawn from that winner’s group. Some of the winner’s original first-choice supporters must switch to the newcomer and some must stay. Record a case if a candidate from a different group wins. Both the newcomer and original winner then lose.

| 101 voters, entrants from 3rd to 20th | Eligible additions | STAR | RCV-IRV |
|---|---:|---:|---:|
| Tighter groups | 2,954 | 3 (0.10%) | 38 (1.29%) |
| Overlapping groups | 2,451 | 1 (0.04%) | 86 (3.51%) |

These are post hoc, related transitions, selected from 18,000 additions in each row. They are conditional on prior agreement and the specified split. First choices come from the underlying rankings. STAR still counts all scores. This screen cannot prove that the split caused the change. FairVote’s spoiler discussion invokes independence of irrelevant alternatives and independence of clones. A shared group is weaker than a formal clone condition. Compare the [existing vote-splitting exercise](https://masiarek.github.io/election-search/split.html).

Save [Ranked Robin](https://www.equalvote.org/ranked_robin) for a focused follow-up. With the same strict rankings, do head-to-head comparisons change winners as often as sequential elimination when we shuffle equal scores?

## 9. A route to a first submission

### Work in stages

**Weeks 1–2.** Read the closest papers. Write down which comparisons are missing. Ask a social choice researcher to challenge the independent-model argument and a simulation specialist to review the design. Settle the research question before expanding the experiments.

**Weeks 3–4.** Freeze the analysis and register a new study if appropriate. Have another person reproduce the pilot. Verify selected cases with a separate tabulator. Agree on contributions and author order before starting joint research.

**Weeks 5–8.** Run fresh batches. Build the paper around one table of winner transitions, a field-size plot and one paired Yee figure. Draft the abstract last. Format the paper for one journal and address a skeptical reader’s strongest alternative explanation.

**Potential venue.** [Social Choice and Welfare](https://link.springer.com/journal/355/aims-and-scope) is a candidate if the paper develops the analytic result and establishes what the simulations teach about aggregation. [Constitutional Political Economy](https://link.springer.com/article/10.1007/s10602-022-09389-3) published the STAR comparison above. Check current scope and instructions before choosing. No venue or timeline guarantees acceptance.

### Find collaborators

Start with [David McCune’s work on ranked elections](https://sites.google.com/view/davidmccunemath/scholarship) for a counting-rule perspective or an author of the related papers for feedback on a specific assumption. The [COMSOC seminar](https://www.comsocseminar.org/) is open to interested researchers. Look for people who might disagree with the interpretation. Send one page and one question first.

Suggested message for Adam to adapt

> I’m studying how often STAR and instant runoff agree when equal star scores leave part of a ranking unspecified. An exploratory result suggests the agreement rate can hide many individual winner changes. Would you have 20 minutes to critique the assumptions about equal scores or point me to the closest prior work? I can share a one-page note and reproducible synthetic examples.

### Credit and disclosure

Use human authors who make substantive contributions, approve the paper and accept responsibility. Disclose relevant affiliations, advocacy, sources of support and software roles. [Social Choice and Welfare’s author guidelines](https://link.springer.com/journal/355/submission-guidelines) exclude language models from authorship and request documentation of substantive use.

Draft disclosure for review — “OpenAI Codex assisted with exploratory study design, pilot implementation, literature searches, simulated data analysis, critical review and drafting.” Add other tools only for work actually used. Record versions and dates, check every claim and citation, and document human verification before submission.

## 10. Reproduce and extend the work

### Two code bases and one new experiment

The [STAR Voting Hub](https://masiarek.github.io/star-voting-library/hub/) links the projects. The existing [Election Search repository](https://github.com/masiarek/election-search/tree/7a4d2d9a6bbae473d93faa90625cf5a9cb19dd0d) contains the public reference experiment and its [saved results](https://github.com/masiarek/election-search/blob/7a4d2d9a6bbae473d93faa90625cf5a9cb19dd0d/reference/benchmarks.json). The new pilot uses the [STAR engine](https://github.com/masiarek/star-tabulation/tree/40ef9c387138b923dd7a38f0b6a46416f75f9077) from the same revision as that project. The 20-candidate extension is in this package.

**Repeat everything.** With Rust, Cargo and Python 3 installed, run `python3 check_all.py` inside the supplied folder. Cargo downloads pinned dependencies on first use. The script regenerates the pilot, checks saved counts and tests both follow-up analyses. The seed is 20261222. A second machine should repeat the run before submission.

| File | Purpose |
|---|---|
| `Explore.html` | Local charts, field-size comparisons and Yee diagrams |
| `src/main.rs` and `Cargo.lock` | Generator, counting rules, tests and dependency revisions |
| `data/trials.csv.gz` | Candidate winners, draw flags and rankings experiment by family |
| `data/results.csv` and `data/net.csv` | Aggregate outcomes and paired change in agreement |
| `data/paired.csv` and `data/bands.csv` | Entry contrasts and field ranges |
| `data/welfare.csv` and `data/entry.csv` | Separate exploratory follow-ups |
| `README.md` | Exact commands, definitions and reproducibility notes |

**Checks already performed.** The public benchmark was regenerated and matched its archived file. The extension checked sampled counts against Election Search. Both programs call the same STAR engine. This is a compatibility check. The separate two-candidate calculation checks a special case. A second Codex session reviewed the design and recomputed boundary contrasts from the original trial file. Human peer review is still needed.

**Before release.** Keep the editable manuscript in Word or a private Google Doc for comments. Tag the exact code, tables and scripts on GitHub, archive the release, record a persistent link in the manuscript and document any changes since registration. Keep names, correspondence and real ballots out of the research package. Check the venue’s anonymous-review rules first.

