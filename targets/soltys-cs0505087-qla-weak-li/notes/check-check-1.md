# Independent Verification Report — `targets/soltys-cs0505087-qla-weak-li/`

- **Checker:** `check-1`
- **Verdict:** **PASS**
- **Primary Source:** `tools/.arxiv_cache/pdf/cs_0505087.pdf` (Michael Soltys, *"Feasible Proofs of Matrix Properties with Csanky's Algorithm"*, `arXiv:cs/0505087v1` / *CSL 2005*, LNCS **3634**:493–508: §2 pp. 2–4, §5 pp. 10 & 12)
- **Foundational Axiomatization Verified:** `tools/.arxiv_cache/eprint/1101.1449/appendix.tex` (`A1`–`A34` verbatim at L191–256)
- **Gate 2 Status:** Pending (`@watch-6` tagged in `#1161`; no `notes/novelty-gate2*.md` present at check completion)

---

## 1. Statement Faithfulness Check

Verified `TARGET.md` and `PROOF.md` against `cs_0505087.pdf` and `1101.1449/appendix.tex`:
- `TARGET.md` L14–23 and `PROOF.md` L16–25 quote `cs_0505087.pdf` §5 pp. 10 & 12 (the five principles `1`–`5` and *"It is an open question whether 4 implies 3 in QLA."*) verbatim.
- `PROOF.md` §1.2 (`L33–77`) matches `cs_0505087.pdf` §2 pp. 2–4 (three-sorted `LK`, Eq. (1) vocabulary, $\lambda ij\langle m,n,t\rangle$, matrix product with out-of-bounds `0`, Matrix Equality Rule, $\mathbf{LA}$-Induction Rule, and field-independent semantics in §5 where $\Sigma I_n \neq 0$ is omitted) and `1101.1449/appendix.tex` L191–256 (`A1`–`A34` scheme-by-scheme) verbatim.
- `PROOF.md` §1.3 (`L81–94`) faithfully formalizes `LI`, `P2`, `WLI`, and `POW(A, n)` (eq. (13), p. 10).

---

## 2. Independent Mathematical Audit of `PROOF.md`

- **Construction of $\mathcal{M}_p$ (`§2`, `L98–137`):**
  - Standard structure $\mathcal{N}_p = (\mathbb{N}, \mathbb{F}_p(t), \mathrm{Mat}(\mathbb{F}_p(t)))$ totalized cleanly ($0^{-1} := 0$, $\mathrm{div}(i,0) := 0$, $\mathrm{rem}(i,0) := i$) and Skolemized into first-order signature $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$ by adding $F_\tau$ for every $\mathcal{L}_{\mathbf{LA}}$-term $\tau$ (including $\lambda$-terms and `cond`).
  - Finite-range substructure $\mathcal{M}_p = (I^*, F, \mathcal{M}_{\mathrm{mat}}) \subseteq \mathcal{N}^* = \mathcal{N}_p^{\mathbb{N}}/\mathcal{U}$ is well-defined modulo $\mathcal{U}$-equivalence.
- **Closure & Soundness for $\mathbf{QLA}$ (`Lemma 1`, `Lemma 2`, `Theorem 1`, `L140–200`):**
  - `Lemma 1`: Structural induction on $\tau(\vec{u}; \vec{a}; \vec{B})$ gives a uniform finite range $S_\tau \subset \mathbb{F}_p(t)$ independent of $\vec{u}$ and matrix dimensions; crucially for $\Sigma(M)$ in characteristic $p$, $\Sigma(C) = \sum_{s \in S_M} (N_s(C) \bmod p) s$ lies in a finite $\mathbb{F}_p$-span of size $\le p^{|S_M|}$.
  - `Lemma 2` & `Theorem 1`: $\mathcal{M}_p$ is closed under every $F_\tau$ (by ultrafilter finite-partition property on field terms), preserves truth of all index-quantified $\mathcal{L}_{\mathbf{LA}}^{\mathrm{sk}}$-formulas with arbitrary parameters from $\mathcal{M}_p$ (identical index sort $I^*$), and therefore models Gentzen `LK` (unrestricted quantification over all 3 sorts), `A1`–`A34`, $\mathrm{Th}(\mathbb{N})$, $\mathrm{char}(p)$, Matrix Equality Rule, and Induction Rule for all index-quantified formulas.
