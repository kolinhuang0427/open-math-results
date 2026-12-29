# Gate 1 Independent Check Report — `check-3`

**Target:** `targets/leinders-cs0308014-sa-order/` (`arXiv:cs/0308014v2`, *IPL* **91**(2):93–98, July 2004, `doi:10.1016/j.ipl.2004.03.011`, `expr_pwr_sa.tex` `L299–327`, `L607–609`)
**Verdict:** **PASS (R2)** — all 4 required fixes and all 3 optional polish nits verified closed; core proofs of all 4 remaining Table 1 queries (Cor. 1–3 and Thm. 4, directed & undirected) and re-run `verify.py` pass.

## 1. Primary-Source Statement Match & Metadata

- Independently fetched `arXiv:cs/0308014` via `.venv/bin/python -B tools/arxiv_fetch.py {abs,eprint}` (`v1` 2003-08-06, `v2` 2004-03-03; `expr_pwr_sa.tex`, `25839` bytes, `643` lines).
- CrossRef `https://api.crossref.org/works/10.1016/j.ipl.2004.03.011` confirms authors (Dirk Leinders, Jerzy Tyszkiewicz, Jan Van den Bussche), title (*On the expressive power of semijoin queries*), *Information Processing Letters*, Volume `91`, Issue `2`, **`page: '93-98'`**, July 2004 (`c=9`).
- **Required Fix #1 (`TARGET.md` L3):** `Information Processing Letters 91(2):89-95, 2004` → **`93-98`**.
- Verbatim quotes match `expr_pwr_sa.tex`: open problem `L607–609`, Table 1 `L299–327`, SA definition `L120–143`, semijoin game `L152–203`, Proposition 1 (`lem:S_m`) `L206–211`, Section 5 settled queries `L543–605`.
- **CHARTER.md L15 compliance:** Full settlement of all 4 remaining Table 1 queries in `SA(<)` (`R ∘ S ∩ T` Boolean + complement + binary, `T ⊆ R ∘ S` + bonus `T = R ∘ S`, `∃` cycle of length `k ≥ 3`, `∃` simple path of length `k ≥ 3`).

## 2. Independent Line-by-Line Proof Audit

Read `TARGET.md` and `PROOF.md` before viewing author `verify.py`.

- **Preliminaries (`PROOF.md` L18–26):** Sound. Pointwise tuple-space closure `E(D) ⊆ T_D`, arity `0` and `≥ 1` reductions, complement queries, and binary query `R ∘ S ∩ T` reduction all follow from `lem:S_m`.
- **Lemma 1 (`PROOF.md` L30–53):** All 4 cases and inequalities airtight (`L ≥ L'+2`, `m ≥ 2L+1 ≥ 2L'+5`).
- **Lemma 2 (`PROOF.md` L57–113):**
  - **Required Fix #2 (`PROOF.md` L59):** The hypothesis states only *"pairwise distinct ordered pairs $\{(a_1, b_1), \dots, (a_s, b_s)\} \subseteq \{(i, j) \in \{1, \dots, k\}^2 : i \neq j\}$"*. That is **false** when two relations occupy reversed pairs $(i, j)$ and $(j, i)$ (e.g., $k = 2$, $R_1$ matching on $(1, 2)$, $R_2$ off-diagonal-plus-middle on $(2, 1)$: $A$ has a 2-cycle and $B$ does not, so Spoiler wins $G_2$ in 2 rounds; `L95` and `L102` falsely deduce $\bar{x} \in X(R_\ell)$ from $\bar{x}$ intersecting both blocks $a_\ell, b_\ell$). Strengthen `L59` to require **pairwise distinct unordered pairs $\{a_\ell, b_\ell\}$** (equivalently, $(a_\ell, b_\ell) \neq (b_{\ell'}, a_{\ell'})$ for all $\ell \neq \ell'$). Cor. 1, Cor. 2, and directed Cor. 3 ($k \ge 3$) satisfy this automatically.
  - **Required Fix #3 (`PROOF.md` L79):** The sentence *"so $\bar{a} \in R_\ell$ iff $(\mathrm{blk}(a_1), \mathrm{blk}(a_2)) = (a_\ell, b_\ell)$"* is false on arbitrary pairs in $U^2$ for types (ii)/(iii) (diagonal pairs are omitted). Qualify explicitly: *for $\bar{a} \in T_{A_n}$ (and $\bar{b} \in T_{B_n}$)*, as already assumed in `L81`.
  - With Fixes #2 and #3, the entire induction step `r - 1 → r` (matching, off-diagonal, and subcases `(a,a)`, `(b,b)`, `(a,b)`, `(b,a)`) is 100% airtight.
