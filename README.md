# STAR and RCV-IRV • Synthetic pilot

**[Open the interactive report](https://masiarek.github.io/star-irv-study/Explore.html)** · [Read the research plan](Study-plan.md) · [Read a review of this pilot](https://github.com/masiarek/star-voting-research-topics/blob/master/reviews/star_irv_study_review.md)

**A newer version exists.** [When do STAR and RCV-IRV agree?](https://masiarek.github.io/star-voting-library/06_Other/simulations/winner_agreement/index.html) in the STAR Voting Library continues this study with robustness checks and proofs. This repository keeps the original pilot.

**An exploratory pilot, not a finding.** It was built with AI assistants and has had no human peer review. The review lists what to change before relying on it, starting with how voters use the star scale.

**Free to use.** Take it, change it and publish your own study under your own name. No permission or credit is needed. The code is under the [MIT licence](LICENSE), and its condition of keeping the copyright notice is waived for the material in this repository. The linked projects keep their own licences.

## What it studies

[STAR](https://masiarek.github.io/star-voting-library/01_STAR/01_Learn/STAR_start_here.html) uses star scores and an automatic runoff between two finalists. [RCV-IRV](https://masiarek.github.io/star-voting-library/06_Other/RCV_IRV/concepts/RCV-IRV-confusing-name.html) is the instant runoff form of ranked choice voting. We use complete rankings. The study compares winners and measures sensitivity to equal-score assumptions.

All ballots are synthetic. This exploratory archive has no participant data. The new code is in this repository. The public [Election Search](https://github.com/masiarek/election-search/tree/7a4d2d9a6bbae473d93faa90625cf5a9cb19dd0d) project and [STAR tabulator](https://github.com/masiarek/star-tabulation/tree/40ef9c387138b923dd7a38f0b6a46416f75f9077) are pinned dependencies.

## Reproduction

Clone or download this repository. In its top folder use Python 3.9 or later, Rust with the 2024 edition, Cargo and an internet connection for the first build. No external Python packages are needed for the results. Keep Python assertions enabled.

```sh
python3 check_all.py
```

This checks Rust tests, the analytic control, all pilot tables, individual trials, maps and both exploratory extensions. It compares data from a temporary directory against included files. To check a five-family subset of the primary simulation use `python3 reproduce.py --quick`. To run just the primary study use `python3 reproduce.py`. Use `python3 build_view.py` to rebuild the local HTML from the CSVs and template. The Word, research plan and handout are edited companion documents.

Run from a clean folder with the original files, as some checks read the bundled tables. For a separate raw export, use the following commands.

```sh
cargo run --release --locked -- 1000 > fresh-trials.csv
cargo run --release --locked -- maps > fresh-map.csv
cargo run --release --locked -- entry > fresh-entry.csv
cargo run --release --locked -- welfare > fresh-welfare.csv
```

The public benchmark is separate. To regenerate it, run these commands in a new folder.

```sh
git clone https://github.com/masiarek/election-search.git
cd election-search
git checkout --detach 7a4d2d9a6bbae473d93faa90625cf5a9cb19dd0d
cargo run --release --locked --example benchmarks > regenerated.json
cmp regenerated.json reference/benchmarks.json
```

Environment versions used in this pilot appear in ENVIRONMENT.txt. The code uses double-precision arithmetic, logarithms and trigonometric functions. Exact checks passed locally. On other architectures check any differences before relying on the same digits. The public benchmark and the pilot implement different designs.

## Design and counts

- The fixed seed is 20261222. ChaCha12 supplies the pseudorandom values. A stream number is 16 times the family identifier plus a channel. Channels 0 and 1 generate candidates and voters, 2 is the main count lottery, 3 the common ballot order, 4 the 32 voter-specific completion orders, 5 the second count lottery and 6 the illustration offsets.
- A family is one electorate and an ordered draw of 20 candidates. Candidate counts 2 through 20 are prefixes. A family ID is a billion times the model code plus a million times the voter count plus the trial number. Model codes are 0 for independent preferences, 1 for positions on one line and 2 for both grouped models. Only the two grouped models share voters and candidates by construction. Four model settings × two voter sizes × 1,000 trials × 19 field sizes produce 152,000 rows. There are 6,000 distinct underlying family IDs. Treat repeated measurements as paired.
- The main STAR engine adds scores, selects two finalists and gives one runoff vote to the higher-scored finalist on each ballot. Equal support gives neither a preference vote. Ties for advancement use head-to-head wins among tied candidates, five-star counts, then priority. A tied runoff uses total stars, five-star counts, then priority. This uses the pinned engine, with no claim of equivalence to every BetterVoting setting. Flat scores add the same amount to every candidate.
- RCV-IRV checks majority before each elimination. It removes only one last-place candidate per round. Under ties the **later** candidate in the randomized count priority is removed. Earlier priority wins a final STAR draw. The priority is independent of all ballot orderings, shared across rules and fixed across candidate counts. The alternate draw replaces that priority everywhere. Zero-vote ties cannot change later transfers. An unresolved-count sensitivity analysis replicates stopping before any necessary draw, including at zero votes. Two draws cannot enumerate every possible elimination path.
- For the first five trials per setting, original, common and first shuffled orders are checked against Election Search before any draw. This checks compatibility with a shared STAR dependency. The independent calculation in controls.py tests the two-candidate model. It uses an odd electorate, binomially distributed tied ballots and equally likely preferences within them.
- Reference conditions, formulas, costs of assumptions and methodological caveats are in Study-plan.md. The physical coordinate scale is arbitrary. The overlap treatment changes both dispersion and the distribution of rounded scores.

## Table guide

| File in data | Interpretation |
|---|---|
| benchmarks.json | Unmodified public study data using seed 42 |
| trials.csv.gz | All 152,000 rows in family order. Candidate identifiers start at zero. f1 and f2 are the finalists in ID order. native uses the unrounded ranking. common uses one common order within equal scores. r1 to r32 are winners after independent within-ballot shuffles. alt1 to alt32 count those same rankings with the second priority. A lot flag means a tie used the count order. positive flags an RCV-IRV elimination tie above zero. repeated and tied_top count ballots. |
| results.csv | Counts per model, voter count and field size. agree uses native rankings. both_decided excludes any STAR draw or RCV-IRV last tie. shuffle_flips counts RCV-IRV winner changes out of 32,000. shuffle_gains and shuffle_losses refer to disagreement. shuffle_lot_flips counts changes when only count priority varies. common_alt counts agreement. The two-shuffle estimate uses all distinct pairs of completions per election. |
| net.csv | Agreement after shuffling minus original agreement in percentage points. The interval uses one paired average per family. |
| paired.csv | Disagreement changes from k−1 to k, and from tighter to wider voter groups. Gains and losses are counts. |
| bands.csv | Average over equally weighted candidate counts inside each family. Intervals apply to disagreement. |
| boundary.csv | The change from 6 to 7 minus the mean change from 5 to 6 and 7 to 8. Intervals are pointwise and exploratory across 16 contrasts. |
| overlap.csv | Change in sensitivity to completing equal scores in the wider groups minus the tighter groups. |
| map.csv | Five candidate counts, two spreads and 81 × 81 translated voter centers. Grid indices i and j map to (i/40−1, 1−j/40). One centered Gaussian sample of 101 voters, one fixed layout, one shuffle. |
| welfare.csv | Optional raw preference gaps by method, for all elections and when the two winners differ. Deltas are STAR minus RCV-IRV. Low and high columns use paired gaps. Average the worst 10% separately per winner, weighting the last observation fractionally. |
| entry.csv | Separate screen for a newcomer in the previous winner’s group who splits first choices. The shared prior winner must lose to an outsider. Eligible denominator is split. The final three columns require the same prior winner across both draws, then count outsider wins under both. Group identity comes from the generating center. |

The 32 shuffles do not create 32 independent electorates. All intervals express simulation uncertainty under a model. The samples cannot recover private preferences, prove universal stability or measure the public’s actual satisfaction.

