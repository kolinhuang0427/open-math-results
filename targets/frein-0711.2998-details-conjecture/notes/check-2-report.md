# Independent Verification Report (`check-2`): `frein-0711.2998-details-conjecture`

**Verdict:** **PASS** (0 blocking defects; 1 minor wording note)
**Verifier:** `check-2` (Flash)
**Date:** 2026-12-19

## 1. Primary Source & Statement Fidelity

- **Source inspected directly:** `tools/.arxiv_cache/eprint/0711.2998.src` (gzipped single-file LaTeX, extracted via `gzip -dc` to scratch, 1508 lines; *Optimizing diversity*, Frein–Lévêque–Sebő, `arXiv:0711.2998v1`).
- **Verbatim checks:**
  - §1, L88–97 (`(n,k)`-generator): defines `[n] = {1,...,n}` for positive integers `n, k`, `$k$-generate`, and `$(n,k)$-generator` (every non-empty subset of `[n]` is a disjoint union of at most `k` members of `\mathcal{G}`). Matches `TARGET.md` L20 and `PROOF.md` L18.
  - §2, L186–194 (`p, r, Constr(n,k), constr(n,k)`): `p = \lceil n/k \rceil`, `n = pk - r` with `0 <= r < k`, partition into `r` blocks of size `p-1` and `k-r` blocks of size `p`, `\Constr(n,k) = (\mathcal{P}(V_1) \cup \dots \cup \mathcal{P}(V_k)) \setminus \{\emptyset\}`. Matches `TARGET.md` L21 and `PROOF.md` L19.
  - §2, L359–362 (`\mathcal{G}^i`, `\constr^i(n,k)`): `\mathcal{G}^i = \{g \in \mathcal{G} : |g| \ge i\}` and `\constr^i(n,k) = |\Constr^i(n,k)|` for `i = 1, \dots, p` (with `p \in \Nset`, where `\Nset` is used for positive integers throughout, e.g. L88–89 and L361). Matches `TARGET.md` L22 and `PROOF.md` L20.
  - §2, L378–384 (`\label{conj:details}`, inequality `(1)`): verbatim match to `TARGET.md` L25–29 and faithful restatement in `PROOF.md` L22–23. Quantifier explicitly ranges over **all** (not necessarily optimal) `(n,k)`-generators, consistent with `Theorem~\ref{th:n7}` (L1293–1294) and `Corollary~\ref{th:n8}` (L1426–1427).
  - Baseline worked example check: L200 and L365–367 give `\constr^1(13,5)=27, \constr^2(13,5)=14, \constr^3(13,5)=3`.
- **`CHARTER.md` L15 compliance:** **YES.** Disproves the full exact universally quantified statement `conj:details` (explicitly covering all `(n,k)`-generators, not just optimal ones) via an explicit counterexample at `(n,k,i)=(9,2,4)` and an explicit infinite family with unbounded deficit `-t = -\min(n-4k, 5k-n)` for all `k >= 2` and `4k+1 <= n <= 5k-1`. (No claim is made regarding the paper's other conjectures.)

## 2. Independent Zero-Float Verification

- **Script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_frein0711.py` (182 lines, written independently from primary source definitions and `PROOF.md` before running author code).
- **Command:** `.venv/bin/python -B -W error -u .../check2_frein0711.py` — **exit `0`**.
- **External AST audit:** `bad = []` (zero `float`, zero `ast.Div`, zero `ast.Pow`, zero `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`).
- **Results:**
  - `[PASS] G_9: |G_9|=135, |G_9^4|=6 < 7, 511/511 generated, 36/36 pairs, irredundancy=[7, 5, 7, 5, 8, 6]`
  - `[PASS] Infinite family identities: 435 (n,k) pairs for k=2..30`
  - `[PASS] Full exhaustive (13,3): 8191/8191 subsets, |G^4|=7 < 8`
  - `[PASS] Full exhaustive (14,3): 16383/16383 subsets, |G^4|=12 < 13`
- **Inline `PROOF.md` assertions cross-check (pure Python, exit `0`):**
  - Verified exact complement sets `B_1..B_6` (L71–76), disjointness/union identities `A_6 \sqcup {4,5,8} = [9]`, `A_1 \sqcup A_4 = [9] \ {3}`, `A_2 \sqcup A_3 = [9] \ {7}` (L62–65), containment and remaining sizes for `A_6` (`x in {4,5,8}`, rem size `2`) and `A_5` (`x in {1,2,6,9}`, rem size `3`) (L66–67), and all 18 entries of the vertex-by-vertex pair cover table (L78–85) partitioning all `36/36` pairs in `\binom{[9]}{2}` with zero overlap.
- **Analytic check of Section 3 (`PROOF.md` L92–121):**
  - `1 <= s <= k-1`, `t = min(s, k-s) >= 1`, `m = s - t >= 0`, `v = k - 2t - m = (k-s) - t >= 0`.
  - `2t + m + v = k`, `9t + 5m + 4v = 4k + s = n`.
  - `4k < n < 5k` gives `p(n,k) = 5` and `r(n,k) = 5k - n = k - s`, so `constr^4(n,k) = (k-s)*1 + s*(5+1) = k + 5s`.
  - Every non-empty block intersection `X \cap U_a` (2-generated via `\mathcal{H}_a` and size `<= 3` subsets), `X \cap W_\ell` (size in `{1..5}`), and `X \cap V_j` (size in `{1..4}`) uses at most `2, 1, 1` disjoint members respectively, totaling at most `2t + m + v = k`.
  - Distinctness of size `>= 4` sets across pairwise disjoint partition blocks gives `|\mathcal{G}_{n,k}^4| = 6t + 6m + v = k + 5s - t = constr^4(n,k) - t`.
  - Setting `k = 2t, n = 9t` yields `s = t, m = v = 0`, deficit `t`.
  - Non-disjoint `(n,k)`-base remark (L11) holds because every `(n,k)`-generator is automatically an `(n,k)`-base.

## 3. Author `verify.py` & AST Audit

- **Command:** `.venv/bin/python -B -W error -u targets/frein-0711.2998-details-conjecture/verify.py` — **exit `0`**.
- **Output:**
  - `AST self-audit: PASS`
  - `Baseline constr^i checks: PASS`
  - `G_9 exhaustive check: PASS (512/512 subsets, |G_9^4|=6 < 7)`
  - `Complement pair-cover (36/36) and disjoint-pair checks: PASS`
  - `Irredundancy check: PASS (missed counts = [7, 5, 7, 5, 8, 6])`
  - `Infinite-family parameter check (k=2..20): PASS (190 pairs)`
  - `G_{13,3} exhaustive check: PASS (8192/8192 subsets, |G_{13,3}^4|=7 < 8)`
  - `ALL CHECKS PASSED`
- **External AST audit:** `lines = 279`, `bad = [('import', 10, 'math'), ('name', 175, 'math'), ('name', 54, 'math'), ('name', 55, 'math'), ('name', 163, 'math')]`. Inspected lines 10, 54–55, 163, 175: strictly exact integer `math.comb(...)` calls only (zero floats, zero `ast.Div`, zero `ast.Pow`).

## 4. Minor Non-Blocking Notes

1. `PROOF.md` L69: the prose phrase *"no pair `{x, y}` lies in the common union of every `A_j`"* is slightly imprecise (should read *"intersects every `A_j`"*); the accompanying formal expression `\bigcap_{j=1}^6 \{e \in \binom{[9]}{2} : e \cap A_j \neq \emptyset\} = \emptyset` immediately after *"i.e."* is exact.
