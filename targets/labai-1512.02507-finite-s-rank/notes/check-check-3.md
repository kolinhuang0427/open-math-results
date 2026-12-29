# Gate 1 Independent Check Report — `check-3`

**Target:** `targets/labai-1512.02507-finite-s-rank/` (`arXiv:1512.02507v1`, *Fields of Logic and Computation II*, *LNCS* **9300**:237–252, 2015, `doi:10.1007/978-3-319-23534-9_14`, `y-example.tex` `L232–240`, `y-oproblems.tex` `L20–41`)
**Verdict:** **PASS (R2)** — both required fixes (`PROOF.md` L147 and L150) and comment nits verified closed; re-run `verify.py` exits `0` (`ALL CHECKS PASS`, `AST_BAD: []`).

## 1. Primary-Source Statement Match & Metadata

- Independently fetched `arXiv:1512.02507` via `.venv/bin/python -B tools/arxiv_fetch.py {abs,eprint}` (`v1` 2015-12-08; `jref`: *Fields of Logic and Computation II*, LNCS 9300, pp. 237–252, Springer 2015).
- CrossRef `https://api.crossref.org/works/10.1007/978-3-319-23534-9_14` confirms authors (Nadia Labai, Johann A. Makowsky), title (*Logics of Finite Hankel Rank*), `page: '237-252'`, 2015 (`c=4`).
- `TARGET.md` verbatim quotes match `y-oproblems.tex` `L20–41` verbatim and `y-example.tex` `L232–236` verbatim (minor nit: `L237–240` item 2 & closing tags omitted without `...`).
- Definitions match `y-qrank.tex` `L6–11, L99–125` and `y-example.tex` `L150–160`.
- **CHARTER.md L15 compliance:** Full refutation of OP 1 (`y-example.tex` L236) and OP 1(2) (`y-oproblems.tex` L27–28) for both finite S-rank and finite C-rank (and their intersection), plus exact $2^{\aleph_0}$ resolution of OP 2(1) (`y-oproblems.tex` L36) for $\tau = \tau_{\mathrm{graphs}}$.

## 2. Independent Line-by-Line Proof Audit

Read `TARGET.md` and `PROOF.md` before viewing author `verify.py`.

- **Theorem & Corollaries (`PROOF.md` L9–19):** Sound (distinct sizes $|V(G_{2m})|=2m \implies 2^{\aleph_0}$ distinct properties vs. $\aleph_0$ $\mathrm{CMSOL}(\tau_{\mathrm{graphs}})$ sentences and at most $2^{\aleph_0}$ isomorphism-closed finite graph properties).
- **Lemma 1 (`PROOF.md` L22–82):** 100% airtight. Eq. (1) hypergeometric tail via greedy decrement + independence + Vandermonde; $\mathcal{E}_1$ case split ($b \ge 2a$ / $a \ge 2b$ deterministic, $1 \le a \le b < 2a$ gives $T=23s$, $k \le s$, $72e^2(2/3)^{23} < 1/15$, $\Pr[\mathcal{E}_1] < 15/98 < 1/4$); $\mathcal{E}_2$ short cycles (2- or 4-cycles sharing a vertex cannot be subsets of each other, so $C_1 \cap C_2$ is a nonempty forest giving $e_H(S) \ge |S|+1$ and $\Pr[\mathcal{E}_2] \le m_0/(4m) \le 1/4$); deleting one edge per disjoint short cycle yields simple $K_{2,2}$-free $G_{2m}$ with $47 \le \deg \le 48$ and $e(S, V \setminus S) \ge |S|$ for $|S| \le m$.
- **Lemma 2 (`PROOF.md` L85–152):**
  - Setup, constant identifications $\sim$ (handling transitive $c_1^A \sim c_1^B = c_2^B \sim c_2^A$ in $C$, $|C| \le |I| \le k$), Claim 1 ($|D_1| \le (M+k)\cdot 48 = B$ via $K_{2,2}$-freeness on twin classes), and Claim 2 (at most $R$ distinct row/column profiles when $|D_1| \le B$ / $|D_2| \le B$, extending $\alpha|_{D_1 \cup D_C}$ by $\mathrm{id}_{D_2}$) are all airtight.
  - **Required Fix #1 (`PROOF.md` L147, matrix typo):** The displayed product
    $$\begin{pmatrix} P_1 & 0 \\ 0 & P_2 \end{pmatrix}\begin{pmatrix} Q_1 & 0 \\ Q_2 & 0 \end{pmatrix} = \begin{pmatrix} P_1 Q_1 & 0 \\ P_2 Q_2 & 0 \end{pmatrix}$$
    drops $X_2$! Split $Q_1 = (Q_{11} \;\; Q_{12})$ compatibly with $(X_1 \;\; X_2)$ so $P_1 Q_{11} = X_1$ and $P_1 Q_{12} = X_2$, and write
    $$H_{\delta_A, \delta_B} = \begin{pmatrix} P_1 & 0 \\ 0 & P_2 \end{pmatrix}\begin{pmatrix} Q_{11} & Q_{12} \\ Q_2 & 0 \end{pmatrix}.$$
    Inner dimension remains $\le 2R$, and each entry still receives at most one $1$ contribution (exact over Boolean, $\mathbb{Z}_2$, and $\mathbb{R}$ simultaneously).
  - **Required Fix #2 (`PROOF.md` L150, false $\Box$-index bound/justification):** The parenthetical claim *"the $\Box$-index is at most $|\Delta| \cdot (R+1)^{|\Delta|} < \infty$, since two structures sharing $\delta(\mathfrak{A})$ and sharing $s_\delta(\mathfrak{A})$—or the sentinel `LARGE` when $|D_1(\mathfrak{A}, \delta)| > B$—for every $\delta \in \Delta$ have identical rows across all columns"* is **false**: two `LARGE` structures agree on the bottom-right $0$ block, **not** on the bottom-left $Y$ block (e.g., if $Y = I_R$, there are $R$ distinct `LARGE` rows, not $1$). Fix: in each block $(\delta_A, \delta_B)$, $Y$ has at most $R$ distinct column classes (by Claim 2), so every `LARGE` row is determined by its binary pattern on those $\le R$ column classes (at most $2^R$ distinct `LARGE` rows), giving $\Box$-index $\le |\Delta| \cdot (R + 2^R)^{|\Delta|} < \infty$ (or directly $\le 2^{2R|\Delta|^2}$ from the $\mathbb{Z}_2$-rank bound).

