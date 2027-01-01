# Blind Pro Adversarial Audit — `mathissen-lmcs2010-klinear-weighted-logic`

- **Auditor:** `audit-5` (strictly blind pass; read only [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), and primary source `arXiv:1001.2175` / *LMCS* **6**(1:5):1–34 (2010)).
- **Verdict:** **`PASS`** (0 blocking mathematical or verification defects; 4 minor non-blocking editorial/metadata notes recorded below).

---

## 1. Primary-Source & Verbatim Fidelity Check

Fetched `1001.2175` via `tools/arxiv_fetch.py` (`tools/.arxiv_cache/pdf/1001.2175.pdf`, 34 pp., and `tools/.arxiv_cache/eprint/1001.2175/1001.2175v1.tex`):

- **Hashes:** PDF SHA-256 `3774eead9ccb478c90fc8a1d34cc093348dae7017b0424f317fcca3ec103d405` and eprint tarball SHA-256 `c5a84a201cdc0b9173e00d0aa79503aaefbe5fb37df4d589a54e1bc570d24206` match [TARGET.md](TARGET.md) (`L20–21`, `L30`).
- **Bibliographic data:** *LMCS* **6**(1:5), pp. 1–34 (2010), published Feb. 19, 2010, `DOI:10.2168/LMCS-6(1:5)2010`, author Christian Mathissen — confirmed against PDF p. 1.
- **Verbatim open-problem quote:** [TARGET.md](TARGET.md) (`L36`) and [PROOF.md](PROOF.md) (`L15`) match `1001.2175v1.tex:L2906–2910` (VoR p. 33) word-for-word, including *"Following these pattern"* `[sic]` and Ref. [27] (Lautemann–Schwentick–Thérien, CSL 1994, LNCS 933, pp. 205–216).
- **Cited definitions and theorems:** Every label and line citation in [PROOF.md](PROOF.md) (`L19–28`, `L55`, `L123`, `L149`) matches `1001.2175v1.tex` exactly:
  - Commutative semiring $\mathbb{K}$ with $0 \neq 1$: `L454–477` (VoR pp. 4–5), fixed throughout Theorems 3.6 (`thm:nw-main`, `L869`), 4.2 (`thm:txt-main`, `L1078`), 6.9 (`thm:algebraiccharac`, `L2594`), and 6.12 (`thm:algebraiccharac-txt`, `L2819`).
  - Nested words (`def:nw`, `L338`): axioms (1) and (3) entail disjointness of calls and returns (if $\nu(i, j)$ and $\nu(j, k)$, then $i < j < k$ contradicts $j < j \vee k < j$), so [PROOF.md](PROOF.md) (`L23`) is strictly equivalent.
  - WNWA (`def:WNWA`, `L479–510`): return weight $\delta_{\mathrm{ret}}(q_{j-1}, q_{i-1}, a_j, q_j)$ matches [PROOF.md](PROOF.md) (`L24`) in exact argument order.
  - $\mathrm{aUMSO}(\mathbb{K})$, $\mathrm{sRMSO}(\mathbb{K})$, $\mathrm{sRFO}(\mathbb{K})$, $\mathrm{sREMSO}(\mathbb{K})$ (`def:srmso`, `L803–828`, `thm:nw-main`, `L869`): exact match.
  - Proper algebraic systems and quasiregular solutions (`def:alg-system`, `def:algseries`, `L1919–1953`): exact match, including the Kuich–Salomaa footnote on $\chi_{\Delta^+} \odot S$.

---

## 2. Line-by-Line Mathematical Audit of [PROOF.md](PROOF.md)