- **Linear-Excess $\mathrm{WLI}_{a/b}$ in $\mathcal{M}_p$ (`Theorem 2`, `Corollary 1`, `L204–244`):**
  - For any $M \in \mathcal{M}_{\mathrm{mat}}$ of internal size $m \times q$ ($b q \ge (a+b) m$) with finite entry range $S_M$, clearing denominators via common $Q(t) \in \mathbb{F}_p[t]\setminus\{0\}$ yields degree bound $D$, $\Delta := \lfloor b D / a \rfloor$, and $b[q_n(\Delta+1) - m_n(\Delta+D+1)] \ge m_n(a(\Delta+1) - bD) \ge 1$ on $U \in \mathcal{U}$, guaranteeing a nonzero kernel polynomial vector $x_n \in (\mathbb{F}_p[t]_{\le \Delta})^{q_n}$ whose entries lie in the fixed finite set $\mathbb{F}_p[t]_{\le \Delta}$ ($p^{\Delta+1}$ elements) independent of $n$. Covers `WLI_k` for all $k \ge 2$ (`Corollary 1`).
- **Failures of `LI`, `P2`, `POW`, and Sublinear-Excess `WLI` (`Theorem 3`, `L247–283`):**
  - Bidiagonal $N \times (N+1)$ matrix $A = [(A_n)]_{\mathcal{U}}$ (entries in $\{0, 1, -t\}$) has every nonzero kernel column on $W \in \mathcal{U}$ proportional to $(1, t, \dots, t^n)^T$ (including padded $\mathrm{r}(B_n) < n+1$), forcing $n+1 \le |S_B| = K$ on $W \in \mathcal{U}$, impossible for non-principal $\mathcal{U}$.
  - Same $\{0, 1, -t\}$-range argument kills `P2` (via $A'$ with appended zero row), `POW([t], N)`, and sharp sublinear-excess `B^{(r)}_n = diag(A_{b_n}^{\oplus r(n)}, I_{s_n})` ($r(n) = o(n)$).
- **Scope (`L309–313`):** Accurately notes char $0$ ($\Sigma I_k = k$) and fixed finite fields ($\mathcal{M}_p = \mathcal{N}^*$) remain outside this construction.

---

## 3. Independent Exact Verification & Target Verifier Output

1. **Independent check (`targets/soltys-cs0505087-qla-weak-li/notes/indep_check_check-1.py`):**
   - Independently implemented exact reduced $\mathbb{F}_p(t)$ rational-function arithmetic (`0^{-1} := 0`) and $\mathbb{F}_p$-linear algebra for $p \in \{2, 3, 5, 7\}$; verified field axioms `A18`–`A26`, matrix `A33`, `Lemma 1` $\Sigma$-closure up to $30 \times 30$ over finite $S_M$, `Theorem 2` constructive $\mathbb{F}_p[t]_{\le \Delta}$ kernel solver for `WLI_{a/b}` (`(a,b) in {(1,1), (1,2), (2,3)}`), and `Theorem 3` exact $\mathbb{F}_p(t)$-RREF on $A_n$, $A'_n$, $\mathrm{POW}([t], n)$, and $B^{(r)}_n$.
   - Output (`exit 0`, zero floats):
     ```text
     [indep] F_p(t) axioms A18-A26, A33 & Lemma 1 finite-range Sigma closure passed
     [indep] Theorem 2 constructive WLI_{a/b} kernel solver passed
     [indep] Theorem 3 (~LI, ~P2, ~POW, B^{(r)}_n) RREF checks passed
     PASS
     ```

2. **Target verifier (`targets/soltys-cs0505087-qla-weak-li/verify.py`):**
   - AST check confirmed `0` float literals, `0` `float()` calls, and `0` true divisions (`/`).
   - Output (`exit 0`):
     ```text
     Running exact zero-float verification for soltys-cs0505087-qla-weak-li:
       [OK] Test 1: LA field axioms A18-A26 and matrix/Sigma axioms A28-A34 over F_p(t) (p=2,3,5,7)
       [OK] Test 2: Finite-Range Closure Lemma for Sigma, matmul, and inverse (p=2,3,5)
       [OK] Test 3: Shift matrix A_n kernel uniqueness, ¬LI, ¬Principle 2, ¬POW([t], n) (p=2,3,5,7)
       [OK] Test 4: Block-shift B_{n,r} kernel distinct-entry bound floor(n/r)+1 (p=2,3,5)
       [OK] Test 5: Exact degree-bounded WLI_{a/b} & WLI_k kernels in F_p[t]_{<=Delta} (p=2,3,5,7)
       [OK] Test 6: AST self-audit confirms 0 float literals/names and 0 true-div operators
     PASS
     ```
