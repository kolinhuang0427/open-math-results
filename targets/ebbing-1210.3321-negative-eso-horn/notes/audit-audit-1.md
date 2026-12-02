# Independent Adversarial Gate 3 Audit — `ebbing-1210.3321-negative-eso-horn`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Target:** `targets/ebbing-1210.3321-negative-eso-horn/`
- **Primary Source:** Johannes Ebbing, Juha Kontinen, Julian-Steffen Müller, & Heribert Vollmer, *"A Fragment of Dependence Logic Capturing Polynomial Time"*, `arXiv:1210.3321v5` (`tools/.arxiv_cache/eprint/1210.3321_dir/d-horn.tex` `L398, L461–470, L501–507, L580–628, L898–966, L984`); open-access published VoR in *Logical Methods in Computer Science* **10**(3:3):1–25 (2014), `doi:10.2168/LMCS-10(3:3)2014`.
- **Verdict:** **PASS** (`0` blocking mathematical, primary-source, or verification defects; `2` tiny non-blocking editorial nits noted for optional pre-promotion polish).

---

## 1. Primary-Source & Open-Status Verification

- **Verbatim Primary-Source Audit (`tools/.arxiv_cache/eprint/1210.3321_dir/d-horn.tex` — camera-ready `\documentclass{LMCS} \def\dOi{10(3:3)2014}`):**
  - `L398`: Class $\mathcal{O}$ of finite successor structures on $\{0, \dots, n-1\}$ ($n \ge 1$) with constants $0, \max$ and built-in successor relation (cleanly renamed from source `$R$` to `$\mathrm{succ}$` in `TARGET.md` / `COUNTEREXAMPLE.md`, avoiding the source typo at `L932, L943`).
  - `L461–470` (`Definition \ref{Gradel_HORN}`): $\exists\text{SO-HORN}$ sentences $\exists P_1 \cdots \exists P_k \forall \overline{x} \bigwedge_j C_j$ where each clause $C_j$ has at most one positive occurrence of a bound predicate $P_i$ (allowing arbitrary positive/negative $\tau_0$-atoms and $\top, \bot$).
  - `L501–507` (`Definition \SDHORN`), `L580–628` (`Lemma \ref{SDHORN_in_ESOHORN}`), `L898–938` (`Lemma \ref{lemma1}` + `Theorem` at `L931–935`): Verified verbatim that any open $\SDHORN[\tau_0]$ formula $\varphi(z_1, \dots, z_k)$ translates into an $R$-negative $\exists\text{SO-HORN}[\tau_0 \cup \{R\}]$ sentence equivalent on all sufficiently large successor structures ($n \ge n_0 = k_{\text{fn}} + 1$, `L613`) and all **non-empty** teams $X \neq \emptyset$ (`L933`).
  - `L963–966, L984`: Downwards closure with respect to $R$ and **Open Question 2** match [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/ebbing-1210.3321-negative-eso-horn/TARGET.md) `L21–23` verbatim.
