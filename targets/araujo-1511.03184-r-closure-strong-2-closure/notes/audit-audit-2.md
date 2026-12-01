# Independent Blind Pro Gate 3 Audit (`audit-2`) — `araujo-1511.03184-r-closure-strong-2-closure`

- **Auditor:** `audit-2` (blind Pro adversarial review; `notes/check-check-3.md` intentionally unread)
- **Date (UTC):** `2026-12-01`
- **Target:** [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/araujo-1511.03184-r-closure-strong-2-closure/TARGET.md) | **Proof:** [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/araujo-1511.03184-r-closure-strong-2-closure/PROOF.md)
- **Verifiers:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/araujo-1511.03184-r-closure-strong-2-closure/verify.py), [`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/araujo-1511.03184-r-closure-strong-2-closure/notes/indep_check_check-3.py)
- **Prior-Art Receipts:** [`notes/watch-1-prior-art.md`](file:///Users/kolinhuang/Documents/open-math/targets/araujo-1511.03184-r-closure-strong-2-closure/notes/watch-1-prior-art.md), [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/araujo-1511.03184-r-closure-strong-2-closure/notes/novelty-gate2-watch-6.md)
- **Verdict:** **PASS** *(zero blocking mathematical defects; 3 minor non-blocking notation/metadata nits and standard `RESULTS.md` disclosures recorded below)*

---

## 1. Primary Source, Definitions, & Open-Status Verification

1. **Primary source inspected verbatim (`tools/.arxiv_cache/eprint/1511.03184/main.tex`, `5,072` lines):**
   - **Action & finite domain (`L222, L3123`):** Right permutation action on a finite set $\Omega$ ($|\Omega| = n$).
   - **Strong $2$-closure (`L3031–3034`):** $G^{\{2\}}$ is the set of all permutations of $\Omega$ preserving the $G$-orbits on $\binom{\Omega}{2}$.
   - **$\mathbb{F}$-closure (`L3072–3079`):** $\overline{G}^{\mathbb{F}}$ is the set of all permutations preserving every $\mathbb{F}G$-submodule of $\mathbb{F}\Omega$.
   - **Conjecture 7.1 (`L3202–3208`):** *"The $\mathbb{R}$-closure of a permutation group coincides with its strong $2$-closure. This is not known in general, but it is true for groups whose permutation character is multiplicity-free."*
   - **Problem 12.22 (`L4351–4353`):** *"Is it true that the \ffi{R}-closure of a permutation group is equal to its strong $2$-closure?"* *(Verified `\newcommand{\ffi}[1]{$\mathbb{#1}\mathrm{I}$}` at `L23`: `\ffi{R}-closure` in `L4352` is a source macro typo for `$\mathbb{R}$-closure`, matching `L3077–3079` and `L3203`.)*
   - **Exact model match:** `PROOF.md` settles Conjecture 7.1 / Problem 12.22 completely for all finite permutation groups $G \le \mathrm{Sym}(\Omega)$ ($|\Omega| = n \ge 1$): proves $\overline{G}^{\mathbb{R}} = G^{\{2\}} \cap G^{(1)}$ unconditionally (`Theorem 1`), hence $\overline{G}^{\mathbb{R}} = G^{\{2\}}$ for every transitive group and every $n \ne 2$, while explicitly identifying the unique degenerate intransitive exception $|\Omega| = 2, G = \{\mathrm{id}\}$ (`Corollary 2`).
2. **2015–Nov 2026 Prior-Art & VoR Audit:**
   - Reviewed `notes/watch-1-prior-art.md` (`74/74` S2 citers of `10.4171/EMSS/4-2-1`, `37/37` OpenCitations DOIs, `31` cached arXiv eprints including Cameron `2609.12811` and Bamberg–Lansdown `2407.07352` / *LAA* 2026, specialist author sweeps) and `notes/novelty-gate2-watch-6.md` (`novelty_grep.py`, `isitsolved_watch.py`, `83` OpenAlex citers, GitHub/Zenodo). Confirmed genuinely **OPEN** through Nov 2026.

---

## 2. Adversarial Step-by-Step Mathematical Audit of `PROOF.md`

Every algebraic, representation-theoretic, and combinatorial step was independently re-derived from scratch — paying particular attention to noncommutative quaternionic endomorphism rings ($D_k = \mathbb{H}$) and multiplicity-1 vs. multiplicity-$\ge 2$ constituents:

- **Section 1 — Setup & Matrix Conventions (`L5–16`):** **Airtight.** The matrix $(P_\sigma)_{x, y} = \mathbf{1}_{x\sigma = y}$ satisfies $P_\sigma P_\tau = P_{\sigma\tau}$ and $P_\sigma^T = P_{\sigma^{-1}} = P_\sigma^{-1}$ under both row-right action ($e_x^T P_\sigma = e_{x\sigma}^T$) and column-left action ($P_\sigma e_x = e_{x\sigma^{-1}}$), with $P_\sigma X = X P_\sigma \iff X_{x\sigma, y\sigma} = X_{x, y}$. Both $\mathcal{A}$ and $C$ are transpose-closed.
- **Section 2 — Lemma 1 (`L21–32`, combinatorial basis of $C_{\mathrm{sym}}$):** **Airtight.** $C = \mathrm{span}_{\mathbb{R}}\{A_O : O \in \Omega^2/G\}$, $A_O^T = A_{O^*}$, so partitioning orbitals into diagonal $\Delta_i$, self-paired off-diagonal $O = O^*$, and paired $\{O, O^*\}$ ($O \neq O^*$) yields the exact basis $\{A_{\Delta_i}\} \cup \{A_E : E \in \binom{\Omega}{2}/G\}$ of $C_{\mathrm{sym}}$. Hence $\sigma \in G^{\{2\}} \cap G^{(1)} \iff P_\sigma$ commutes with $C_{\mathrm{sym}} \iff P_\sigma \in \mathcal{B}'$.
- **Section 3 — Isotypic Decomposition & Lemma 2 (`L38–46`):** **Airtight** *(even for noncommutative $D_k = \mathbb{H}$; see minor Nit N1)*.
  - Distinct isotypic components $W_k, W_\ell$ are pairwise orthogonal (since $G$-orthogonality makes the orthogonal projection $\pi_\ell$ a $G$-map, so $\pi_\ell|_{W_k} \in \mathrm{Hom}_{\mathbb{R}G}(W_k, W_\ell) = 0$), and their projections $e_k$ lie in $Z(\mathcal{A}) \cap C_{\mathrm{sym}}$.
  - Re-proved positive involution uniqueness from first principles: for any self-adjoint $T = T^\dagger \in D_k = \mathrm{End}_{\mathbb{R}G}(V_k)$, the Real Spectral Theorem yields a real eigenvalue $\lambda \in \mathbb{R}$, so $\ker(T - \lambda I) \neq 0$ forces $T = \lambda I$ by Schur's lemma. Hence $d + d^\dagger \in \mathbb{R} \cdot 1$ and $d^\dagger d \in \mathbb{R}_{>0} \cdot 1$ ($d \neq 0$), forcing $u^\dagger = -u$ on pure imaginary elements of $\mathbb{C}$ and $\mathbb{H}$, i.e., standard conjugation $\overline{d}$ on all three Frobenius division algebras $\mathbb{R}, \mathbb{C}, \mathbb{H}$.
  - Rescaling $G$-isomorphisms $\phi_r : V_k \xrightarrow{\sim} V_k^{(r)}$ by $c_r^{-1/2}$ makes each $\phi_r$ a $G$-isometry; under left action $X \mapsto (d_{rs})$ with $d_{rs} = \phi_r^{-1} \pi_r X|_{V_k^{(s)}} \phi_s \in D_k$, matrix multiplication respects composition order ($\Phi(XY) = \Phi(X)\Phi(Y)$ — genuine algebra isomorphism, not anti-isomorphism, even for noncommutative $\mathbb{H}$) and adjoints satisfy $(\Phi(X^T))_{rs} = \overline{d_{sr}}$.
- **Section 3 — Lemma 3 (`L48–57`, structure of $\mathcal{B} = \langle C_{\mathrm{sym}} \rangle$):** **Airtight.**
  - Central idempotents $e_k \in C_{\mathrm{sym}}$ split $\mathcal{B} = \bigoplus_{k=1}^s \mathcal{B}_k$ with $\mathcal{B}_k = \langle (C_k)_{\mathrm{sym}} \rangle$.
  - $m_k = 1$: $\{d \in D_k : \overline{d} = d\} = \mathbb{R} \cdot 1_{D_k}$, so $\mathcal{B}_k = \mathbb{R} e_k$.
  - $m_k \ge 2$: $E_{ii}$ and $H_{ij}(d) = dE_{ij} + \overline{d}E_{ji}$ ($i \neq j$) lie in $\mathrm{Herm}_{m_k}(D_k)$; products $E_{ii} H_{ij}(d) = d E_{ij}$ and $(d E_{ij}) H_{ji}(1) = d E_{ii}$ generate all of $M_{m_k}(D_k)$ (checked explicitly for noncommutative $D_k = \mathbb{H}$), so $\mathcal{B}_k = C_k$.
- **Section 4 — Theorem 1 (`L63–85`, $\overline{G}^{\mathbb{R}} = \mathrm{Sym}(\Omega) \cap \mathcal{B}' = G^{\{2\}} \cap G^{(1)}$):** **Airtight.**
  - ($\Leftarrow$): $P_\sigma \in \mathcal{B}'$ commutes with $e_k \in \mathcal{B}$, preserving $W_k$. For $m_k = 1$, $W_k$ is $\mathbb{R}G$-irreducible so $U \cap W_k \in \{0, W_k\}$ is preserved automatically (crucially avoiding any need for $P_\sigma$ to commute with $\mathbb{C}$ or $\mathbb{H}$ when $m_k = 1$!). For $m_k \ge 2$, $\mathcal{B}_k = C_k$, and by Jacobson Density / Wedderburn Double Commutant (verified directly for noncommutative $D_k = \mathbb{H}$: commuting with $E_{rr}, E_{rs}, dE_{11}$ forces $S = S_0^{\oplus m_k}$ with $S_0 \in \mathrm{End}_{D_k}(V_k) = \mathcal{A}_k|_{V_k}$), $P_\sigma|_{W_k} \in \mathcal{A}_k$, preserving every $\mathbb{R}G$-submodule $U \cap W_k$.
  - ($\Rightarrow$): $\sigma \in \overline{G}^{\mathbb{R}}$ preserves $W_k$ and $W_k^\perp$ (orthogonality), giving $T e_k = e_k T$ (settling $m_k = 1$). For $m_k \ge 2$, invariance of $V_k^{(r)}$ block-diagonalizes $T|_{W_k}$ into blocks $T_r$, and invariance of the $\mathbb{R}G$-graph submodules $\Gamma_{r, s, d} = \{\phi_r(v) + \phi_s(dv)\}$ forces $T_s d = d T_r$ for all $r \neq s, d \in D_k$; setting $d = \mathrm{id}$ yields $T_r = T_s = S$ and substituting back yields $Sd = dS$ for all $d \in D_k$, so $T|_{W_k} = S^{\oplus m_k}$ commutes with all of $M_{m_k}(D_k) \cong C_k = \mathcal{B}_k$ (even for noncommutative $\mathbb{H}$).
- **Section 5 — Corollary 2 (`L91–104`):** **Airtight.** Case analysis across $n = 1$, $n = 2$ (transitive $S_2$ vs. unique exception $G = \{\mathrm{id}\}$), and $n \ge 3$ ($|\Omega_i| \ge 2$ via $V(E) = \Omega_i$; $|\Omega_i| = 1$ via $V(E) \setminus \Omega_j$ when some $|\Omega_j| \ge 2$, or $\{x, y\} \cap \{x, z\}$ when $G = \{\mathrm{id}\}$) proves $G^{\{2\}} \subseteq G^{(1)}$ whenever $n \neq 2$ or $G$ is transitive.

---

## 3. Direct Verifier Execution, AST Purity, & Independent Quaternionic Test (PASS)

All scripts were executed directly with no edits to workspace files:
1. `.venv/bin/python -u targets/araujo-1511.03184-r-closure-strong-2-closure/verify.py`: **`exit 0`** (`Suites 0–4 PASS`: AST self-audit, all 38 subgroups of $S_2..S_4$ + 12 named groups in $S_5..S_8$, Lipschitz quaternion Hermitian generation $m=2,3$, exact $\mathbb{Z}[u]$ $C_5$ + 7 exact integer cofactor submodule witness suites; `ALL VERIFICATION SUITES PASS`). Independent AST audit: `534` lines, `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`.
2. `.venv/bin/python -u targets/araujo-1511.03184-r-closure-strong-2-closure/notes/indep_check_check-3.py`: **`exit 0`** (`INDEP_CHECK_3_ARAUJO_1511_03184_PASS`: all 39 subgroups of $S_1..S_4$ via exact `Fraction` nullspace + algebra closure $\mathcal{B}$, $4m \times 4m$ real embeddings of $M_m(\mathbb{R}), M_m(\mathbb{C}), M_m(\mathbb{H})$ for $m=2,3$, plus $C_3$ diagonal, $C_3+2\text{ fix}$, $C_4$ diagonal, and regular $Q_8$ where $\dim \mathcal{B} = 5 < 8 = \dim C$). Independent AST audit: `493` lines, `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`.
3. **Auditor's independent noncommutative $D_k = \mathbb{H}, m_k = 2$ check (ephemeral Python):** Tested $G = Q_8$ acting diagonally on $16$ points ($Q_8 \sqcup Q_8$, where all 5 irreps including the quaternionic irrep $\mathbb{H}$ have multiplicity $m_k = 2$): exact `Fraction` algebra closure confirmed $\dim C = 32$, $\dim C_{\mathrm{sym}} = 18$, and $\dim \mathcal{B} = \dim \langle C_{\mathrm{sym}} \rangle = 32 = \dim C$, matching Lemma 3(2) exactly.

---

## 4. Non-Blocking Polish Nits & Publication Disclosures

No blocking defects were found. Minor non-blocking items and required disclosures:
- **N1 (`PROOF.md L46, L72`):** At `L46`, $d_{rs} = \phi_r^{-1} X|_{V_k^{(s)}} \phi_s$ implicitly projects onto $V_k^{(r)}$ first ($\phi_r^{-1} \pi_r X|_{V_k^{(s)}} \phi_s$); at `L72`, $V_k \otimes_{D_k} D_k^{m_k}$ uses the standard opposite-ring convention when $D_k = \mathbb{H}$ is noncommutative (both steps are mathematically sound).
- **N2 (`TARGET.md L14, L19, L43`):** The cached arXiv TeX file is `main.tex` (line numbers identical to `SynchGroups.tex`), and `main.tex L4352` prints `\ffi{R}-closure` (a source macro typo for `$\mathbb{R}$-closure` per `L23, L3203`).
- **N3 (`verify.py L315–318`):** Unused stub function `z_lincomb_in_span_check` (harmless).
- **Standard `RESULTS.md` Disclosures:** (i) Honest `written proof, internally audited` label (not peer-reviewed, not yet Lean-checked); (ii) Published *EMS Surveys in Mathematical Sciences* **4**(2):101–184 (2017, `doi:10.4171/EMSS/4-2-1`) PDF is subscription-gated (not bypassed; `arXiv:1511.03184v1` `main.tex` audited verbatim + Crossref/OpenAlex/S2 verified); (iii) Scope: resolves Conjecture 7.1 / Problem 12.22 completely for all finite permutation groups ($\overline{G}^{\mathbb{R}} = G^{\{2\}} \cap G^{(1)}$, hence $\overline{G}^{\mathbb{R}} = G^{\{2\}}$ for all transitive groups and all $n \neq 2$, with unique degenerate exception $|\Omega|=2, G=\{\mathrm{id}\}$); infinite-$\Omega$ and positive-characteristic/$p$-adic analogues remain separate.
