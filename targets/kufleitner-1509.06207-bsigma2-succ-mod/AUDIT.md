# Strictly Blind Adversarial Audit: `kufleitner-1509.06207-bsigma2-succ-mod`

- **Auditor:** `audit-1` (Pro-tier, strictly blind: `notes/` was never listed, opened, or read)
- **Target:** `targets/kufleitner-1509.06207-bsigma2-succ-mod/` (Part 1: Factor topology $\mathbb{B}(\tau_{\mathrm{fac}})$ and $\mathbb{B}\Sigma_2[<,+1]$ over $\Gamma^\infty$ and $\Gamma^\omega$, plus fixed-modulus Proposition 2 for $\mathbb{B}(\tau_d^{\mathrm{mod}})$; Part 2 general modular collapse left explicitly open)
- **Primary Sources Checked:**
  - `tools/.arxiv_cache/eprint/1509.06207/main.tex` (Kufleitner & Walter, `arXiv:1509.06207v1`, **KW15**)
  - `tools/.arxiv_cache/pdf/1101.0115v1.pdf` (Kallas, Kufleitner & Lauser, `arXiv:1101.0115v1`, STACS 2011, **KKL11**)
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (none edited)
- **Verdict:** **PASS** (0 mathematical defects; 2 minor non-blocking editorial nits noted below)

---

## 1. Statement & Definition Fidelity

1. **Verbatim quote (`TARGET.md` vs. KW15 `main.tex` L953–L961):** Exact verbatim match. Scope split in `TARGET.md` and `PROOF.md` is honest and unambiguous: Part 1 (Boolean combinations of factor-open sets and decidability of $\mathbb{B}\Sigma_2[<,+1]$ over $\Gamma^\infty$ and $\Gamma^\omega$) is proved completely; Part 2 records only the fixed-modulus characterization $(\mathrm{M}_d)$ (Proposition 2) while leaving a computable modulus-collapse bound $d_0(h)$ and full decidability of $\mathbb{B}\Sigma_2[<,\mathrm{MOD}]$ explicitly open.
2. **Core definitions (`PROOF.md` §1 vs. KKL11 §2 & KW15 §2):**
   - Overlapping product $\circ_k$, $A^{*_k}$, $A^{\omega_k}$, $A^{\infty_k}$, $k$-factor monomials/polynomials, and $k$-factor topology $\tau_k$ match KKL11 p. 3 & §2.1 verbatim.
   - Basic neighborhood identity $u \circ_k A^{\infty_k} = \{u\gamma \in \Gamma^\infty : \mathrm{alph}_k(\mathrm{last}_{k-1}(u)\gamma) \subseteq A\}$ for $u \in \Gamma^{\ge k-1}$, edge cases $1 \le |u| < k-1$ ($u \circ_k A^{\infty_k} = \{u\}$) and $u = 1$ ($A^{\infty_k} = \{1\} \cup \bigcup_{w \in A}(w \circ_k A^{\infty_k})$), chain monotonicity $\tau_{k_1} \subseteq \tau_{k_2}$, and trivial alphabet $\Gamma = \emptyset$ all check out without error.
   - Strong recognition via linked pairs $(s, e)$ ($se = s, e^2 = e$, $1^\omega = 1$) and syntactic preorder $\le_L$ ($u \le_L v$ iff $xvyz^\omega \in L \Rightarrow xuyz^\omega \in L$ and $x(vy)^\omega \in L \Rightarrow x(uy)^\omega \in L$) match KKL11 p. 5–6 verbatim (downward-closed convention, consistent with KKL11 Lemma 3.7).
   - First-order logic signature $\mathrm{FO}[<,+1]$ ($\top, \bot, \lambda(x)=a, x<y, x=y+1$) matches KKL11 p. 4 verbatim.

---

## 2. Adversarial Line-by-Line Verification

