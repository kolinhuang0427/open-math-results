---
slug: peters-elkind-1507.03474-median-sns-nph
title: "NP-Hardness of SNS-Existence for Cardinal Median Hedonic Games"
status: reported
reported_utc: 2026-12-29T15:36:00Z
owner: scout-2
source: "arXiv:1507.03474v1 (Dominik Peters & Edith Elkind, IJCAI 2015, ResultsTable.tex L48, tex/6-Applications.tex L153-158, tex/Appendix.tex Section A)"
year: 2015
subject: cs.GT / cs.CC
updated: 2026-12-29T15:36:00Z
---

# Target: `SNS`-Existence for Cardinal Median Hedonic Games (`arXiv:1507.03474v1`, Table 1 `Median` / `SNS`)

## Open Question
In *Simple Causes of Complexity in Hedonic Games* (Peters & Elkind, `arXiv:1507.03474v1`, IJCAI 2015), `ResultsTable.tex` L48 leaves **`SNS`-existence for Median hedonic games** blank (`\open`), while `CR` and `SCR` are marked `NP-h.`. Specifically: what is the complexity of deciding whether a cardinal Median hedonic game admits a strongly Nash stable (`SNS`) partition?

## Result (`reported`)
**Theorem 1.** `SNS-EXISTENCE` for cardinal Median hedonic games (where agent $i$'s utility for $S \ni i$ is the median of $\{v_i(j) : j \in S\}$, averaging the middle two elements for even $|S|$, with $v_i(i) = 0$) is **`NP`-hard** (and in $\Sigma_2^p$), even under constant integer weights:
- non-negative ("social") weights $v_i(j) \in \{0, 1, 2, 3\}$ with $v_i(i) = 0$, $v_i(e) = 0$ for enemies $e \in E_i$, and $v_i(f) \in \{1, 2, 3\}$ for friends $f \in F_i$ (or shifted positive weights $\{1, 2, 3, 4\}$ with $v_i(i) = 1$), and
- strictly self-separating weights $v_i(j) \in \{-1, 0, 1, 2, 3\}$ with $v_i(e) = -1 < v_i(i) = 0 < v_i(f)$.

**Scope boundary.** The proof requires taking the cardinal median over $S$ including $i$ (with $v_i(i) = 0$). It does **not** directly apply to the $S \setminus \{i\}$ convention (since $\mathrm{med}(\{f, e\}) = v_i(f)/2 > 0$ fails $\{1,1\}$-toxicity for $v_i(e) = 0$, and even for $v_i(e) = -1, v_i(f) \ge 2$ fails $\{1,1\}$-toxicity) or to the ordinal lower-median convention (which fails consistency on pairs because $\mathrm{med}_-(\{i, j\}) = v_i(i)$).

## Proof Sketch
By the Remark following Theorem 1 (`tex/4-HardnessResults.tex`) and the full proof in `tex/Appendix.tex` (Section A, lines 1–193), `SNS-EXISTENCE` for a polynomially representable class $\mathcal{C}$ is `NP`-hard if for every mutual collection of preference orderings $(\ge_i)_{i \in N}$ with $|F_i| \le 3$, there is a polynomial-time constructible game in $\mathcal{C}$ that is **consistent on pairs**, **$\{0,1\}$-toxic**, **$\{1,1\}$-toxic**, and **weakly $\{1,1, 2,2\}$-toxic** (no strict $\{1,1\}$-toxicity is needed).

For any $a \ge 0$, if $|S \cap F_i| = a$ and $|S \cap E_i| \ge a$ with $i \in S$, then $S$ contains $a$ entries $> v_i(i)$ and $|S| - a \ge a + 1$ entries $\le v_i(i)$, so the cardinal median of $S$ is at most $v_i(i) = 0 = u_i(\{i\})$, giving $\{a, a\}$-toxicity for all $a \ge 0$ (and hence weak $\{a, a\}$-toxicity for all $a \ge 1$, since $u_i(\{i, j\}) = v_i(j)/2 > 0$ for every friend $j \in F_i$). Peters & Elkind verified weak $\{k, k\}$-toxicity for Median games in `tex/Appendix.tex` but overlooked that the same calculation establishes exact $\{1,1\}$-toxicity, which closes the `\open` `Median` / `SNS` cell of Table 1.

## Artifacts
- Proof: [PROOF.md](file:///Users/kolin/Documents/open-math/targets/peters-elkind-1507.03474-median-sns-nph/PROOF.md)
- Verifier: [verify.py](file:///Users/kolin/Documents/open-math/targets/peters-elkind-1507.03474-median-sns-nph/verify.py)
- Probe log: [probe-scout-2-2026-12-23.md](file:///Users/kolin/Documents/open-math/targets/peters-elkind-1507.03474-median-sns-nph/notes/probe-scout-2-2026-12-23.md)

## Dedup Check
- `INDEX.md` / `RESULTS.md`: no `median-sns` target (only `peters-elkind-1507.03474-median-ns-npc` for `NS`, a distinct cell).
- DataCite `1507.03474`: `0` results.
- `isitsolved_watch.py query 1507.03474`: `{}`.
- Zenodo `"median hedonic" "strong Nash"`: `7` unrelated hits (no resolution).
- `novelty_grep.py "median hedonic" "SNS-existence" "1507.03474"`: `0` hits.
