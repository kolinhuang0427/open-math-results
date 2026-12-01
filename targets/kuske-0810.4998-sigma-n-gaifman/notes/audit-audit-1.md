# Independent Adversarial Gate 3 Audit — `kuske-0810.4998-sigma-n-gaifman`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Target:** `targets/kuske-0810.4998-sigma-n-gaifman/`
- **Primary Source:** Dietrich Kuske & Markus Lohrey, *"Automatic structures of bounded degree revisited"*, `arXiv:0810.4998v1` (2008-10-28), Section 6 (*"Open problems"*), `tools/.arxiv_cache/eprint/0810.4998/1.tex` (`L2015–2028`); published in *The Journal of Symbolic Logic* **76**(4):1352–1380 (Dec 2011), `doi:10.2178/jsl/1318338854`.
- **Verdict:** **PASS** (`0` blocking mathematical, primary-source, or verification defects; `2` non-blocking editorial/polish nits recommended before publication, notably cleaning up scratch `"wait — ... wait:"` wording at `COUNTEREXAMPLE.md L67`).

---

## 1. Primary-Source & Open-Status Verification

- **Verbatim Primary-Source Audit (`tools/.arxiv_cache/eprint/0810.4998/1.tex`):**
  - `L200–213`: Relational structures $\mathcal{A} = (A, (r^{\mathcal{A}})_{r \in \mathcal{S}})$, induced restriction $\mathcal{A} \upharpoonright B = (B, (r^{\mathcal{A}} \cap B^{m_r})_{r \in \mathcal{S}})$, and expanded structures $(\mathcal{A}, a_1, \dots, a_k)$.
  - `L228–249`: Gaifman graph $G(\mathcal{A})$, shortest-path distance $d_{\mathcal{A}}(a, b)$, $d$-sphere $S_{\mathcal{A}}(d, a) = \{b \in A \mid d_{\mathcal{A}}(a, b) \le d\}$, and bounded degree. (For an undirected simple graph with symmetric irreflexive $E$, self-loops $(a,a)$ in `L231–233` do not change shortest-path distances, so $d_{\mathcal{A}}$ coincides identically with graph distance in $\mathcal{A}$.)
  - `L264–280`: First-order syntax over $\{=, r\}$ with $\lor, \neg, \exists$ (derived $\land, \forall, \to$) and **quantifier depth** = maximal nesting depth of quantifiers; $\varphi(x_1, \dots, x_m)$ has free variables *among* $x_1, \dots, x_m$ (so unused dummy bound variables are well-formed; conjoining $z = z$ would avoid even vacuous binding without changing depth).
  - `L779–793`: Standard Gaifman locality (`Theorem~\ref{T-Gaifman}`) with sphere radius $D_1, \dots, D_k \ge 2^d$.
  - `L1816–1829`: Inductive $\Sigma_n$ / $\Pi_n$ hierarchy ($\Sigma_0 = \Pi_0$ quantifier-free; universal block over $\Sigma_k$ is $\Pi_{k+1}$; existential block over $\Pi_k$ is $\Sigma_{k+1}$).
  - `L2015–2028`: Conjecture 6.2 verified **verbatim** against [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/kuske-0810.4998-sigma-n-gaifman/TARGET.md) `L11–15`: asks whether $D_1, \dots, D_k \ge d \cdot 2^n$ suffices for $\Sigma_n$-indistinguishability of quantifier depth $\le d$ on any structure $\mathcal{A}$. Note that $\mathcal{A}_n$ is finite, connected, undirected, of maximum degree $3$ (hence also string-automatic and tree-automatic of bounded degree and constant/polynomial growth, with no constants or unary predicates).
