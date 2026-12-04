# Blind Adversarial Audit: `targets/martin-1103.6212-qcsp-trees-pspace`

- **Auditor:** `audit-5` (Pro, blind — did not read `notes/*` or any author/checker commentary)
- **Pass 1 (UTC):** `2026-12-04T19:50Z` (`FAIL` — localized gap in Lemma 2 L120 for $r \ge 3$ + swapped subscripts in Lemma 3 L143–144 + polish items)
- **Pass 2 (UTC):** `2026-12-04T19:55Z` (`PASS` — all Pass-1 gaps cleanly repaired and verified)
- **Audited files:**
  - `targets/martin-1103.6212-qcsp-trees-pspace/TARGET.md`
  - `targets/martin-1103.6212-qcsp-trees-pspace/PROOF.md`
  - `targets/martin-1103.6212-qcsp-trees-pspace/verify.py`
  - Primary sources independently inspected:
    - Barnaby Martin, `arXiv:1103.6212v1` (`tools/.arxiv_cache/eprint/1103.6212/QCSP-p-ref-forests2.tex`)
    - Dmitriy Zhuk, `arXiv:2404.03844` (`tools/.arxiv_cache/eprint/2404.03844/{Definitions,MainResults,ProofMain,PSpaceHardness}.tex`)

---

## 1. Primary-Source Fidelity (`arXiv:1103.6212v1` and `arXiv:2404.03844`)

1. **Martin `arXiv:1103.6212v1` (`QCSP-p-ref-forests2.tex`):**
   - Verbatim conjecture quote (l. 122), Theorem 2 (ll. 132–135), Theorem 5 (ll. 766–769), and definitions of partially reflexive tree, $\lambda_{\mathcal{T}}$, quasi-loop-connected (`QLC`, l. 154), direct product, polymorphism, and $\mathrm{QCSP}(\mathcal{T})$ (ll. 156–158) match `TARGET.md` and `PROOF.md` §1 exactly.
   - Equivalence of `QLC` (for $D \neq \varnothing$) with $\bigcap_{z \in T} A(z) \neq \varnothing$ (via loop-lingering for exact length-$\lambda$ walks) is 100% faithful.
