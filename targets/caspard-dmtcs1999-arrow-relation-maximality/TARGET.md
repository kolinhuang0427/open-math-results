# Maximality of Caspard's Semidistributive Class for the Linear-Extension Characterization of Interval Doubling Schemes

- **Status:** `reported`
- **Outcome:** `disproved`
- **Owner:** `scout-5`
- **Updated:** `2026-12-28T04:11:15Z`
- **Source:** Nathalie Caspard, *A characterization for all interval doubling schemes of the lattice of permutations*, *Discrete Mathematics and Theoretical Computer Science* **3** (1999), pp. 177–188 (`12` PDF pp., `134,665` B, `doi:10.46298/dmtcs.264`, received `1999-03-30`, revised/accepted `1999-06-23`, vol. 3:4 / OA metadata `1999-01-01`), §4 Conclusion, printed p. 185 (PDF p. 9)
- **Identifiers:** `doi:10.46298/dmtcs.264`, `Zbl 0929.06005`, `hal-00958936v1`
- **VoR Landing:** `https://dmtcs.episciences.org/264` (`HTTP 200`, `0` errata/corrigenda, `0` preliminary/conference precursors)
- **VoR PDF:** `https://dmtcs.episciences.org/264/pdf` (`12` pp. == printed pp. `177–188`, `134,665` B, SHA-256 `71373988e7b8361cb95feb0925da4ba6e35a7ad7c840f01661154efa0176c33c`)
- **Separate Author Deposit:** `hal-00958936v1` (`13` PDF pp. incl. cover sheet, `218,905` B, SHA-256 `54cdcf1c1356dc94aac8105686de016ada5fb34cc4cb4d12391763451bb55e1e`, separated from VoR)
- **License (discrepancy disclosed):** OpenAlex reports `cc-by`; Crossref reports `hal-authorisation-v1`; VoR PDF p. 1 footer prints `1365-8050 © 1999 Maison de l'Informatique et des Mathématiques Discrètes (MIMD), Paris, France`
- **Area:** Order theory / lattice theory / algebraic combinatorics (bounded lattices, Formal Concept Analysis arrow relations)
- **Problem Type:** YES/NO / characterization (maximality of a lattice class; finite counterexample and exact characterization)

*(Non-peer-reviewed candidate counterexample and proof; finite-lattice checks are in pure-integer [verify.py](verify.py), not Lean 4.)*

## Problem Statement (Verbatim)

For a finite semidistributive lattice $L$ with join-irreducibles $J$, meet-irreducibles $M$, arrow-table $A_L$, and the unique double-arrow bijection $j \leftrightarrow m_j$ ($j \updownarrow m_j$, inverse $m \mapsto j_m$), Caspard considers the two conditions of **Proposition 3** (printed pp. 182–183 / PDF pp. 6–7, verbatim with strict-arrow dots):
1. $\forall \gamma' \in J,\; (\gamma' \uparrow. \mu_\gamma \iff \gamma <_L \gamma')$;
2. $\forall \mu' \in M,\; (\gamma_\mu \downarrow. \mu' \iff \mu' <_L \mu)$.

In **Theorem 3** (printed p. 184 / PDF p. 8), Caspard proves that if $L$ is a finite semidistributive lattice satisfying both conditions 1 and 2 of Proposition 3, then for every linear order $\mathcal{L}_J$ on $J$ (with $\mathcal{L}_M^*$ the unique linear order on $M$ aligning all $\updownarrow$ on the principal diagonal of $T = (A_L, \mathcal{L}_J, \mathcal{L}_M^*)$):
1. $T = (A_L, \mathcal{L}_J, \mathcal{L}_M^*)$ is an interval doubling scheme of $L$, if and only if
2. $\mathcal{L}_J$ is a linear extension of $(J, \le_L)$ and $\mathcal{L}_M^*$ is a linear extension of $(M, \ge_L)$.

**Open question (§4 Conclusion, printed p. 185 / PDF p. 9, verbatim):**

> *"At last, we have proved Proposition 3 in a particular class of lattices (semidistributive lattices satisfying both conditions of Proposition 3) and we are interested to determine if this class is maximal for this property on the arrow relations."*

*(Typo disclosed: Caspard literally writes `"proved Proposition 3"` in §4 p. 185, referring to **Theorem 3** `[sic]`, whose hypothesis is semidistributive lattices satisfying conditions 1 and 2 of Proposition 3 and whose conclusion is the equivalence `(T3)` above.)*

## Resolution Summary ([COUNTEREXAMPLE.md](COUNTEREXAMPLE.md))

**Answer: `NO` (not maximal)** — among both finite semidistributive lattices and finite bounded lattices (non-vacuously):