- **Prior-Art & Novelty Receipts:** Reviewed [`notes/novelty-gate2-watch-3.md`](file:///Users/kolinhuang/Documents/open-math/targets/kuske-0810.4998-sigma-n-gaifman/notes/novelty-gate2-watch-3.md), [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/kuske-0810.4998-sigma-n-gaifman/notes/novelty-gate2-watch-6.md), and [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/kuske-0810.4998-sigma-n-gaifman/notes/lit-check.md). Confirmed `0` prior resolutions in 2008–Nov 2026 (including Kuske–Schweikardt `LICS 2017` / `arXiv:1703.01122v1`, which established an *upper* bound $|\varphi|^n$ on finite structures while noting Conjecture 6.2 expected a linear bound, without proving any super-linear lower bound). Paywalled CUP/JSTOR *JSL* 2011 VoR PDF (`10.2178/jsl/1318338854`) properly disclosed.

---

## 2. Blind Adversarial Proof Audit (`COUNTEREXAMPLE.md`)

All proof steps in [`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/kuske-0810.4998-sigma-n-gaifman/COUNTEREXAMPLE.md) were audited from scratch prior to consulting [`notes/check-check-3.md`](file:///Users/kolinhuang/Documents/open-math/targets/kuske-0810.4998-sigma-n-gaifman/notes/check-check-3.md).

1. **Graph $\mathcal{A}(L_a, L_b)$ (`L26–40`):**
   - Vertices: left arm $v_0, \dots, v_{L_a}$ ($L_a + 1$), triangle extras $t_2, t_3$ ($2$), right arm $u_0, \dots, u_{L_b-1}$ ($L_b$), total $|V| = L_a + L_b + 3$. For $L_a, L_b \ge 3$: $\deg(v_0) = \deg(u_0) = 1$, $\deg(v_{L_a}) = \deg(t_2) = 3$, all others degree $2$; connected, max degree $3$.
   - Edges $\{v_{L_a-1}, v_{L_a}\}$ and $\{u_{L_b-1}, t_2\}$ are bridges separating two acyclic paths from $T = \{v_{L_a}, t_2, t_3\}$, so $T$ is the **unique** $3$-cycle (in fact unique cycle) in $\mathcal{A}(L_a, L_b)$.
   - Exact distances: $d(a_1, v_{L_a}) = L_a$, $d(b_1, t_2) = L_b$, $d(b_1, v_{L_a}) = d(b_1, t_3) = L_b + 1 \implies \min_{t \in T} d(b_1, t) = L_b$.
   - For any $D \le L_a - 1 < L_b$, $S(D, a_1) = \{v_0, \dots, v_D\}$ and $S(D, b_1) = \{u_0, \dots, u_D\}$ are induced paths of length $D$, so $v_i \mapsto u_i$ is an exact rooted isomorphism $(\mathcal{A} \upharpoonright S(D, a_1), a_1) \simeq (\mathcal{A} \upharpoonright S(D, b_1), b_1)$. **Airtight.**
2. **$\Sigma_n$-Formula $\varphi_{n,p,q}(x_1)$ (`L43–60`):**
   - $\mathrm{path}_{\le M}(u, z; w_1, \dots, w_q)$ ($M = q + 1$, $q \ge 1$) covers length $0$ ($u=z$), length $1$ ($E(u,z)$), and lengths $r \in \{2, \dots, q+1\}$ using $w_1, \dots, w_{r-1}$; on any nonempty graph, $\exists w_1 \cdots \exists w_q\, \mathrm{path}_{\le M}(u, z; \bar{w}) \iff d_{\mathcal{A}}(u, z) \le M$.
   - **Odd $n = 2r + 3$ ($r \ge 0$):** Prefix $\exists \alpha_1 \forall \beta_1 \cdots \exists \alpha_r \forall \beta_r\; \exists y_1 \cdots y_p t_1 t_2 t_3\; \forall u\; \exists w_1 \cdots w_q$ has $2r + 3 = n$ nonempty alternating blocks ending in $\Sigma_1$ ($\exists \bar{w}\,\psi$), so it is $\Sigma_n$ of exact quantifier depth $2r + (p + 3) + 1 + q = p + q + n + 1$.
   - **Even $n = 2r + 4$ ($r \ge 0$):** Appending innermost dummy $\forall z_{\mathrm{bot}}$ yields $2r + 4 = n$ nonempty alternating blocks starting from $\Pi_1$ ($\forall z_{\mathrm{bot}}\,\psi$), so it is $\Sigma_n$ of exact quantifier depth $2r + (p + 3) + 1 + q + 1 = p + q + n + 1$. **Airtight.**
3. **Exact Acceptance Threshold Lemma (`L62–70`):**
   - **Part (1) ($\mathcal{A}(L_a, L_b) \models \varphi_{n,p,q}(a_1)$):** For $p + 1 \le L_a \le (p+1)M$ (which holds in every concrete instantiation in §3), setting $s_i = \lfloor i L_a / (p + 1) \rfloor$ satisfies $s_0 = 0$, $s_{p+1} = L_a$, and $1 \le s_{i+1} - s_i \le M$, so $y_0, \dots, y_{p+1}$ are pairwise distinct; for any $u \in V$, at most one antecedent $(u = y_i)$ fires, and $w_k := v_{\min(s_i + k, s_{i+1})}$ ($1 \le k \le q$) witnesses $\mathrm{path}_{\le M}(y_i, y_{i+1}; \bar{w})$ for $r = s_{i+1} - s_i \in \{1, \dots, M\}$. *(Note: the Lemma statement at `L62` omits $L_a \ge p + 1$, but remains true for $L_a < p + 1$ as well: $s_i = \lfloor i L_a / (p+1) \rfloor$ then has $s_{i+1} - s_i \in \{0, 1\}$, so every triggered disjunct satisfies $(u = y_{i+1}) \lor E(u, y_{i+1})$ independently of $\bar{w}$; see Nit #1 below.)*
   - **Part (2) ($\mathcal{A}(L_a, L_b) \not\models \varphi_{n,p,q}(b_1)$):** $\mathrm{tri}(t_1, t_2, t_3)$ forces $t_1 \in T$; instantiating $\forall u$ at $u = y_i$ ($0 \le i \le p$) forces $d_{\mathcal{A}}(y_i, y_{i+1}) \le M$, so $d_{\mathcal{A}}(b_1, t_1) \le (p+1)M < L_b \le \min_{t \in T} d_{\mathcal{A}}(b_1, t)$, contradiction. **Airtight.**
4. **Concrete Parameters (`L74–86`) & Lower-Bound Claims (`L22, L87`):**
   - **Minimal $n = 3$:** $p = q = 17, M = 18, L_a = 324, L_b = 326, |V| = 653, d = 38, D_1 = 38 \cdot 8 = 304 < 324 < 326$. **Exact.**
   - **Uniform family for all $n \ge 3$:** $p = q = 2^{n+2}, M = 2^{n+2}+1, L_a = (2^{n+2}+1)^2 = 2^{2n+4} + 2^{n+3} + 1, L_b = L_a + 2, d = 2^{n+3} + n + 1, D_1 = 2^{2n+3} + (n+1)2^n$. Since $n + 1 < 2^{n+3}$ for all $n \ge 0$, $D_1 < 2^{2n+4} < L_a < L_b$. **Exact.**
   - **Quadratic $\Sigma_3$ bound (`L22`):** For $d \ge 6$ take $p = \lfloor(d-4)/2\rfloor, q = \lceil(d-4)/2\rceil$; then $D_1 = (p+1)(q+1) - 1 \ge \frac{1}{4}(d-4)^2 + (d-4) > \frac{1}{4}(d-4)^2$ (and $d \in \{4, 5\}$ trivially holds). **Exact.**
   - **Odd $n = 2m + 1 \ge 3$ asymptotic lower bound (`L22, L87`):** Iterating milestone-and-single-$\forall u_k$ verification $m$ times asserts $d_{\mathcal{A}}(a_1, T) \le L^{m+1}$ in $\Sigma_{2m+1}$ with exact depth $(m+1)(L-1) + m + 3$ (outer $\exists t_1 t_2 t_3$) or $(m+1)(L-1) + m + 1 \le (m+1)(L-1) + 2m$ (for $L \ge 3$, folding triangle verification around $t_1$ into $\bar{w}$ at $u_m = t_1$), yielding $\Omega((d/n)^{(n+1)/2})$ (see Nit #2 below).

---

## 3. Direct Verification & AST Audit

All scripts were executed directly with `.venv/bin/python -u -B` and externally AST-audited:

| Script | Lines | Asserts | Exit | Runtime | AST (`Div` / `FloorDiv` / `float` / `random`) | Key Output |
|---|---:|---:|---:|---:|---|---|
| [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/kuske-0810.4998-sigma-n-gaifman/verify.py) | 296 | 28 | `0` | `13.70s` | `[]` / `[248]` / `[]` / `[]` | Suites `0–4` `PASS` (brute-force $\mathcal{A}(9,11)$, explicit $\mathcal{A}_3$, uniform $n=3..15$, `32,768` 6-vertex graphs) |
| [`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/kuske-0810.4998-sigma-n-gaifman/notes/indep_check_check-3.py) | 278 | 26 | `0` | `2.23s` | `[]` / `[228]` / `[]` / `[]` | `INDEP_CHECK_3_KUSKE_0810_4998_PASS` |

*(Logic note on `verify.py` & `indep_check_check-3.py`: in `verify.py` `Suite 1` `L169–180`, restricting `w1 in adj[u]` with fallback `(0, 0)` is 100% equivalent to searching all $V \times V$ because every $r \ge 2$ disjunct begins with $E(u, w_1)$. In `indep_check_check-3.py` `L168–176`, `brute_force_eval_phi` evaluates the relaxation $\forall u \bigwedge_i ((u = y_i) \to \exists \bar{w}\, \mathrm{path}_{\le M})$ instead of a single shared $\bar{w}$; this is sound for refuting $b_1$, while the unrelaxed single-$\bar{w}$ formula for $a_1$ is directly verified in `verify.py` `Suites 1–2` and `indep_check_check-3.py` `L235–242`.)*

**Additional adversarial checks executed independently (`exit 0`):**
- **Test A & B ($L_a < p + 1$ edge case of the Lemma):** Verified `s_i = (i * la) // (p + 1)` has all steps $s_{i+1} - s_i \in \{0, 1\}$ for all $1 \le L_a < p + 1$ ($p = 2..9$) and verified `eval_qf_psi` holds for all $u \in V$ on $\mathcal{A}(3, 13)$ ($p=5, q=1$): **PASS**.
- **Test C ($\Sigma_5$ iterated formula, $m = 2, L = 2, L^3 = 8$):** Full brute-force quantifier evaluation on $\mathcal{A}(8, 9)$ ($|V| = 20$) confirmed $\Phi_2(a_1) = \text{True}$ and $\Phi_2(b_1) = \text{False}$: **PASS**.
- **Test D (triangle-folded $\Sigma_3$ depth $2(L-1)+2 = 6$ at $L = 3$):** Verified explicit witness on $\mathcal{A}(9, 10)$ reusing $w_1, w_2$ at $u = t_1$ to check $\mathrm{tri}(t_1, w_1, w_2)$: **PASS**.

---

## 4. Non-Blocking Nits & Publication Disclosures

1. **Recommended polish (`COUNTEREXAMPLE.md` `L67`):** Clean up the raw scratch-draft phrase *"wait — if we make all steps $s_{i+1} - s_i \ge 1$ whenever $L_a \ge p + 1$, wait: to handle ALL $u$ uniformly even if $s_i = s_j$, simply pick..."* before publishing, and either add the 1-line $L_a < p + 1$ subcase (where $s_{i+1} - s_i \in \{0, 1\}$ makes $(u = z) \lor E(u, z)$ hold for every $\bar{w}$) or state $p + 1 \le L_a \le (p+1)(q+1) < L_b$ in the Lemma hypothesis at `L62`.
2. **Minor remark-depth precision (`COUNTEREXAMPLE.md` `L87`):** The parenthetical remark gives $d = (m+1)(L-1) + 2m$ for $d_{\mathcal{A}}(a_1, T) \le L^{m+1}$ without specifying how $T$ is checked; naively keeping $\exists t_1 t_2 t_3$ in the outer block with single $\forall u_k$ per level yields exact depth $(m+1)(L-1) + m + 3$ (matching §2 at $m=1$), while checking $t_1 \in T$ via $w_1, w_2$ at $u_m = t_1$ (for $L \ge 3$) yields depth $(m+1)(L-1) + m + 1 \le (m+1)(L-1) + 2m$. In either case the asymptotic bound $\Omega((d/n)^{(n+1)/2})$ is exact.
3. **Mandatory disclosures for `RESULTS.md`:**
   - Carry the standard non-peer-review label.
   - Disclose that the published *Journal of Symbolic Logic* **76**(4):1352–1380 (Dec 2011, `doi:10.2178/jsl/1318338854`) VoR PDF is paywalled (CUP/JSTOR) and verbatim statement verification rests on the open-access `arXiv:0810.4998v1/1.tex` preprint (corroborated by Kuske–Schweikardt `LICS 2017` / `arXiv:1703.01122v1` citing `[KusL11, Conjecture 6.2]`).