### Section 1: Preliminaries, Sum-of-Products Form, and $\mathrm{klin}_k$ (`L10–45`)
- **Proper $k$-linear systems vs. sum-of-products (`L27–34`):** Verified both directions over arbitrary commutative semirings $\mathbb{K}$ (no cancellation, idempotence, or absence of zero divisors assumed). For a monomial $c \cdot u_0 Y_1 u_1 \cdots Y_m u_m$ ($1 \le m \le k$), every term of $P_{Y_t}$ is either in $\Delta^+$ or has length $\ge 2$ with one variable $\neq X_0$; hence $P_{Z_1} = c \cdot u_0 P_{Y_1} u_1$ and $P_{Z_t} = P_{Y_t} u_t$ remain strictly proper and linear (even when $u_t = \epsilon$ or when zero divisors annihilate coefficients), with $S_{Z_1} \cdots S_{Z_m} = c \cdot u_0 S_{Y_1} u_1 \cdots S_{Y_m} u_m$. Conversely, $P_{X_0} = \sum_{m_e \ge 2} Y_{e,1} \cdots Y_{e,m_e} + \sum_{m_e = 1} P_{Y_{e,1}}$ over disjoint proper linear systems avoids $\epsilon$ and unit rules (including $E = 0 \mapsto P_{X_0} = 0$). Also verified that forbidding $X_0$ on RHS in a proper $1$-linear system is equivalent to allowing $X_0$ on RHS (introduce fresh start $X_0'$ with $P_{X_0'} = P_{X_0}$).
- **FO definability of $\mathrm{Nest}_n^{(k)}$ (`L35–45`):** Verified both directions. By non-crossing, the arch poset $(\nu, \subset)$ is a forest rooted at the surface arches. Forbidding $x < x_1 < y_1 < x_2 < y_2 < y$ holds iff every arch has at most one immediate child arch (each tree is a linear chain), in which case pairwise-disjoint arches correspond to distinct surface arches, so forbidding $k+1$ arches with $y_t < x_{t+1}$ holds iff there are at most $k$ surface arches. For $k = 1$, $\mathrm{lin}$ implies the first conjunct directly. Empty relation $\emptyset \in \mathrm{Nest}_n^{(k)}$ and $\epsilon$-handling (`L43–45`) are consistent throughout.

### Section 2: Theorem 1 (`L49–146`)
- **$(4) \Rightarrow (3) \Rightarrow (2)$ (`L54–55`):** Immediate from $\mathrm{sREMSO}(\mathbb{K}) \subseteq \mathrm{sRMSO}(\mathbb{K})$ and Mathissen's Theorem 3.6(a) (`thm:nw-main`), with $(\pi_k(R), \epsilon) = 0$.
- **$(2) \Rightarrow (1)$ (`L57–83`):** Checked every polynomial (`L60–71`):
  - Properness and $k$-linearity: inline expansion of $P_{C_{p,q}}$ (all monomials in $\Delta^2 \cup \Delta (\mathcal{X} \setminus \{X_0\}) \Delta$), $P_{R_{p,q}}$ into $P_{L_{p,q}}$, and $P_{U^+}, P_L$ into $P_{X_0}$ guarantees zero $\epsilon$-monomials, zero unit rules, no $X_0$ on any RHS, $\le 1$ variable in non-start polynomials, and $\le k$ variables in $P_{X_0}$ (empty second sum at $k = 1$).
  - Weight preservation: in $P_{C_{p,q}}$, return transitions use $\delta_{\mathrm{ret}}(p', p, b, q)$ (for $|w|=2$) and $\delta_{\mathrm{ret}}(q', p, b, q)$ (for $|w| \ge 3$), matching `def:WNWA` (`q_{i-1} = p` at call position $1$), with commutativity of $\mathbb{K}$ allowing $\delta_{\mathrm{ret}}$ to factor outside the inner sum.
  - Unique cut decomposition (`L83`): for $m \ge 2$ surface arches $(i_1, j_1), \dots, (i_m, j_m)$, requiring factors $1, \dots, m - 1$ to end at their unique surface arch's return forces unique cuts after $j_1, \dots, j_{m-1}$, absorbing all internal gaps $[j_t + 1, i_{t+1} - 1]$ uniquely into $L^{\mathrm{pre}}_{q_t, q_{t+1}}$ (or $L_{q_{m-1}, q_m}$) with zero arches crossing any cut.
