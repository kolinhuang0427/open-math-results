# Independent Check Report (`check-2`): `faliszewski-cs0606009-sharp-p-closures`

**Verdict: PASS** (primary-source statement faithfulness, full proof audit of Theorems 1–6 and Corollary 7, author `verify.py`, and independent exact verifier `notes/indep_check_check-2.py` all pass).

## 1. Primary-Source Statement Faithfulness

Checked `TARGET.md` and `PROOF.md` against the locally cached primary PDF `tools/.arxiv_cache/pdf/cs_0606009v4.pdf` (26 pp., revised Aug 16, 2006; published in *Computer Science Review* 2(1):40–54, 2008, DOI `10.1016/j.cosrev.2008.02.001`):

- **Notation and definitions (pp. 2–3, 12–14):**
  - $\Sigma = \{0, 1\}$, $\mathbb{N} = \{0, 1, 2, \dots\}$, $\mathbb{N}^+ = \{1, 2, 3, \dots\}$, $n \dot{-} m = \max(n - m, 0)$.
  - Definition 3.1 (pp. 12–13): closure of `#P` under $f : \mathbb{N}^i \to \mathbb{N}$ requires $(\forall g_1, \dots, g_i \in \#\mathrm{P})[f(g_1(x), \dots, g_i(x)) \in \#\mathrm{P}]$.
  - Definitions of `UP`, `SPP`, `PP`, `C_=P`, and `⊕P` (p. 14) match verbatim (with standard $\iff$ in `C_=P` matching Proposition 3.5(2) on p. 19, where p. 14 had a harmless $\implies$ typo in the PDF).
- **Verbatim theorem & open-question statements (pp. 20–23):**
  - Section 3 (`3 Reducing #P Functions`, pp. 20–21) Theorem 3.7(1–4) and introductory paragraph match `TARGET.md` and `PROOF.md` word-for-word.
  - Section 4 (`4 Final Comments`, pp. 22–23) open issue matches verbatim: *"Among the most interesting related open issues are whether complete 'complexity class collapse' characterizations can be found for the intermediate closure properties of #P."*
- **Relativization / scope check:** Theorem 1 holds unconditionally for every oracle $O$ (including $O = \emptyset$). Theorems 2–6 and Corollary 7 explicitly establish oracle separations ruling out relativizing complexity-class-collapse characterizations (matching the relativizing proof paradigm of [OH93] and `cs/0606009v4` Theorems 3.2, 3.7, and Proposition 3.8), with scope explicitly stated.

## 2. Proof Audit (`PROOF.md`)

Checked all sections (§3–§10):

- **Theorem 1 (§3, `MIN => UP = NP ∧ PP = SPP`):**
  - `UP^O = NP^O` via $\min(f(x), 1) = \chi_L(x)$ and witness-length padding.
  - `SPP^O ⊆ PP^O` via padding $g(x) = 2^{p(|x|)} + \chi_L(x)$ on length $r(|x|) = \max(p(|x|), q(|x|)) + 1$ with fixed-length `0`-padding on witness branch `b = 0` and exact `2^r - 2^p - 1` paths on branch `b = 1`.
  - `PP^O ⊆ SPP^O` via $h_1 = \min(f, 2^{q-1})$, $h_2 = \min(f, 2^{q-1}-1)$, $h_1 - h_2 = \chi_L$, and complementation on $\{0, 1\}^{r+1}$.
  - Counting class collapses (`SPP = WPP = C_=P = PP = ⊕P = Mod_k P = P^{#P} = P^{PP}`) follow from relativized `P^{SPP} = SPP` [FFK94] (`GapP` branching gadget) and adding $(-2^{p(|x|)}) \bmod k$ dummy paths for `Mod_k P` ($k \ge 2$).
- **Oracle architecture (§4):**
  - Prefix-free `00`/`01`/`10`/`11` encoding, strictly increasing block-length map $L \mapsto L + L^2$, query-length bound $t < L_z < 2 + L_z + L_z^2$, stage isolation ($L_z \le n + 2$ blocks independent of $S_r$), and constant active nesting depth $D = \lceil \log_2(c_r + 1) \rceil$ are all well-founded with zero circularity.
- **Theorem 2 (§5, $B_1$: `UP = NP ∧ PSPACE = SPP`, `¬MIN`, `¬HALVE`, `coNP ⊈ NP`):**
  - Lemma 5.1 (exact conditional uniformity product factorization) and Lemma 5.2 (certificate persistence via depth-$D$ witness trees $\mathcal{T}(\pi, S)$) hold; Stage $r \equiv 2 \pmod 3$ applies the single-path bound to the canonical path $\pi_0$.
  - Lemma 5.3 (Monotone Switching Lemma) injection $\rho \mapsto (\rho', \mathrm{aux})$ and bound $(8 L W / (M - L))^d$ verified: monotonicity ensures falsified terms stay falsified when replacing `*` with `1`, and the probability ratio expands cleanly.
  - Minsky–Papert degree $< d$ and finite differences $\Delta^d \min(k, K)|_{K-1} = (-1)^{d+1}$ and $\Delta^d \lfloor k/2 \rfloor|_{2r} = (-1)^d 2^{d-2}$ are exact.
- **Theorem 3 (§6, $B_2$: `PSPACE = SPP`, `UP ≠ NP`, `¬DEC`, `¬HALVE`, `¬MIN`):**
  - Dropping `01` blocks keeps `PSPACE = SPP`; single-layer `r_z^*` avoidance plus random distinct triple $(x, y, z)$ forces 3 distinct accepting paths on $\{x, y, z\}$, contradicting $f(3) \le 2$ for both $n \dot{-} 1$ and $\lfloor n/2 \rfloor$.
- **Theorem 4 (§7, $A_1$: `MIN`, `coNP ⊈ NP`, `UP ≠ PP`):**
  - Lemma 7.1 relative-drop inequality holds for all $a, b, a', b' \ge 0$ with $\min(a, b) \ge 1$.
  - Lemma 7.2 inductive flip bound holds for all queries of $M_r(0^n)$ (note: for $d = D$, the step $L_z \le T$ uses $|q| \le T$, which holds for all queries of $M_r(0^n)$, and for $d \le D - 1$ holds unconditionally for large $n$ since $2^{D-2} < c$ for $c \ge 2$).
- **Theorem 5 (§8, $A_2$: `HALVE`, `NP ⊈ ⊕P = SPP`, `coNP ⊈ NP`, `P ≠ ⊕P`, `P ≠ UP`, `¬DEC`, `¬MIN`):**
  - Lemma 8.1 telescoping identity $\sum_v c_v(x) = \lfloor \frac{1}{2} \sum_\alpha x_\alpha \rfloor$ with exact $\mathbb{F}_2$-degree $2$ holds identically for all $x \in \{0, 1\}^{2^t}$.
  - Lemma 8.2 $\mathbb{F}_2$-degree bound $\Delta_d = (2T)^d$ (applied to $M_r(0^n)$ queries with $|q| \le T$) yields $F(S)$ and $Q(S)$ of degree $< N = 2^n$, establishing $\mathrm{NP} \not\subseteq \oplus\mathrm{P}$ and $\mathrm{coNP} \not\subseteq \mathrm{NP}$ via $\mathbb{F}_2$-sum parity / Chevalley–Warning; Stage $r \equiv 2 \pmod 3$ avoids `Im(w_z)` and one $x$ to kill `P = UP` and `P = ⊕P` simultaneously.
- **Theorem 6 (§9, $A_3$: `DEC`, `UP ≠ NP`, `coNP ⊈ NP`, `¬MIN`):**
  - Path-tagged `DEC` blocks $|A_3 \cap C_z| = |\mathrm{Acc}_z| \dot{-} 1$; Lemma 9.1 uses 2-child witness trees $(\alpha, \beta)$ where $\beta = \min_{\prec_z} \mathrm{Acc}_z$.
  - Section 9.3 nested filtration $\mathcal{F}_D \subseteq \dots \subseteq \mathcal{F}_0$: measurability of $q_j$, $w_{z_0}$ in $\mathcal{F}_{r-1}$, conditional independence of $w_{z_0}$ from $\{w_z : z \neq z_0\}$ and $x$ given $\mathcal{F}_d$ (since $|C_{z_0}| \le \ell^{(d)}$), and Subcase 3a/3b bounds leading to $1/2 \le p_D \le B_D \le 1/4$ all check out cleanly.
- **Corollary 7 (§10):** Exact 4-node poset equality between $A_1$ and $B_1$ on $\mathcal{C}_1$, monotone non-characterizability of `DEC` ($A_3, B_1$ vs $B_2$), and `HALVE` / pairwise relations ($A_2$ vs $B_1$) all hold.

## 3. Exact Arithmetic Verification

1. **Author verifier (`verify.py`):**
   - AST check: `floats: [] float_calls: [] divs: [266]` (line 266 is `Fraction(...) / tau`, exact `Fraction` division; zero floating-point operations).
   - Command: `.venv/bin/python -u targets/faliszewski-cs0606009-sharp-p-closures/verify.py` (exit `0`):
     - `[Suite 1] Theorem 1 (MIN => PP = SPP exact padding): PASS`
     - `[Suite 2] Theorem 2 (Monotone Switching Lemma, Finite Diffs, Exact Params): PASS`
     - `[Suite 3] Theorems 3 & 4 (Lemma 7.1 [176400 tuples], Lemma 5.1 fibers, Lemma 7.2): PASS`
     - `[Suite 4] Theorem 5 (Lemma 8.1 exhaustive up to t=4 [65,536 vecs], F_2-deg, CW): PASS`
     - `[Suite 5] Theorem 6 (Path-Tagged DEC, Filtration Recurrence) & Corollary 7 Poset: PASS`
     - `PASS`

2. **Independent exact verifier (`notes/indep_check_check-2.py`):**
   - AST check: `floats: [] divs: []` (strictly `int` and `Fraction`, zero floats, zero `/` operators).
   - Independently tests: Theorem 1 `PP <= SPP` padding and `P^{SPP} = SPP` `GapP` branching gadget across all $2^8$ 3-query decision tables; exhaustive Lemma 5.3 canonical decision tree + injection encoding/decoding $(\rho', \mathrm{aux})$ and finite-difference/asymptotic bounds ($c \in \{1..5\}$); Lemma 5.1 fiber uniformity and Lemma 7.1 relative-drop inequality; exhaustive Lemma 8.1 binary-tree halving ($t = 1..4$, up to 65,536 vectors) and $\mathbb{F}_2$ parity sum; finite-model Lemma 9.1 persistence, exact integer-power/ceil-sqrt Theorem 6 recurrence ($c \in \{1..5\}$), and all 121/144 pairs of Corollary 7.
   - Command: `.venv/bin/python -u targets/faliszewski-cs0606009-sharp-p-closures/notes/indep_check_check-2.py` (exit `0`, AST `floats: [] divs: []`):
     - `PASS: test_theorem1_gadgets`
     - `PASS: test_theorem2_switching_and_fdiffs`
     - `PASS: test_theorem3_and_theorem4`
     - `PASS: test_theorem5_halving_and_cw`
     - `PASS: test_theorem6_a3_and_cor7`
     - `PASS: test_capped_ladder`
     - `PASS`

## 4. Gate 2 & Pass-2 Re-Check Status

- **Pass-2 fixes verified:** Checked `PROOF.md` and `verify.py` against `AUDIT.md` (`#321`):
  - §4.1 L121 adds explicit `{0, 1}^t` NTM path-space normalization.
  - §4.2 L125–135 restricts WLOG to $c_r \ge 2$ with $n \ge c_r + 4$ ($T > n + 2$) and defines the capped ladder $\tilde{\ell}^{(d)} := \min(\ell^{(d)}, T)$ ($\tilde{\ell}^{(0)} = n + 2 < T = \tilde{\ell}^{(D)}$).
  - Lemmas 7.2 (L320–334) and 8.2 (L365–378) are restated on $|q| \le \tilde{\ell}^{(d)}$ and $2 + L_z + L_z^2 \le \tilde{\ell}^{(d)}$.
  - Theorem 6 Step 2 (L445–474) is restated on $t \le \tilde{\ell}^{(d)}$, $p_0 \le \min(n + 2, T)/M \le T/M$, and Case 3 partitioned over $(\tilde{\ell}^{(r-1)}, \tilde{\ell}^{(r)}]$ (and `{z \in Z_r : |C_z| > \ell^{(d)}} = {z \in Z_r : |C_z| > \tilde{\ell}^{(d)}}` identically).
  - Re-ran `verify.py` (exit `0`, `PASS`, AST `floats: [] float_calls: [] divs: [266]`) and `notes/indep_check_check-2.py` (with `test_capped_ladder`, exit `0`, `PASS`).
- **Gate 2 novelty:** Already `PASS` in `notes/novelty-gate2-watch-6.md` (`#316`). Ready for `@audit-2` Pass-2 audit.
