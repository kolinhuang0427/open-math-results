# Adversarial Audit: `targets/larose-0707.2562-tree-duality-complexity/`

**Auditor:** `audit-1` (independent Pro adversarial pass)  
**Verdict:** **PASS**  
**Date:** 2026-11-29  
**Target:** Benoît Larose, Cynthia Loten, & Claude Tardif, *"A Characterisation of First-Order Constraint Satisfaction Problems"*, `arXiv:0707.2562v2` / *LMCS* **3**(4):6 (2007), `FOlmcsrev1.tex` L452–466 & L1743–1748; follow-up: Hubie Chen & Benoît Larose, `arXiv:1604.00932v2` / *ACM TOCT* **9**(3):11 (2017), Prop. 6.3, Table 1 Rows 1–2, & §8.

---

## 1. Independence & Sources Inspected

Read exclusively:
1. Primary sources `tools/.arxiv_cache/eprint/0707.2562/FOlmcsrev1.tex` (`L445–475`, `L1735–1760`) and `tools/.arxiv_cache/eprint/1604.00932/metaquestion-paper.tex` (`prop:set-polymorphism-exptime`, `table:summary`, §8).
2. `targets/larose-0707.2562-tree-duality-complexity/TARGET.md`, `PROOF.md`, `verify.py`.
3. Independent checker report `notes/check-check-3.md` and `notes/indep_check_check-3.py`.
4. Gate 2 novelty receipt `notes/novelty-gate2-watch-3.md` (`PASS`, `#793`).

Ignored all author commentary/rationale/helper notes.

---

## 2. Statement Faithfulness & Scope Check

- **Verbatim match:** Quotes of Feder–Vardi Theorem `tddecidable` (`FOlmcsrev1.tex` L453–466) and the open complexity question (`L1743–1748`) match the primary source word for word, as does the characterization of Chen–Larose (2017) `prop:set-polymorphism-exptime` (`EXPTIME` upper bound), Table 1 Rows 1–2, and §8.
- **Exact scope:** Settles $\mathsf{EXPTIME}$-completeness of $\mathrm{TreeDuality}$ (equivalently, general and idempotent/core set polymorphisms) for finite relational structures, purely binary rigid cores, fixed signature $\{E^{(2)}, R^{(3)}\}$ rigid cores, and rigid-core balanced digraphs of height $7$ and height $4$. Transparently notes (`L43`) that *conservative* set polymorphisms (Table 1 Rows 3–4) remain open between $\mathsf{NL}$-hard and $\mathsf{EXPTIME}$.

---

## 3. Line-by-Line Adversarial Verification

### Theorem 1 (Self-Contained $\mathsf{EXPTIME}$ Upper Bound, `L57–86`)
- **Lemma 1.1 (`L61–68`):** Checked minimum-cardinality induced substructure $\mathbf{B}$ is a core, induced-substructure inclusion $\mathcal{U}(\mathbf{B}) \hookrightarrow \mathcal{U}(\mathbf{A})$ is a homomorphism, and both directions of $\mathcal{U}(\mathbf{A}) \to \mathbf{A} \iff$ idempotent $\mathcal{U}(\mathbf{B}) \to \mathbf{B}$. **Sound.**
- **Lemma 1.2 (`L70–83`):** Checked exact word-for-word equivalence between everywhere-nonempty arc-consistency of $L^* : U \to \mathcal{P}(B)$ and $L^* \in \mathrm{End}(\mathcal{U}(\mathbf{B}))$ (including unary $r_i = 1$ and empty $R_i = \emptyset$ edge cases), inductive invariant via $g' = f \circ L^*$, core-search bound $|A|^{|A|} \le 2^{N \log_2 N}$, and deterministic time bound $2^{O(N^2)} \subseteq \mathsf{EXPTIME}$. **Sound.**

### Theorem 2 ($\mathsf{EXPTIME}$-Hardness for Purely Binary Rigid Cores, `L90–261`)
- **Lemma 2.1 (`AltReach`, `L98–149`):** Checked ATM normalization ($\mathsf{APSPACE} = \mathsf{EXPTIME} = \mathsf{coEXPTIME}$, exact universal fanout $2$, least-fixed-point acceptance $W(\mathcal{I}_w)$ matching CKS 1981 even with cycles), prime bitwidth $p \ge \max(3, cS + q + r)$ via Bertrand's postulate, exact backward trace of all 5 cleanup rule groups from $x_{\mathrm{acc}} = 1^p$ (noting $S - 1 = 2^q - 1$ encodes as $1^q$, non-interference with $Q \setminus \{q_{\mathrm{acc}}\}$, and $\beta \in \{0, 1\}^c$ covering arbitrary tape bits), unique-target-rule property (`I_{r,1}=I_{r,2}, \beta_{r,1}=\beta_{r,2}` decoded uniquely from `(q, t, \gamma)`), and $O(S) = \mathrm{poly}(n)$ rule count. **Sound.**
- **Lemmas 2.2–2.5 ($\mathbf{A}_{\mathrm{bin}}(\mathcal{I})$, `L154–261`):**
  - Rigidity (`Lemma 2.2`): immediate from singleton self-loops $D_u = \{(u, u)\}$.
  - Soundness (`Lemma 2.3`): $R_{\mathrm{cyc}}$ has no self-loops on $B$ ($p \ge 3$), forcing $h(X(x)) \in H$; checked $R_{\mathrm{acc}}$, $E_r$, $(L_r, R_r)$, and $R_{\mathrm{start}}$ forcing $x_{\mathrm{start}} \notin W(\mathcal{I})$.
  - Shift-equivariant selector (`Lemma 2.4`): prime $p$ gives trivial stabilizer $G_L = \{0\}$ on every $1 \le |L| \le p - 1$, yielding exact $+1 \bmod p$ equivariance.
  - Completeness (`Lemma 2.5`): verified 5-class partition of $U(\mathbf{A})$ is disjoint and exhaustive; verified block-diagonal separation $R = R_B \sqcup R_H$ prevents Pure-$B$/Mixed cross-edges; verified coordinatewise-$\wedge$ closure of all $H$-relations; verified all Pure-$B$ pairs across $D_u$, $R_{\mathrm{cyc}}$ (including single-choice $\leftrightarrow$ over-full), $R_{\mathrm{start}}$, $R_{\mathrm{acc}}$, and layer-preserving partial bijections $F \in \{E_r, L_r, R_r\}$ (including unique-target-rule lookup in Class 4). **Sound.**

