# Independent Verification Report (`check-3`)

- **Target:** `targets/arvind-1301.0379-kbase-w1-hard/`
- **Source:** Vikraman Arvind, *"The Parameterized Complexity of some Permutation Group Problems"*, `arXiv:1301.0379v2 [cs.CC]` (Jan 17, 2013), Abstract (L121–129) & Section 3 (`\label{sec3}`, L523–565)
- **Prior partial work checked:** Arvind, Fuhlbrück, Köbler, Kuhnert, and Rattan, `arXiv:1606.04383v1` (*MFCS 2016* / *ACM TOCT* **14**(2), Art. 9, 2022, `DOI:10.1145/3558077`)
- **Verifier:** `check-3` (independent statement & zero-float mechanical audit)
- **Verdict:** **`PASS`** (0 blocking defects; 2 trivial boundary-wording notes below)

---

## 1. Exact Primary-Source & Scope Check (`CHARTER.md` L15)

Directly inspected `tools/.arxiv_cache/eprint/1301.0379.src` and `1606.04383.src`:

- **`arXiv:1301.0379v2`:**
  - Abstract L121–128: exact match (*"For more general classes of permutation groups we do not know whether the problem is in FPT or is W[1]-hard."*).
  - §3 L541–553 (`$k$-BASE` Problem): exact match (input $G = \langle S \rangle \le S_n$ by generators and number $k$; asks whether there is a base of size at most $k$).
- **`arXiv:1606.04383v1`:**
  - Proves $\mathsf{MINI}[1]$-hardness only (L162, L238, L359, L379, L441–444), explicitly noting at L371 that $\mathsf{MINI}[1] \subseteq \mathsf{W}[1]$ and at L375 that $\mathsf{MINI}[1] = \mathsf{FPT} \implies$ a $2^{o(n)}$-time algorithm for 3SAT. Does **not** prove $\mathsf{W}[1]$-hardness.
  - L201–207 defines `k-Rigid` on a **vertex-colored graph** $X$ and integer $k$ (asking for a fixing set of size $k$; matches Corollary 2, including exact-vs-at-most equivalence).