- **$(1) \Rightarrow (4)$, Step 1 (`L85–119`):**
  - Unary-step normalization (`L87–91`): checked left-then-right peeling order ($a_1, \dots, a_p$ as `L`-rules, then $b_q, \dots, b_1$ as `R`-rules so $b_q$ is outermost and $b_1$ is innermost adjacent to $Y$), weight $c$ on first step and $1$ on subsequent steps, and coefficient summing for identical monomials. Preserves $S_{X_0}$ exactly over any commutative semiring.
  - Canonical $1$-chain WNWA (`L93–119`): checked all states, $\iota, \kappa$, and call/internal/return transitions across every boundary case ($d = 0, n = 1$; $d = 0, n \ge 2$; $d \ge 1$ with $|L_0| = 0$ or $\ge 1$, $|L_t| = 1$ or $\ge 2$ for $t < d$, $|L_d| = 0, 1, \ge 2$, $|R_t| = 1$ or $\ge 2$, self-loops, and $X_0$ on RHS). Verified the stack invariant: the $B$-component of `L_mid`/`L_end` (and $B_{\mathrm{prev}}$ of `L_pre`) equals $\bot$ iff the call stack is empty, preventing premature transitions to `done` and ensuring calls never occur after entering `R`. Every step-nonzero derivation $\delta$ corresponds bijectively to a unique step-nonzero accepting run $(\nu_\delta, r_\delta)$ with $\nu_\delta \in \mathrm{Nest}_n^{(1)}$ and $\mathrm{wt}_{\mathcal{A}}(r_\delta) = \mathrm{wt}(\delta)$; zero support runs exist outside $\mathrm{Nest}_n^{(1)}$.
- **$(1) \Rightarrow (4)$, Step 2 (`L121–146`):**
  - $E = 0$: $\Phi := 0 \in \mathrm{sREMSO}(\mathbb{K})$ works cleanly.
  - $E \ge 1$: verified $\alpha_t(x)$, $\beta_e$ (including $m_e = 1$, $m_e = 2$, $n < m_e$ where $\exists z.\,(b_{m_e - 1} < z)$ fails and gives $0$, and no need for a $\max$ symbol), bijection between $\beta_e$-satisfying $\nu \in \mathrm{Nest}_n$ and $\prod_{t=1}^{m_e} \mathrm{Nest}_{|I_t|}^{(1)} \subseteq \mathrm{Nest}_n^{(k)}$, and fresh-variable hygiene ($b_1, \dots, b_{m_e - 1}$ absent from all $\psi_{e,t}$).
  - Relativization (`L132–135`): crucial third bullet (relativizing classical FO formulas $\chi$ inside syntactically unambiguous subformulas $\chi^\pm$ before applying $(\cdot)^\pm$) keeps every $\forall x$-body inside $\mathrm{aUMSO}(\mathbb{K})$ without introducing set quantifiers, and $\alpha_t(x)^- \vee (\alpha_t(x)^+ \wedge \theta|_{I_t})$ evaluates to $1 + 0 \cdot (\cdots) = 1$ for $x \notin I_t$ because $0$ is absorbing in $\mathbb{K}$.
  - Quantifier prefix and semantics (`L137–146`): $\mathrm{empty}_e^+$, $\beta_e^+$, $\mathrm{sub}_{e,t}^+$ are syntactically unambiguous classical FO (no set quantifiers, all internal $\forall$ quantifiers restricted to $\eta^- \in \mathrm{aUMSO}(\mathbb{K})$), so $\Phi \in \mathrm{sREMSO}(\mathbb{K}, \sigma_{\mathrm{nw}}(\Delta))$. Finite sum/product distribution over commutative $\mathbb{K}$ yields $(\llbracket \exists \nu.\, \Phi \rrbracket^{\mathrm{nest}}, w) = (\llbracket \exists \nu.\, \Phi \rrbracket^{k\text{-lin}}, w) = (S, w)$ for all $w \in \Delta^*$.

