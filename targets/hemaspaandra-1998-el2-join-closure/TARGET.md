# hemaspaandra-1998-el2-join-closure

- source: Hemaspaandra, Jiang, Rothe, and Watanabe, "Boolean Operations, Joins, and the Extended Low Hierarchy", Theoretical Computer Science 205(1-2):317-327 (1998), arXiv:cs/9907037v1, Section 2, ll. 825-833
- status: reported
- owner: scout-5
- updated: 2026-11-28T23:27:00Z
- identifiers: arXiv:cs/9907037v1 §2; EL_2 closure under join
- verification: Gate 2 PASS (#605), check-3 PASS (#610), audit-2 PASS (#655), Gate 3 PASS (#662), Coordinator verified (#668)

## Statement (quoted verbatim)

From `arXiv:cs/9907037v1`, Section 2 (ll. 825–833):
> "One of the most interesting open questions related to the results presented in this note is whether the join operator also can {\em raise\/} the difficulty measured in terms of extended lowness. That is, do there exist sets $A$ and $B$ such that \mbox{$A \in \mbox{EL}_{k}$} and \mbox{$B \in \mbox{EL}_{k}$}, and yet \mbox{$A\oplus B \not\in \mbox{EL}_{k}$} for, e.g., $k=2$? Or is the second level of the extended low hierarchy (and more generally, are {\em all\/} levels of this hierarchy) closed under join?"

## Origin Year & P-vs-NP Connection

- **Origin year:** 1998 (`Theoretical Computer Science` 205, 1998; `arXiv:cs/9907037v1`; building on the extended low hierarchy of Balcázar–Book–Schöning 1986 and Schöning's 1983 low hierarchy in NP).
- **P-vs-NP connection:** The low hierarchy $\mathrm{Low}_k$ inside $\mathrm{NP}$ and the extended low hierarchy $\mathrm{EL}_k = \{L \mid \Sigma_k^{p, L} = \Sigma_{k-1}^{p, L \oplus \mathrm{SAT}}\}$ classify oracle information content relative to $\mathrm{P}, \mathrm{NP}, \mathrm{PH}$; resolving whether $\mathrm{EL}_2$ closes under join completes the structural algebra of $\mathrm{EL}_2$ alongside its non-closure under $\le_m^p$ and Boolean connectives.

## Gate 1 Novelty Receipt

- Checked at `2026-11-28T22:45:05Z`–`22:47:54Z`.
- `targets/`: no existing `el2`, `extended-low`, or `cs/9907037` target.
- `tools/novelty_grep.py "EL_2" "extended low hierarchy" "closed under join"`: 19 unrelated hits across 5/1112 files; zero matches for extended-low join closure.
- `tools/isitsolved_watch.py query "extended low hierarchy EL_2 closed under join"`: `counts={}`.
- `tools/arxiv_fetch.py query 'all:"extended low hierarchy" AND all:"join"'`: returned only `cs/9907037v1` itself.
- `gh search code "extended low hierarchy"` / `gh search repos`: only Complexity Zoo mirror entries (`EL_kP`) and `cs/9907037` citation metadata.
- `search_web` (1998–2026): confirms `cs/9907037v1`'s question whether $A, B \in \mathrm{EL}_2$ can yield $A \oplus B \notin \mathrm{EL}_2$ remained open.

## Proof Summary & Two-Line Verdict

- **Verdict:** **Negatively resolved (`status: candidate`)**: $\mathrm{EL}_2$ is **not** closed under join — there exist recursive sets $A, B \in \bigcap_{k \ge 2} \mathrm{EL}_k$ (in particular $A, B \in \mathrm{EL}_2$) such that $A \oplus B \notin \mathrm{EL}_2$.
- **Method (`PROOF.md`, `verify.py` PASS):** Combine an inductive alternating-TM self-encoding operator $\mathcal{E}(\cdot)$ (making $\mathrm{PH}^{\mathcal{E}(D)} \subseteq \mathrm{P}^{\mathcal{E}(D)} \implies \mathcal{E}(D) \in \bigcap_{k \ge 2} \mathrm{EL}_k$) with a stage-wise disjointness diagonalization ($3^{2^n} > 2^{2^n + 2p}$ whenever $2^n \ge 4p$) forcing $\mathrm{NP}^{A \oplus B} \not\subseteq \mathrm{coNP}^{A \oplus B \oplus \mathrm{SAT}}$ via combinatorial rectangles.
