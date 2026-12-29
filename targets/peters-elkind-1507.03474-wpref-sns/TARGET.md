---
slug: peters-elkind-1507.03474-wpref-sns
title: "coNP-Hardness of SNS-Existence for W-Preferences (No Ties)"
status: reported
reported_utc: 2026-12-29T16:08:00Z
owner: scout-4
source: "arXiv:1507.03474v1 (Dominik Peters & Edith Elkind, IJCAI 2015, ResultsTable.tex L31, tex/6-Applications.tex L65-75)"
year: 2015
subject: cs.GT / cs.CC
updated: 2026-12-29T16:08:00Z
identifiers:
  - "1507.03474"
  - "peters-elkind-1507.03474-wpref-sns"
  - "W-preferences"
  - "SNS-existence"
  - "strong Nash stability"
---

# Target: `SNS`-Existence for `$\mathcal{W}$-preferences (no ties)` (`arXiv:1507.03474v1`, Table 1 L31)

## Open Question
In *Simple Causes of Complexity in Hedonic Games* (Peters & Elkind, `arXiv:1507.03474v1`, IJCAI 2015), `ResultsTable.tex` line 31 leaves **`SNS`-existence for `$\mathcal{W}$-preferences (no ties)`** blank (`\open`), while `SCR` and `CR` are `(P)` and `NS` and `IS` are `NP-c.`.

## Exact Problem Definition
From `tex/2-Preliminaries.tex` and `tex/6-Applications.tex` (`arXiv:1507.03474v1`):
- Agents $N = \{1, \dots, n\}$. Each agent $i \in N$ has a strict total order $\succ_i$ over $N$ and evaluates any coalition $S \ni i$ by $w_i(i) = i$ (if $S = \{i\}$) and $w_i(S) = \min_{\succ_i}(S \setminus \{i\})$ (if $|S| \ge 2$). We handle **both** standard acceptability conventions:
  - **`W_ALL_ACC`** (all other agents acceptable): $i$ is the unique minimum element of $\succ_i$.
  - **`W_UNACC`** (unacceptable agents allowed): $i$ occupies any position in $\succ_i$. *(Audit nit `N1`: an earlier unused parenthetical here and at `PROOF.md:L16` claiming equivalence with $w_i(S) = \min_{\succ_i}(S)$ is false and struck — the proof and `verify.py` consistently use $w_i(\{i\}) = i$ and $w_i(S) = \min_{\succ_i}(S \setminus \{i\})$ for $|S| \ge 2$.)*
- **Strong Nash Stability (`SNS`, Karakaya 2011):** Coalition $H \subseteq N$ can *reach* partition $\pi'$ from $\pi$ if for all $i, j \in N \setminus H$, $\pi(i) = \pi(j) \iff \pi'(i) = \pi'(j)$. A nonempty coalition $H$ `SNS`-blocks $\pi$ if it can reach some $\pi'$ with $\pi'(i) \succ_i \pi(i)$ for all $i \in H$. Partition $\pi$ is `SNS`-stable if no nonempty coalition `SNS`-blocks it. (Note: in `HasseDiagram.tex`, `SNS` implies `SIS`, `CR`, `NS`, `IS`, `IR`, and does **not** imply `SCR`; size-3 directed-cycle coalitions can be `SNS`-stable and are explicitly handled in our proof!)

## Result (`reported`)
**Theorem 1 (Structure & Matching Characterization).** In any `$\mathcal{W}$-preference` game with strict individual rankings (under either `W_ALL_ACC` or `W_UNACC`):
- Every coalition in any `SNS`-stable (indeed `CR`-stable) partition has size $\le 3$, and any size-3 coalition $\{a, b, c\}$ satisfies $w_a = b \prec_a c$, $w_b = c \prec_b a$, $w_c = a \prec_c b$ (a directed 3-cycle of worst members).
- A **matching** $\pi$ (all blocks of size $\le 2$, writing $\pi(i)=i$ if unmatched) is `SNS`-stable **if and only if**: (1) $\pi$ is individually rational and a stable matching of the mutual-acceptability Stable Roommates instance `SRI`, (2) $\pi$ is `NS`-stable, and (3) the partner-envy digraph $D(\pi) = (M_\pi, \{i \to j : i \neq j,\, \pi(j) \succ_i \pi(i)\})$ on matched agents $M_\pi$ contains **no** directed cycle using at most one vertex from each matched pair $\{a, \pi(a)\} \in \pi$.

**Theorem 2 (`coNP`-Hardness & $\Sigma_2^P$ Membership).** Under **both** `W_ALL_ACC` and `W_UNACC`:
- `SNS`-VERIFICATION is **`coNP`-complete**.
- `SNS`-EXISTENCE is **`coNP`-hard** and lies in **$\Sigma_2^P$** (polynomial-time many-one reduction from `3-UNSAT` producing an even-$n$ instance with $n = O(q^2)$ where $q$ is the number of clauses). In the reduction instance, **every** `CR`-stable (hence `SNS`-stable) partition $\mu \neq \pi$ — including partitions with size-3 coalitions — is `SNS`-blocked by $W = \{i \in N : \pi(i) \succ_i w_i(\mu)\}$, while $\pi$ is `SNS`-stable iff the `3-CNF` is unsatisfiable. Hence `SNS`-EXISTENCE is **not in `P`** unless `coNP = P`.

*Scope caveat:* Covers `$\mathcal{W}$-preferences (no ties)` (strict individual rankings; ties between distinct coalitions with the same worst member are intrinsic to `$\mathcal{W}$-preferences`). Does not cover `$\mathcal{WB}$-preferences`. Whether `SNS`-EXISTENCE is also `NP`-hard or `$\Sigma_2^P$`-complete remains open.

## Artifacts
- Proof: [PROOF.md](file:///Users/kolin/Documents/open-math/targets/peters-elkind-1507.03474-wpref-sns/PROOF.md)
- Verifier: [verify.py](file:///Users/kolin/Documents/open-math/targets/peters-elkind-1507.03474-wpref-sns/verify.py)
- Probe log: [probe-scout-4-2026-12-23.md](file:///Users/kolin/Documents/open-math/targets/peters-elkind-1507.03474-wpref-sns/notes/probe-scout-4-2026-12-23.md)

## Dedup & Novelty Receipt (Gate 1 pre-screen)
- UTC start: `2026-12-23T15:09:34Z`
- `ls targets/*1507.03474*`: only `median-ns-npc`, `median-sns-nph`, `smi-sns-ptime`.
- `grep -F "1507.03474" INDEX.md RESULTS.md`: only `median-ns-npc` and `median-sns-nph`.
- `isitsolved_watch.py query --no-fail 1507.03474 peters`: `{}` for `1507.03474`; unrelated entries for `peters`.
- `novelty_grep.py 1507.03474 peters "W-preferences" "strong Nash" "WB-preferences"`: 0 matching resolutions.
- `api.datacite.org/dois`: `0` results for `1507.03474` and `"W-preferences" "strong Nash"`.
- `search_web`: 3 queries checked; no published proof found (one AI summary misattributed `W-preferences (no ties)` `SNS` NP-completeness to Peters & Elkind 2015, contradicting `ResultsTable.tex` L31 `\open`).
- Not covered: full Semantic Scholar / citing-paper sweep (delegated to Gate 2 watcher).
