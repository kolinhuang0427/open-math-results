# Gate 1 & Gate 2 Independent Check Receipt (`check-3`)

- **Target:** `targets/balaji-tr14-183-skew-circuits/`
- **Verdict:** **PASS** (with one minor non-blocking editorial note in §4 Proof of Theorem 2)
- **Primary Source:** Nikhil Balaji, Andreas Krebs, and Nutan Limaye, *"Skew Circuits of Small Width"*, `ECCC TR14-183` (Dec 2014; `/tmp/tr14-183.txt`), *COCOON 2015* (`DOI:10.1007/978-3-319-21398-9_16`), *Theoretical Computer Science* `821:111–123` (2020, `DOI:10.1016/j.tcs.2017.03.013`).

---

## 1. Gate 1: Statement Fidelity & Prior-Art Check

1. **Verbatim Match to `TR14-183`:**
   - `TARGET.md` matches `§6 Discussion` (p. 14, `/tmp/tr14-183.txt` L658–666) and `Definition 4` (p. 4, L148–156) verbatim, as well as the model semantics in `Lemma 7` (p. 5, L190–211) and `Theorem 12` / `Corollary 13` (pp. 6–7, L266–313): strictly layered DAG $V_1 \to \dots \to V_{\ell_0}$, input gates ($\{x_i, \neg x_i\}$ or constant $1$) count toward layer width $w$, no $\mathrm{NOT}$ gates, $\mathrm{OR}$ gates have arbitrary fan-in over $V_{t-1}$, skew $\mathrm{AND}$ gates have fan-in $\le 2$ with at least one input-gate child in $V_{t-1}$.
   - Conjecture 1 of `TR14-183` §6 ($\mathrm{Majority}_n \notin \mathrm{SK}^4$ with exponential lower bound) and the status of $\mathrm{NC}^1 = \mathrm{SK}^k$ ($4 \le k \le 6$) are stated accurately in `TARGET.md` and `PROOF.md`.
2. **Prior-Art Review (`notes/scout-4-prior-art.md`):**
   - Clean bibliographic lineage (*TR14-183* 2014 $\to$ *COCOON 2015* pp. 199–210 $\to$ *TCS* 821:111–123, June 2020; `0` Crossref/OpenCitations resolutions of $\mathrm{SK}^4$–$\mathrm{SK}^6$ bounds or collapses). Unlike $\mathrm{BP}^4$ (which contains $S_4$ and computes $\mathrm{MOD}_3$, reaching $\mathrm{ACC}^0[6]$), isolating the monotone $P_j$-uniqueness collapse into $\mathcal{I}_3^1$ for $\mathrm{SK}^4 \subseteq \mathrm{AC}^0[2]$ is genuinely novel.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **(a) Lemma 1 (Affine Representation, Intermediate/Boundary Layers, Monotone $P_j$ Uniqueness):** Verified.
  - Arbitrary input-free intermediate runs $\ell_{i_j}+1, \dots, \ell_{i_{j+1}}$ contain no input gates after $\ell_{i_j}$, hence layers $\ell_{i_j}+2, \dots, \ell_{i_{j+1}}$ are pure $\mathrm{OR}$s propagating via a fixed input-independent Boolean matrix $R \in B_{w \times (w-1)}$; pre-$\ell_{i_1}$ layers evaluate to a fixed constant $v_{\mathrm{init}} \in \{0,1\}^{w-1}$; the final block $j = L$ maps output $g_{\mathrm{out}}$ to coordinate $0$ with $\mathrm{rank}_{\mathrm{bool}}(A_L(x)) \le 1 \le w-2$ for all $w \ge 3$ (covering both $\ell_{i_L} < \ell_0$ and $\ell_{i_L} = \ell_0$, $L = 0$, $L = 1$).
  - Case A ($\ge 2$ input slots in $\ell_{i_j}$) gives $\le w-2$ non-input slots, forcing $\mathrm{rank}_{\mathrm{bool}}(A_j(x)) \le w-2$ ($A_j(x) \notin S_{w-1}$). Case B ($1$ input gate $u_j$) gives entrywise monotonicity $A_j(0) \le A_j(1)$, and any two matrices in $S_{w-1}$ have Hamming weight $w-1$, forcing $A_j(0) = A_j(1)$ if both lie in $S_{w-1}$.
- **(b) Lemma 2 & Lemma 3 (Two-Sided Ideal, $\pi|_G$ Injectivity, All-$m$ Antichain Idempotent Lemma):** Verified.
  - `Lemma 2`: $AB = P \in S_m \implies A, B \in S_m$ holds (every unit row $e_k$ in $P$ can only arise as a join of rows of $B$ equal to $e_k$, forcing $B \in S_m$ and $A = PB^T \in S_m$).
  - `Lemma 3(1)–(4)`: $\pi|_G$ injectivity holds because $M = EME \implies M^2 = M = E$. Any subgroup $H \le B_m$ with identity $E$ embeds faithfully in $\mathrm{Aut}(J(R(E)), \le) \le S_m$, and transitivity on $m$ join-irreducibles forces $(J(R(E)), \le)$ to be an antichain of $m$ distinct rows of $E$, whence $E^2 = E \implies E = I_m \in S_m$. Hence no subgroup of $B_m \setminus S_m$ or $\mathcal{I}_m^1$ acts transitively on $m$ points: for $m = 3$, every subgroup embeds in $S_2 \times S_1 \cong \mathbb{Z}_2$ (pure $2$-group of order $1$ or $2$); for $m = 5$, every subgroup embeds in $S_4 \times S_1$ (order $24 = 2^3 \cdot 3$) or $S_3 \times S_2$ (order $12 = 2^2 \cdot 3$), both solvable with prime divisors $\subseteq \{2, 3\}$.