- **Prior-Art & Novelty Receipts:** Audited [`notes/watch-4-prior-art.md`](file:///Users/kolinhuang/Documents/open-math/targets/ebbing-1210.3321-negative-eso-horn/notes/watch-4-prior-art.md), [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/ebbing-1210.3321-negative-eso-horn/notes/novelty-gate2-watch-6.md), and [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/ebbing-1210.3321-negative-eso-horn/notes/lit-check.md) (`7/7` Semantic Scholar and `5/5` OpenCitations citers of the open-access *LMCS* 2014 VoR, plus Feng–Zhao `arXiv:2209.04837v1` which addresses Grädel's 1992 unordered-structure question without built-in successor). Confirmed Open Question 2 remained genuinely open through Nov 2026.

---

## 2. Blind Adversarial Proof Audit (`COUNTEREXAMPLE.md`)

All proof steps in [`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/ebbing-1210.3321-negative-eso-horn/COUNTEREXAMPLE.md) were audited from scratch prior to consulting [`notes/check-check-3.md`](file:///Users/kolinhuang/Documents/open-math/targets/ebbing-1210.3321-negative-eso-horn/notes/check-check-3.md).

1. **Lemma 1 (Monotone Circuit Collapse, `L18–39`):**
   - Because $\tau_0 = \{0, \max, \mathrm{succ}\}$ has no function symbols and defines a unique successor structure $\mathfrak{A}_n$ of size $n$, grounding $\forall x_1 \cdots \forall x_r$ yields $M = m n^r$ clauses over $N = \sum_{i=1}^k n^{\mathrm{arity}(P_i)}$ ground atoms $p_{i, \overline{u}}$ and $n^2$ indicators $X_{u, v}$.
   - Evaluating all $\tau_0$-literals (positive or negative) to constants depending only on $(n, \overline{a})$ leaves strictly propositional Horn clauses in which every $X_{u, v}$ occurs only negatively (positively in rule/goal antecedents).
   - Componentwise non-decreasing iteration $p^{(0)} = 0 \le \dots \le p^{(N)}$ stabilizes in $\le N$ steps (Hamming weight can increase at most $N$ times; tautological clauses $p \lor \neg p \lor \dots$ are absorbed; $N = 0$ and empty goal/rule clauses all behave cleanly) to the unique minimal rule-model $p^*(X)$, so $\Phi_n(p; X)$ is UNSAT iff at least one goal clause is violated by $p^*(X)$.
   - Sharing gate nodes layer-by-layer yields a strictly monotone ($\land, \lor, 0, 1$, zero NOT gates) DAG circuit $C_n(X)$ of size $O((N+1)(M|C_{\max}| + N)) = \mathrm{poly}(n)$ computing $(\mathfrak{A}_n, R) \not\models \psi$, and substituting $X_{u,v} = X_{v,u} = e_{\{u,v\}}$ ($u \neq v$), $X_{u,u} = 0$ preserves monotonicity and polynomial size. **Airtight.**
2. **Corollary 2 (Open $\SDHORN[\tau_0]$, `L41`):**
   - Follows directly from `d-horn.tex` `L931–935` + Lemma 1 for $n \ge n_0$ and all non-empty binary teams $X \neq \emptyset$ (non-empty graphs $E(G) \neq \emptyset$). Moreover, even if one evaluates $C_n^{\mathrm{graph}}$ on the edgeless graph $\overline{K_n}$ ($e = \mathbf{0}$), monotonicity of $C_n^{\mathrm{graph}}$ automatically forces $C_n^{\mathrm{graph}}(\mathbf{0}) = 0$ whenever $C_n^{\mathrm{graph}}(e) = 0$ on any non-empty $(s(n)-1)$-colorable graph. **Airtight.**
3. **Theorem 3 (Shifted Lovász-$\vartheta$ Counterexample, `L45–76`):**
   - **SDP formula & monotonicity (`L48`):** $\vartheta(\overline{G}) = \max\{\mathbf{1}^T B \mathbf{1} : B \succeq 0,\, \mathrm{Tr}(B) = 1,\, B_{uv} = 0 \text{ for } u \neq v,\, \{u,v\} \notin E(G)\}$ satisfies $\omega(G) \le \vartheta(\overline{G}) \le \chi(G)$ (Lovász `1979`) and is monotone non-decreasing under edge addition (removing zero-entry constraints).
   - **$\mathrm{P}$-membership (`L49–50, L63`):** Deterministic Grötschel–Lovász–Schrijver (`1981`/`1988`) ellipsoid algorithm computes $\tilde{\vartheta}(G)$ from the canonical adjacency matrix of $G(R)$ to precision $\varepsilon = \frac{1}{2n^3}$ ($O(\log n)$ bits) in deterministic $\mathrm{poly}(n)$ time.
   - **Downwards closure (`L64–66`):** At $n = 1$ ($(\mathfrak{A}_1, R) \notin D$), downwards closure holds vacuously. For $n \ge 2$ and $Q \subseteq R$: if $G(Q) = G(R)$, deterministic $\tilde{\vartheta}(G(Q)) = \tilde{\vartheta}(G(R))$ gives $\psi_{\mathrm{T}}(G(Q)) = \psi_{\mathrm{T}}(G(R))$; if $G(Q) \subsetneq G(R)$, $|E(G(R))| - |E(G(Q))| \ge 1$ yields $\psi_{\mathrm{T}}(G(R)) - \psi_{\mathrm{T}}(G(Q)) > -\frac{2}{2n^3} + \frac{1}{n^2} = \frac{n-1}{n^3} > 0$, so $D$ is downwards closed in $R$.
   - **Clique/colorability sandwich (`L67–73`):** For all $n \ge 2$: $\omega(G) \ge s(n) \implies \psi_{\mathrm{T}}(G) > s(n) - \frac{1}{2n^3} \ge s(n) - \frac{1}{16} > s(n) - \frac{1}{4}$ (rejected from $D$); $\chi(G) \le s(n) - 1 \implies \psi_{\mathrm{T}}(G) < (s(n)-1) + \frac{1}{2n^3} + \frac{n(n-1)}{2n^2} = s(n) - \frac{1}{2} - \frac{n^2-1}{2n^3} < s(n) - \frac{1}{4}$ (accepted in $D$).
   - **Alon–Boppana (`1987`) / Tardos (`1988`) contradiction (`L74`):** For all sufficiently large $n$ (in fact all $n \ge 895$ for $s(n) = \lfloor n^{1/4} \rfloor \le \frac{1}{4}(n / \log_2 n)^{2/3}$, and $n \ge 16{,}384$ for the unfloored $4n^{1/4}(\log_2 n)^{2/3} \le n^{2/3}$; see Nit #1), any monotone Boolean circuit separating $s(n)$-cliques from $(s(n)-1)$-colorable graphs has size $\exp(\Omega(\sqrt{s(n)})) = \exp(\Omega(n^{1/8}))$ (indeed $n^{\Omega(n^{1/8})}$), contradicting Lemma 1 / Corollary 2. **Airtight.**

---

## 3. Direct Verification & AST Audit

All scripts were executed directly with `.venv/bin/python -u -B` and externally AST-audited:

| Script | Lines | Asserts | Exit | Runtime | AST (`Div` / `FloorDiv` / `float` / `random`) | Key Output |
|---|---:|---:|---:|---:|---|---|
| [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/ebbing-1210.3321-negative-eso-horn/verify.py) | 394 | 20 | `0` | `32.51s` | `[]` / `[]` / `[]` / `[]` | Suites `0–3` `ALL VERIFICATION SUITES PASS` |
| [`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/ebbing-1210.3321-negative-eso-horn/notes/indep_check_check-3.py) | 322 | 18 | `0` | `0.63s` | `[]` / `[269]` / `[]` / `[]` | `INDEP_CHECK_3_EBBING_1210_3321_PASS` |

**Additional independent check executed (`exit 0`):** Exact integer audit of $(4 s(n))^3 (\log_2 n)^2 \le n^2$ across $n \in [81, 4999]$ confirmed failure at $n = 81$ (`62,208 > 6,561`) up through $n = 804$ (with $\lfloor \log_2 n \rfloor$) / $n = 894$ (with $\lceil \log_2 n \rceil$), and exact validity for all $n \ge 895$.

---

## 4. Non-Blocking Nits & Publication Disclosures

1. **Recommended 1-line polish (`COUNTEREXAMPLE.md` `L74`):** Separate the two thresholds cleanly: `s(n) = \lfloor n^{1/4} \rfloor \ge 3` holds for all $n \ge 81$, whereas $s(n) \le \frac{1}{4}(n / \log_2 n)^{2/3}$ holds for all sufficiently large $n$ (specifically all $n \ge 895$, failing at $n = 81$). The asymptotic contradiction only uses sufficiently large $n$, so correctness is unaffected.
2. **Minor cross-reference nit (`TARGET.md` `L30`):** Writes `(Theorem 2)` instead of `(Theorem 3)` (`COUNTEREXAMPLE.md L57`).
3. **Metadata note (`notes/lit-check.md` `L12` / `notes/novelty-gate2-watch-6.md` `L20`):** As noted in `notes/watch-4-prior-art.md L37`, `10.1007/978-3-642-39992-3_16` is an unrelated WoLLIC 2013 paper; omit it from `RESULTS.md` and cite the open-access *LMCS* **10**(3:3):1–25 (2014) VoR (`doi:10.2168/LMCS-10(3:3)2014`).
4. **Mandatory disclosures for `RESULTS.md`:** Carry the standard non-peer-review label, explicit credit/reliance on the two classical published theorems (Grötschel–Lovász–Schrijver `1981`/`1988` and Alon–Boppana `1987` / Tardos `1988`), open-access *LMCS* 2014 VoR verification status, and clear distinction from Feng–Zhao (`arXiv:2209.04837`, unordered structures without built-in successor).
