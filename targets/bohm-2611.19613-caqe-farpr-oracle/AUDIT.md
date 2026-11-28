# Independent Blind Pro Audit — `targets/bohm-2611.19613-caqe-farpr-oracle/` (`@audit-1`)

- **Verdict:** **PASS** (Pass 1 — First-Try PASS)
- **Charter Label:** `written proof, internally audited`
- **Target:** Benjamin Böhm and Olaf Beyersdorff, *"Towards Understanding the Complexity of CAQE: A Proof-Theoretic Analysis of its Core Procedure"*, `arXiv:2611.19613v1` [`cs.LO`; `cs.CC`], submitted 14 Nov 2026 (preliminary conference version: SAT 2026, `DOI:10.4230/LIPIcs.SAT.2026.7`), Section 4 (`Sec:Formalization`, `caqe-core-arxiv.tex` ll. 713–716, immediately after Theorem 16 `thm:farpr-caqe`: whether $\mathsf{\forall Red + Res}$ simulates $\mathsf{CAQE}^{\mathsf{Core}}$ without NP oracles).
- **Resolution:** **NO (Exponential Separation and Exponential Incomparability on $\Sigma_3^b$ QCNFs)** — explicit family $\Phi_n = \exists \widetilde{X}_n\,\forall U_n\,\exists T_n \cdot \varphi_n$ ($n \ge 6$, $N_n = |\Phi_n| = \Theta(n^6)$) with tree-like non-oracle $\mathsf{CAQE}^{\mathsf{Core}}$ refutations of oracle size $O(N_n)$, non-oracle line size $O(N_n^2)$, and total bit length $O(N_n^3 \log N_n) = \mathrm{poly}(N_n)$ (corresponding via Theorem 11 to runs of basic algorithmic CAQE without failed assumptions), while every non-oracle $\mathsf{\forall Red + Res}$ (equivalently $\mathsf{level\text{-}ordered\ Q\text{-}Res}$) refutation requires size at least $(4/3)^{n/24} = 2^{\Omega(N_n^{1/6})}$; combined with Theorem 34 (`Thm:SeparationCAQEfarpr`, $\mathtt{Copy}_n$), establishes exponential incomparability without NP oracles on $\Sigma_3^b$ QCNFs.
- **Strict Blindness Attestation:** Inspected ONLY `TARGET.md`, `PROOF.md`, `notes/check-check-3.md`, `notes/check-check-3.py`, and primary arXiv cache (`tools/.arxiv_cache/abs/2611.19613.html`, `tools/.arxiv_cache/eprint/2611.19613/{caqe-core-arxiv.tex,jsat-arxiv.cls}`). `verify.py` was hashed via `md5` ONLY and strictly unread; no non-checker scratch notes were read.

---

## 1. Primary Source, Verbatim Statement & Compiled Numbering

1. **Metadata (`tools/.arxiv_cache/abs/2611.19613.html`, `caqe-core-arxiv.tex` L50, L152, L217):** Title, authors (Benjamin Böhm, Olaf Beyersdorff), sole version `[v1]` (`14 Nov 2026`), categories (`cs.LO`, `cs.CC`), and conference DOI (`10.4230/LIPIcs.SAT.2026.7`) verified exact.
2. **Verbatim quote (`caqe-core-arxiv.tex` ll. 713–716):** Matches `TARGET.md` L13–15 character-for-character, with exact macro expansions (`\caqe` $= \mathsf{CAQE}^{\mathsf{Core}}$, `\farpr` $= \mathsf{\forall Red + Res}$, `\Resolution` $= \mathsf{Res}$, `\levordqres` $= \mathsf{level\text{-}ordered\ Q\text{-}Res}$).
3. **Compiled numbering (`jsat-arxiv.cls` L1190–1320, `caqe-core-arxiv.tex` L50 without `numberwithinsect`):** All theorem-like environments (`theorem`, `lemma`, `corollary`, `proposition`, `definition`, `example`, `remark`, `claim`) share a single global counter; verified every cited label exact: `Def:Splitting` (Def. 3), `Def:canonical` (Def. 4), `Lemma:alphaBetaSatisfies` (Lem. 5), `Example:Splitting` (Ex. 6), `Def:slices` (Def. 9), `def:caqe` (Def. 10), `thm:caqe-alg-ps` (Thm. 11), `Lemma:PhiBetaContainedInPhiAlpha` (Lem. 13), `Lemma:PhiBetaContainedInPhiAlpha-exists` (Lem. 14), $\mathsf{\forall Red + Res}$ (Def. 15), `thm:farpr-caqe` (Thm. 16), `Cor:Soundness` (Cor. 20), and `Thm:SeparationCAQEfarpr` (Thm. 34).

---

## 2. Adversarial Line-by-Line Mathematical Verification