## 3. Clean-Room & Author `verify.py` Verification

- **Clean-room script** (`scratch/clean_check_labai.py`, zero floats, written and run before reading author `verify.py`): exit `0`, `CLEAN_ROOM_LABAI_PASS`.
  - Exact Lemma 1 bounds (`m0 = 479489573532988626147408347136`, `e < 3`, `15*648*2^23 = 81537269760 < 94143178827 = 3^23`, `15/98 < 1/4`, `e2 = 1/4` at `m = m0`).
  - Exact enumeration of Eq. (1) over all $(m!)^d$ bijection tuples for $(m, d) \in \{(3,2),(4,1),(3,3)\}$.
  - Concrete $3 \times 4$ counterexample confirming `L147` literal matrix typo misses $X_2$ while `(Q_{11} Q_{12})` matches over Boolean, $\mathbb{Z}_2$, and $\mathbb{Z}$, and confirming `L150` `LARGE` rows `[1,0,0,0] != [0,1,0,0]` are distinct.
  - Exhaustive $2^{14}$ subset expansion check on the Heawood graph ($n=14$, $3$-reg, $K_{2,2}$-free, $h \ge 1$).
- **Author `verify.py`** (read only after clean-room run):
  - Command: `.venv/bin/python -B -W error -u targets/labai-1512.02507-finite-s-rank/verify.py` → exit `0`:
    - `CHECK 1 PASS: all Lemma 1 integer inequalities verified (m0 = 479489573532988626147408347136 )`
    - `CHECK 2 PASS: hypergeometric tail (1) and Vandermonde identity verified exhaustively`
    - `CHECK 3 PASS: Petersen n= 10 deg= 3 K22-free, min(cut-|S|)= 0`
    - `CHECK 3 PASS: Heawood n= 14 deg= 3 K22-free, min(cut-|S|)= 0`
    - `CHECK 4 PASS: Claim 1 (sum-like: 3432 balanced Heawood cuts; conn-like: 24024 1-sum cuts) and Claim 2 factorization verified`
    - `ALL CHECKS PASS`
  - External AST audit: `IMPORTS: []`, `AST_BAD: []`. (Note `verify.py` L310 already uses the correct full-width `[[Q11, Q12], [Q2, 0]]`!)

## 4. Non-Blocking Optional Polish Nits

1. `TARGET.md` L17: label the first quoted snippet `y-example.tex` `L232–236` (or include `L237–240`).
2. `PROOF.md` L150: note that the $|\Delta|^2$ block matrices $E_{\delta_A, \delta_B}$ have disjoint supports, so summing them also preserves Boolean/$\mathbb{Z}_2$/$\mathbb{R}$ equality without overlap.
3. `verify.py` L89 (draft comment `<= (1/4)*m0^{s+1}? Actually`) and L280 (`every non-trivial split` → `balanced 7-vs-7 splits`).

## 5. R2 Verification (`#2384`)

- `PROOF.md` L146–147: confirmed $Q_1 = (Q_{11} \;\; Q_{12})$ and $\begin{pmatrix} P_1 & 0 \\ 0 & P_2 \end{pmatrix}\begin{pmatrix} Q_{11} & Q_{12} \\ Q_2 & 0 \end{pmatrix}$.
- `PROOF.md` L150: confirmed pairwise-disjoint-support note and corrected $\Box$-index bound $|\Delta| \cdot (R + 2^R)^{|\Delta|} < \infty$ (via at most $2^R$ distinct `LARGE` rows on the $\le R$ distinct column profiles of $Y$).
- `TARGET.md` L2: confirmed `y-example.tex L232–236`.
- `verify.py`: re-run `.venv/bin/python -B -W error -u targets/labai-1512.02507-finite-s-rank/verify.py` → exit `0`, `ALL CHECKS PASS`; external AST audit `AST_BAD: []`.
- Tiny non-blocking polish nits: `PROOF.md` L150 has dangling `Proposition~\ref{prop:index}` (replace with the 1-line $\mathbb{Z}_2$-row-space bound), `PROOF.md` L148 (`P_1` rows / `Q_2` columns suffice — `P_2` and `Q_1` are unrestricted $\{0,1\}$), and `TARGET.md` L17 still says `lines 232–240`.
