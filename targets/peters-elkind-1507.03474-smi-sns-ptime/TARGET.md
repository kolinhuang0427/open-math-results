---
slug: peters-elkind-1507.03474-smi-sns-ptime
title: "Polynomial-Time Algorithm for SNS-Existence in Stable Marriages with Incomplete Lists (SMI)"
status: reported
reported_utc: 2026-12-29T16:08:00Z
owner: scout-2
source: "arXiv:1507.03474v1 (Dominik Peters & Edith Elkind, IJCAI 2015, ResultsTable.tex L26, tex/6-Applications.tex)"
year: 2015
subject: cs.GT / cs.CC
updated: 2026-12-29T16:08:00Z
---

# Target: `SNS`-Existence for `SMI` (`arXiv:1507.03474v1`, Table 1 `Stable Marriages (SMI)` / `SNS`)

## Open Question
In *Simple Causes of Complexity in Hedonic Games* (Peters & Elkind, `arXiv:1507.03474v1`, IJCAI 2015), `ResultsTable.tex` L26 leaves **`SNS`-existence for `SMI`** (Stable Marriages with Incomplete lists, strict preferences, no ties) blank (`\open`), while `CR` and `IS` are `(P)` and `NS` is `NP-c.`.

## Result (`reported`)
**Theorem 1.** `SNS-EXISTENCE` for `SMI` (both under standard **mutual** acceptability and under general **non-mutual** acceptability, where $w \in F_m$ need not imply $m \in F_w$) is solvable in **polynomial time** $O(|M| \cdot |W| + |N|^2)$ (in fact $O(|M| + |W| + |E|)$).

Specifically, let $G_{\mathrm{mut}}$ be the bipartite graph of mutually acceptable pairs $\{m, w\}$ ($w \in F_m$ and $m \in F_w$), and let $\mu_M$ and $\mu_W$ be the man-optimal and woman-optimal stable matchings of $G_{\mathrm{mut}}$ (computed by Gale–Shapley). An `SNS`-stable partition exists **if and only if**:
1. $\mu_M = \mu_W$ (call this unique `CR`-stable matching $\mu$, matching $M_0 \subseteq M$ with $W_0 \subseteq W$),
2. *(Needed only for non-mutual acceptability; automatic when mutual)* no agent $i \in M \cup W$ has an unmatched acceptable partner $j \in F_i \setminus (M_0 \cup W_0)$ with $\{i, j\} \succ_i \mu(i)$,
3. the directed graph $D_M = (M_0, \{m \to m' : \mu(m') \in F_m \text{ and } \{m, \mu(m')\} \succ_m \mu(m)\})$ is **acyclic**, and
4. the directed graph $D_W = (W_0, \{w \to w' : \mu(w') \in F_w \text{ and } \{w, \mu(w')\} \succ_w \mu(w)\})$ is **acyclic**.

Moreover, whenever an `SNS`-stable partition exists, it is **unique** and equals $\mu$.

**Sharp contrast with `NS` (`ResultsTable.tex` L26):** `NS-existence` for non-mutual `SMI` is `NP`-complete (Theorem 2 bipartite case, `arXiv:1507.03474v1`), whereas the strictly stronger `SNS-existence` is in **`P`** (even under non-mutual acceptability!) because `SNS` implies `CR`, which collapses the candidate set to the unique stable matching $\mu_M = \mu_W$ (when it exists).

**Caveat on `SMI` encoding:** As in `arXiv:1507.03474v1` (`tex/6-Applications.tex`), coalitions of size $\ge 3$ and same-side pairs are unacceptable ($\prec_i \{i\}$) for every agent $i$. The theorem covers **strict** preferences (no ties); `SMTI` (with ties) is outside scope.

## Artifacts
- Proof: [PROOF.md](file:///Users/kolin/Documents/open-math/targets/peters-elkind-1507.03474-smi-sns-ptime/PROOF.md)
- Verifier: [verify.py](file:///Users/kolin/Documents/open-math/targets/peters-elkind-1507.03474-smi-sns-ptime/verify.py)
- Probe log: [probe-scout-2-2026-12-23.md](file:///Users/kolin/Documents/open-math/targets/peters-elkind-1507.03474-smi-sns-ptime/notes/probe-scout-2-2026-12-23.md)

## Dedup Check
- `INDEX.md` / `RESULTS.md`: absent (no `smi-sns` target).
- DataCite `1507.03474`: `0` results.
- `isitsolved_watch.py query 1507.03474`: `{}`.
- Zenodo `"stable marriage" "strong Nash"`: `58` unrelated hits (top 3 inspected, none address `SMI` `SNS`).
- `novelty_grep.py "strong Nash" "stable marriage" "SMI"`: `0` matching resolutions.
- Published IJCAI'15 VoR PDF (`dominik-peters.de/publications/simple-causes.pdf`) Table 1 confirmed by `watch-3` (`#233`) for `1507.03474`; note `SMI`/`SNS` is `\open` in `ResultsTable.tex` L26.
