# Adversarial Pro Gate 3 Audit (`audit-2`) — `targets/thomas-2009-circumscription-affine/`

- **Auditor:** `audit-2` (`Gemini Pro Next` / independent blind Pro Gate 3)
- **Target:** `targets/thomas-2009-circumscription-affine/` (Michael Thomas, *"The Complexity of Circumscriptive Inference in Post's Lattice"*, *LPNMR 2009* LNCS **5753**:290–302, `DOI:10.1007/978-3-642-04238-6_25` / *Theory of Computing Systems* **50**(3):401–419 (2012), `DOI:10.1007/s00224-010-9311-6`; quoted verbatim in `arXiv:1009.1990v1` `nml_survey.tex` `L933–939`, `arXiv:1006.4923v1` `abduction.tex` `L1613`, and reaffirmed open in `arXiv:2603.05055v1` `main.tex` `L2316–2320`)
- **Verdict:** **PASS (Pass 2 — both Pass-1 blocking defects B1–B2 and minor nits cleanly repaired and re-verified)**

---

## Pass-2 Re-Audit (`2026-12-01`) — **PASS**

Re-read patched `PROOF.md` (`62` lines) and `verify.py` (`576` lines) verbatim and directly re-executed both verifiers and AST audits:

1. **B1 Closed (`PROOF.md` `L7` & `verify.py` Suites 1, 3):** `PROOF.md` `L7` now accurately enumerates all five affine clones in $[\mathrm{L}_2, \mathrm{L}]$: `\{\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_1, \mathrm{L}_3, \mathrm{L}\}`. `verify.py` adds `L1 = {xnor2}` (`L57–58`, `L86–89`, `L468–469`) and mechanically tests all 5 clones across `750` formula trees (Suite 1) and `5,000` stress instances with verified $(P, Z)$-minimal witnesses (Suite 3).
2. **B2 Closed (`PROOF.md` `L62`; nits `L3`, `L53`):** `PROOF.md` `L62` now states the self-consistent deterministic polynomial-time bound $O((|\Gamma| + |\varphi|) n + s n^2 + n^5)$ (accounting for bottom-up syntax-tree translation $O((|\Gamma| + |\varphi|) n)$ — or $O(|\Gamma| + |\varphi| + s n)$ via top-down parity accumulation — and $(r+1) \cdot k \cdot O(m k^2 + m^2) = O(n^5)$). Editorial nits at `L3` and `L53` also tidied.
3. **Direct Re-Execution & AST Audit:**
   - `.venv/bin/python -u targets/thomas-2009-circumscription-affine/verify.py`: `EXIT=0`, `PASS` (Suites 0–3, `750` 5-clone trees, `900` exhaustive all-partitions, `5,000` 5-clone stress tests with verified witnesses), AST `ISSUES: []`.
   - `.venv/bin/python -u targets/thomas-2009-circumscription-affine/notes/indep_check_check-1.py`: `EXIT=0`, `ALL CHECKS PASSED`, AST `ISSUES: []`.

**Final Gate 3 Verdict:** **PASS** — cleared for publication.

---

## Pass-1 Audit Record (Historical)

---

## 1. Blocking Defects Requiring Surgical Fix Before Publication