### 2.1 Helper Lemmas 1–3 (`PROOF.md` §2)
- **Lemma 1 (Monotonicity of basic neighborhoods):** Verified for $n = 1$ and $n \ge 2$, $\gamma = 1$ and $\gamma \neq 1$. Airtight.
- **Lemma 2 (Ramsey factorization with tail overlap):** Checked $0$-based indexing carefully ($|u_0| = i_1 > i_0 \ge p \ge k$, $x_k \alpha[i_1..] = \alpha[i_1 - (k-1)..]$ is a suffix of $\alpha[p - (k-1)..]$, $\hat e = \alpha[i_1..i_R-1] \in [e] \cap \Gamma^+$ with $\mathrm{last}_{k-1}(x_k \hat e) = x_k$ and $\mathrm{alph}_k(x_k \hat e) = C$). Airtight.
- **Lemma 3 (Factor stabilization under pumping):**
  - Part (1): Checked all three cases of start position $i$ in $p g^N q$ ($i < P$, $i \ge P + (N-n)d$, and $P \le i < P + (N-n)d$ using $r + n - 1 < d - 1 + n \le nd$). Airtight.
  - Part (2): Maximal $j$ with $s_j \le a$ gives $a + n - 1 \le s_{j+1} + n - 2 < s_{j+1} + |P_{j+1}|$ when $j \le r-1$, and containment in $P_r \subseteq P_{r-1} b_{r-1} P_r$ when $j = r$. Airtight.
  - Part (3): Induction on $t \ge 1$ holds verbatim whenever $W_j \in \Gamma^+$ has suffix $x_j \in \Gamma^{\ge n-1}$.

