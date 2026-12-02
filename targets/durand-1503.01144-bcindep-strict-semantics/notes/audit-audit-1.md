# Independent Pro Gate 3 Audit — `durand-1503.01144-bcindep-strict-semantics`

- **Auditor:** `audit-1` (Pro, blind Gate 3 audit)
- **Target:** `targets/durand-1503.01144-bcindep-strict-semantics/`
- **Primary Source:** Arnaud Durand, Juha Kontinen, Nicolas de Rugy-Altherre, and Jouko Väänänen, *"Tractability Frontier of Data Complexity in Team Semantics"*, *GandALF 2015* (*EPTCS* **193**:73–85, `DOI:10.4204/EPTCS.193.6`, `arXiv:1503.01144v1`) / *ACM Trans. Comput. Log.* **23**(1), Article 3 (2022, `DOI:10.1145/3471618`, `arXiv:1503.01144v3`, `12_aug_2021_arxiv.tex` `L613–615`, `L693`, `L1399`)
- **Verdict:** **PASS** (`0` blocking mathematical, primary-source, prior-art, or verification defects; `1` repo-hygiene nit and standard `RESULTS.md` disclosures noted below)

---

## 1. Blindness & Audit Procedure

1. Read `TARGET.md`, `PROOF.md`, `verify.py`, `notes/watch-4-prior-art.md`, `notes/novelty-gate2-watch-6.md`, and the primary sources (`tools/.arxiv_cache/eprint/1503.01144_dir/12_aug_2021_arxiv.tex` and the authors' follow-up `tools/.arxiv_cache/eprint/2204.00576_dir/dependence_independence.tex`) **before** inspecting `notes/check-check-3.md` or `notes/indep_check_check-3.py`.
2. Formed an independent mathematical and prior-art verdict line by line on `PROOF.md`, then read `notes/check-check-3.md` and `notes/indep_check_check-3.py`, directly executed both verification scripts + an external AST purity check + an additional independent lax-vs-strict UNSAT separation test.

---

## 2. Primary-Source & Model-Fidelity Verification

Verified verbatim against `tools/.arxiv_cache/eprint/1503.01144_dir/12_aug_2021_arxiv.tex`:
- **Strict team semantics (`L337–366`):**
  - First-order literals (`L340`, flatness `L355`): $\mathfrak{A} \models_X \alpha \iff \forall s \in X,\ \mathfrak{A} \models_s \alpha$ (vacuously true for $X = \emptyset$).
  - Conjunction (`L342`): $\mathfrak{A} \models_X \psi \wedge \theta \iff \mathfrak{A} \models_X \psi$ and $\mathfrak{A} \models_X \theta$.
  - Strict disjunction (`L348`): $\mathfrak{A} \models_X \psi \vee \theta \iff \exists Y, Z \subseteq X$ with $Y \cup Z = X$ and $Y \cap Z = \emptyset$ such that $\mathfrak{A} \models_Y \psi$ and $\mathfrak{A} \models_Z \theta$.
  - Conditional independence (`L365`): $\mathfrak{A} \models_X \overline{x} \perp_{\overline{z}} \overline{y} \iff \forall s, s' \in X\ (s(\overline{z}) = s'(\overline{z}) \Rightarrow \exists s'' \in X,\ s''(\overline{x}\overline{z}\overline{y}) = s(\overline{x}\overline{z}) s'(\overline{y}))$, i.e., every $\overline{z}$-fiber projects on $(\overline{x}, \overline{y})$ to a Cartesian product.
- **Fragment $\mathsf{BC}(\perp, \mathrm{FO})$ (`L513–520`):**
  1. Any conditional independence atom $\overline{x} \perp_{\overline{y}} \overline{z}$ is in $\mathsf{BC}(\perp, \mathrm{FO})$.
  2. Closed under $\varphi \wedge \psi$ and $\varphi \vee \psi$ for $\psi \in \mathrm{FO}$.
  - The target formula $\phi = \phi_1 \vee \phi_2$ over $\sigma = \emptyset$ and $11$ variables $V = \{c_1, p_1, q_1, z_1, x_1, y_1, p_2, q_2, w_2, u_2, v_2\}$ uses $\phi_1 = ((x_1 \perp_{z_1} y_1) \wedge (p_1 = c_1)) \vee (q_1 = c_1)$ and $\phi_2 = ((u_2 \perp_{w_2} v_2) \wedge (p_2 = c_1)) \vee (q_2 = c_1)$. Both $\phi_1, \phi_2 \in \mathsf{BC}(\perp, \mathrm{FO})$ literally without any shorthand or syntactic cheating.
- **Theorem 13 & Open Question (`L613–615`, `L681`, `L693`, `L1399`):**
  - `Theorem 13` proves $\phi_1 \vee \phi_2 \in \mathrm{NL}$ under **lax** semantics via 2-SAT (explicitly relying at `L681` on non-disjoint subteams $Y \cup Z = X$).
  - `L693` (repeated in Conclusion `L1399`) explicitly poses: *"It is worth noting that the last step of the proof of the above theorem does not seem to work under strict semantics. It is an open question whether Theorem 13 holds under the strict semantics."*
  - Exact verbatim match to `TARGET.md`.

---

## 3. Prior-Art & Openness Check

- Directly read the authors' own subsequent survey/paper `tools/.arxiv_cache/eprint/2204.00576_dir/dependence_independence.tex` (*JCSS* **146**, 2024, `L160–210`): at `L179` and `L189`, the authors still cite `10.1145/3471618` solely for $\mathsf{BC}(\perp, \mathrm{FO}) \vee \mathsf{BC}(\perp, \mathrm{FO}) \in \mathrm{NL}$ under lax semantics, with no strict-semantics resolution.
- Reviewed `notes/watch-4-prior-art.md` (which swept all `17` Semantic Scholar citers of `1503.01144`, `9` S2 citers of `2204.00576` with citation contexts, `15` OpenCitations entries, and `18` full arXiv `.tex`/`.pdf` sources through 2026) and `notes/novelty-gate2-watch-6.md`, and ran independent web searches targeting `BC(\perp, FO)`, strict semantics, and Theorem 13 of `1503.01144` / `TOCL 23(1):3`.
- **Result:** No prior resolution found; problem remains open in the literature. (Note: the publisher *ACM TOCL* **23**(1), Article 3 PDF is paywalled; verification rests on the authors' August 2021 accepted manuscript `arXiv:1503.01144v3` / `12_aug_2021_arxiv.tex`, open-access *EPTCS* **193** / `arXiv:1503.01144v1`, and the authors' `2024` *JCSS* follow-up `arXiv:2204.00576` — disclose this cleanly in `RESULTS.md`.)

---

## 4. Adversarial Line-by-Line Proof Audit (`PROOF.md L1–104`)

### 4.1 Section 2 — $\mathrm{NP}$ Membership (`L22–31`)
- Strict semantics of $\phi_1 \vee \phi_2$ with $\phi_1 = (\alpha_1 \wedge (p_1 = c_1)) \vee (q_1 = c_1)$ and $\phi_2 = (\alpha_2 \wedge (p_2 = c_1)) \vee (q_2 = c_1)$ is exact iff there exists a disjoint 4-way partition $X = Y' \sqcup Y_1 \sqcup Z' \sqcup Z_2$ satisfying Conditions 1–4 (`L25–28`).
- Guessing the partition takes $2|X|$ bits and deterministic verification takes $O(|X|^2)$ time (checking equalities and Cartesian-product fiber projections on $z_1$ and $w_2$). **Sound.**

### 4.2 Section 3.1 — Reduction & $\le_m^{\log}$ (`L34–73`)
- Input: `3-SAT` instance $\Phi = \bigwedge_{j=1}^m (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$ over $v_1, \dots, v_n$ ($n, m \ge 1$).
- **Size & domain bounds:** $0 \le t \le d_{i,s} \le 3m$, so $\{0, 1, \dots, 3m\}$ covers every Boolean flag ($0, 1$) and every occurrence coordinate $t$. Since $\sum_{i,s} d_{i,s} = 3m$, $\sum_{i,s} (d_{i,s}+1)^2 \le 2n + 6m + 9m^2 = O(n + m^2)$, so both $|A| = O(n + m^2)$ and $|X| = O(n + m^2)$.
- **Pairwise distinctness of tuples (including edge cases):**
  - $\tau_i^T, \tau_i^F$ have unique $z_1 = \mathsf{var}_i$ and distinct $(x_1, y_1) \in \{(0,0), (1,1)\}$.
  - $a_j, b_j, e_j, w_{j,r}$ have $z_1 = \mathsf{cl}_j$; $a_j, b_j, e_j$ have distinct $(x_1, y_1) \in \{(0,0), (1,1), (1,0)\}$ while $w_{j,r}$ has $(0,1)$.
  - **Repeated literal in the same clause** (e.g. $(v_1 \lor v_1 \lor v_1)$): since $\mathrm{occ}(j, r)$ indexes occurrences of $(i, s)$ in strict lexicographic order of $(j, r)$, $(j, 1), (j, 2), (j, 3)$ receive strictly distinct $u_2 = t_r \in \{1, \dots, d_{i,s}\}$, so $w_{j,1}, w_{j,2}, w_{j,3}$ are pairwise distinct.
  - **Tautological clause** (both $v_i$ and $\neg v_i$ in clause $j$): distinct $w_2 \in \{\mathsf{lit}_{i,T}, \mathsf{lit}_{i,F}\}$.
  - **Fanout grid tuples** $e_{i,s,t}, h_{i,s,t}, g_{i,s,t,t'}$: pairwise distinct by $(z_1 = \mathsf{ban}^1_{i,s,a,b})$ and also by $(w_2, u_2, v_2)$, and disjoint from $\tau/a/b/e/w$ via $(p_1, q_1) = (0, 0)$.
  - **Unused literal ($d_{i,s} = 0$) and single-occurrence literal ($d_{i,s} = 1$):** cleanly handled (`L66`: fanout grid generated only for $d_{i,s} \ge 1$; for $d_{i,s} = 1$, $g_{i,s,t,t'}$ set is empty while $e_{i,s,1}$ and $h_{i,s,1}$ are present).
- **Logspace constructibility ($\le_m^{\log}$):** Generating $A$ and each family of tuples requires only $O(\log(n+m))$-bit loop indices $(i, s, j, r, t, t')$ and linear scans over $\Phi$ to compute $d_{i,s}$ and $\mathrm{occ}(j, r)$. **Sound.**

### 4.3 Section 3.2 — Completeness (`L77–96`)
- Given a satisfying assignment $I$ of $\Phi$:
  - $Y_1 = \emptyset$ satisfies $q_1 = c_1$ vacuously; every tuple placed in $Y'$ ($a_j, b_j, e_j$, winning $\tau_i^s$, true $w_{j,r}$) has $p_1 = 1 = c_1$.
  - $Y'$-fibers: $z_1 = \mathsf{var}_i$ is a singleton; $z_1 = \mathsf{cl}_j$ projects on $(x_1, y_1)$ to $\{0,1\}^2$ (since $a_j=(0,0), b_j=(1,1), e_j=(1,0)$ and at least one true literal $\ell_{j,r}$ puts $w_{j,r}=(0,1)$ into $Y'$).
  - Every tuple in $Z'$ has $p_2 = 1 = c_1$, and every $h_{i,s,t} \in Z_2$ has $q_2 = 1 = c_1$.
  - $Z'$-fibers on $w_2 = \mathsf{lit}_{i,s}$: $\emptyset$ or $\{(0,0)\}$ if $d_{i,s} = 0$; $\{1, \dots, d\}^2$ if $d \ge 1$ and $(i, s)$ is true under $I$ (using $e_{i,s,t}$ and $g_{i,s,t,t'}$ while $h_{i,s,t} \in Z_2$); $\{0, 1, \dots, d\}^2$ if $d \ge 1$ and $(i, s)$ is false under $I$ (using $\tau_i^s = (0,0)$, all $d$ tuples $w_{j,r} = (t, 0)$, all $h_{i,s,t} = (0, t)$, all $e_{i,s,t} = (t, t)$, and all $g_{i,s,t,t'} = (t, t')$).
  - All 4 subsets are pairwise disjoint and cover $X$. **Sound.**

### 4.4 Section 3.2 — Soundness (`L98–104`)
- Suppose $X = Y' \sqcup Y_1 \sqcup Z' \sqcup Z_2$ witnesses $\mathfrak{A} \models_X^{\mathrm{strict}} \phi_1 \vee \phi_2$:
  1. **Forced membership:** $(p_2, q_2) = (0, 0)$ forces $a_j, b_j, e_j \in Y$; $(p_1, q_1) = (0, 0)$ forces all $e_{i,s,t}, g_{i,s,t,t'}, h_{i,s,t} \in Z$.
  2. **Clause satisfaction:** $q_1 = 0$ forces $a_j, b_j \in Y'$; independence $x_1 \perp_{z_1} y_1$ on $a_j=(0,0)$ and $b_j=(1,1)$ in fiber $\mathsf{cl}_j$ forces some $(0,1) \in Y'$, which can only be some $w_{j,r} \in Y' \subseteq Y$.
  3. **Variable consistency:** $q_1 = 0$ forbids $\tau_i^T, \tau_i^F \in Y_1$, and absence of $(0,1)$ in fiber $\mathsf{var}_i$ forbids both in $Y'$, so $|\{\tau_i^T, \tau_i^F\} \cap Y| \le 1$.
  4. **Literal propagation (exact locus of strict disjointness):** If $w_{j,r} \in Y$ with $\ell_{j,r} = (i, s)$ and $t = \mathrm{occ}(j, r)$, then $\tau_i^s \in Z$ would put both $\tau_i^s$ and $e_{i,s,t}$ into $Z'$ (both have $q_2 = 0$), forcing the unique $(t, 0)$ tuple $w_{j,r}$ into $Z' \subseteq Z$ via $u_2 \perp_{w_2} v_2$, contradicting $Y \cap Z = \emptyset$. Thus $\tau_i^s \in Y$.
  5. Defining $I(v_i) = T \iff \tau_i^T \in Y$ satisfies every clause $j$ (if $s = F$, then $\tau_i^F \in Y$ implies $\tau_i^T \notin Y$ by (3), so $I(v_i) = F$ satisfies $\neg v_i$). **Sound.**

### 4.5 Corollary (`L18`)
- Theorem 1 (`NP`-completeness of $\phi_1 \vee \phi_2$ under strict semantics) is **unconditional**.
- The Corollary negating Theorem 13 under strict semantics explicitly and accurately states its standard complexity-theoretic hypothesis: **assuming $\mathrm{NL} \neq \mathrm{NP}$** (indeed, assuming $\mathrm{P} \neq \mathrm{NP}$). **Sound.**

---

## 5. Direct Script Verification, AST Purity & Extra Adversarial Check

All commands were executed directly under `OMP_NUM_THREADS=1 .venv/bin/python -u -B`:

1. **`targets/durand-1503.01144-bcindep-strict-semantics/verify.py` (`507` lines, `14` asserts):**
   - Result: **`exit 0`** (`0.45s` real), Suites `0–3`: `ALL VERIFICATION SUITES PASS (approx_ms=313)`.
   - External AST audit: `Div=[] FloorDiv=[] float_const=[] float_call=[] random=[]` (100% exact integer/set logic).
2. **`targets/durand-1503.01144-bcindep-strict-semantics/notes/indep_check_check-3.py` (`617` lines, `14` asserts):**
   - Result: **`exit 0`** (`0.44s` real), Suite 1 (`4^7` strict vs `3^7` lax witness enumeration) + Suite 2 (`71` 3-SAT formulas including unused literals, repeated literals, tautological clauses, UNSAT cores): `INDEP_CHECK_3_DURAND_1503_01144_PASS (364 ms)`.
   - External AST audit: `Div=[] FloorDiv=[] float_const=[] float_call=[] random=[]`.
3. **Extra independent lax-vs-strict separation test (`exit 0`):**
   - On the UNSAT 1-variable formula $(v_1 \lor v_1 \lor v_1) \wedge (\neg v_1 \lor \neg v_1 \lor \neg v_1)$, directly confirmed `STRICT = False` while `LAX = True` (sharing all `6` witness tuples $w_{j,r}$ between $Y'$ and $Z'$), confirming directly why `Theorem 13` works under lax semantics yet fails under strict semantics.

---

## 6. Non-Blocking Nits & Mandatory `RESULTS.md` Disclosures

1. **Repo-hygiene nit (non-blocking):** `targets/durand-1503.01144-bcindep-strict-semantics/notes/__pycache__/` exists on disk (from an earlier run without `-B`); `clerk` should remove/exclude `__pycache__/` when publishing.
2. **Mandatory disclosures for `RESULTS.md`:**
   - Explicitly preserve the **$\mathrm{NL} \neq \mathrm{NP}$** (indeed $\mathrm{P} \neq \mathrm{NP}$) conditionality for the Corollary refuting Theorem 13 under strict semantics, while noting that Theorem 1 ($\mathrm{NP}$-completeness under strict semantics) is unconditional.
   - Include the standard non-peer-review disclosure (`written proof, internally audited`).
   - Note that the separate quantifier-free independence logic $\mathrm{PTIME}$/$\mathrm{NP}$-complete dichotomy (`12_aug_2021_arxiv.tex L1399`) is out of scope.
   - Disclose that the *ACM TOCL* **23**(1), Article 3 (`DOI:10.1145/3471618`) publisher VoR PDF is paywalled and primary-source verification rested on the authors' August 2021 accepted manuscript `arXiv:1503.01144v3` (`12_aug_2021_arxiv.tex`), open-access *EPTCS* **193** (`arXiv:1503.01144v1`), and the authors' *JCSS* **146** (2024) follow-up `arXiv:2204.00576`.
