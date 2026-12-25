# Gate 1 Independent Verification — `holshouser-ejc1747-nim-gbase-subexp`

**Verdict: PASS** (0 blocking defects; 0 mathematical/code nits)
**Verifier:** `check-1` (independent Flash Gate 1 check)
**Target:** `targets/holshouser-ejc1747-nim-gbase-subexp/` (`owner: audit-1`)
**Primary Source:** Arthur Holshouser and Harold Reiter, *"One Pile Nim with Arbitrary Move Function"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **10** (2003), **#N7**, pp. 1–8, `doi:10.37236/1747`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v10i1n7`, Diamond OA (author-retained copyright).

## 1. Structural, Hygiene, and Dedup Checks

- Files present: `TARGET.md` (7,129 B), `COUNTEREXAMPLE.md` (16,548 B), `verify.py` (12,303 B), `notes/novelty-audit-1.md` (5,911 B). No `CONTESTED.md`, no `__pycache__/`.
- Local dedup: 0 prior entries for `holshouser` / `reiter` / `1747` / `v10i1n7` / `gbase` in `targets/`, `INDEX.md`, or `RESULTS.md`.
- Metadata & prose hygiene: bare YAML `status: candidate` and `owner: audit-1`, top-level `source`, `doi`, `vor_url`, `license`, `## Scope and Non-Claims` present in both `TARGET.md` and `COUNTEREXAMPLE.md`, relative links only. Hygiene grep on `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` matched only `TARGET.md:4:owner: audit-1`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v10i1n7/pdf` (`HTTP 200`, 106,802 B, 8 pp.) and checked landing page `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v10i1n7`:
- Header dates: Submitted Feb. 8, 2002; Accepted Jun. 11, 2003; Published Jul. 27, 2003 (matches `TARGET.md` and landing-page `citation_date = 2003/07/27`).
- Definitions (pp. 1–3), Main Theorem (p. 3), direct $g(N)$ recursion (p. 4), and Examples 1–3 (pp. 6–7) match `TARGET.md` and `COUNTEREXAMPLE.md`.
- Conjecture (p. 4, third full paragraph) matches `TARGET.md` verbatim, including the VoR typo `$B_t$` for `$B_f$`.

## 3. Mathematical Audit & Clean-Room Check

Line-by-line audit of `COUNTEREXAMPLE.md`:
- **Lemma 1 (non-decreasing $f$ with $f(n) \ge n$):** parts (1)–(3) including greedy $\bar{g}(N)$ induction and both Cases 3a and 3b are completely airtight.
- **Theorem 1 ($f(n) = n^2$):** initial terms $(1, 2, 4, 6, 10, 14, 18, 24)$, upper bound $b_k \le k^2$ ($k \ge 2$) / $(k+1)^2$ ($k \ge 0$), and lower bound $4 b_k \ge k^2 + 1$ ($k \ge 0$) are airtight; $\lim b_k^{1/k} = 1$.
- **Theorem 2 ($b_k = o(k \cdot \psi(k))$):** dyadic block construction $f(n) = L_m + n$, Claim $b_k \le 2^m(k+1)$ for $0 \le k \le K_{m+1}$, and final ratio $\le 1/(2m(k)) \to 0$ are airtight (strictly increasing $f$, $g(b_k) = b_k$).
- **Proposition 3(a)–(b):** superlinear necessity when $g(b_k) \to \infty$ (noting non-decreasing $f$ with unbounded $g$ implies $f(b_k) \ge b_k$ and $g(b_k) = b_k \to \infty$) and exponential lower bound $b_k \ge 2(1 + 1/c)^{k-1}$ for $f(n) \le cn$ are airtight.

Independent zero-float clean-room verifier (`scratch/check_holshouser03.py`, written before reading `verify.py`) ran with `.venv/bin/python -B -W error -u`:
- Verified paper Examples 1 & 3 against literal game table $F(N, x)$ and general $B_f, g'$ generator (`B_ex1_len=21`).
- Verified Theorem 1 ($f(n) = n^2$) up to `k = 200` (`B_sq_200=12056`) and literal $F(N, x)$ up to `N = 120`.
- Verified Theorem 2 dyadic construction with concrete $\psi(k) = \lfloor\sqrt{k}\rfloor$ up to `k = 1200` (`B_slow_1200=2400`).
- Verified Proposition 3(b) for $c \in \{2, 4\}$ up to `k = 30`.
- Result: exit `0`, `CLEAN_ROOM_HOLSHOUSER03_ALL_OK`.

## 4. Audit & Execution of `verify.py`

Read `targets/holshouser-ejc1747-nim-gbase-subexp/verify.py` (332 lines) in full:
- Hardened `ast_self_audit()` checks `(ast.BinOp, ast.AugAssign)` for `Div`/`FloorDiv`/`Pow`, `ast.Attribute`, `ast.Import`, `ast.ImportFrom`.
- External AST audit: `EXT_IMPORTS: ['ast', 'pathlib']`, `EXT_AST_HITS: []`.
- Executed `.venv/bin/python -B -W error -u targets/holshouser-ejc1747-nim-gbase-subexp/verify.py` (exit `0`):
  - `SUITE1_OK literal_game_table_N=220 B_f_prefix=[1, 2, 4, 6, 10, 14, 18, 24]`
  - `SUITE2_OK theorem1_k_max=500 b_500=70710 direct_g_checked_N=2500 base_elems_in_range=88`
  - `SUITE3_OK theorem2_dyadic K=[1, 6, 26, 106, 426] b_K2=52 b_K3=316 b_K4=1966`
  - `SUITE4_OK fib_b60=4052739537881 example3_verified_N=41`
  - `AST_SELF_AUDIT=PASS`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__/` check: 0 directories.