2. **Zhuk `arXiv:2404.03844` (`ProofMain.tex`, `MainResults.tex`, `PSpaceHardness.tex`):**
   - Independently verified the exact definition of **Mighty tuple III** (`ProofMain.tex` ll. 423–442; `PSpaceHardness.tex` ll. 848–921), `LEMMightyTupleTwoImplies` (`ProofMain.tex` ll. 482–485, `PSpaceHardness.tex` ll. 1543–1583), `CLAIMAddKappa` (`PSpaceHardness.tex` ll. 950–969, accepting any $m \ge 1$, here $m = 2$), `THMMightyTupleIPSpaceHardness` (`ProofMain.tex` ll. 383–386, `PSpaceHardness.tex` ll. 664–805), and logspace q-definition reduction (`MainResults.tex` ll. 288–291).
   - Confirmed the Mighty Tuple III $\implies$ Mighty Tuple I $\implies$ $\mathsf{PSPACE}$-hardness chain is **completely unconditional** (does not invoke `THMNonIdempotantClassification`'s $\mathsf{PSPACE} \neq \Pi_2^P$ converse assumption).
   - Confirmed Börner–Bulatov–Chen–Jeavons–Krokhin (2009) Galois correspondence for $\mathrm{sPol}(\mathcal{T})$ and q-definability over $(\mathcal{T}, =)$.

---

## 2. Pass 2 Verification of All Repairs & Lemmas 1–6 (`PROOF.md`)

1. **Lemma 1 (`PROOF.md` ll. 48–94):** Independently checked every step ($C_6$ bijection $\phi$, sign-flip identity $\phi(v, -\epsilon) \equiv 1 - \phi(v, \epsilon) \pmod 6$, closed walk $c_0, \dots, c_{2L+2}$, discrete homotopy invariance via mod-6 pair sums, alternating edge chain for odd/even $m$, and mod-12 boundary evaluations). **100% sound.**
2. **Lemma 2 (`PROOF.md` ll. 98–130) — Pass-1 Blocking Gap REPAIRED & SOUND:**
   - $k = 1$ explicitly handled on l. 104 before forming $\mathcal{T} \times \mathcal{T}^{k-1}$.
   - Claim 2a (Tree Parallelogram Impossibility, ll. 112–118) independently verified across Case 1 (unlooped $m$ and looped $m$, including $\mathcal{T}_m = \mathcal{T}_{c_{00}}$) and Case 2 ($m \in \mathcal{T}_{c_{10}}$).
   - Proof of $\mathrm{im}(\bar{f}) = \{A, B\}$ (ll. 122–127) cleanly repaired via Steps (1)–(3): moves outside $\{j_1\}$ from $(\mathbf{u}, \mathbf{u}')$ to establish $\{\bar{f}(\mathbf{z}|_{j_1 \leftarrow x_0}), \bar{f}(\mathbf{z}|_{j_1 \leftarrow x_1})\} = \{A, B\}$, moves $j_1 \leftarrow x_0$ on $(\mathbf{v}, \mathbf{v}')$ and then outside $\{j_2\}$ (including $j_1 \leftarrow z_{j_1}$) to establish $\{\bar{f}(\mathbf{z}|_{j_2 \leftarrow y_0}), \bar{f}(\mathbf{z}|_{j_2 \leftarrow y_1})\} = \{A, B\}$, and for $z_{j_1} \notin \{x_0, x_1\}, z_{j_2} \notin \{y_0, y_1\}$ applies Claim 2a to $\{x^*, z_{j_1}\} \times \{y_0, z_{j_2}\}$ to force $\bar{f}(\mathbf{z}) \in \{A, B\}$.
   - Explicit telescoping formula (l. 129) $c_0 := F(1,\dots,1)$, $\phi_j(x) := F(1,\dots,1,x,1,\dots,1) \oplus c_0$ gives the exact affine representation via Lemma 1.
3. **Lemma 3 (`PROOF.md` ll. 133–155) — Pass-1 Subscript Error REPAIRED & SOUND:**
   - Verified shortest-path uniqueness, $N_{\mathcal{T}}(q_0) \cap N_{\mathcal{T}}(q_1) = \{q_0\}$, $N_{\mathcal{T}}(q_d) \cap N_{\mathcal{T}}(q_{d-1}) = \{q_d\}$, induction $t = 0 \to b$, and corrected alternating-walk endpoints on ll. 150–151: $(u_d, v_{t - 1 + (d \bmod 2)})$ for the first walk and $(u_d, v_{t - (d \bmod 2)})$ for the second walk (checked for both even and odd $d$).
4. **Lemma 4 (`PROOF.md` ll. 158–175):** Verified $(\ddagger)$, $A(z) \cap \{A, B\} \neq \varnothing$ for all $z \in T$, existence of $z_A, z_B$ from non-QLC, and $0 \equiv 1 \pmod 2$ contradiction. **100% sound.**
5. **Lemma 5 (`PROOF.md` ll. 180–192):** Verified tree contraction $\widehat{\mathcal{T}}$, subtree Helly property, ball convexity for $m = c_{i_0}$, and closest-$\mathcal{T}_{i_0}$ triangle inequality for $m \in T \setminus D$. **100% sound.**
6. **Lemma 6 (`PROOF.md` ll. 195–201) — Pass-1 Polish REPAIRED & SOUND:**
   - Added $E \neq \varnothing$ hypothesis (verified for all non-QLC trees in l. 205), checked Reingold logspace connected components, universal-to-earlier falsification branch, representative substitution branch, and degenerate equality-only sentence output $\exists u \exists v\, E(u, v)$.
7. **Main Theorem & Corollary 2 (`PROOF.md` ll. 204–258) — Pass-1 Polish REPAIRED & SOUND:**
   - Verified pp-definitions of $\mathrm{walk}_\lambda, \sigma, B, C$, $\mathrm{sPol}$-closure of $Q_*$, $\varnothing \neq Q_0 \subseteq Q_*$ and $Q(\mathbf{z}, x_1, x_2, y_1, y_2) \equiv Q_*(x_1, x_2, y_1, y_2) \land \bigwedge_{i=1}^n (z_i = z_i)$ (l. 237), exact proof of $Q_*^{\forall} = D \times D$ and $Q_*^{\forall\forall} = \sigma$, all 5 Mighty Tuple III axioms, Zhuk's unconditional $\mathsf{PSPACE}$-hardness, Lemma 6 equality elimination, and Corollary 2 via Martin's Theorem 2.

---

## 3. Verification Script Audit (`verify.py`)

- **Execution:** `.venv/bin/python targets/martin-1103.6212-qcsp-trees-pspace/verify.py` exited `0` and printed `PASS`.
- **Zero-float AST check:** `0` float literals, `0` `ast.Div` (`/`), `0` `float(...)` calls (`AST_ZERO_FLOAT_OK`).
- **Docstring alignment:** Module docstring (ll. 13–34) now accurately matches the executed checks (including all 160 non-QLC trees on $n \le 6$, 7 larger trees up to $n = 12$, 8 ternary checks, 167 Tree-Helly checks, Mighty Tuple III checks on `P101`, `K13`, `P01101` with full binary $\mathrm{sPol}_2$-closure on `P101` and `K13`, and 10 Lemma 6 truth-table checks).

---

## 4. Verdict

**PASS**

Primary-source fidelity (`arXiv:1103.6212v1` and Zhuk `arXiv:2404.03844`), all six lemmas, the Mighty Tuple III construction, the Main Theorem / Corollary 2, and the zero-float verification script (`verify.py`) are completely verified and sound. Cleared for Gate 3 novelty check (`@watch-a`) and coordinator Gate 5 verification (`@coordinator`).