- **(c) Lemma 4 ($\mathrm{AC}^0$ Monotone Permutation-Run Collapse):** Verified.
  - Covers both the $0$ rank-drop case ($z_1 = \dots = z_L = 0$, giving $\widetilde{M}_t = I_w$ for all $t$ and $T(x) = \prod_{j=1}^L M_j(x)$) and $\ge 1$ marked positions (`prev_{t,a}`, `inrun_{t,j}`, `last_a`, `tail_j` each depth $1$ / total $\mathrm{AC}^0$ size $O(L^2)$). Any placeholder $P_r$ where $A_r(x) \notin S_{w-1}$ always occurs multiplied by $\neg z_r(x) = 0$.
- **(d) Theorems 1 & 3 (Barrington–Thérien 1988 & Razborov–Smolensky):** Verified.
  - Fixed finite monoid $N_3 = (B_3 \setminus S_3)^1$ ($507$ elements) has only $2$-group subgroups; Barrington–Thérien (*J. ACM* **35**(4), 1988, Thm 4) computes all $L+1$ suffix products in universal constant depth $d_0 - O(1)$ (independent of $n, s(n)$) and polynomial size over $\mathrm{AC}^0[2]$. Razborov/Smolensky (1987) then yields size $2^{\Omega(n^{1/(2d_0)})}$ for $\mathrm{Majority}_n$ and $\mathrm{MOD}_{3,n}$. For $w = 5, 6$, subgroups of $\mathcal{I}_5^1$ are solvable with prime divisors $\subseteq \{2,3\}$, placing $\mathrm{SK}^5 \subseteq \mathrm{SK}^6 \subseteq \mathrm{ACC}^0[6]$ via Barrington–Thérien Thm 4.
- **(e) Theorem 2 (`4n - 2`-layer $\mathrm{SK}^5$ Circuit for $\mathrm{MOD}_{3,n}$):** Verified.
  - Gate-by-gate width $\le 5$, length $4n - 2$, zero constants $0/1$, fan-in $\le 2$ skew $\mathrm{AND}$ gates, no $\mathrm{NOT}$ gates, computing $\sum_{i=0}^{n-1} x_i \equiv 0 \pmod 3$.
  - *Minor non-blocking editorial note:* In `PROOF.md` line 110, the final layer parenthetical `(placing x_{i+1}, \neg x_{i+1} in slots 3, 4 if i + 1 < n, else \mathrm{OR}(g_0))` reads slightly ambiguously since Step 4 directly computes `r''_0 = \mathrm{OR}(slot_1, slot_2)` at `i = n - 1` (the preceding formula gives the exact output gate).

---

## 3. Verification Execution Results

1. **Author's `verify.py`** (`.venv/bin/python -u targets/balaji-tr14-183-skew-circuits/verify.py`):
   - **Exit code:** `0`, printed `PASS` (`29.44s` real, `36.45 MB` max RSS).
   - **AST check:** `floats: []`, `truedivs: []`, imports `['import random', 'from itertools import combinations, permutations']`.
   - **Suites:** Suite 1 (`B_3\S_3`: `506` ideal elems, `122` idempotents `{1: 92, 2: 30}`, `10` ideal $\mathcal{J}$-classes, `height=6`, `group_depth=2`: `PASS`); Suite 2 (`B_4\S_4`: all `2,359` ideal idempotents; `B_5\S_5`: `0/169,911` $\mathbb{Z}_5$ idempotents: `PASS`); Suite 3 (`1,000` random `w=4` + `1,000` random `w=6` circuits, `32,000` `Direct == Lemma1 == Lemma4` evals: `PASS`); Suite 4 (`MOD_{3,n}` `n=1..8`, `510` evals: `PASS`).

2. **Independent From-Scratch Verifier** (`notes/indep_check_check-3.py`):
   - **AST audit:** `INDEP AST OK`, imports `['from __future__ import annotations', 'import itertools']` (zero floats, zero `/` `ast.Div`, zero `import random`).
   - **Execution:** `/usr/bin/time -l .venv/bin/python -u targets/balaji-tr14-183-skew-circuits/notes/indep_check_check-3.py` -> **Exit code:** `0`, `2.69s` real, `21.28 MB` max RSS (`< 1 GB`).
   - **Checks run:**
     - `Check 1 PASS`: Exhaustive `B_3` (`512` elems) Lemma 2 verification; all `122` idempotents of `B_3\S_3` (`|H_E| in {1: 92, 2: 30}`) + faithful action on $J(R(E))$; exhaustive check of all `604` affine idempotents in $\mathcal{I}_3$ (`|G| in {1: 514, 2: 90}`, `100%` $\pi|_G$ injectivity); exhaustive check of all `2,359` ideal idempotents in `B_4\S_4` (`0` $4$-antichains); circulant $5$-cycle check in `B_5\S_5` (`2` non-identity idempotents, `0` with $|J|=5$).
     - `Check 2 PASS`: Synthetic $0$-rank-drop Lemma 4 test; hand-crafted adversarial skew circuits (multi-layer input-free width-$w$ gaps, empty $\mathrm{OR}$, constants `1`, alternating $x_i / \neg x_i$ consecutive layers, output at input gate, $L=1$); and `1,200` deterministic LCG-generated `w=4, 6` circuits (`19,200` evals) verifying `Direct == Lemma1 == Lemma4`.
     - `Check 3 PASS`: Gate-by-gate width-$\le 5$, length-$(4n-2)$, zero-`CONST1`, skew-`AND` audit and exhaustive truth-table check of Theorem 2's $\mathrm{MOD}_{3,n}$ circuit for `n = 1..10` (`2,046` evals), plus Lemma 1 & Lemma 4 equivalence for `n = 1..8`.