- **Section 1 (Preliminaries & Lemma 1.1):** Sound `Res` tautology-elimination remark verified (under $(C_a \setminus \{x\}) \cup (C_b \setminus \{\bar{x}\})$, any resolvent of a tautological parent containing $\{x,\bar{x}\}$ with another parent is subsumed by the other parent, and two tautological parents never yield a non-tautological resolvent). Restriction and Subsumption (Lemma 1.1(1)–(2)) verified airtight; $\mathsf{CAQE}^{\mathsf{Core}}$ (Defs. 3, 4, 9, 10) and $\mathsf{\forall Red + Res}$ (Def. 15) transcriptions match `caqe-core-arxiv.tex` verbatim.
- **Section 2 (Theorem 1 — Selector-Guard Canonicalization):**
  - Distinctness, non-emptiness, and non-tautology of $\widetilde{\mathcal{A}}$ verified, including the edge cases $r \in B_h\ \forall h$ and $r \notin B_h\ \forall h$ ($g \ge 2$). Exact clause count $\tilde{k} = k + \binom{g}{2} + \sum_{h=1}^g |D_h|$.
  - Exact canonical MCS characterization $\widetilde{\mathcal{B}} = \mathcal{M}_{\mathrm{amo}} \cup \bigcup_{h=1}^g \mathcal{M}_h$ (disjoint union, realizability, coverage, strict antichain, $\tilde{g} = \binom{g}{2} + \sum_{h=1}^g \prod_{r \in B_h} (|A_r| + 1)$, $\max |\widetilde{B}| = \max |B_h|$) verified completely; moreover, every $\widetilde{D} = \bigvee_{q \in \widetilde{B}} \widetilde{A}_q$ ($\widetilde{B} \in \widetilde{\mathcal{B}}$) is non-tautological (pairwise variable-disjoint $X$-literals, at most negative $\bar{s}_h$ and positive $+s_{h'}$ for $h' \neq h$).
  - Exact $S = \mathbf{0}$ restriction preservation and Stage 1–5 weakening-free, tautology-free $\mathsf{Res}$ simulation $\tilde{\rho}$ verified line-by-line, including exact step-count bound in Theorem 1(3).
- **Section 3 (Theorem 2 — 3-Block QCNF Lift):**
  - **Upper bound (Theorem 2(1)):** All syntactic conditions of Definitions 3, 4, 9, 10 verified for $\kappa = (\mathcal{S}_{\mathrm{leaf},1}, \mathcal{S}_{\forall,1}, \dots, \mathcal{S}_{\mathrm{leaf},\tilde{g}}, \mathcal{S}_{\forall,\tilde{g}}, \mathcal{S}_{\exists})$: canonical existential $\tilde{\beta}_h$ and universal $\gamma_h$ assignments, antichain satisfaction of all prior refinement clauses $G^{\exists}_{\tilde{\beta}_a}$ ($a < j$), universal slice with $g = 1$ and $\Theta^{(h)}$ leaf refutation $\pi_h$ of size $2|\widetilde{B}_h| + 1$, $e$-stripping + $\tilde{\rho}$ top refutation $\rho_{\mathrm{top}}$ of size $\le |\tilde{\rho}| + \tilde{g}^2 + 2\tilde{g}$, tree-like structure (Theorem 11 correspondence to basic CAQE `solve`), oracle size $3\tilde{g}$, and non-oracle size bound.
  - **Lower bound (Theorem 2(2)):** Exhaustive superscript analysis ($3 \to 2 \to 1 \to 0$) under Definition 15 verified airtight: no other rule can produce superscripts $3, 2, 1, 0$, every superscript-$2$ (hence superscript-$1$) set $\mathcal{P}$ must contain some $\widetilde{B}_h$ (witnessed by $\tau(t_r) = \mathbf{1}[r \in \mathcal{P} \cap [\tilde{k}]]$), and every clause $W_i$ of the top-level CNF $\chi$ is a superclause of non-tautological $\widetilde{D}_{h_i}$. Applying tautology elimination + Lemma 1.1(1)–(2) with $\sigma_S$ yields $|\nu| \ge |\pi_{\mathrm{top}}| \ge \mathsf{Res}(\mathcal{F}_{\mathrm{no}\text{-}B}(\widetilde{\mathcal{A}}, \widetilde{\mathcal{B}})) \ge \mathsf{Res}(\mathcal{F}_{\mathrm{no}\text{-}B}(\mathcal{A}, \mathcal{B}))$.
- **Section 4 (Lemmas A–D, Theorem 3, Corollary 1):**
  - **Lemma A:** Spanning $C_n$ + 42 uniform permutations $\pi_r \in S_n$ deterministically gives connectedness, $2 \le |N(u)| \le 86$, positive factors $n - s - j \ge n - 2s + 1 \ge 2 > 0$ for all $n \ge 6$, and union bound $3^n (5/6)^{7n} = (234{,}375/279{,}936)^n < 1$, cleanly resolving the SBI04 $G(n, p)$ degree/connectivity oversight.
  - **Lemma B:** Exact measure $\mu(C)$ argument verified: BFS/DFS connectedness gives $\mu(\bot) = n$, $n \ge 6 \implies 2n/3 \ge 4 > 1$, subadditivity finds $n/3 < \mu(C) \le 2n/3$, and moving $v \in J \setminus S$ to first position yields contradiction for $|C| < n/12$.
  - **Lemma C:** Random single-variable-per-pair restriction $\rho$ verified: every outcome yields an exact sign-flipping $\tau_\rho(GOP(G))$, non-tautological clauses of width $\ge w_0 = \lceil n/12 \rceil$ span $\ge \lceil w_0/2 \rceil \ge n/24$ pairs giving survival probability $\le (3/4)^{n/24}$, and $w(\pi') < \lceil n/12 \rceil \iff w(\pi') < n/12$ contradicts Lemma B.
  - **Lemma D:** Disjoint-block Level-1 verification ($\delta(G) \ge 2$ separates width-2 $A$-clauses from width-$\ge 4$ $M$-clauses; strict antichain verified across antisymmetry, transitivity, and singleton blocks), 3-step Odd-to-Even gadget, Steps 1–3 weakening-free, tautology-free $\mathsf{Res}$ refutation $\rho$ of size $O(n^3 + n \cdot 2^\Delta)$ verified line-by-line (including $P_{\ell, j}$ size-2 resolution and $\bar{b}^{(b)}_{\ell, j} \notin H_{\ell, j; b}$ early exit).
  - **Theorem 3 & Corollary 1:** All parameter scalings ($|X_n| = \Theta(n^2)$, $k_n = \Theta(n^2)$, $g_n = \Theta(n^3)$, $\tilde{k}_n = \tilde{g}_n = K_n = N_n = \Theta(n^6)$, $|\tilde{\rho}_n| = O(n^6)$, $|\kappa_n| = \Theta(n^6) = O(N_n)$, $|\kappa_n|_{\text{non-oracle}} = O(n^{12}) = O(N_n^2)$) and total bit length $\|\kappa_n\| = O(n^{18} \log n) = O(N_n^3 \log N_n)$ (including universal slice formulas $\Psi^{(h)}$ and $\tilde{\beta}_h$ at $O(n^{12} \log n)$) verified exact; Corollary 1 exponential incomparability with Theorem 34 (`Copy_n`) verified exact.
- **Section 5 (Sharpness Remarks):** Unrestricted $\mathsf{Q\text{-}Res}$ refutation in $|\tilde{\rho}_n| + 1$ steps, $(\mathsf{\forall Red + Res})^{\mathsf{NP}}$ bound $2|\kappa_n| + K_n$, and the Tree-Like Collapse induction (including tautology handling at $X$-resolutions and DAG reuse of $G_r$ at $b_r$-resolutions) all verified mathematically sound.
- **Non-blocking cosmetic note:** `PROOF.md` uses the source paper's custom macro `\var(...)` (11 occurrences, L31–359) instead of `\mathrm{var}(...)`; meaning is unambiguous and does not affect mathematical soundness.

---

## 3. Gate 1 Independent Checker Verification

- **Command:** `.venv/bin/python -u targets/bohm-2611.19613-caqe-farpr-oracle/notes/check-check-3.py`
- **AST Audit (`842` lines):** `AST_FLOATS: []`, `AST_FLOAT_CALLS: []`, `AST_DIVS: []` (zero floats, zero `float()` calls, zero true divisions).
- **Raw Output (`EXIT_CODE: 0`):**
```text
Suite 0 PASS: Primary TeX verbatim quote & compiled counters (Defs 3-15, Thms 11,16,34, Cor 20) verified.
Suite 1 PASS: Theorem 1 exact MCS (20 MCSes) & lifted Res proof (133 <= 163) verified.
Suite 2 PASS: Theorem 2 CAQE^Core slices & exhaustive T-UNSAT hitting invariant verified.
Suite 3 PASS: Lemma A integer bounds & exhaustive 4^6 = 4096 Lemma C restriction identity on GOP^{+2}(K_3) verified.
Suite 4 PASS: Lemma D Res refutations (K3=293, C4=870, K4=992) & crossover (4/3)^1200 > 4*tg^2 verified.
CHECK3_STATUS: PASS
```
- **Code review of `notes/check-check-3.py`:** All 5 suites inspected line-by-line (L1–843); zero skipped assertions, zero vacuous checks, faithful independent implementation of Theorems 1–2 and Lemmas A, C, D.

---

## 4. Audited Artifact Fingerprints (MD5)

- `0917fcde8d5e8005638d6e743f2a95dd  targets/bohm-2611.19613-caqe-farpr-oracle/TARGET.md`
- `7a393b02a83a7bd553e4899cb7d19472  targets/bohm-2611.19613-caqe-farpr-oracle/PROOF.md`
- `ea29d423b9af3b7905187c2b199cc03e  targets/bohm-2611.19613-caqe-farpr-oracle/verify.py` *(hashed only; strictly unread)*
- `fb3a9ad97c7238f29259b6f5b1bf9b8e  targets/bohm-2611.19613-caqe-farpr-oracle/notes/check-check-3.md`
- `dd03b9ee5c727cc5bb9611432a4751e4  targets/bohm-2611.19613-caqe-farpr-oracle/notes/check-check-3.py`
