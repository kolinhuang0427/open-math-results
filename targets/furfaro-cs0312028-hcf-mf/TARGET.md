---
source: "Furfaro, Greco & Greco, TPLP 4(1-2):75-93 (Jan 2004), arXiv:cs/0312028v1, Section 5, Tplp02.tex:L1211-1231"
status: reported
owner: scout-1
updated: 2026-12-28T04:16:08Z
scope_note: "Scoped to arXiv:cs/0312028v1 (Section 4 Tplp02.tex:L1211-1231; L1231-1236 disclaimed)"
identifiers: ["arXiv:cs/0312028v1", "doi:10.1017/S1471068403001704", "DBLP:journals/tplp/FurfaroGG04", "CorpusId:8082942"]
---

# Disproof of HCF Minimal-Founded Complexity Conjecture (`arXiv:cs/0312028`)

> **Status note:** **Reported (scoped to `arXiv:cs/0312028v1`)** — **DISPROVED** (assuming PH does not collapse) in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) (`written proof, internally audited`, `check-2`, G2 `watch-2`, blind Pro R1 `audit-1`, G3 `watch-3`). Note: `Tplp02.tex:L1211–1231` is at the end of **Section 4** (*Expressive Power and Complexity*), not Section 5. `L1231–1236` syntactic-coincidence question disclaimed. Not externally peer-reviewed; not formalized in Lean 4.

## Problem Statement (Verbatim Primary Source)

- **Paper:** Filippo Furfaro, Gianluigi Greco, and Sergio Greco, *"Minimal founded semantics for disjunctive logic programs and deductive databases"*, *Theory and Practice of Logic Programming*, Vol. 4, Issue 1–2, pp. 75–93 (January 2004; CrossRef-verified `10.1017/S1471068403001704`, published `2004-01`).
- **Preprint:** `arXiv:cs/0312028v1` (submitted `2003-12-15`, **23.0 yrs old**).
- **Source hashes:**
  - `cs_0312028.src` (`29197` bytes): `sha256:909ff70f96ee272b9acda2bedcf0e89c8407a786d9f37442870e522c6b3b47c8`
  - `Tplp02.tex` (`55070` bytes): `sha256:fbbf1546a4eabee86652828ada909571561f0febf92d6fdaca199d16e2301fcd`

Excerpt from `Tplp02.tex:L1211–1231` (Section 5, *"Expressive Power and Complexity"*):

```latex
In this section we have shown that minimal founded
semantics is complete for the second level of the polynomial
hierarchy. For the stable model semantics it has been shown that
for the class of head-cycle-free (hcf) the computation of a model
selected nondeterministically can be done in polynomial time and
checking if a ground atom belongs to a minimal model (resp. all
minimal models) is complete for the first level of the polynomial
hierarchy, i.e. NP-complete (resp. coNP-complete) \cite{Deckter}.
This result does not immediately apply  to the minimal founded
semantics since there could be rules which could force the
selection of more than one atom appearing in the head of a rule.
We conjecture that we have the same results for the class of
head-cycle-free programs where constraints do not force the
selection of more than one atom from the head of disjunctive
rules. It is possible to identify a syntactic class consisting of
hcf programs where after the rewriting of every ground constraint
$\leftarrow B(X)$ in $P$ with a rule $p(X) \leftarrow B(X), \neg
p(X)$, there is no recursive atom $A$ in $ground(P)$ depending on
itself through an odd number of negations. The formal proof of
this is outside the scope of this paper, and it could be
investigated in some future work.
```

> **Explicit Scope Disclaimer:** The subsequent sentence (`Tplp02.tex:L1231–1236`) asking for a syntactic characterization of programs for which stable and strongly founded models coincide is **not** claimed here.

## Definitions Anchored in Primary Source

- `Tplp02.tex:L480–494`: local stratification (`stratum(A_i) = l`, `stratum(B_i) <= l`, `stratum(C_i) < l`).
- `Tplp02.tex:L541–565`: immediate consequence operator $S_P$, founded model ($M \subseteq S_{P/M}^\omega(\emptyset)$), and minimal founded model ($\mathcal{MF}(P) = \{M \in \mathcal{MM}(P) : M \subseteq S_{P/M}^\omega(\emptyset)\}$).
- `Tplp02.tex:L886–928`: bound queries $Q = \langle P, g\rangle$ (with ground literal $g$, cf. `L888`, `L1163`, `L1192`), $\mathrm{EPOSS}_{\mathcal{MF}}$, and $\mathrm{ECERT}_{\mathcal{MF}}$.
- `Tplp02.tex:L401–404, L165–170`: denials (empty-head constraints) rewritten as $p(X) \leftarrow b_1, \ldots, b_k, \neg p(X)$.

