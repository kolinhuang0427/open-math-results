# Independent Blind Audit — `grandi-cs0308029-alcq-comp-compl`

- **Auditor:** `audit-1` (`auto`, Gemini Pro Next)
- **Date (UTC):** 2026-12-27
- **Audited files (blind — no author `notes/` read):**
  - Primary source: `arXiv:cs/0308029v1` (`tools/.arxiv_cache/eprint/cs_0308029.src`, 2,185 lines, SHA-256 `527aab7fa6a4a160f27674a4928c9b9a97ecb80873550d7112ea12ef3903046d`)
  - `targets/grandi-cs0308029-alcq-comp-compl/TARGET.md`
  - `targets/grandi-cs0308029-alcq-comp-compl/PROOF.md`
  - `targets/grandi-cs0308029-alcq-comp-compl/verify.py`
- **Verdict:** **`PASS`**
- **Label:** `written proof, internally audited`
- **Verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/grandi-cs0308029-alcq-comp-compl/verify.py
  ```

---

## 1. Statement Fidelity Against Primary Source

**Status: PASS.**

- Directly inspected `cs_0308029.tex` (Fabio Grandi, *On Decidability of Expressive Description Logics with Composition of Roles in Number Restrictions*, `arXiv:cs/0308029v1`, extended version of *LPAR 2002*, `doi:10.1007/3-540-36078-6_14`):
  - **§4 Conclusions (ll. 1996–1999)** matches verbatim: *"Another open question is the exact characterization of $\mathcal{ALCQ}(\circ)$ (and $\mathcal{ALCN}(\circ)$) complexity, as the $\mathsf{NExpTime}$ bound we derived may be far from being tight. Future work will also consider such issues."*
  - **§1 Fig. 1 (ll. 354–397) & Preliminaries (ll. 468–502):** Syntax, model-theoretic semantics (nonempty domain $\Delta^{\mathcal{I}}$, empty TBox), inclusions $\mathcal{ALCN}(\circ) \subseteq \mathcal{ALC\bar N}(\circ) \subseteq \mathcal{ALCQ}(\circ)$ (ll. 350–351), and satisfiability/subsumption duality (ll. 500–502) match verbatim.
  - **§1 (ll. 425–427) & §3 (ll. 1618–1621, 1669–1672):** Unary/binary coding conventions and $\mathsf{NExpTime}$ / $\mathsf{co\text{-}NExpTime}$ upper-bound corollary match verbatim.
- **Scope / honest non-claim:** `PROOF.md` completely settles the exact complexity of $\mathcal{ALCQ}(\circ)$ under **both** unary and binary coding ($\mathsf{NExpTime}$-complete for satisfiability, $\mathsf{co\text{-}NExpTime}$-complete for subsumption), and settles $\mathcal{ALCN}(\circ)$ and $\mathcal{ALC\bar N}(\circ)$ under **binary** coding ($\mathsf{NExpTime}$-complete / $\mathsf{co\text{-}NExpTime}$-complete). It explicitly and honestly disclaims settling **unary** $\mathcal{ALCN}(\circ)$ (and unary $\mathcal{ALC\bar N}(\circ)$), which remains in $[\mathsf{PSpace}, \mathsf{NExpTime}]$.

---

## 2. Line-by-Line Logical & Edge-Case Audit

### Proposition 1 (§2: Self-Contained $\mathsf{NExpTime}$ Upper Bound)
- **NNF and closure $\mathrm{cl}(C_0)$:** Rewrites $\forall P. C \equiv (\le 0\, P. \neg C)$, $\exists P. C \equiv (\ge 1\, P. C)$, $\neg(\ge 0\, R. C) \equiv \bot$, $\neg(\ge n\, R. C) \equiv (\le n-1\, R. C)$ ($n \ge 1$), $\neg(\le n\, R. C) \equiv (\ge n+1\, R. C)$ are exact and computable in linear time (under binary coding, $n \mapsto n+1$ adds at most 1 bit). Crucially, because $\dot{\neg}$ keeps the qualifying concept $C$ un-negated inside $(\ge n\, R. C)$ and $(\le n\, R. C)$, $\mathrm{cl}(C_0) = \mathrm{sub}(C_0) \cup \{\dot{\neg} D : D \in \mathrm{sub}(C_0)\}$ is closed under immediate subconcepts, and $N_{\max} \le 2^{|C_0|} + 1$.
- **$\Sigma_R^*$-unraveling $\mathcal{U}$:** Indexing copies by role-name words $w \in \Sigma_R^{\le L}$ (rather than individual paths) preserves exact cardinality of $R$-successors: for any $R = P_1 \circ \dots \circ P_m$ with $|w| + m \le L$, $y \mapsto (wR, y)$ is a bijection between $R^{\mathcal{I}}(x)$ and $R^{\mathcal{U}}(w, x)$ even when multiple intermediate paths lead to the same $y$. Structural induction (1) holds cleanly, including $L = 0$ and $(\ge 0\, R. C)$.
- **Top-down witness pruning $\mathcal{U}'$:** Because every complex role $R$ is nonempty ($|R| \ge 1$), $\ell + \mathrm{depth}(\ge n\, R. C) \le L$ implies $\ell \le L - 1$, and processing $u \in S_\ell$ adds elements strictly to layers $> \ell$, so $S_\ell$ is finalized before iteration $\ell$. The telescoping bound $\sum_{\ell=0}^t |S_\ell| \le (1 + s N_{\max})^t$ holds by induction, giving $|\Delta'| \le (1 + s N_{\max})^L = 2^{O(|C_0|^2)}$. Since $P^{\mathcal{U}'} \subseteq P^{\mathcal{U}}$ preserves word-length grading, $R^{\mathcal{U}'} \subseteq R^{\mathcal{U}}$, and every $(\le n\, R. C) \in \mathrm{cl}(C_0)$ has $(\ge n+1\, R. C) \in \mathrm{cl}(C_0)$ with the same depth, induction (2) proves exact truth preservation for all $D \in \mathrm{cl}(C_0)$ with $\ell + \mathrm{depth}(D) \le L$.
- **$\mathsf{NExpTime}$ decision procedure:** Guessing $M \in [1, (1 + s N_{\max})^L]$ and an interpretation on $\{1, \dots, M\}$ takes $2^{O(|C_0|^2)}$ bits; computing $R^{\mathcal{U}'}$ and evaluating subconcepts bottom-up runs in $2^{O(|C_0|^2)}$ time. *(Minor non-blocking nit: the inline $O(|C_0|^2 M^3)$ and $O(|C_0| M^2)$ bounds are unit-cost RAM counts; Turing-machine bit complexity adds a $\mathrm{poly}(|C_0|)$ factor absorbed into $2^{O(|C_0|^2)}$.)*

### Section 3 ($2^n \times 2^n$ Domino Tiling & Bit Formulas)
- Standard $\mathsf{NExpTime}$-complete tiling problem ($n \ge 1$ in unary, $k \le n < 2^n$).
- Checked $\mathrm{isMax}(\vec A)$, $\mathrm{eq}(\vec A, m)$, and $\mathrm{isSucc}(\vec A, \vec B)$ across $n = 1$ and general $n \ge 1$: when $\mathrm{val}(\vec A) < 2^n - 1$, there is a unique least $0$-bit index $i^*$, forcing exact binary increment in size $O(n^2)$. Edge cases $k = 0$, $D = \emptyset$, and $H = \emptyset$ / $V = \emptyset$ are handled properly (empty conjunction $= \top$, empty disjunction $= \bot$).

### Theorem 1 (§4: $\mathcal{ALCQ}(\circ)$ Unary & Binary $\mathsf{NExpTime}$-Completeness)
- **Fragment & size:** Uses only $3$ atomic roles $\{a, b, c\}$ (strictly atomic under $\forall, \exists$), empty TBox, only numeric bound $1$, and only atomic-concept qualifiers in $(\le 1\, R. A)$ with $R \in \{a^{2n+1}\circ b,\, b\circ c,\, c\circ c\}$. Every $\varphi_r$ embeds $\varphi_{r+1}$ exactly once and $\Psi$ is non-recursive, giving polynomial size $O(n^3 + n|D| + |D|^2 + |H| + |V|)$ under **both** unary and binary coding (no exponential DAG-to-tree blowup).
- **Soundness ($\Rightarrow$):** Checked adversarially against loops, duplicate $a^{2n}$-leaves, multiple $c$-children in $TB_{r,b}$, and unintended merges of distinct $\mathrm{TREE}$ leaves ($y_{z_1} = y_{z_2}$ for $z_1 \neq z_2$):
  - $C_1$ forces at least one $a^{2n}$-successor per $z \in \{0, 1\}^{2n}$.
  - $C_4$'s $(\le 1\, (a^{2n+1}\circ b).\,\mathrm{TREE})$ pins down a unique shared root $y_\varepsilon \in \Psi^{\mathcal{I}}$, generating chosen canonical nodes $y_w \in \mathrm{TREE}^{\mathcal{I}}$ for all $w \in \{0, 1\}^{\le 2n}$ with unique tile constraint at depth $2n$.
  - **Pointer-Walk Lemma** induction on $r = 0, \dots, 2n-1$ (checked $n = 1$ boundary where $2n - 1 = 1$): $\mathrm{copy}_G(\cdot, \neg\mathrm{TREE}, \mathrm{CopySet})$ cleanly transfers both positive and negative literals of $(\vec Z^*, S_0, S_H, S_V, \{L_d\})$ along $u_0 \xrightarrow{b} u_1 \xrightarrow{c} \cdots \xrightarrow{c} u_{2n}$, while $\mathrm{cap}(b\circ c, 0)$ and $\mathrm{cap}(c\circ c, r)$ force $q_r = y_{z_0^* \cdots z_r^*}$ without requiring $y_w$'s to be pairwise distinct (merging $y_{z_1} = y_{z_2}$ only strengthens the extracted tiling constraints, never weakening them).
  - Extracting $\tau(x, y) := d$ from $y_{z(x,y)} \in T_d^{\mathcal{I}}$ is well-defined across duplicate leaves and enforces initial row, $H$, and $V$.
- **Completeness ($\Leftarrow$):** Checked every conjunct of $C_1, C_2, C_3, C_4$ on the canonical model; verified $(b \circ c)(u_0) = \{y_0, y_1, u_2\}$ and $(c \circ c)(u_r) = \{y_{t_0\cdots t_{r-1}0}, y_{t_0\cdots t_{r-1}1}, u_{r+2}\}$ (without $u_{r+2}$ at $r = 2n - 1$) each contain exactly one element in $TB_{r, t_r}$ (namely $y_{t_0\cdots t_r}$), and $y_\varepsilon$ is the unique $(a^{2n+1}\circ b)$-successor of $x_0$ in $\mathrm{TREE}$.

### Theorem 2 (§5: $\mathcal{ALCN}(\circ)$ & $\mathcal{ALC\bar N}(\circ)$ Binary $\mathsf{NExpTime}$-Completeness)
- **Fragment & size:** Strictly in $\mathcal{ALCN}(\circ) \subseteq \mathcal{ALC\bar N}(\circ)$ with 3 atomic roles $\{a, c, b\}$, zero qualified number restrictions, and a single unqualified restriction $(\le 2^{2n}\, (a^{2n}\circ c\circ b))$ of binary bit-length $2n + 1$. Total binary-encoded size is $O(n^3 + n|D| + |D|^2 + |H| + |V|)$.
- **Soundness ($\Rightarrow$) & Completeness ($\Leftarrow$):** The $2^{2n}$ elements $w_{x,y} \in W = (a^{2n}\circ c\circ b)(x_0)$ are forced pairwise distinct by their $(\vec P, \vec Q)$-vectors; combined with $|W| \le 2^{2n}$, this forces an exact pigeonhole bijection $W = \{w_{x,y}\}$, unifying duplicate leaves and routing $S_H, S_V$ checks to $w_{x+1,y}$ and $w_{x,y+1}$ cleanly. Completeness on the 4-layer model holds for every conjunct with $|W| = 2^{2n}$.

---

## 3. Mechanical Verification (`verify.py`)

Executed:
```sh
.venv/bin/python -B -W error -u targets/grandi-cs0308029-alcq-comp-compl/verify.py
```
Exit code: `0`. Output:
- Suites 1+2 (`n1_checker`, `n2_checker`, `n2_3tile`, adversarial perturbations `dup_leaf + extra_nt + extra_y + conflicting_tile` and `(N^2+1)-th node`, plus 4 unsatisfiable instances across all/near-miss canonical grid assignments): **PASS**.
- Suite 3 (NNF, negation involution, $\Sigma_R^*$-unraveling + top-down witness pruning truth equivalence across full $\mathrm{cl}(C_0)$ on 6 test formulas): **PASS**.
- Suite 4 (subsumption/satisfiability duality, exact telescoping recurrence equality, and exact cubic size scaling $d^4 = 0$ for $n = 1..6$ on both `build_alcq_unary` and `build_alcn_binary`): **PASS**.
- Final line: `ALL SUITES PASS`.

---

## 4. Audit Verdict

**`PASS`** — Label: **`written proof, internally audited`** (no blocking gaps; ready for Gate 3 novelty check via `@watch-2`).
