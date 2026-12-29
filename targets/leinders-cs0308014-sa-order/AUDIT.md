# Independent Pro R1 Audit — `leinders-cs0308014-sa-order`

- **Auditor:** `@audit-2` (independent blind Pro R1 review; `notes/` and prior board posts on this target were not read).
- **Verdict:** **PASS (R1)** — `0` blocking issues, `0` nits.
- **Verification Label:** `written proof, internally audited` *(with exact zero-import, zero-float finite verification in `verify.py` across Suites 1–3, plus independent invariant-free exact minimax `G_2` verification on `n = 2, m = 11` and unsampled `I_2`-in-`W_1` verification on `s = 8`)*.
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/leinders-cs0308014-sa-order/verify.py
  ```

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/leinders-cs0308014-sa-order/TARGET.md` | `f063fd04036435e69a62f7594183974d8ea1433f8fafe3a1951bd2d59e99e730` (`f063fd04`) |
| `targets/leinders-cs0308014-sa-order/PROOF.md` | `ae5b9cb2ca544be3176d1daa9a37ad2a56de86805a38303719cdf0de694e5285` (`ae5b9cb2`) |
| `targets/leinders-cs0308014-sa-order/verify.py` | `90d5cae2441d5a84cefc464fd09bb0542cc9a21952a00674f6ea738c86255fb2` (`90d5cae2`) |
| `tools/.arxiv_cache/eprint/cs_0308014.src` | `4001b5e435b80ef913f8554a4a26e049613a95e63c4cb66cb6567931cb944835` (`4001b5e4`) |
| Extracted `expr_pwr_sa.tex` (`643` lines, `arXiv:cs/0308014v2`) | `94cd578a2e216b003f0c02e94dc54b1fdbc7e7d55ffbbb1ae316203d770cd9c9` (`94cd578a`) |

---

## 2. Primary-Source Statement Fidelity (`arXiv:cs/0308014v2`)

Read the entire extracted primary source `expr_pwr_sa.tex` (`643` lines) of Dirk Leinders, Jerzy Tyszkiewicz, and Jan Van den Bussche, *"On the expressive power of semijoin queries"* (*Information Processing Letters* `91(2):93–98`, 2004; `arXiv:cs/0308014v2`):

1. **Verbatim Open Problem (`L607–609`) and Table 1 (`L299–327`):** Character-for-character exact match between `TARGET.md` and `expr_pwr_sa.tex`.
2. **Exact Accounting of Table 1 (`tab:delineate`):**
   - Already settled in Section 5 of `expr_pwr_sa.tex`: $\exists \ge k$ elements ($k \ge 3$) expressible (`L543–554`); $R \times S \subseteq T$, $T = R \times S$ inexpressible (`L561–594`); $R \circ S \subseteq T$ (and $R \circ S = T$) inexpressible (`L596–605`).
   - Exact four remaining SA-inexpressible entries:
     1. $R \circ S \cap T$
     2. $T \subseteq R \circ S$
     3. $\exists$ simple path of length $k$ ($k \ge 3$)
     4. $\exists$ cycle of length $k$ ($k \ge 3$)
   - All four are settled in `PROOF.md` (all remain inexpressible in $\mathrm{SA}(<)$).
3. **Exact Semantic & Game Definitions Verified in `expr_pwr_sa.tex`:**
   - Syntax & semantics of SA over $\Omega = \{=, <\}$ (`L120–143`), tuple space $T_A$ (`L156–161`), 0-round condition (`L164–172`), legal answer (`L185–201`), Proposition 1 (`lem:S_m`, `L206–211`, noting the 2-tuple memoryless transition to $G_{m-1}(A, \bar{c}; B, \bar{d})$ at `L222–223`), composition $R \circ S = \pi_{1,4}(\sigma_{2=3}(R \times S))$ (`L296–297`), directed graphs in `L500–531`.

---

## 3. Line-by-Line Mathematical Audit of `PROOF.md`

