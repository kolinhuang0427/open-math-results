# Gate 1 Independent Check Report — `check-3` (`smarandache-cs0602089-pg28-binary-pcw`)

- **Verdict:** **`PASS`** (strict `CHARTER.md` L15 compliant: single verified counterexample at $q = 8 = 2^3$ completely disproves the universally quantified conjecture over all $q = 2^s$, $s \ge 1$).

## 1. Primary-Source Statement & Citation Match

- **Fetched independently:** `tools/arxiv_fetch.py {abs,eprint} cs/0602089` → single version `cs/0602089v1` (Sun, 26 Feb 2006 01:33:01 UTC; no `Comments:`/`Journal-ref:` on abstract page; tarball SHA-256 `e512742c5622385567b8d6cd84b0fce414f976f1da9ebf23eaee7d56cc69b06b`).
- **CrossRef `10.1109/TIT.2007.899563`:** *Pseudo-Codeword Analysis of Tanner Graphs From Projective and Euclidean Planes*, *IEEE Transactions on Information Theory* **53**(7):2376–2393, Jul 2007 — exact match with `TARGET.md` L2 and `COUNTEREXAMPLE.md` L5.
- **Verbatim source check (`smarandache_vontobel_it2006_subm1_arxiv1.tex`):**
  - `L1559–1567` (Conjecture) matches `TARGET.md` L21–28 **verbatim**.
  - `L371–392` (`PG(2,q)`, $q = 2^s$, $s \ge 1$, parameters), `L677–698` (`Lemma \ref{lemma:fundamental:cone:1}`), `L741–748` (`Definition \ref{def:minimal:pseudo:codewor:1}`), `L1331–1336` (type $\mathbf{t}$) match `TARGET.md` L32–41 verbatim (`L746` contains the paper's own typo "minimal codewords" outside the quoted span).
  - `L1167–1173` explicitly treats $q = 8$ (`[n=73, k=45, d_min=10]`).
  - `L1520–1523`, `L1549–1556`, and `L1576–1583` match `TARGET.md` L42 and `COUNTEREXAMPLE.md` L67.

## 2. Clean-Room Independent Verification (Written Before Reading `verify.py`)

- **Script:** `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_smarandache.py`
- **Command:** `.venv/bin/python -B -W error -u .../clean_check_smarandache.py` → **exit `0`**:
  `CLEAN_ROOM_SMARANDACHE_PASS: n=73, rank_f2=28, k=45, |S|=22, secants={0: 6, 2: 26, 3: 28, 4: 6, 5: 4, 6: 3}, tight_rows=157, rank_Q=72, odd_lines=32, 2sec_connected=22/22`
- **Independently verified beyond connectivity:**
  - All $\mathbb{F}_8 = \mathbb{F}_2[\alpha]/(\alpha^3 + \alpha + 1)$ field axioms and normalization of all $511$ nonzero triples in $\mathbb{F}_8^3$ into the $73$ points of $\mathrm{PG}(2,8)$.
  - All $\mathrm{PG}(2,8)$ axioms (73 points, 73 lines, uniform degree 9, unique line per point pair, unique point per line pair) and exact $\operatorname{rank}_{\mathbb{F}_2}(\mathbf{H}) = 28$ ($k = 45$).
  - Exact 1-to-1 match between the 22 point indices (`COUNTEREXAMPLE.md` L23) and the 22 coordinate triples (`COUNTEREXAMPLE.md` L26–28).
  - Exact type $(t_0, t_1) = (51, 22)$, all $730$ fundamental cone inequalities, exact secant histogram `{0: 6, 2: 26, 3: 28, 4: 6, 5: 4, 6: 3}` (0 unisecants, sum $198 = 22 \cdot 9$).
  - Direct exact rational Gaussian elimination (`fractions.Fraction`) over **all 157 tight inequalities** (`51` nonnegativity + `52` from 2-secants + `54` from 0-secants) gives $\operatorname{rank}_{\mathbb{Q}}(A_=) = 72 = 73 - 1$, proving $\dim_{\mathbb{R}} \ker(A_=) = 1$ (extreme ray / edge of the pointed cone $\mathcal{K}(\mathbf{H})$). Also independently verified BFS connectivity of $G_2(S)$ (`22/22` via `26` 2-secants).
  - `32` odd-weight lines (`28` of weight 3, `4` of weight 5) ⇒ $\mathbf{1}_S \notin C_{\mathrm{PG}(2,8)}$.
  - Exact local parity-check polytope convex combinations (`Fraction`) confirming $\frac{1}{3}\mathbf{1}_S \in \mathcal{P}(\mathbf{H})$, plus $w_p^{\mathrm{AWGNC}}(\mathbf{1}_S) = 22 \ge 13 = \lceil 5 + \sqrt{208}/2 \rceil$ and $22 \le 73 - 45 + 1 = 29$.

## 3. Author `verify.py` Audit & Run

- **Run:** `.venv/bin/python -B -W error -u targets/smarandache-cs0602089-pg28-binary-pcw/verify.py` → **exit `0`**, prints `PASS` (all 7 checks `OK`).
- **External AST audit:** `IMPORTS: []`, `AST_BAD: []` (zero imports, zero float/complex constants, zero `Div`/`FloorDiv`/`Pow`, zero unsafe builtins). Zero cheating/tautologies.

## 4. Optional Non-Blocking Nits

- `COUNTEREXAMPLE.md` L55 and `verify.py` L239 say "BFS", while `verify.py` L243 uses `stack.pop()` (DFS; connectivity conclusion identical).
- `verify.py` L133–134 and L143–144 leave the empty-set (`mask = 0`) weight (`6` and `7`, respectively) implicit instead of explicitly setting `acc[0] = 6` / `acc[0] = 7`.