1. **Defect B1 (`PROOF.md` `L7`; reflected in `verify.py` `L8, L46, L487, L533`) — False Enumeration of Post's Lattice Interval $[\mathrm{L}_2, \mathrm{L}]$ (Missing Clone $\mathrm{L}_1$):**
   - `PROOF.md` `L7` states: *"Let $B$ be a finite set of Boolean functions satisfying $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ in Post's lattice (that is, $[B] \in \{\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_3, \mathrm{L}\}$)."*
   - **Why false:** In Post's lattice — verified verbatim in both `tools/.arxiv_cache/eprint/1009.1990/nml_survey.tex` (`L227–231`) and `tools/.arxiv_cache/eprint/1006.4923/abduction.tex` (`L351–359`) — the interval $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ contains **five** clones, not four:
     $$\{\mathrm{L}_2,\; \mathrm{L}_0,\; \mathrm{L}_1,\; \mathrm{L}_3,\; \mathrm{L}\},$$
     where $\mathrm{L}_1 := \mathrm{L} \cap \mathrm{R}_1 = [\{x \leftrightarrow y\}] = [\{x \oplus y \oplus 1\}]$ satisfies $(x \oplus y \oplus 1) \oplus z \oplus 1 = x \oplus y \oplus z \in \mathrm{L}_1$, hence $\mathrm{L}_2 \subsetneq \mathrm{L}_1 \subsetneq \mathrm{L}$.
   - Note that the Section 3 algorithm and proof (`L23–62`) hold verbatim for **every** finite basis $B \subseteq \mathrm{L}$, including $[B] = \mathrm{L}_1$; only the parenthetical enumeration on `L7` is factually wrong (and `verify.py` omits `L1` from its clone-tree Suites 1 and 3).
   - **Surgical fix:** Update `PROOF.md` `L7` to `[B] \in \{\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_1, \mathrm{L}_3, \mathrm{L}\}` and add `L1 = {xnor2}` to `verify.py` Suites 1 and 3 so all five affine clones in $[\mathrm{L}_2, \mathrm{L}]$ are mechanically verified.

2. **Defect B2 (`PROOF.md` `L62`) — Self-Contradictory Arithmetic in Step 5 Runtime Bound:**
   - `PROOF.md` `L62` writes: *"Converting $\Gamma \cup \{\varphi\}$ into $(A, b, c, d)$ takes $O(|\Gamma| + |\varphi|)$ time. Computing $V'$, $K_P$, $W$, $W'$, and $T$ by Gaussian elimination over $\mathbb{F}_2$ takes $O((s + n) n^2)$ time. There are $r + 1 \le m + 1$ pairs $(M(A_0), M(B_j))$, each on ground set size $m \le n$ with rank $k \le m$, and Edmonds' unweighted matroid intersection algorithm finds a maximum common independent set of two $\mathbb{F}_2$-linear matroids using at most $k$ augmentations, each taking $O(m k^2 + m^2)$ bit operations over $\mathbb{F}_2$. Thus the entire algorithm decides $\Gamma \models_{(P,Z)} \varphi$ in deterministic polynomial time $O(s n^2 + n^4)$."*
   - **Why defective:**
     1. Multiplying the paper's own stated factors gives $(r + 1) \cdot k \cdot O(m k^2 + m^2) = O(n) \cdot O(n) \cdot O(n^3) = O(n^5)$, **not** $O(n^4)$.
     2. The final bound omits the formula-size term $|\Gamma| + |\varphi|$ (which can exceed $s n^2$ when formulas have repeated variables), and bottom-up evaluation of $\mathbb{F}_2^V \times \mathbb{F}_2$ vectors at every syntax-tree node (`L24`) takes $O((|\Gamma| + |\varphi|) n)$ time (whereas $O(|\Gamma| + |\varphi| + s n)$ is achieved via top-down DFS parity accumulation over active children $j \in I_g$).
   - **Surgical fix:** State the exact, self-consistent deterministic polynomial-time bound $O((|\Gamma| + |\varphi|) n + s n^2 + n^5)$ (or $O(|\Gamma| + |\varphi| + s n^2 + n^5)$ if noting top-down DFS parity accumulation over active inputs $j \in I_g$).

*(Minor non-blocking editorial nits to tidy in the same pass: `PROOF.md` `L3` still says "awaiting Gate 2–3 verification"; `PROOF.md` `L53` could parenthetically clarify "common basis (equivalently, common independent set of size $k$)" matching `L59` for the $\mathrm{rank}(B_0) = k - 1$ case.)*

---

## 2. Verified Components (Zero Mathematical Flaws in Core Proof)