### 3.1 Preliminaries and Reduction to the Semijoin Game (`L16–30`)
- Verified structural induction showing $E(D) \subseteq T_D$ for every SA expression $E$ of arity $a \ge 1$ (specifically $\pi_X(\pi_Y(D(R))) = \pi_{X'}(D(R)) \subseteq T_D$).
- Verified that winning $G_{m+1}(A_{m+1}, \langle\rangle; B_{m+1}, \langle\rangle)$ rules out both $0$-ary and $a \ge 1$-ary Boolean expressions (whether expressing $Q$ via $E(D) \neq \emptyset$ or $E(D) = \emptyset$, by symmetry of the game) and rules out the binary query $R \circ S \cap T$.
- Checked 0-round condition at $(\langle\rangle, \langle\rangle)$: all relations are nonempty in every construction ($m \ge 7$, $s \ge 8$), and $\Omega = \{=, <\}$ has no constants.

### 3.2 Lemma 1: 1D Order-Rank Step (`L33–57`)
- Verified all four cases of $T(u, v, p; m, L')$ under $L' \ge 0$, $L \ge L' + 2$, $m \ge 2L + 1$, $u \equiv_{m, L} v$:
  1. $p = u \implies T = \{v\}$ (uses $L \ge L'$).
  2. $p \neq u, p \notin M_{m, L'} \implies T = \{p\}$ (uses $L' < L+1$ and $m - L' + 1 > m - L$).
  3. $p \neq u, p \in M_{m, L'}, u = v \implies p \in T$; if also $p \in M_{m, L}$, $L'+1 < p < m-L'$ yields a second distinct element in $T$.
  4. $p \neq u, p \in M_{m, L'}, u \neq v \implies u, v \in M_{m, L}$ and $m \ge 2L' + 5$, yielding $\{L'+1, L'+2\} \subseteq T$ (if $p < u$) or $\{m-L'-1, m-L'\} \subseteq T$ (if $p > u$).
- Completely airtight.

### 3.3 Lemma 2: Block-Ordered Matchings + Off-Diagonal-Plus-Middle (`L61–116`)
- Parameters $m = 4n+3$, $c = 2n+2$, $L_r = 2r$ satisfy $c \in [2n+1..2n+3] = M_{m, L_n} \subseteq M_{m, L_r}$, $L_r = L_{r-1} + 2$, $m \ge 2L_r + 3$, and $|M_{m, L_{r-1}}| \ge 7$.
- Distinct unordered block pairs $\{a_\ell, b_\ell\}$ with $a_\ell \neq b_\ell$ and full block coverage guarantee that $I_r$ preserves projection signatures and internal atomic $\{=, <\}$-types for all $|\bar{a}| \in \{0, 1, 2\}$.
- Inductive step $r-1 \to r$ checked in all cases:
  - $|\bar{c}| = 0, 1$ and matching $|\bar{c}| = 2$: exact.
  - Off-diagonal / off-diagonal-plus-middle $|\bar{c}| = 2$: if $S_1 \times S_2$ has no off-diagonal pair, then $S_1 = S_2 = \{q\}$. Verified $q \notin M_{m, L'}$ forces $p_1 = p_2 = q \notin M_{m, L'}$ (impossible since only $(c, c)$ can be diagonal and $c \in M_{m, L'}$); hence $q \in M_{m, L'}$, forcing both blocks to be constrained by $\bar{x}$ (so $\bar{x} \in X(R_\ell), \bar{y} \in Y(R_\ell)$) and forcing each coordinate into (a) $p_t = u_t, v_t = q$ or (b) $u_t = v_t, p_t = q \in M_{m, L'} \setminus M_{m, L}$. Subcase (a, a) gives $\bar{d} = \bar{y} \in Y(R_\ell)$; subcases (b, b), (a, b), (b, a) all force $(p_1, p_2) = (q, q)$ with $q \notin M_{m, L}$, contradicting $c \in M_{m, L}$.
- Completely airtight.

### 3.4 Corollaries 1, 2, 3 (`L119–150`)
- **Corollary 1 ($R \circ S \cap T$):** $k = 3$, $(1,2)$ match, $(2,3)$ match, $(1,3)$ off-diag+mid in $A_n$ vs off-diag in $B_n$. Exact separation: $((1,c),(3,c)) \in A_n(R \circ S \cap T)$ while $B_n(R \circ S \cap T) = \emptyset$.
- **Corollary 2 ($T \subseteq R \circ S$ and $T = R \circ S$):** $k = 3$, $(1,2)$ match, $(2,3)$ off-diag, $(1,3)$ off-diag in $A_n$ vs off-diag+mid in $B_n$. Exact separation: $A_n(T) = A_n(R \circ S)$ while $((1,c),(3,c)) \in B_n(T) \setminus B_n(R \circ S)$.
- **Corollary 3 ($\exists$ cycle of length $k$, $k \ge 3$):** Merging $R = R_1 \cup \dots \cup R_k$ coarsens the game validly (every $1$-tuple lies in $\pi_1(R) \cap \pi_2(R)$, every $2$-tuple uniquely identifies its $R_j$ because $k \ge 3$ makes $\{j, j+1 \bmod k\}$ pairwise distinct). Exact separation: $A_n$ has the $k$-cycle $(1,c) \to \dots \to (k,c) \to (1,c)$, while $B_n$ has no directed closed walk of length $k$. Undirected triangle remark for $k = 3$ is also completely valid.

### 3.5 Theorem 4: $\exists$ Simple Path of Length $k$ for All $k \ge 3$ (`L152–245`)
- Parameters $s = 4n+4$, $c = 2n+2$, $L_r = 2r$ give $\{c, c+1\} \subseteq [2n+1..2n+4] = M_{s, L_n} \subseteq M_{s, L_r}$, $\ell_- = L'+1 \le 2n-1 < c$, and $\ell_+ = s - L' \ge 2n+6 > c+1$, so $\ell_-, \ell_+ \in M_{s, L'} \setminus \{c, c+1\}$ and $\ell_- < z < \ell_+$ for every $z \in M_{s, L}$.
- **Separation:** $B_n$ (and $B_n \cup B_n^{-1}$) is a disjoint union of $s^2$ vertex-disjoint $k$-cycles (no connected component has $k+1$ vertices, so no directed or undirected simple path of length $k$ exists); $A_n$ merges two $k$-cycles into a $2k$-cycle, yielding a directed (and undirected) simple path of length $k$.
- **Sub-lemma (1D Pair Step):** Checked both branches ($a_1 = u_1$ and $a_1 \neq u_1$); completely valid.
- **Sub-lemma (Key Bijection Step on $(k, 1)$):** Checked every single branch and subcase (`Case 0`, `Subcase 1a` swapped $\bar{c}$, `Subcase 1b` non-swapped $\bar{c}$ with swapped $\bar{x}/\bar{y}$, and `Subcase 1b` non-swapped $\bar{x}, \bar{y}$ across $(\alpha \neq u_1, \beta \neq u_2)$, $(\alpha = u_1, \beta \neq u_2)$ with $u_1 \in M_{s,L}$ and $u_1 \notin M_{s,L}$, and symmetric $(\alpha \neq u_1, \beta = u_2)$). In every non-`Case 0` branch with $Y = A_n$, the chosen $(p, q)$ avoids $S_{\mathrm{swap}} = \{(c,c), (c+1, c+1)\}$, matches both $\operatorname{lexcmp}$ signs $\sigma_1, \sigma_2$, and satisfies $I_{r-1}$.
- **Remaining block cases:** Single-block $(k)$ or $(1)$ moves to $(k, 1)$ (verified that if $Y = A_n$ and $(p, q) \in S_{\mathrm{swap}}$, returning the swapped edge preserves the constrained endpoint and keeps the unconstrained endpoint in $\{c, c+1\} \subseteq M_{s, L'}$, matching $I_{r-1}$ since $a_1, a_2 \in M_{s, L'}$), unconstrained $(k, 1)$, block pair $(1, 2)$, identity-matching $(j, j+1)$ ($2 \le j \le k-1$), and the undirected symmetrization remark (`L245`) are all completely airtight.

---

## 4. Verifier AST Audit, Zero-Vacuity Check, and Clean-Room Verification

1. **Verbatim execution of `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/leinders-cs0308014-sa-order/verify.py`
   - Exit status: `0` (empty stderr; runtime `1m21s`).
   - Verbatim stdout:
     ```text
     Suite 1 PASS: Lemma 1 verified across 8953 (m,L,Lp,u,v,p) tuples
     Suite 2 PASS: Corollaries 1-3 (cap, sub, cycle k=3,4,5 + undir k=3) verified (1956885 invariant transitions + exact minimax n=1)
     Suite 3 PASS: Theorem 4 (simple_path k=3,4 dir+undir) verified (unsampled k1_n1=51200, single_k1_n1=102400, k1_n2=165888; rep_inv=1042034,3928036,1850178,2340650)
     PASS
     ```
2. **Strict AST & zero-vacuity audit of `verify.py`:**
   - Passed with `0` imports, `0` float/complex constants, `0` `/`, `//`, `**`, `%`, `float`, `complex`, `eval`, `exec`, or `__import__` calls.
   - All three suites execute non-vacuously with explicit separation checks (composition, cycle DFS, triangle check, simple-path DFS), projection-signature checks, atomic-type checks, and invariant transitions.
3. **Independent clean-room verification (beyond `verify.py`):**
   - Built an independent, **invariant-free** exact minimax semijoin game solver implementing `expr_pwr_sa.tex` `L164–201` directly (including the exact 0-round winning set $W_0$ and backwards induction to $W_r$), and verified **2-round `G_2`** (`n = 2, m = 11`) with **zero invariant assumptions**:
     - `G_2` on `cap` ($R \circ S \cap T$, $n=2, m=11$): **PASS**
     - `G_2` on `sub` ($T \subseteq R \circ S$, $n=2, m=11$): **PASS**
     - `G_2` on `cycle(3)` directed ($n=2, m=11$): **PASS**
     - `G_2` on `cycle(3)` undirected ($n=2, m=11$): **PASS**
   - Verified invariant-free `G_1` on `simple_path(3)` directed and undirected ($n=1, s=8$): **PASS**
   - Verified **100% unsampled** across **all** `2,401` pairs $(x, y) \in I_2$ on `simple_path(3)` ($n=1, s=8$) and **all** `770` Spoiler moves ($385$ in $T_A$ + $385$ in $T_B$ = `1,848,770` move checks) that every pair in $I_2$ admits a legal Duplicator reply: **PASS**.

---

## 5. L15 Completeness & Caveats

- **L15 Completeness:** **COMPLETE.** Every remaining SA-inexpressible query in Table 1 (`tab:delineate`, `L299–327`) left open at `L607–609` is completely settled (for all $k \ge 3$ in both the cycle and simple-path families, both Boolean and binary forms of $R \circ S \cap T$, and $T \subseteq R \circ S$).
- **Edition note:** Primary-source verification used `arXiv:cs/0308014v2` (`expr_pwr_sa.tex`, 2004-03-03, *"to appear in Information Processing Letters"*). The paywalled journal print (*IPL* `91(2):93–98`, 2004) was not directly inspected here (standard caveat for Gate 3 if accessible).