### 2.2 Proposition 1 (Fixed-$k$ characterization $(\mathrm{F}_k)$, `PROOF.md` §3)
- **`(3) ⇒ (1)`:** Regularity of $W \circ_k A^{\infty_k} = \bigcup_{z \in \Gamma^{k-1}} (W \cap \Gamma^* z) \cdot R_{k, z, A}$ verified for both $k=1$ and $k \ge 2$. Finite-word part $L \cap \Gamma^*$ is cleanly separated via $(L \cap \Gamma^*) \cup (\Gamma^\omega \cap \bigcup L_k(s, x_k, C))$ using $\Gamma^*, L \cap \Gamma^* \in \tau_k^{\mathrm{reg}}$. Both `⊆` (via Lemma 2) and `⊇` (via Lemma 2 at $p' = \max(|\tilde u|, k)$ and $(\mathrm{F}_k)$) are airtight, including $w = 1$ (length-$0$ path in $G_{k, C}$).
- **`(2) ⇒ (3)`:** DNF reduction $\bigcup_{i=1}^r (U_i \setminus V_i)$ ($r \ge 0$) is valid for any topology. The zig-zag induction on $\ell = 0, \dots, r$ yields the contradiction at $\ell = r$ (and directly for $r = 0$).
  - *Minor Nit 1 (non-blocking):* In `(2) ⇒ (3)`, invoking "Lemma 3(3) (with all suffixes $x_k \in \Gamma^{k-1}$)" for $\alpha_\ell = p_\ell \hat e^\omega$ and $\beta_\ell = p'_\ell w_{st} \hat f^\omega$ is slightly loose because $|\hat e|, |\hat f|$ may be $< k - 1$ and $w_{st}$ may be empty or shorter than $k - 1$, whereas Lemma 3(3) literally requires each $W_j \in \Gamma^+$ to have suffix $x_j \in \Gamma^{\ge k-1}$. Replacing $\hat e, \hat f$ by $\hat e^k, \hat f^k$ (as Theorem 1 Step 1 already does) and applying Lemma 1 to $w_{st}$ immediately validates $\alpha_\ell \in p_\ell \circ_k C^{\infty_k}$ and $\beta_\ell \in p'_\ell \circ_k C^{\infty_k}$ with zero mathematical gap.
- **Decidability:** Finite BFS on $G_{k, \Gamma^k}$ (from all $(h(z), z)$, $z \in \Gamma^{k-1}$), on $M \times \Gamma^{k-1} \times \mathcal{P}(C)$ (nonempty loop since $C \neq \emptyset$), on $G_{k, C}$, and ultimately periodic word testing $u_0 \hat e^\omega \in L \iff v_0 \hat f^\omega \in L$ on the extended Büchi automaton. Airtight.

### 2.3 Theorem 1 (Linear Collapse Bound $k_0 = 3|M|$ and $\mathbb{B}(\tau_{\mathrm{fac}})$, `PROOF.md` §3)
- **Step 1:** Replacing $\hat e, \hat f$ by $\hat e^{k_0}, \hat f^{k_0}$ ensures $|\hat e|, |\hat f| \ge k_0$, $\mathrm{last}_{k_0-1}(\hat e) = x_{k_0}$, and $\mathrm{alph}_{k_0}(x_{k_0} \hat e^j) = \mathrm{alph}_{k_0}(\hat e^{j+1}) = C$ for all $j \ge 1$ (checked both inclusions). Canonical prefix-pumping $\mathrm{pump}_N(u) = u^{(1)} g_u^N u^{(2)}$ works in *any* finite monoid $M$ (no aperiodicity or commutativity required), preserves $h$, gives $|\mathrm{pump}_N(u)| \ge N$, and satisfies $(*)$ via two applications of Lemma 3(1). Since $|ubv| \le 3m - 1 < 3m = k_0$, every factor $ubv$ of any $Z \in \Gamma^{\ge k_0}$ with $\mathrm{alph}_{k_0}(Z) \subseteq C$ extends to a $k_0$-factor in $C$, hence lies in $T_C$ (which is nonempty since $C \neq \emptyset$).
- **Step 2:** Checked $\mathrm{Pump}_N^R$ block alignment explicitly: because the remainder $b \in \Gamma^{<m}$ sits on the left of $\mathrm{Pump}_N^R(\alpha_\tau)$ and $\mathrm{Pump}_N^R(\beta_\tau \hat e')$, no two remainders are ever adjacent in $\mathrm{pump}_{N_0}(x)\,\hat e_\tau(N)$, every consecutive pair of pumped blocks has separator in $\Gamma^{<m}$ and unpumped triple in $T_C$, and every block $\hat e_\tau(N), \hat e(N), \hat f(N), w_{st}(N), w_{ts}(N)$ lies in $\Gamma^+$ and ends in $\mathrm{pump}_N(x)$ or $\mathrm{pump}_N(y)$ of length $\ge N \ge n$ (so Lemma 3(2) and Lemma 3(3) apply literally everywhere). Verified $s h(w_{st}(N)) = s e h(w_{st}) f = t$ and $\mathrm{alph}_{k_0}(x_{k_0} z_{st}) = C$ (including when $w_{st} = 1$).
- **Step 3 (Beating arbitrary/non-regular/unbounded-$k$ open sets in $\tau_{\mathrm{fac}}$):** Crucially, $U_i, V_i \in \tau_{\mathrm{fac}}$ need neither be regular nor lie in a fixed $\tau_k$. Because $\alpha_\ell = p_\ell \hat e(N_\ell)\hat e(N_\ell+1)\cdots$ and $\beta_\ell = p'_\ell w_{st}(M_1)\hat f(M_1)\hat f(M_1+1)\cdots$ send their pumping parameter $N \to \infty$, for any adversarially chosen $(m_1, q_1, A_1)$ (resp. $(m_2, q_2, A_2)$) from $U_{i^*}$ (resp. $V_{i^*}$), picking $M_1 \ge \max(N_\ell, m_1)$ past $q_1$ (resp. $M_2 \ge \max(M_1, m_2)$ past $q_2$) forces $C_{m_1} = \mathrm{alph}_{m_1}(\hat e(M_1+1)) \subseteq A_1$ (resp. $C_{m_2} \subseteq A_2$) while maintaining $n_i \le N_\ell \le N_{\ell+1}$ for all $i \in I_\ell$. The contradiction at $\ell = r$ (and $r = 0$) is completely airtight.
- **Subspace reduction ($L \subseteq \Gamma^\omega$):** Since $\Gamma^* \in \tau_1 \subseteq \mathcal{T}$ and intersection with $\Gamma^\omega$ is a Boolean homomorphism, $L \in \mathbb{B}(\mathcal{T}|_{\Gamma^\omega}) \iff L \in \mathbb{B}(\mathcal{T})$ in $\Gamma^\infty$ for $\mathcal{T} \in \{\tau_k, \bigcup_k \tau_k, \tau_{\mathrm{fac}}\}$. Airtight.

### 2.4 Lemmas 4–5 and Theorem 2 ($\mathbb{B}\Sigma_2[<,+1]$ over $\Gamma^\infty$ and $\Gamma^\omega$, `PROOF.md` §4)
- **Lemma 4:** Bijection onto $k$-compatible words, $\circ_k$-morphism property, pullback of $\infty$-monomials (both $p \ge 1$ and $p = 0$), and $k_1 \le k$ refinement via $\sigma_{k_1}(w) = \pi(\tilde w')\,\sigma_{k_1}(b)$ and trailing $b\emptyset^*$ all checked (including $q = 0$, $s = 0$, $|w| = k$, $k_1 = k$). Airtight.
- **Lemma 5:** Binary marked-position merge preserves $\tilde w \in N \subseteq M_1 \cap M_2$ and trailing $b\emptyset^*$ (since $A_r = \emptyset$ forces position $|\tilde w|-1$ to be marked with $b$ and $C_p = \emptyset \cap B_t = \emptyset$). Airtight.
- **Theorem 2 `(1) ⇒ (2)`:** Direct from KKL11 Theorem 3.1 (`(2) ⇒ (1)`). Airtight.
- **Theorem 2 `(2) ⇒ (3)`:**
  - (3b) follows from KKL11 Theorem 3.1 (`(1) ⇒ (4)`) and Theorem 1.
  - (3a): Checked KKL11 Lemma 3.7 (p. 11–12) order direction: $K_{i, t} = \{w \in \Gamma^* : h_i(w) \le_i t\}$ is downward closed for $\le_i$ (matching KKL11 Lemma 3.7's $h(u) \le h(w)$), so $K_{i, t}$ is a $(2|M_i|)$-factor polynomial, hence $\Sigma_2[<,+1]$-definable over $\Gamma^*$ (KKL11 Thm. 3.2). Since $\le_i$ is a partial order on $M_i$, $h_i^{-1}(t) = K_{i, t} \setminus \bigcup_{t' <_i t} K_{i, t'} \in \mathbb{B}\Sigma_2[<,+1]$, and the product homomorphism $g = (h_1, \dots, h_r)$ refines $\equiv_L$, so every $h^{-1}(s)$ is a finite Boolean combination of $h_i^{-1}(t_i)$'s.
  - **Boundary predicates ($\min, \max$) & semigroup equivalence $h(\Gamma^+) \in \mathbf{DD}_2$:** Checked carefully! Over $\Gamma^+$, $\min$ and $\max$ are expressible inside $\Sigma_2[<,+1]$ without extra alternation via $\exists x_{\min} \exists x_{\max} \forall y\,(x_{\min} \le y \land y \le x_{\max} \land \dots)$, so $\mathbb{B}\Sigma_2[<,+1] = \mathbb{B}\Sigma_2[<,+1,\min,\max] = \text{dot-depth } 2$ over $\Gamma^+$ (Thomas 1982; KKL11 p. 2, 8). The empty word $\{1\}$ is defined over $\Gamma^*$ by $\forall x\,\bot \in \Pi_1 \subseteq \mathbb{B}\Sigma_2[<,+1]$ and $\Gamma^+$ by $\exists x\,\top$. The embedding $h(\Gamma^+) \hookrightarrow \prod_{s \in M} \mathrm{Synt}_+(h^{-1}(s) \cap \Gamma^+)$ and quotient directions are exact (including when $1_M \notin h(\Gamma^+)$).
- **Theorem 2 `(3) ⇒ (1)`:**
  - Finite-word fibers $h^{-1}(s) \cap \Gamma^{\ge k} = \sigma_k^{-1}(R_s)$ via KKL11 Thm. 3.2 and Lemma 4(2) (handling singletons in $\Gamma^{<k}$ and $\Gamma^{\ge k}$ cleanly), giving $(\dagger)$ with degree bound $m_0 \ge 1$.
  - **Claim ($\sigma_k(\alpha) \equiv_\ell^\infty \sigma_k(\beta)$ and $\alpha \in L \Rightarrow \beta \in L$):**
    - Verified all three technical repairs over KW15 Proposition `prp:algebra2monomial` (testing $\mathrm{im}$ via degree-$1$ monomials $\Delta^* d D^\infty$; Ramsey prefixes $u, v$ via Lemma 2 at $p = p_1 + k - 1$ with exact index alignment $\sigma_k(\alpha[p-(k-1)..]) = \tilde \alpha[p_1..]$; forcing $N'$ to end in $b\emptyset^*$ via degree-$(m_0+1)$ refinement $\widehat{M'}$ so $N = B_0^* d_1 \cdots d_\kappa C^\infty$ is a genuine $\infty$-monomial and $\tilde u \tilde z$ is $k$-compatible; using $P = A_0^* a_1 \cdots a_g A_g^\infty$ directly).
    - Checked all boundary cases of $\tilde u \tilde z \equiv_{m_0} \tilde v$: $\tilde z = 1$, $d = 0$, $j' = d$, $g = 0$, $g = j'$, $g = d$. All hold cleanly.
  - **Reconstruction in $\mathcal{B}_k$:** Checked $\Gamma^* = \Gamma^{<k} \cup \bigcup_{u \in \Gamma^k} ((\Gamma^k)^{*_k} \circ_k u \circ_k \emptyset^{\infty_k}) \in \mathcal{B}_k$, $\Gamma^\omega, \Gamma^{\ge k} \in \mathcal{B}_k$, $L \cap \Gamma^\omega \in \mathcal{B}_k$, and $L \cap \Gamma^* \in \mathcal{B}_k$ (including degree-$0$ $\infty$-monomials $A_0^\infty$ where $\sigma_k^{-1}(A_0^\infty) \cap \Gamma^{\ge k} = A_0^{\infty_k} \cap \Gamma^{\ge k}$).
- **Decidability (Theorem 2):** Combines effective computation of $h_L : \Gamma^* \to \mathrm{Synt}(L)$, Theorem 1 for $(\mathrm{F}_{3|M|})$, and Thomas (1982) + Straubing (1985, $\mathbf{DD}_2 = \mathbf{V}_2 * \mathbf{D}$) + Place–Zeitoun (2014, decidability of $\mathbf{V}_2$) for $h_L(\Gamma^+) \in \mathbf{DD}_2$ (consistent with KW15 `main.tex` L948–L953). The $\Gamma^\omega$ reduction via $\psi_{\mathrm{fin}} = (\forall x\,\bot) \lor (\exists x \forall y\,(y \le x)) \in \mathbb{B}\Sigma_2[<,+1]$ is exact.

### 2.5 Worked Examples (§5) & Fixed-Modulus Proposition 2 (§6)
- **Section 5 Examples ($L_1, L_4, L_2, L_{\mathrm{even}}$):** All four examples — including idempotency, linked-pair identities $se = sf = s$, exact $k$-factor equality, and separating membership for every $k \ge 1$ — were independently checked both algebraically and computationally.
- **Section 6 (Proposition 2, $(\mathrm{M}_d)$):** Both directions (`⇒` via DNF zig-zag in $\tau_d^{\mathrm{mod}}$; `⇐` via residue-tracked Ramsey factorization and regular open combinations $L_d^{\mathrm{mod}}(s, r_1, C)$) and finite-BFS decidability are completely sound.
  - *Minor Nit 2 (editorial typo):* Section 0 says *"In Section 5 we record and prove Proposition 2"*, whereas Proposition 2 is in Section 6.

---

## 3. Mechanical & Independent Verification

1. **Official verifier (`verify.py`):**
   - Command: `.venv/bin/python -B -W error -u targets/kufleitner-1509.06207-bsigma2-succ-mod/verify.py`
   - Result: **EXIT 0** (`ALL_CHECKS_PASSED`, `<1s`):
     - Suite 0: AST zero-float / zero-Div / stdlib guard PASS
     - Suite 1: $(\mathrm{F}_k)$ verified on 10 examples (`|M_aa|=9, |M_4|=20, |M_ev|=13, |M_2|=10, |M_aba|=17`)
     - Suite 2: Lemma 3 & Theorem 1 pumping construction PASS (`|T_C|=11, |C_3|=5, |C_4|=7`)
     - Suite 3: Lemma 4 refinement (7 cases) & Lemma 5 compression (62 words) PASS
     - Suite 4: $(\mathrm{M}_d)$ verified on $L_{\mathrm{even}}$ ($d = 1..4$) and $L_{aa}$ ($d = 1..3$) PASS
2. **Independent AST & hygiene check:**
   - Independent AST parse of `verify.py` (`885` lines): `floats=[]`, `divs=[]`, stdlib-only.
   - Grep hygiene check on `PROOF.md` and `verify.py`: zero internal worker/board/notes/scratch references.
3. **Independent adversarial stress test** (written from scratch in scratch directory, testing cases not covered by `verify.py`):
   - **Test A (Non-commutative, non-aperiodic $|M|=4$ monoid for Theorem 1, $k_0 = 12$):** Verified Step 1 & Step 2 with *distinct* $s \neq t$, $e \neq f$, $x \neq y$, and short $|w_{ts}| = 1$ across `|T_C|=42`, `N=1..4`, `n=1..N`, plus multi-parameter zig-zag tails. **PASS.**
   - **Test B (Section 5 witnesses):** Independently verified $L_{\mathrm{even}}$ and $L_2$ witnesses for $k = 1..6$ and $L_4$ witness at $k = 2$. **PASS.**
   - **Test C (Theorem 2 Claim core):** Simulated $N'$, $\hat{\tilde v}$, $\tilde z$, $k$-compatibility of $\tilde u \tilde z$, and $\tilde u \tilde z \equiv_1 \tilde v$ across all degree-$\le 1$ monomials over $\Delta_2 = \{a,b\}^2$ (`|M_u|=102, |tz|=20`). **PASS.**

---

## 4. Final Verdict

**PASS.** Part 1 (Proposition 1, Theorem 1 with linear collapse bound $k_0 = 3|M|$ for $\mathbb{B}(\tau_{\mathrm{fac}})$ over $\Gamma^\infty$ and $\Gamma^\omega$, and Theorem 2 giving the effective characterization and decidability of $\mathbb{B}\Sigma_2[<,+1]$ over $\Gamma^\infty$ and $\Gamma^\omega$) and the partial Part 2 result (Proposition 2 for fixed-modulus $\mathbb{B}(\tau_d^{\mathrm{mod}})$) are mathematically airtight, honestly scoped, and mechanically checked. Ready for independent Gate 3 prior-art review.