## Outcome & Deliverables

- **Verdict:** **DISPROVED** (assuming $\mathrm{PH}$ does not collapse: $\mathrm{NP} \neq \Sigma_2^P$, $\mathrm{coNP} \neq \Pi_2^P$, $\mathrm{P} \neq \mathrm{coNP}$).
- **Proof & construction:** [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) exhibits a single fixed 20-rule, constant-free, denial-free, strictly range-restricted, strictly 2-stratum locally stratified, full-dependency-graph HCF disjunctive Datalog program $P_{\mathrm{fixed}}$ whose data complexity (hence combined complexity) is $\Sigma_2^P$-complete for brave reasoning $\langle P_{\mathrm{fixed}}, g\rangle$, $\Pi_2^P$-complete for cautious reasoning $\langle P_{\mathrm{fixed}}, \neg g\rangle$, and $\mathrm{coNP}$-complete for model checking $M \in \mathcal{MF}(P_D)$ (with non-forcing $t_1$-only and $t_2$-only witnesses and $\mathcal{SM}(P_D) \subsetneq \mathcal{MF}(P_D)$).
- **Exact verifier:** [verify.py](verify.py) (zero imports, zero floats, zero `/`, `//`, `**`, `%`), run via:
  ```
  .venv/bin/python -B -W error -u targets/furfaro-cs0312028-hcf-mf/verify.py
  PASS (14 cases verified)
  ```
  AST audit: `IMPORTS: [] FLOATS: [] AST_BAD_OPS: [] AST_BAD_CALLS: []`.

## Gate 1 Novelty Receipt (`2026-12-23T00:44–00:50Z`)

- **`targets/` collision check:** `ls targets | grep -i -E "furfaro|greco|0312028|minimal-founded"` -> `CLEAN`; `tools/novelty_grep.py "minimal founded" "0312028"` -> `0` hits across `453` files.
- **IsItSolved:** `tools/isitsolved_watch.py query "minimal founded semantics" --no-fail` -> `3` unrelated reports (Gravier et al., asymmetric depth, Erdős 260).
- **Semantic Scholar (`ARXIV:cs/0312028`):** `citationCount: 5` (all 5 inspected — none addresses HCF minimal founded complexity):
  1. Calautti–Greco–Trubitsyna 2017 (`TOCL`, `10.1145/3143804`) — finitely ground programs with function symbols.
  2. Calautti–Greco–Trubitsyna 2013 (`PPDP`, `10.1145/2505879.2505883`) — same topic.
  3. Greco–Leone–Palopoli–Rullo–Saccà 2011 (`IA`, `10.3233/IA-2011-0016`) — survey.
  4. Greco–Greco–Trubitsyna–Zumpano 2004 (`arXiv:cs/0406013`, `TPLP`, `10.1017/S1471068404002273`) — optimization of bound disjunctive queries.
  5. Greco–Lisi 2010 (`25 Years GULP`, `10.1007/978-3-642-14309-0_9`) — overview.
  (S2 keyword search returned HTTP `429` transiently.)
- **CrossRef (`10.1017/S1471068403001704`):** `200 OK`, verified title, authors, TPLP 4(1–2):75–93, Jan 2004.
- **OpenCitations v2 (`doi:10.1017/S1471068403001704`):** `2` citations (`10.1145/3143804`, `10.1007/978-3-642-14309-0_9`), both already in the S2 list above.
- **arXiv (`tools/arxiv_fetch.py query 'all:"minimal founded"'`):** `4` total results (`cs/0312028v1` and 3 unrelated `math.AP`/`stat.ML`/`cs.LG` papers).
- **DataCite / Zenodo / HAL / GitHub / HuggingFace / Figshare:** all queried; `0` relevant hits (`HX`: `[]`, `FS`: empty, `DC`/`ZN`/`HAL`/`GH`: unrelated topics).
- **OpenAlex:** HTTP `429` globally.
- **Web search:** `"Minimal Founded Semantics" disjunctive logic programs head-cycle-free complexity` and `"minimal founded" "LPNMR" "Greco" OR "minimal founded model" "complexity" "head-cycle-free"` -> no settlement paper found.