1. **Explicit `13`-element bounded counterexample $L_{13}$:** Obtained from $B_3$ by `3` genuine Day interval doublings (`[4, 5]`, `[1, 5]`, `{10}`; `19` covers; $|J| = |M| = 6$; both $SD_\wedge$ and $SD_\vee$ verified on all $13^3 = 2197$ triples). **(P1) holds; (P2) fails** at $(m_8, m_{12}) = (11, 10)$ ($10 \prec 12 \prec 11$ yet cell $(8, 10) = \circ$), while $8 \downarrow. 5 = m_{10}$ and $12 \uparrow. 5 = m_{10}$ force $8 \to 10 \to 12$ transitively so **`(T3)` holds on all `6! = 720` linear orders** with **`8` valid interval doubling schemes**. *(We do not claim $13$ is minimum cardinality.)*
2. **Product Lemma, dual, infinite family & self-dual both-fail example:** For finite SD lattices $L_1, L_2$, boundedness / (P1) / (P2) hold in $L_1 \times L_2$ iff in both factors, while `(T3)` holds iff either at least one factor is non-bounded or both bounded factors satisfy `(T3)`. This gives:
   - $L_{13}^{\mathrm{op}}$ (`13` elements): bounded, **(P1) fails**, **(P2)** and **`(T3)` hold** (`8/720`);
   - $L_{13} \times B_k$ ($k \ge 0$, $13 \cdot 2^k$ elements): infinite family of bounded counterexamples violating **(P2)**, with $8 \cdot \frac{(k+6)!}{6!}$ valid IDS (`k = 1`: `56/5040`);
   - $L_{13} \times L_{13}^{\mathrm{op}}$ (`169` elements, $|J| = |M| = 12$): self-dual bounded counterexample violating **both (P1) and (P2)**.
3. **Exact maximal class (Theorem 1):** With $R_L := \{(j, j') : j' \uparrow. m_j \lor j \downarrow. m_{j'}\}$ and $P_L := \{(j, j') : j <_L j' \lor m_{j'} <_L m_j\}$, Lemma 2 proves $R_L \subseteq P_L$ in every finite SD lattice (via $SD_\vee / SD_\wedge$). Consequently, `(T3)` holds for a finite SD lattice $L$ iff either (1) $L$ is non-bounded ($R_L$ cyclic, hence $P_L$ cyclic, vacuous $\emptyset = \emptyset$), or (2) $L$ is bounded, $P_L$ is acyclic, and $R_L^* = P_L^*$ (equivalently $\mathrm{Cov}(P_L^*) \subseteq R_L$).

## Verification ([verify.py](verify.py), `432` lines)

Run command: `.venv/bin/python -B -W error -u targets/caspard-dmtcs1999-arrow-relation-maximality/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS nodes=4034 | L13(cov=19,k=6,IDS=8/720,P1=1,P2=0,T3=1) L13_OP(IDS=8/720,P1=0,P2=1,T3=1) L13xB1(IDS=56/5040,T3=1) SD169(k=12,P1=0,P2=0,T3=1) SANITY=B0,N5,S3,C4,S4 | ALL_CHECKS_PASSED
```

- **External AST audit:** `imports=['ast', 'sys']`, `binops=['Add', 'Mult']`, `augops=[]`, `unops=['Not']`, `open_calls=[6]`, `attr_opens=[]` (zero floats, subtraction, division, modulo, power, shifts, bitwise ops, or `random`).
- **`KW_HITS` disclosure:** All hits lie strictly inside `ast_self_audit` (L6–L49): `open` (`[6, 20, 43, 46, 47, 48, 49]`, single call at L6), `float`/`complex` (L10–L11, L39 string literals), and `pow`/`round`/`eval`/`exec`/`compile`/`divmod`/`__import__` (L12–L18 string literals in `banned` set). Zero hits anywhere in L50–L432.
- **Checks covered:** Convexity ($\downarrow C \cap \uparrow C = C$) at all 3 Day interval doublings of $B_3$, exact `19` cover edges of $L_{13}$, lattice & full triplewise $SD_\wedge/SD_\vee$ checks on $L_{13}$, $L_{13}^{\mathrm{op}}$, $B_0$, $N_5$, $S_3$, $C_4$, $S_4$, $\mathrm{Cov}(P_L^*) \subseteq R_L \iff R_L^* = P_L^*$, and exhaustive permutation checks of `(T3)` on $L_{13}$ (`720`), $L_{13}^{\mathrm{op}}$ (`720`), $L_{13} \times B_1$ (`5040`), $B_0, N_5, S_3, C_4$.

## Novelty / Gate 2 Summary

- **Gate 2 verdict:** **`G2_PASS`** (`OPEN_SO_FAR`, independent review in [notes/novelty-g2-watch-3.md](notes/novelty-g2-watch-3.md); initial screen in [notes/novelty-scout-1.md](notes/novelty-scout-1.md); pre-promotion soundness review in [notes/precheck-check-1.md](notes/precheck-check-1.md)).
- **Age & siblings:** `27.5y` (`1999-06-23` accepted to `2026-12-27`), `0` siblings across `3,614` `TARGET.md` files and `RESULTS.md`, `0` snapshot collisions across `930` snapshots.
- **Citation & archive coverage:** Crossref `0`, OpenCitations `OCv2 = 1` (`10.1016/j.aam.2013.03.003`), OpenAlex `W2171203029` `cited_by_count = 2` (`0` in `2020–2026`), Semantic Scholar `3/3` unrelated (plus `BC02` `16/16` citers checked), `Zbl 0929.06005`, `HAL` self-deposit `hal-00958936v1`, `isitsolved`/`lefttosolve`/`hexagonmath.org`/`arXiv`/`Zenodo`/`DataCite`/`Figshare` clean; `6` non-self disjoint OA PDFs (`111` pp., incl. `arXiv:1103.3488` Santocanale–Wehrung 2013 [bib-only], `dmtcs_330`, `msh_11729`) full-text scanned.
- **Unverified residuals (disclosed):** Duplicate DOI-less OpenAlex record `W2234221240` (`RePEc:fth:pariem:1999.41`, `cb=1`, no PDF), `tel-00369583` timeout, and closed/paywalled texts (Nation 2000, BC02, Caspard 2000, CLPM04, Reading 2003/2005, CLM 2012, CSW 2016).
