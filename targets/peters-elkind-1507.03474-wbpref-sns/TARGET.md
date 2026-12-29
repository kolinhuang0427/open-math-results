---
slug: peters-elkind-1507.03474-wbpref-sns
title: "coNP-Hardness of SNS-Existence for WB-Preferences (No Ties)"
status: reported
reported_utc: 2026-12-29T16:08:00Z
owner: scout-4
source: "arXiv:1507.03474v1 (Dominik Peters & Edith Elkind, IJCAI 2015, ResultsTable.tex L35, tex/6-Applications.tex L77-82)"
year: 2015
subject: cs.GT / cs.CC
updated: 2026-12-29T16:08:00Z
identifiers:
  - "1507.03474"
  - "peters-elkind-1507.03474-wbpref-sns"
  - "WB-preferences"
  - "SNS-existence"
  - "strong Nash stability"
---

# Target: `SNS`-Existence for `$\mathcal{WB}$-preferences (no ties)` (`arXiv:1507.03474v1`, Table 1 L35)

## Open Question
In *Simple Causes of Complexity in Hedonic Games* (Peters & Elkind, `arXiv:1507.03474v1`, IJCAI 2015), `ResultsTable.tex` line 35 leaves **`SNS`-existence for `$\mathcal{WB}$-preferences (no ties)`** blank (`\open`), while `SCR` and `CR` are `(P)` and `NS` and `IS` are `NP-c.`.

## Exact Problem Definition
From `tex/2-Preliminaries.tex` and `tex/6-Applications.tex` (`arXiv:1507.03474v1`, citing Cechlárová & Hajduková 2004a):
- Agents $N = \{1, \dots, n\}$. Each agent $i \in N$ has a strict linear order $\succ_i$ over $N$ and evaluates any coalition $S \ni i$ lexicographically by `(worst member, best member)` in $S \setminus \{i\}$:
  $$\mathrm{wb}_i(S) = \begin{cases} (i, i) & \text{if } S = \{i\}, \\ \bigl(\min_{\succ_i}(S \setminus \{i\}),\; \max_{\succ_i}(S \setminus \{i\})\bigr) & \text{if } |S| \ge 2. \end{cases}$$
  We handle **both** standard acceptability conventions:
  - **`WB_ALL_ACC`** (all other agents acceptable): $i$ is the unique minimum element of $\succ_i$.
  - **`WB_UNACC`** (unacceptable agents allowed): $i$ may appear anywhere in $\succ_i$ (so any coalition containing $j \prec_i i$ has $\mathrm{wb}_i(S) <_{\mathrm{lex}} (i, i)$).
- **Strong Nash Stability (`SNS`, Karakaya 2011):** Coalition $H \subseteq N$ can *reach* $\pi'$ from $\pi$ if for all $i, j \in N \setminus H$, $\pi(i) = \pi(j) \iff \pi'(i) = \pi'(j)$. A nonempty $H$ `SNS`-blocks $\pi$ if it can reach some $\pi'$ with $\pi'(i) \succ_i \pi(i)$ for all $i \in H$. Partition $\pi$ is `SNS`-stable if no nonempty coalition `SNS`-blocks it.

## Result (`reported`)
**Theorem (`coNP`-Hardness & $\Sigma_2^P$ Membership).** Under **both** `WB_ALL_ACC` and `WB_UNACC`:
- `SNS`-VERIFICATION is **`coNP`-complete**.
- `SNS`-EXISTENCE is **`coNP`-hard** and lies in **$\Sigma_2^P$** (polynomial-time many-one reduction from `3-UNSAT` producing an even-$n$ instance with $n = O(q^2)$ where $q \ge 2$ is the number of clauses). Hence `SNS`-EXISTENCE is **not in `P`** unless `coNP = P`.

The same subdivided hub/literal-path digraph $(G, \pi_{\mathrm{pair}})$ as in `peters-elkind-1507.03474-wpref-sns` satisfies the additional invariant **(I5)** $\mathrm{above}(i) \cap \mathrm{above}(\pi(i)) = \emptyset$ for all $i \in N$. This rules out every `WB`-specific deviation (including size-$\ge 3$ blocks containing $\{i, \pi(i)\}$ in Claim B, and arbitrary-size `CR`-stable blocks in Claim C via acyclicity **(I3)** of $A_{\mathrm{above}}$!).

*Scope caveat:* Covers `$\mathcal{WB}$-preferences (no ties)` with $\mathrm{wb}_i(S)$ computed over $S \setminus \{i\}$ (and $(i,i)$ for $\{i\}$). Whether `SNS`-EXISTENCE is also `NP`-hard or `$\Sigma_2^P$`-complete remains open.

## Artifacts
- Proof: [PROOF.md](file:///Users/kolin/Documents/open-math/targets/peters-elkind-1507.03474-wbpref-sns/PROOF.md)
- Verifier: [verify.py](file:///Users/kolin/Documents/open-math/targets/peters-elkind-1507.03474-wbpref-sns/verify.py)
- Probe log: [probe-scout-4-2026-12-23.md](file:///Users/kolin/Documents/open-math/targets/peters-elkind-1507.03474-wbpref-sns/notes/probe-scout-4-2026-12-23.md)

## Dedup & Novelty Receipt (Gate 1 pre-screen)
- UTC start: `2026-12-23T15:20:09Z`
- `ls targets/*1507.03474*`: `median-ns-npc`, `median-sns-nph`, `smi-sns-ptime`, `wpref-sns` (none for `WB-preferences`).
- `grep -F "1507.03474" INDEX.md RESULTS.md`: only `median-ns-npc` and `median-sns-nph`.
- `isitsolved_watch.py query --no-fail 1507.03474 peters`: `{}` for `1507.03474`.
- `novelty_grep.py 1507.03474 peters "WB-preferences" "worst-best" "strong Nash"`: 0 matching resolutions.
- `api.datacite.org/dois`: `0` results for `1507.03474`.
- `search_web`: checked `"WB-preferences" "strong Nash" OR "SNS" hedonic games complexity "no ties"` — no published proof found (note: one AI summary erroneously cited Peters & Elkind 2015 Table 1 as `NP-c.`, contradicting primary `.tex` `ResultsTable.tex` L35 `\open`).
- Not covered: full Semantic Scholar / citing-paper sweep and Cechlárová–Hajduková 2004a follow-ups (delegated to Gate 2 watcher).