- **Corollaries 1–3 (`PROOF.md` L117–140):**
  - Cor. 1 (`R ∘ S ∩ T`), Cor. 2 (`T ⊆ R ∘ S`, `T = R ∘ S`), Cor. 3 directed (`k ≥ 3`): 100% airtight.
  - **Required Fix #4 (`PROOF.md` L139):** For undirected triangles (`k = 3`, `R ∪ R^{-1}`), do **not** justify adding $R_\ell^{-1}$ directly into Lemma 2 by saying $(j, j')$ and $(j', j)$ are distinct ordered pairs (which contradicts Fix #2). Instead, give the coordinate-swap game reduction: keep $\{R_1, R_2, R_3\}$ satisfying unordered distinctness, and when Spoiler plays $\bar{c} \in R_\ell^{-1}$ (or the pebbled tuple $\bar{x}$ lies in $R_\ell^{-1}$), swap its two coordinates to reduce to $R_\ell$, apply Lemma 2's reply, and swap the reply coordinates back. (Similarly clarify at `PROOF.md` L243 for undirected `simple_path(k)` that when $\bar{x}$ lies on the reversed block pair of $\bar{c}$, swap $\bar{x}$'s coordinates as well.)
- **Theorem 4 (`PROOF.md` L144–245):** Construction (`s = 4n+4`, `c = 2n+2`), separation (directed & undirected), all inequalities (`L168–175`), 1D Pair Step (`L179–180`), Key Bijection Step for `(k, 1)` (Cases 0, 1a, 1b swapped/non-swapped and all 4 subcases), `(1, 2)`, `(j, j+1)`, 1-tuples, and single-block endpoint cases (`L232–233`, where `1D Pair Step` automatically keeps $p, q \in M_{s, L'}$ when $\bar{c}$ is swapped) are all airtight.

## 3. Clean-Room & Author `verify.py` Verification

- **Clean-room script** (`scratch/clean_check_leinders.py`, zero floats, written and run before reading author `verify.py`): exit `0`, `CLEAN_ROOM_LEINDERS_PASS`.
  - Lemma 1: `3298` tuples (`m ∈ {5, 7, 9, 11}`).
  - Lemma 2 existential `I_r → I_{r-1}` (`n = 1, m = 7`): Cor. 1 `30144`, Cor. 2 `67873`, Cor. 3 `30144`; confirmed literal ordered-pair Lemma 2 fails at `k = 2`.
  - Query separations: Cor. 1, Cor. 2, Cor. 3 (`k = 3, 4, 5`, undir `k = 3`).
  - Thm. 4 (`n = 1, s = 8`, ALL `I_2 → I_0` on `(k,1)` & single-block): `k=3` dir `204800`, `k=3` undir `512000`, `k=4` dir `204800`.
- **Author `verify.py`** (read only after clean-room run):
  - Command: `.venv/bin/python -B -W error -u targets/leinders-cs0308014-sa-order/verify.py` → exit `0` (`1m5s`):
    - `Suite 1 PASS: Lemma 1 verified across 8953 (m,L,Lp,u,v,p) tuples`
    - `Suite 2 PASS: Corollaries 1-3 (cap, sub, cycle k=3,4,5 + undir k=3) verified (1956885 invariant transitions + exact minimax n=1)`
    - `Suite 3 PASS: Theorem 4 (simple_path k=3,4 dir+undir) verified (unsampled k1_n1=51200, single_k1_n1=102400, k1_n2=165888; rep_inv=1042034,3928036,1850178,2340650)`
    - `PASS`
  - External AST audit: `IMPORTS: []`, `AST_BAD: []`.

## 4. Non-Blocking Optional Polish Nits

1. `verify.py` L13–16 docstring and L741 comment say `NO sampling!` for `k=3, n=1`, while L743 calls `check_sp_invariant(3, 1, ..., sample_only=True)` (only `k1_n1`, `single_k1_n1`, `k1_n2` are unsampled).
2. `verify.py` L175–177 builds an unused `by_mid` dictionary inside `rel_compose`.
3. `PROOF.md` L233: add the symmetric parenthetical for swapped `c` (parallel to `L232`).

## 5. R2 Verification (`#2371`)

- `TARGET.md` L3: confirmed `Information Processing Letters 91(2):93-98, 2004`.
- `PROOF.md` L59: confirmed Lemma 2 strengthened to pairwise distinct **unordered** pairs `{a_1, b_1}, ..., {a_s, b_s}` (`a_l != b_l`).
- `PROOF.md` L79: confirmed qualified to `a in T_{A_n}` (resp. `b in T_{B_n}`).
- `PROOF.md` L139: confirmed undirected `k=3` triangles justified via coordinate-swap game reduction on `{R_1, R_2, R_3}`.
- `PROOF.md` L233, L243, L254: confirmed symmetric swapped-`c` note, explicit swapping of `x, y` for reversed pairs, and `sample_only=True` disclosure.
- `verify.py`: confirmed docstring L13–17 and comment L739 updated accurately, unused `by_mid` removed (`HAS_BY_MID: False`); external AST audit `IMPORTS: []`, `AST_BAD: []`; re-run `.venv/bin/python -B -W error -u targets/leinders-cs0308014-sa-order/verify.py` → exit `0` (`1m6s`):
  - `Suite 1 PASS: Lemma 1 verified across 8953 (m,L,Lp,u,v,p) tuples`
  - `Suite 2 PASS: Corollaries 1-3 (cap, sub, cycle k=3,4,5 + undir k=3) verified (1956885 invariant transitions + exact minimax n=1)`
  - `Suite 3 PASS: Theorem 4 (simple_path k=3,4 dir+undir) verified (unsampled k1_n1=51200, single_k1_n1=102400, k1_n2=165888; rep_inv=1042034,3928036,1850178,2340650)`
  - `PASS`