### Section 3: Sharpness Propositions (`L148–177`)
- **Proposition 2 (`L151–171`):** Verified $S \to Scc \mid Acc, A \to aAb \mid ab$ generates $L = \{a^n b^n c^{2r} : n, r \ge 1\}$. Every sentence in Mathissen's classical $\mathrm{FO}(\sigma_{\mathrm{nw}})$ has quantifier rank $q \ge 1$ (no constant symbols).
  - Cases 1–2 (`L157–158`): innermost arch $(i_d, j_d)$ has $i_d \le 2n$, so $[2n+1, 2n+2r]$ has $0$ calls and $\le 2n$ returns, giving $\le 2n+1$ maximal internal $c$-runs summing to $\ge 2r - 2n = (2^{q+2} - 2)n$. Verified algebra $(2^{q+2} - 2)n - (2n+1)(2^q - 1) = (2n-1)2^q + 1 > 0$, forcing an internal $c$-run of length $\ge 2^q > 2^q - 1$. Verified $2^q - 1$ is the exact $\mathrm{FO}_q$ threshold for finite linear orders, and verified EF composition with the identity outside the internal run still preserves all $\nu$-edges spanning over the run.
  - Case 3 (`L159–171`): verified every claim about the 5-interval partition $A < B < C_0 < C_b < C_a$, zero cross-edges among $\mathcal{M}_0, \mathcal{M}_b, \mathcal{M}_a$, all degenerate subcases ($C_b = \emptyset$, $C_a = \emptyset$, $A$ no calls, $g_0 = \emptyset$, $g_i = \emptyset$), pigeonhole on the $n = |M_q| + 1$ non-empty prefixes of $W_a \in \Gamma^n$, congruence $[xy^3z]_{\equiv_q} = [xyz]_{\equiv_q}$, Duplicator's $q$-round EF strategy (bijectivity of index pairing, at most $q$ simulated moves, independent $\mathrm{EF}_q$ strategies on paired gaps $g_i, g'_{i'}$, exact order preservation on $A < g_0 < C_a \setminus g_0$ including reverse order on returns and $\mathrm{ret} < \mathrm{gap}$), and composition with the identity on $B \cup C_0 \cup C_b$ giving $w'' = a^{n+2|y|} b^n c^{2r+2\Delta_c} \notin L$ with $\nu'' \in \mathrm{Nest}_{|w''|}^{(1)}$.
- **Proposition 3 (`L173–177`):** Verified $M \ge 3$ (infinite $L_0$ forces at least one $\Delta^+ \mathcal{X} \Delta^+$ rule), $2Md + M \ge 2n + 10Mn \implies d > 5n > |\mathcal{X}|$, $|u_s|, |v_s| \le |\mathcal{X}| M < n < m$ for $0 \le s \le |\mathcal{X}|$, pigeonhole $X_i = X_j$, and pumping $a^{n+|u'|} b^n c^{m+|v'|} \notin L_0$.

### Section 4: Scope & Non-Claim Audit (`L179–191`)
- All scope caveats (metalinear-of-order-$k$ convention, commutativity of $\mathbb{K}$, openness of single-$\exists M$ compression, lack of Lean 4 formalization / external peer review, inaccessible references) are transparent and accurate.
- Leak and math-balance checks on [PROOF.md](PROOF.md): 0 pipeline/internal-path leaks and 0 unbalanced `$`/`$$` lines.

---

## 3. Verification Script Audit & Independent Stress Tests

### Audit of [verify.py](verify.py)
- **Execution:** Ran `.venv/bin/python -u -B -W error targets/mathissen-lmcs2010-klinear-weighted-logic/verify.py` under both `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`. Both runs exited `RC=0` with zero warnings and byte-identical output:
  - `AST_AUDIT=PASS nodes=10114`
  - `SUITE1_KLIN_FO=PASS motzkin=[1, 2, 4, 9, 21, 51, 127] fo_checks=733`
  - `SUITE2_WNWA_TO_KLIN=PASS wnwas=2 ks=1..3 word_checks=276`
  - `SUITE3_KLIN_TO_SREMSO=PASS norm=124 zero_out_k1=352 bij=41 k3_words=62 E0_m2=OK`
  - `SUITE4_SHARPNESS=PASS prop2_ineq=54 case3=4 prop3_ineq=36`
  - `ALL_CHECKS_PASSED`
- **Integrity:** SHA-256 `88b184a7d6b1a7c575b3b4f4b823e4f1795b13e5bf29d4f6b3c21eba443a0faa` matches [TARGET.md](TARGET.md) (`L55`) and [PROOF.md](PROOF.md) (`L191`). Pure `ast`/`signal` imports, `signal.alarm(30)`, zero `float`/`complex`/`/`/`**`/`pow`, no `__pycache__`.
- **Honesty:** All 4 suites perform non-tautological exact $\mathbb{Z}[u, v]$ and integer checks faithfully implementing the definitions and constructions in [PROOF.md](PROOF.md). (In Suite 3, `eval_phi_k_linear` evaluates each relativized factor via its underlying WNWA on $(w|_{I_t}, \nu_t)$ via Theorem 3.6(a) rather than building a raw weighted-logic AST; this is appropriate for a finite verifier and was complemented by our independent test below.)

### Independent Adversarial Stress Tests (`audit-5`)
Ran an independent Python script testing aspects not covered by [verify.py](verify.py):
1. **Zero-divisor semiring $\mathbb{K} = \mathbb{Z}/6\mathbb{Z}$ (with $2 \cdot 3 = 0$):**
   - Verified the sum-of-products conversion ([PROOF.md](PROOF.md), `L32–34`) on a $3$-linear system with interspersed terminals and empty $u_i$ (`TEST_A_SUM_OF_PRODUCTS_Z6=PASS`).
   - Verified Theorem 1 `(1) => (4)` Step 1.2 canonical $1$-chain WNWA on a self-looping system with $X_0$ on RHS and zero-divisor weights: exact 1-to-1 bijection across all `170` step-nonzero derivations and `170` step-nonzero accepting runs (including `129` zero-divisor product cancellations) and zero support runs outside $\mathrm{Nest}_n^{(1)}$ (`TEST_B_CANONICAL_BIJECTION_Z6=PASS`).
   - Verified Theorem 1 `(2) => (1)` over $\mathbb{Z}/6\mathbb{Z}$ for $k = 1, 2, 3$ across all words of length $1 \dots 5$ (`TEST_C_WNWA_TO_KLIN_Z6=PASS`).
2. **Direct relativization semantics (`L132–135`):** Verified explicit evaluation of a weighted $\mathrm{sRFO}(\mathbb{Z})$ formula containing $\exists x$, $\forall x$ over an $\mathrm{aUMSO}(\mathbb{Z})$ body with $(\exists y.\, \nu(x, y))^\pm$, and a free set variable $X$, confirming $\psi|_{I_t}$ on $(w, \nu)$ matches $\psi$ on $(w|_{I_t}, \nu_t)$ for all $X \subseteq I_t$ (`TEST_D_RELATIVIZATION=PASS`).
3. **Proposition 2 edge cases:** Checked Case 3 with $C_a = \emptyset$ and verified that $L = \{a^n b^n c^{2r}\}$ itself is FO-definable over $\mathrm{Nest}^{(2)}$ on lengths $1 \dots 8$ (`TEST_E_PROP2_EDGES_AND_NEST2=PASS`).

---

## 4. Minor Non-Blocking Notes (Informational Only)

1. **[TARGET.md](TARGET.md) (`L22`, `L45`, metadata only):** Records `license: "CC-BY (Creative Commons Attribution License, verified PDF p. 1)"`. In `1001.2175.pdf`, p. 1 displays only the generic `CC Creative Commons` mark, while the p. 34 footer specifies the **Creative Commons Attribution-NoDerivs License (`CC-BY-ND`)**. (Does not appear in [PROOF.md](PROOF.md).)
2. **[PROOF.md](PROOF.md) (`L19`, `L25`, notation/page wrap):** `L19` cites `VoR p. 4` for `1001.2175v1.tex:L454–477`, whose concluding sentence (`0 \neq 1`) wraps onto the top of VoR p. 5. `L25` writes $\sigma_{\mathrm{nw}}(\Delta) = (\le, \nu, (P_a)_{a \in \Delta})$, whereas Mathissen uses $(\Delta, \le, \nu)$ and $\mathrm{Lab}_a(x)$ (`L571–581`) — standard equivalent notation.
3. **[PROOF.md](PROOF.md) (`L117`, zero-divisor phrasing):** Step 1.2 states that each derivation $\delta$ determines a unique $(\nu_\delta, r_\delta)$ with "non-zero accepting run $r_\delta$." In a semiring with zero divisors, the exact bijection is between *step-nonzero* derivations and *step-nonzero* accepting runs (or, equivalently, between *non-zero-weight* derivations and *non-zero-weight* accepting runs), since a step-nonzero derivation whose product of weights cancels to $0$ yields a run with $\mathrm{wt}_{\mathcal{A}}(r_\delta) = \mathrm{wt}(\delta) = 0$. The identity $\pi_1(\mathrm{beh}(\mathcal{A})) = S_{X_0}$ holds without change over every commutative semiring.
4. **[PROOF.md](PROOF.md) (`L187`, informal remark):** The parenthetical *"and by the same proof idea for higher $k$, though stated here only for $k = 1$"* applies to higher-$k$ witnesses such as $\{a_1^{n_1} b_1^{n_1} \cdots a_k^{n_k} b_k^{n_k} c^{2r} : n_t, r \ge 1\}$ over $\mathrm{Nest}^{(k)}$ (the single $k = 1$ language $L = \{a^n b^n c^{2r}\}$ is itself FO-definable over $\mathrm{Nest}^{(2)}$). No theorem or proposition is affected since Proposition 2 is explicitly restricted to $k = 1$.