- **Primary-Source Fidelity (`nml_survey.tex` `L227–231, L778–939`; `abduction.tex` `L351–359, L1613`; `2603.05055/main.tex` `L2316–2320`):** Verified verbatim definitions of $\le_{(P,Z)}$, circumscriptive inference $\Gamma \models_{(P,Z)} \varphi$, the $\oplus\mathrm{L}$-hard / $\mathrm{coNP}$ gap for arbitrary $B$-formula queries under $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$, and explicit confirmation that `DBLP:journals/mst/Thomas12` remained open as of March 2026.
- **Step 1 & Lemma 1 (`PROOF.md` `L23–35`):** Exact affine translation $\sigma \models \Gamma \iff Ax = b$, $\sigma \models \varphi \iff c^T x = d$ (including $\Gamma = \emptyset$, unsat $\Gamma$, $V = \emptyset$). Lemma 1's equivalence ($x \in \mathrm{Sol}(Ax = b)$ is $(P, Z)$-minimal iff $\forall w \in W \setminus \{0\},\; \mathrm{supp}(w) \not\subseteq \mathrm{supp}(\pi_P(x))$ iff $P \setminus \mathrm{supp}(\pi_P(x))$ contains a column basis $I$ of $G_W$) is completely rigorous, including $k = 0$ and $m = 0$.
- **Step 3 (`L37–43`):** All five branches verified: $V' = \emptyset$, $m = |P| = 0$, $K_P \not\subseteq \ker(c)$ (using Lemma 1's crucial invariance of $(P, Z)$-minimality under $K_P$-shifts that preserve $\pi_P(x)$ even while altering $\pi_Q(x)$), $K_P \subseteq \ker(c) \implies \pi_P(V') = u_0 + L'$, and $W \subseteq L'$ (minimal Hamming weight in $u_0 + W$).
- **Step 4 & Lemma 2 (`L45–59`):** Verified completely across all regimes including $k = 1$ ($W' = \{0\}$, empty $0 \times m$ matrix $G_{W'}$), $r = 0$ ($T = \{0\}$, only $B_0$), and $\mathrm{rank}(B_0) = k - 1$ ($w_0 \oplus u_0 \in W'$, where both $\det(B_0[:, I]) = 1$ and common basis / size-$k$ common independent set of $(M(A_0), M(B_0))$ are simultaneously vacuous). The unique normal functional $n_I \in (\mathbb{F}_2^I)^*$ with $\ker(n_I) = H_I = W'|_I$ and $n_I(w_0|_I) = 1$, together with $\det_{\mathbb{F}_2}(B_0[:, I]) = 1 \oplus n_I(u_0|_I)$, yields an exact iff equivalence between $u_0|_I \in H_I + T|_I$ and $\exists j \in \{0, \dots, r\},\; \det(A_0[:, I]) = \det(B_j[:, I]) = 1$.
- **Direct Execution & AST Audits (2026-11-30):**
  - `.venv/bin/python -u targets/thomas-2009-circumscription-affine/verify.py`: `EXIT=0`, `PASS` (Suites 0–3: 600 trees, 900 exhaustive all-partitions, 5,000 stress instances with verified witnesses); AST `ISSUES: []`.
  - `.venv/bin/python -u targets/thomas-2009-circumscription-affine/notes/indep_check_check-1.py`: `EXIT=0`, `ALL CHECKS PASSED` (edge cases, 950 brute-force cross-checks, 357 Lemma 2 subspace checks); AST `ISSUES: []`.
- **Novelty Check:** Independent `search_web` sweep plus `notes/watch-1-prior-art.md` and `notes/novelty-gate2-watch-6.md` confirm the problem remained genuinely open through November 2026.

---

## 3. Required Actions for Pass 2

1. Fix **B1** (`PROOF.md` `L7` & `verify.py` Suites 1, 3): include $\mathrm{L}_1$ in the clone enumeration `\{\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_1, \mathrm{L}_3, \mathrm{L}\}` and add `L1 = {xnor2}` to `verify.py` (re-running `verify.py` with AST clean).
2. Fix **B2** (`PROOF.md` `L62`): replace `$O(s n^2 + n^4)$` with the exact consistent bound `$O((|\Gamma| + |\varphi|) n + s n^2 + n^5)$` (or `$O(|\Gamma| + |\varphi| + s n^2 + n^5)$` noting DFS parity accumulation).