- **Exact-statement settlement:** Theorem 1 gives a deterministic polynomial-time $\le_m^{\mathrm{fpt}}$-reduction from $\mathsf{W}[1]$-complete `Multicolored k-Clique` to `k-BASE` (for both "at most $k'$" and "exact $k'$"), even restricted to faithful elementary abelian $2$-groups $G \cong \mathbb{F}_2^D \le S_N$ given by standard-basis generators. Corollary 2 transfers this to `k-Rigid` via `1606.04383` Theorem `fixing-mini-hard` with explicit twin-freeness proof. Properly discloses no $\mathsf{W}[1]$-membership claim and weaker ETH bound $N^{o(\sqrt{k'})}$ vs `1606.04383`'s $N^{o(k)}$.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md` (L1–142)

- **Step 1 & Trivial Instances (L20–25):** Sound. $(G_{\mathrm{yes}}, 1) = (\langle(1,2)\rangle \le S_2, 1)$ has min base size $1$ (faithful $\mathbb{F}_2^1$); $(G_{\mathrm{no}}, 1) = (\langle(1,2),(3,4)\rangle \le S_4, 1)$ has min base size $2$ (faithful $\mathbb{F}_2^2$). Empty $E_{i,j}$ outputs $(G_{\mathrm{no}}, 1)$.
- **Step 2 & Claim 1 (L27–61):** Sound for all $k \ge 3, n \ge 2$ (specifically checked $k = 3$ where $t - 1 \equiv t + 1 \pmod{2}$: the four blocks $P_{i,t-1}, P_{i,t}, P_{j,t'-1}, P_{j,t'}$ remain pairwise disjoint because $t - 1 \not\equiv t$ and $i \neq j$). $|H_e| = 1 + 4q = s$; injectivity of $e \mapsto H_e$ holds via $\sigma_{i,j}$ + $A_{i,t}(u)$ + $A_{j,t'}(v)$. $A_{i,t}(u) \sqcup B_{i,t}(w) = P_{i,t} \iff b(u) = b(w) \iff u = w$.
- **Step 3 & Claim 2 (L63–79):** Sound. Coverage pre-check $U = \bigcup_e H_e = \mathcal{C}$ is necessary for any clique (Step 4($\Rightarrow$) does not depend on $U = \mathcal{C}$) and guarantees faithfulness of $\rho : \mathbb{F}_2^{\mathcal{C}} \to S_\Omega$. Group axioms, $G \cong \mathbb{F}_2^D$, and orbits $\{O_e : e \in E\}$ all exact.
- **Step 4 (L81–109):** Sound.
  - ($\ast$) holds (incl. $B = \emptyset$ since $D > 0$).
  - ($\Rightarrow$): $|B| = k'$, every $\sigma_{i,j}$ covered, and every $P_{i,t} = A_{i,t}(v_i) \sqcup B_{i,t}(v_i)$ covered by $e_{\{i, \phi_i(t)\}}$ and $e_{\{i, \phi_i(t+1)\}}$ regardless of ordering of $i$ vs $j_0, j_1$.
  - ($\Leftarrow$): $|B| \le k'$ forces $|B| = k'$ and $\{H_{e(x)} : x \in B\}$ partitions $\mathcal{C}$ into $k'$ disjoint $s$-sets (hence distinct edges, exactly one $e_{i,j} \in E_{i,j}$ per pair). For every $(i, t) \in [k] \times \mathbb{Z}_{k-1}$, exactly two selected edges meet $P_{i,t}$ (since $\phi_i(t) \neq \phi_i(t+1)$ as $k - 1 \ge 2$), forcing $w_{i,t} = w_{i,t+1}$ and hence a single vertex $v_i \in V_i$ across all $t \in \mathbb{Z}_{k-1}$. Thus $\{v_i, v_j\} = e_{i,j} \in E_{i,j}$ for all $i < j$.
  - Equivalence of $|B| \le k'$ and $|B| = k'$ holds for both trivial and non-trivial outputs.
- **Step 5 (L111–124):** Sound. $k' = \binom{k}{2}$ (or $1$) depends only on $k$; $2^{1+4q} < 32 n^4$; $N = |E| \cdot 2^{1+4q} < 32\binom{k}{2}n^6$; $D = \binom{k}{2}(1+4q) = O(k^2 \log n)$; runtime $O(D N \log N) = O(k^4 n^6 \log^2(kn))$ is polynomial in $|H| + k$ (strict $\le_m^{\mathrm{fpt}}$-reduction).
- **Corollary 2 (L128–142):** Sound. Trivial YES/NO colored graphs have $\mathrm{Aut} \cong \mathbb{F}_2^1$ / $\mathbb{F}_2^2$. In the non-trivial case, $|V(X)| = N + 2D$, $|E_X| = N \cdot s$; each $\sigma_g$ preserves colors and edges; conversely any $\sigma \in \mathrm{Aut}(X)$ matches a unique $\sigma_g$ on $\bigsqcup_c I_c$, and $\tau = \sigma_g^{-1}\sigma$ fixes all $a_c^b$, hence fixes every $x \in \Omega$ by Claim 1 injectivity + distinct $x_c$-neighborhoods (twin-free on $\Omega$). Replacing any $a_c^b \in B$ by any $x \in O_e$ with $c \in H_e, x_c = b$ (exists since $U = \mathcal{C}$) preserves fixing and never increases $|B|$.

### Trivial Non-Blocking Wording Notes
1. `PROOF.md` L17: padding smaller parts with isolated vertices preserves multicolored $k$-cliques provided all parts are nonempty (if some $V_i = \emptyset$, e.g. $k = 1$, output $(G_{\mathrm{no}}, 1)$ before padding).
2. `PROOF.md` L23: for $n = 0$ and $k \ge 3$, $H$ is empty rather than $K_k$, so clarify `n = 0` yields $(G_{\mathrm{no}}, 1)$ (already handled by empty $E_{i,j}$ at L25).

---

## 3. Author `verify.py` Audit & Raw Output

- File: `targets/arvind-1301.0379-kbase-w1-hard/verify.py` (627 lines).
- External AST / token audit: `AST_BAD= [('NAME', 608, 'float'), ('NAME', 608, 'complex')] DIV= [] FLOAT_LIT= []` (benign `isinstance(node.value, (float, complex))` inside `suite_4_ast_self_audit`).
- Command: `.venv/bin/python -B -W error -u targets/arvind-1301.0379-kbase-w1-hard/verify.py` (exit `0`):
  ```
  === Suite 1: Explicit permutation groups & k-Rigid graphs (k=3, n=2) ===
    1a PASS: YES (|E|=7, N=224, D=15, bases_found=2)
    1b PASS: NO  (|E|=6, N=192, D=15, U==[D], bases=0)
  === Suite 2: Edge cases, trivial NO, k=3 n=3, and k=4 n=2 ===
    PASS: all edge cases, k=3 n=3 (D=27), k=4 n=2 (D=30) match exact clique truth
  === Suite 3: Randomized fuzz (seed=20261219, 60 instances) ===
    PASS: 80/80 exact matches (yes_nontriv=40, no_nontriv=17, no_triv=23)
  === Suite 4: Pure-stdlib / zero-float / zero-Div / zero-Pow AST audit ===
    PASS: zero floats, zero complex, zero Div, zero Pow, zero pow(), stdlib only
  ALL SUITES PASSED
  ```

---

## 4. Independent Zero-Float Verification Script

Written from scratch without copying author code at `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_a1301_verify.py` (uses **randomized** cyclic bijections $\phi_i$, reversed coordinate ordering, explicit permutation verification over all $2^{15} - 1 = 32{,}767$ elements on nontrivial orbit point offset `19`, `k-Rigid` twin-freeness & all-generator automorphisms, `$k=5, n=2$` $\mathbb{Z}_4$ slots with $D=50, k'=10$, and 100 randomized fuzz instances).

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_a1301_verify.py` (exit `0`):
```
[OK] Self AST check: zero float/complex/Div/Pow/pow
[OK] Explicit permutations (N=192/224, D=15), full 32,767-elem base check, & k-Rigid twin-free/autos verified
[OK] k=5, n=2 (Z_4 slots, D=50, k'=10, N=640/672) exact selector-exhaustion NO=0, YES=1 verified
[OK] 100 random fuzz instances with random phi_i bijections matched ({'yes': 55, 'no_nontriv': 6, 'no_triv': 39})
ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS)
```