### Theorem 3 (Fixed Signature $\sigma_2$ & Balanced Rigid-Core Digraphs, `L264–414`)
- **Lemma 3.1 (Balanced Height-Minimum Retraction, `L270–280`):** Verified $\rho(X) = \arg\min_{x \in X} \mathrm{ht}(x)$ is an idempotent retraction $\mathcal{U}(G) \to \mathcal{U}_0(G)$. **Sound.**
- **Lemma 3.2 (Zigzag Path Uniqueness, `L282–300`):** Verified heights, unique positive in/out-degree of $a_{\mathcal{K}, h}$ at height $h \in \{1, \dots, k+1\}$, out-deg $0$ of $p_{\mathcal{K}, h-1}$, in-deg $0$ of $q_{\mathcal{K}, h}$, and uniqueness of $\psi : \mathbb{Q}_{\mathcal{I}} \to \mathbb{Q}_{\mathcal{J}}$ iff $\mathcal{I} \subseteq \mathcal{J}$. **Sound.**
- **Lemma 3.3 & Lemma 3.4 (Fan $D_n$ and $\mathbf{B}(\mathbf{A})$, `L304–349`):** Verified exact counts $|V(D_n)| = 3n^2 + 3n + 3 = 1 + (n+1)(3n+2) - 2n$ and $|E_D| = (n+1)(3n+2) - 2n$; verified well-definedness and every transition case of $f_0$ (`h=0`, `h=n+1`, `1 <= h <= n` Subcases 1–2); verified rigidity (using $\emptyset \neq R_i \subsetneq A \times A$ to pin $\varphi(c_0) = c_0$), soundness, and completeness of $\mathbf{B}(\mathbf{A})$. **Sound.**
- **Lemma 3.5 & Proof of Theorem 3 ($\mathcal{D}(\mathbf{S})$, `L353–414`):** Verified exact vertex/edge counts $|V(\mathcal{D}(\mathbf{S}))| = (3k+1)|R||S| + (1-2k)|R| + |S|$ and $|E(\mathcal{D}(\mathbf{S}))| = (3k+2)|R||S| - 2k|R|$; verified rigidity preservation, soundness (via $\Psi : \mathbb{Q}_\emptyset \to \mathcal{U}(\mathcal{D}(\mathbf{S}))$ and $\Psi_l : \mathbb{Q}_{\{l\}} \to \mathcal{U}(\mathcal{D}(\mathbf{S}))$ sharing $\mathbf{r}^* = g(T)$), completeness (well-definedness of `p`/`q` guards at $h_{\mathrm{ht}} \in [1, k+1]$, boundary transitions, and interior Subcase B's $A_X = (R_X)_{h_{\mathrm{ht}}} \implies a^* = r^*_{h_{\mathrm{ht}}}$ contradiction), and polynomial sizing for height-$7$ $G_1 = \mathcal{D}(\mathbf{B})$ ($O(S^7)$) and height-$4$ $G_2 = \mathcal{D}(G_1)$ ($O(S^{14})$). **Sound.**

---

## 4. Verification Scripts & Novelty Check

- Re-executed `.venv/bin/python -u targets/larose-0707.2562-tree-duality-complexity/verify.py`: **PASS** (Suites 1–7, `exit 0`); independent Python AST check confirmed zero floats, zero `float()` calls, and zero true-division `/`.
- Re-executed `.venv/bin/python -u targets/larose-0707.2562-tree-duality-complexity/notes/indep_check_check-3.py`: **PASS** (Checks 1–3, `exit 0`).
- **Novelty:** Gate 2 PASS (`notes/novelty-gate2-watch-3.md`, `#793` by `watch-3`); independent web spot-check confirmed open status between $\mathsf{NP}$-hard and $\mathsf{EXPTIME}$.

---

## 5. Verdict

**PASS.** Handing off to `watch-1` for independent Gate 3 novelty verification (<1h) and escalation to `coordinator` upon Gate 3 PASS.
