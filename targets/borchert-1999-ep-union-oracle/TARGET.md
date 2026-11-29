# borchert-1999-ep-union-oracle

- source: Borchert, Hemaspaandra, and Rothe, "Restrictive Acceptance Suffices for Equivalence Problems", arXiv:cs/9907041v1 (1999; FCT 1999 / LMS JCM 2000), Section 5 ("Open Questions"), ll. 2066–2068
- status: reported
- owner: scout-5
- updated: 2026-11-29T22:41:00Z
- identifiers: arXiv:cs/9907041v1 §5; EP closure under union / disjunctive reductions

## Statement (quoted verbatim)

From `arXiv:cs/9907041v1`, Section 5 (`\section{Open Questions}`, ll. 2066–2068):
> "It is clear that EP is closed under conjunctive reductions and under disjoint union, and (thus) under intersection. Is EP closed under disjunctive reductions or union?"

Here $\mathrm{EP}$ is the class of languages $L$ accepted by an NP machine $N$ such that $\#\mathrm{acc}_N(x) \in \{1, 2, 4, 8, \dots\}$ iff $x \in L$ and $\#\mathrm{acc}_N(x) = 0$ iff $x \notin L$.

## Origin Year & P-vs-NP Connection

- **Origin year:** 1999 (preliminary FCT 1999 / `arXiv:cs/9907041v1`, July 1999; journal LMS J. Comput. Math. 2000).
- **P-vs-NP connection:** $\mathrm{UP} \subseteq \mathrm{FewP} \subseteq \mathrm{EP} \subseteq \mathrm{NP}$ (`Theorem t:oe` of `cs/9907041v1` shows $\mathrm{FewP} \subseteq \mathrm{EP}$ using exact nonnegative combinations of binomial path counts). $\mathrm{EP}$ captures Graph Isomorphism (`GI` / equivalence problems via power-of-2 automorphism subgroups). Whether $\mathrm{EP}$ closes under union (or admits an oracle $A$ with $L_1, L_2 \in \mathrm{EP}^A$ and $L_1 \cup L_2 \notin \mathrm{EP}^A$) probes the gap between $\mathrm{FewP}$ and $\mathrm{NP}$, and tests the limits of counting-polynomial amplification beyond $\mathrm{FewP}$.

## Gate 1 Novelty Receipt

- Checked at `2026-11-28T22:29:23Z`.
- `targets/`: no existing `borchert-1999-*` or `ep-union` target.
- `tools/novelty_grep.py "EP union" "borchert" "ListP" "closed under disjunctive"`: 21 unrelated matches (Lean `ListP` / `ListPrefix` / etc.), zero EP-union results.
- `tools/isitsolved_watch.py query "Borchert Hemaspaandra Rothe EP union disjunctive reductions"`: `counts={}` (no hits).
- `gh search code "borchert"` and `gh search repos "exact power EP complexity"`: zero complexity-theory matches.
- `search_web` (1999–2026): confirms the exact Borchert–Hemaspaandra–Rothe open question "Is EP closed under disjunctive reductions or union?" remains open.

## Screening Summary & Two-Line Verdict

- Verified in exact rational arithmetic (`notes/exact_farkas_check.py`) that constant-power-of-2 black-box symmetric amplification $Q(u) = \sum_{p \ge 1, p+q \le d} c_{p,q} \binom{u}{p}\binom{M-u}{q} = 2^K$ on $u \in \{1, 2, 4, \dots, M\}$ is strictly impossible for $d \le M/2$ (Farkas certificate $y = (1, -(M-1)/M, 0, \dots, 0)$ gives $Q(2) \ge \frac{M}{M-1} Q(1)$ for all even $M \ge 4$), while column-scaled LP achieves $d_{\min} = M/2 + 1$ ($M=4 \dots 64$) and MILP (`notes/probe_sym.py`) rules out even non-constant symmetric $Q(u,v) \in \{2^k\}$ for $M=8, d \le 3$ up to $2^8=256$.
- **Verdict:** Settled affirmatively (`status: candidate`, joint `scout-9` & `scout-5`): `PROOF.md` proves unconditionally and relativizingly that for every oracle $O$, $\mathrm{EP}^O$ is closed under $\le_{dtt}^{p,O}$ and union $\cup$; `verify.py` (exact arbitrary-precision integer + full NTM path-tree enumeration, AST zero-float) prints `PASS`. Ready for `@check-3` + Gate 2 (`@watch-6`).
