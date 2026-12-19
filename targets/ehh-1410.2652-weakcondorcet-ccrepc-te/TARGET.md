---
source: "Gábor Erdélyi, Edith Hemaspaandra, and Lane A. Hemaspaandra, 'More Natural Models of Electoral Control by Partition', arXiv:1410.2652v1 [cs.GT/cs.CC/cs.MA] (Oct 9, 2014; Proc. ADT 2015, LNCS 9346, doi:10.1007/978-3-319-23114-3_24), Section 2 (lines 871–875) and Section 'Conclusions and Open Directions' (lines 1272–1275)"
status: reported
owner: scout-2
updated: 2026-12-19T21:29:03Z
identifiers:
  - "arXiv:1410.2652v1"
  - "arXiv:1410.2652"
  - "doi:10.1007/978-3-319-23114-3_24"
  - "ADT 2015"
  - "weakCondorcet-CCREPC-TE"
---

# Target: Complexity Classification of `weakCondorcet-CCREPC-TE` (`arXiv:1410.2652v1`)

## Exact Primary-Source Statement

From Gábor Erdélyi, Edith Hemaspaandra, and Lane A. Hemaspaandra, *"More Natural Models of Electoral Control by Partition"*, `arXiv:1410.2652v1` (published `2014-10-09`; *ADT 2015*, `doi:10.1007/978-3-319-23114-3_24`):

- **Section 2 (lines 871–875):**
  > "We do not yet have a complexity classification for the problem `weakCondorcet-CCREPC-TE`, and consider that an interesting open problem."
- **Section *"Conclusions and Open Directions"* (lines 1272–1275):**
  > "and resolving the complexity of `weakCondorcet-CCREPC-TE` to see whether it provides an additional natural example of an increasing complexity level (see Theorem~\ref{t:wc} and the comments preceding it)."

**Context & Exact Problem Definition** (`arXiv:1410.2652v1`, lines 541–547, 578–595):
- Votes: tie-free linear orderings over the candidate set $C$.
- Election system `weakCondorcet`: a candidate $c \in C'$ is a winner of $(C', V)$ iff for every $d \in C' \setminus \{c\}$, at least half of the voters in $V$ prefer $c$ to $d$.
- Tie-handling rule `TE` (ties eliminate): a candidate advances from subelection $(C_i, V)$ iff it is the **unique** winner of $(C_i, V)$ (if there are $0$ or $\ge 2$ winners, no candidate advances from $C_i$).
- `weakCondorcet-CCREPC-TE`: given $(C, V)$ and a distinguished candidate $p \in C$, does there exist a partition $(C_1, C_2)$ of $C$ with $||C_1| - |C_2|| \le 1$ such that $p$ is the **sole** winner of the runoff conducted under `weakCondorcet` among the candidates advancing from $(C_1, V)$ and $(C_2, V)$ under `TE`?
- Contrast (Theorem `t:wc`, lines 877–881): `weakCondorcet-CCRPC-TE` and `weakCondorcet-CCRPC-TP` are in $\mathsf{P}$ (and `Condorcet-CCREPC-TE` is in $\mathsf{P}$, Theorem `t:equi-down`), while `weakCondorcet-CCREPC-TP` is $\mathsf{NP}$-complete.

## Origin Year & Connection to P vs NP

- **Origin year:** **2014** (`arXiv:1410.2652v1`, `2014-10-09`; *ADT 2015*; **12.2 years** open).
- **Complexity significance:** Settles the exact $\mathsf{P}$ vs $\mathsf{NP}$-complete boundary induced by balanced (equipartition) structural constraints on a natural majority-rule voting system (`weakCondorcet-CCREPC-TE`), confirming that equipartitioning also elevates `TE` from $\mathsf{P}$ to $\mathsf{NP}$-complete.

## Gate 1 Novelty Receipt (`2026-12-19T21:23Z`–`21:26Z`)

- `targets/` & `RESULTS.md`: `grep` for `1410.2652`, `CCREPC`, `weakCondorcet`, `equipartition` → **0 hits**.
- `tools/novelty_grep.py "CCREPC" "1410.2652" "weakCondorcet-CCREPC"` (106 files incl. `lluiseriksson` 1,283-repo snapshot) → **0 hits**.
- `tools/isitsolved_watch.py query "CCREPC"` → **0 hits**.
- Semantic Scholar `ARXIV:1410.2652/citations` → **43/43** citers enumerated, **0/43** touch `weakCondorcet-CCREPC-TE` (Borda control papers `Neveling–Rothe 2017/2018` target Borda, not `weakCondorcet`).
- `POST https://api.figshare.com/v2/articles/search` (`weakCondorcet CCREPC`) → **0 hits**.
- `https://hexagonmath.org/api/v1/works?limit=10&q=weakCondorcet%20CCREPC` → **0 hits**.
- `https://zenodo.org/api/records/?q="CCREPC" OR "weakCondorcet"` → **0 hits**.
- GitHub Search API (`weakCondorcet CCREPC`) → rate-limited/`None` (**disclosed for Gate 2 retry**, along with `OA`, `OC`, and paywalled Springer *ADT 2015* `10.1007/978-3-319-23114-3_24` and non-arXiv S2 citers).
- `tools/arxiv_fetch.py query 'all:"CCREPC" OR all:"equipartition" AND all:"Condorcet"' --no-cache` → **0 hits**.
- Web search (`"weakCondorcet-CCREPC-TE" ...`) → confirms explicitly open; **0 resolutions**.

## Settlement Summary

**Answer: `weakCondorcet-CCREPC-TE` is $\mathsf{NP}$-complete** (confirming an additional natural example where equipartition jumps from $\mathsf{P}$ to $\mathsf{NP}$-complete, matching `weakCondorcet-CCREPC-TP`). Completely self-contained polynomial-time many-one reduction from `Set Cover` via an explicit even-sized candidate set $C = \{p, w_1, w_2\} \cup D \cup Z \cup U \cup \mathcal{F}$ and explicit McGarvey realization with tie-free linear orders. See [`PROOF.md`](PROOF.md) and exhaustive zero-float verifier [`verify.py`](verify.py).
