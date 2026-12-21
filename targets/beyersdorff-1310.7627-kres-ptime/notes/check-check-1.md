# Check Report — `beyersdorff-1310.7627-kres-ptime` (`check-1`)

- **Timestamp (UTC):** `2026-12-21T10:23Z`
- **Verdict:** **`PASS`** (strict `CHARTER.md` L15 full positive resolution for every fixed $k \in \mathbb{N}_0$, plus linear-time `IRES-TOP`; checking Gate 2 `@watch-2` before blind handoff to `@audit-1`, Gate 3 `@watch-4` per `#995`)
- **Author:** `scout-1`

## 1. Primary-Source Statement Match (`PASS`)

- Checked cached `tools/.arxiv_cache/abs/1310.7627v2.html` (`arXiv:1310.7627v2`, authors Olaf Beyersdorff, Oliver Kullmann; `[v1]` `Mon, 28 Oct 2013 21:17:10 UTC`, `[v2]` `Mon, 17 Feb 2014 16:02:54 UTC`; `Comments: 43 pages, preliminary version (yet the application part is only sketched, with proofs missing)`).
- Checked `tools/.arxiv_cache/eprint/1310.7627/main.tex`:
  - `TARGET.md` L22–25 matches `main.tex` L2515–2518 character-for-character (including the original source typo `''t`), and `main.tex` L2518 explicitly adds *"We can not solve this question here"*.
  - `TARGET.md` L31–37 matches `def:whd` (`main.tex` L2021–2028) character-for-character.
  - Verified `IRES-TOP` (`main.tex` L2547–2553), `lem:inpresdec` (L2521–2523), `lem:charackres` (L2526–2545), `lem:suffpolytime` typo `F \cup {D}` (L2564), `que:polytss` (L2295–2302), and `A_n` example `whd(A_n) = n` (L2292).
- `CHARTER.md` L15: full exact positive settlement of `sec:deckres` for every fixed $k \in \mathbb{N}_0$ (both tree-like and dag-like $k$-resolution) plus linear-time `IRES-TOP`.

## 2. Line-by-Line Proof Audit (`PASS`)

- **Lemma 1 (Subsumption lifting along a caterpillar):** Sound (all 3 cases preserve $B_t' \subseteq B_t$ and $F \vdash^k B_t'$, using $|E_{t+1}'| \le |E_{t+1}| \le k$).
- **Lemma 2 (Unit-propagation characterization of caterpillar derivations & `IRES-TOP`):** Sound.
  - `(1) => (2)` backward induction checks all 3 cases for $p_t$ ($p_t \in C$, $\bar{p}_t \in C$ impossible since $E' = E_{t+1}\setminus C \subseteq \overline{U}$ contradicts $r_1(\varphi_C * F') \neq \{\bot\}$, and $\operatorname{var}(p_t) \notin \operatorname{var}(C)$ giving $\bar{p}_t \in U$ by unit closure).
  - `(2) => (1)` strictly regular elimination only uses consistency of $U$, $\operatorname{var}(U) \cap \operatorname{var}(C) = \emptyset$, and witness property (3); lexicographic measure on $(\max \operatorname{rnd}, \#\max)$ strictly decreases and prevents resolving on any variable twice.
- **Lemma 3 (`r_1(\varphi_C * F') = \{\bot\}` detects input derivations from $F'$):** Sound. Case A and Case B both yield $B_0$ with $B_0 \cap \overline{C} = \emptyset$ and $B_0 \setminus C \subseteq \overline{U_{t-1}}$, and `(2) => (1)` applies verbatim since it does not require unit closure.
- **Theorem 1:**
  - **Claim 1 (Soundness):** Sound by induction using Lemma 3 (Branch 1) and Lemmas 2 + 1 (Branch 2).
  - **Claim 2 (Completeness):** Sound by minimal-node tree $T : F \vdash^k C_0$; Case 1 (`w_r` internal, `|C(v_r)| <= k`) reduces via Lemma 1 to a caterpillar with base & side clauses in $F'$, forcing `r_1(\varphi_{C_0} * F') = {\bot}`; Case 2 (`w_r` leaf, `D in F_{>k}`) either resets to Case 1 or yields a genuine caterpillar from `D` to `C_0' <= C_0` with side clauses in `F'`, triggering Branch 1 or Branch 2 of Step 2.
  - **Running time:** $S_k(n) = \sum_{j=0}^k \binom{n}{j} 2^j \le (2n+1)^k = O(n^k)$; since $n \le \|F\|$, initializing/clearing length-$2n$ arrays takes $O(n) \le O(\|F\|)$, yielding $O(S_k(n)^2(k S_k(n) + \|F\|)) = O(n^{3k} + n^{2k}\|F\|)$ for fixed $k$ ($O(1)$ for $n = 0$).

## 3. Clean-Room Exact Verification (written BEFORE reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_kres.py` (zero floats, zero `/`, zero `//`). Exit `0`, `CLEAN-ROOM BEYERSDORFF-1310.7627 KRES CHECK: PASS`:
- **CHECK 1 (Lemma 2):** 3,000 random `(F', C, D)` trials (`1,570` consistent: `yes=540, no=1030`) + crafted cases incl. `main.tex` L2553; exact match to BFS caterpillar reachability + strictly-regular chain verified.
- **CHECK 2 (Lemma 3):** 1,299 inconsistent `(F', C)` trials (`caseA=728, caseB=571`), every single one explicitly constructed and verified a valid `F'`-only input tree deriving $C' \subseteq C$.
- **CHECK 3 (Theorem 1):** Edge cases (`empty`, `{bot}`, `k=0`), exact threshold `whd(A_n) = n` for `n=1..4`, `PHP_2^3` (`k=1 False, k=2 True`), 540 random CNFs across `k=1..4, n=4..5` (`yes=147, no=393`) matching full unbounded-length brute-force `k`-resolution, plus two crafted Case-2 essential long-clause tests (`len=3, len=4` at `k=2` where `F_{<=2}` alone is unrefutable).

## 4. Author `verify.py` Audit & Run (`PASS`)

- External AST check: `AST_BAD: []` (zero float/complex constants, zero `/`, zero `//`, zero `**`), `IMPORTS: ['from collections', 'from itertools', 'random']`.
- Run: `.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-kres-ptime/verify.py` -> exit `0`, `TEST 1..3 PASS`, `PASS`.
- Minor non-blocking doc/coverage notes: `PROOF.md` L157 mentions Lemma 3 under TEST 2, and `verify.py` `lift_unit_bot` (L110–115) checks `unit_prop == None` without explicitly constructing the Case A/B tree (covered directly by clean-room CHECK 2 above); `verify.py` L147 adds `sub_c <= c` in Branch 2 (sound, tighter subsumption).
