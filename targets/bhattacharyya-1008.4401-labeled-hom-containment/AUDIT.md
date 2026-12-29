# Blind Audit Report — `bhattacharyya-1008.4401-labeled-hom-containment`

- **Auditor:** `audit-2` (independent blind Pro audit, R1)
- **Verdict:** **PASS**
- **Verification Label:** `written proof, internally audited`
- **Blindness:** Strictly blind — no file under `targets/bhattacharyya-1008.4401-labeled-hom-containment/notes/` was read before forming this verdict.
- **Files Audited (SHA-256):**
  - `TARGET.md`: `5bf34f86a2addedc50f48672209e1605a357ba384054ddc9938a303e300ea51a`
  - `PROOF.md`: `21ed9787cf39a59e17671599858c6575eaa24c161eebfe97aac71f0615343014`
  - `verify.py`: `f8560e4e4efc9d9fd819f3a883993c71cc8a0110632acf3033311d288c12ff83`
- **Primary Source Checked Directly:** A. Bhattacharyya, E. Grigorescu, J. Nordström, and N. Xie, *"Separations of Matroid Freeness Properties"*, `arXiv:1008.4401v2 [cs.CC]` (24 pp., downloaded directly from `https://arxiv.org/pdf/1008.4401v2.pdf`, SHA-256 `59efd67e62e9f6de85dc79d10b184ea26bc075e87fa6b460a266408eabfdb531`).

---

## 1. Primary-Source Fidelity

Checked directly against `arXiv:1008.4401v2` (pp. 2–7, 9–10, 19–20):

1. **Definitions (exact match):**
   - **Definition 1.1 (p. 2):** Arbitrary $\mathbb{F}$-linear map $L : \mathbb{F}^r \to \mathbb{F}^n$ (no injectivity assumed); paper focuses on $\mathbb{F} = \mathbb{F}_2$, $\mathcal{R} = \{0, 1\}$.
   - **Definitions 2.1–2.2 (p. 5):** $\delta$-separated (infinitely many $n$ with $\operatorname{dist}(f_n, \mathcal{P}) \ge \delta$, fixed $\delta > 0$ independent of $n$) and $\delta$-strictly contained.
   - **Graphic matroid & simple-graph requirement (p. 6):** $G$ is required to be simple (no self-loops or parallel edges). Every $C_k$ ($k \ge 3$) is simple.
   - **Definitions 2.3–2.4 (p. 6):** Labeled matroid homomorphism $\phi : (M, \sigma) \to (N, \tau)$ is an $\mathbb{F}$-linear map $\mathbb{F}^{k'} \to \mathbb{F}^{m'}$ with $\phi(\mathbf{v}_i) = \mathbf{w}_j \in N$ and $\sigma_i = \tau_j$ for all $i \in [k]$.
   - **Definition 2.5 (p. 7):** Standard binary matroid representation ($d < k$, $\mathbf{v}_i = \mathbf{e}_i$ for $i \le d$, remaining $\mathbf{v}_j$ linear combinations in lexicographical order of support). Satisfied verbatim by $M(C_k) = \{\mathbf{e}_1, \dots, \mathbf{e}_{k-1}, \mathbf{e}_1 + \dots + \mathbf{e}_{k-1}\} \subseteq \mathbb{F}_2^{k-1}$ (only one $j > d$, so lexicographical ordering holds vacuously).
   - **Non-monotone focus (p. 6):** $\sigma \notin \{0^k, 1^k\}$. Satisfied by $\sigma^{(k)} = 0^{k-1} 1$ for all $k \ge 3$.
2. **Verbatim Open Problem Statements:**
   - **Section 6, p. 19 (para. 2):** Matches `TARGET.md` and `PROOF.md` word-for-word (*"...whether it can be extended to arbitrary labeled graphic matroids, or even arbitrary linear matroids. That is, is it always true that $(M, \sigma)$-freeness is contained in $(N, \tau)$-freeness if and only if there is a labeled matroid homomorphism from $(M, \sigma)$ to $(N, \tau)$, and that the two properties must be well separated otherwise?"*).
   - **Section 3, p. 9:** Matches verbatim (*"We note that it remains an intriguing open problem whether this connection holds in general for any pair of binary matroids $(M, \sigma)$ and $(N, \tau)$."*).
   - **Section 6, p. 20 (last paragraph):** Explicitly states that whether equality of non-monotone matroid freeness properties corresponds to bidirectional labeled matroid homomorphisms *"remains wide open"*.
3. **Scope fidelity:** `PROOF.md` §4 and `TARGET.md` transparently note that these cycle-matroid counterexamples refute the Section 6 question for arbitrary labeled graphic (and linear/binary) matroids and Section 6's identical-property characterization, while not refuting the narrower complete-graph sub-question on $(M(K_d), \sigma)$.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **§3.1 Well-definedness of $(M(C_k), \sigma^{(k)})$:** Sound. For $k \ge 3$, proper subsets of $\{\mathbf{e}_1, \dots, \mathbf{e}_{k-1}, \mathbf{e}_1 + \dots + \mathbf{e}_{k-1}\}$ are linearly independent over $\mathbb{F}_2$ (omitting the sum leaves a basis subset; omitting $\mathbf{e}_j$ leaves coordinate $j$ supported only in the sum), while the full set sums to $\mathbf{0}$. Thus linear dependencies match cycles of $C_k$ identically. Moreover, swapping $\mathbf{e}_1 \leftrightarrow \mathbf{e}_1 + \dots + \mathbf{e}_{k-1}$ while fixing $\mathbf{e}_2, \dots, \mathbf{e}_{k-1}$ is an invertible $\mathbb{F}_2$-linear involution, so all single-$1$ labelings of $M(C_k)$ are isomorphic, and non-existence of homomorphisms is independent of the choice of faithful $\mathbb{F}_2$-linear representation.
- **§3.2 Claim A (Odd cycles $C_{2m+1}$, $m \ge 1$, $n \ge 1$):** Sound. Under Definition 1.1 with $\mathcal{R} = \{0, 1\}$, $(M(C_{2m+1}), \sigma^{(2m+1)})$-freeness is equivalent to $Z = f^{-1}(0)$ being closed under sums of $2m$ (not necessarily distinct) elements. Since $2m - 1 \ge 1$ is odd, $\mathbf{x} + (2m-1)\mathbf{y} = \mathbf{x} + \mathbf{y}$ in $\mathbb{F}_2^n$; taking $\mathbf{y} = \mathbf{x}$ yields $\mathbf{0} \in Z$. Verified edge cases $m = 1$, $n = 1$, $|Z| \in \{0, 1\}$.
- **§3.2 Claim B (Even cycles $C_{2m}$, $m \ge 2$, $n \ge 1$):** Sound. $(M(C_{2m}), \sigma^{(2m)})$-freeness is equivalent to $Z$ being closed under sums of $2m - 1$ elements. For any affine subspace $\mathbf{a} + S$, odd-length sums preserve the shift $(2m-1)\mathbf{a} = \mathbf{a}$. Conversely, for nonempty $Z$ and $\mathbf{a} \in Z$, setting $S = Z + \mathbf{a}$ gives $\mathbf{0} \in S$, and since $m \ge 2$ implies $2m - 3 \ge 1$ is odd, $(\mathbf{x}, \mathbf{y}, \mathbf{a}, \dots, \mathbf{a}) \in Z^{2m-1}$ sums to $\mathbf{x} + \mathbf{y} + \mathbf{a} \in Z$, so $(\mathbf{x}+\mathbf{a}) + (\mathbf{y}+\mathbf{a}) = (\mathbf{x}+\mathbf{y}+\mathbf{a}) + \mathbf{a} \in S$. Verified edge cases $m = 2$, $n = 1$, $|Z| \in \{0, 1\}$.
- **§3.2 Injective-$L$ containment for $C_3$ vs $C_4$:** Sound for all $n \ge 1$ (vacuously true for $n \in \{1, 2\}$ where no injective $L : \mathbb{F}_2^3 \to \mathbb{F}_2^n$ exists; for $n \ge 3$, if $\mathbf{x}, \mathbf{y}, \mathbf{z}$ are linearly independent then $\{\mathbf{x}, \mathbf{y}\}$ and $\{\mathbf{x}+\mathbf{y}, \mathbf{z}\}$ are both linearly independent, and $f(\mathbf{x}+\mathbf{y}) \in \{0, 1\}$ exhausts both cases). Note that Theorem Part 2 ($C_3 = C_5$) is properly scoped to Definition 1.1 only (since injective-$C_3$-free $\subsetneq$ injective-$C_5$-free).
- **§3.3 Claim C (Homomorphisms):** All four parts are airtight:
  1. $C_3 \not\hookrightarrow C_k$ ($k \ge 4$): sum of two weight-$1$ vectors in $\mathbb{F}_2^{k-1}$ has weight $\in \{0, 2\} \neq k - 1 \ge 3$.
  2. $C_4 \not\hookrightarrow C_{2m}$ ($m \ge 3$): sum of three weight-$1$ vectors has weight $\le 3 < 2m - 1 \ge 5$.
  3. $C_4 \not\hookrightarrow C_3$: sum of three weight-$1$ vectors has odd weight $\equiv 1 \pmod 2$, contradicting $|\mathbf{e}_1 + \mathbf{e}_2| = 2$.
  4. $C_5 \hookrightarrow C_3$: explicit witness $(\mathbf{e}_1, \mathbf{e}_1, \mathbf{e}_1, \mathbf{e}_2)$ maps $(1,1,1,1) \mapsto 3\mathbf{e}_1 + \mathbf{e}_2 = \mathbf{e}_1 + \mathbf{e}_2$, preserving all labels.
  5. Graph-theoretic Eulerian-multiset remark on girth $\ge 4$ is also exact (3 copies of an edge give degree 3; 2+1 copies give degrees 1 and 3; 3 distinct edges form a forest with leaves of degree 1).
- **§3.4 Parity Separator & Distance Lower Bounds:** Sound across all edge cases:
  - $f_n(\mathbf{x}) = 1 - (|\mathbf{x}| \bmod 2)$ has $|O_n| = |E_n| = 2^{n-1}$ via translation by $\mathbf{e}_1$ (valid for all $n \ge 1$).
  - $f_n$ is $(M(C_4), \sigma^{(4)})$-free for all $n \ge 1$ (sum of three odd-weight vectors has odd weight).
  - For any $(M(C_3), \sigma^{(3)})$-free $g$ with $S = g^{-1}(0)$, all three cases ($S = \emptyset$, $S \subseteq E_n$, $S \not\subseteq E_n$) yield $|S \triangle O_n| \ge 2^{n-1}$, hence $\operatorname{dist}(f_n, g) \ge 1/2$ for every $n \ge 1$.
  - For injective $L$: if $g$ avoids injective $(M(C_3), \sigma^{(3)})$, then $S' = g^{-1}(0) \cup \{\mathbf{0}\}$ is a linear subspace of $\mathbb{F}_2^n$ (any two distinct nonzero vectors over $\mathbb{F}_2$ are linearly independent). Hence $|g^{-1}(0) \triangle O_n| \ge |S' \triangle O_n| - 1 \ge 2^{n-1} - 1$, giving $\operatorname{dist}(f_n, g) \ge 1/2 - 2^{-n}$ for all $n \ge 1$, and $\ge 3/8$ for all $n \ge 3$ (while $f_n$ contains an injective copy of $(M(C_3), \sigma^{(3)})$ via $\mathbf{e}_1, \mathbf{e}_2$ for all $n \ge 2$; at $n = 1$, injective-$C_3$-free and injective-$C_4$-free both equal all 4 functions, consistent with the explicit `$n \ge 3$` / `$n \ge 2$` scoping in §2 and §3.4).

---

## 3. Computational Verification

### 3.1 Execution of `verify.py`
Command:
```bash
.venv/bin/python -B -W error -u targets/bhattacharyya-1008.4401-labeled-hom-containment/verify.py
```
- **Exit code:** `0`
- **Raw stdout:**
  ```text
  ALL_CHECKS_PASSED AST_NODES=2733 HOM_C5_C3=8 N3_C3=17 N3_C4=52 N3_C5=17 N3_INJ_C3=32 N3_INJ_C4=88 PAR3_MIN_D=4 PAR3_INJ_MIN_D=3 N4_SUBS=67 PAR4_MIN_D=8 PAR4_INJ_MIN_D=7
  ```
- **Code audit of `verify.py`:** Pure stdlib (`ast`, `itertools`, `pathlib`), zero floats, zero banned operators, zero `eval`/`exec`/`__import__`/`float()` calls. All routines (`cycle_matroid`, `count_labeled_homs`, `is_linearly_independent`, `contains_pattern`, `generate_all_subspaces`, `check_eulerian_multiset`) are faithful and exact. Subspace counts match Gaussian binomial identities over $\mathbb{F}_2$ ($n=3$: $1+7+7+1=16$ linear, $8+28+14+1=51$ affine; $n=4$: $1+15+35+15+1=67$ linear).

### 3.2 Independent Clean-Room Verification
Ran an independent in-memory Python check (bitmask implementation over $\mathbb{F}_2^n$, zero repo edits) verifying:
- Homomorphism counts for 17 pairs through $C_8$: `hom(C_3, C_k) = 0` for $k \in \{4, 5, 6, 7, 8\}$; `hom(C_4, C_k) = 0` for $k \in \{3, 5, 6, 8\}$; `hom(C_5, C_3) = 8`, `hom(C_6, C_4) = 60`, `hom(C_7, C_3) = 32`, `hom(C_7, C_5) = 480`, `hom(C_8, C_4) = 546`.
- Exhaustive Boolean-function enumeration for $n \in \{1, 2, 3\}$ across $k \in \{3, 4, 5, 6, 7\}$:
  - Arbitrary $L$: $C_3 = C_5 = C_7 \subsetneq C_4 = C_6$ at every $n \in \{1, 2, 3\}$, with counts $(3, 4)$ at $n=1$, $(6, 12)$ at $n=2$, $(17, 52)$ at $n=3$, and exact parity distance $2^{n-1}/2^n = 1/2$ at all $n \in \{1, 2, 3\}$.
  - Injective $L$: $\text{inj-}C_3 \subseteq \text{inj-}C_4$ at $n = 1$ ($4 = 4$), strict at $n = 2$ ($10 \subsetneq 16$) and $n = 3$ ($32 \subsetneq 88$); exact parity distances $0/2, 1/4, 3/8$; and exact characterization $\{Z \in \{S, S \setminus \{\mathbf{0}\}\} : S \le \mathbb{F}_2^n\}$ verified with 0 mismatches at $n = 1, 2, 3$ (counts $4, 10, 32 = 2 \times \text{subspaces}$).

---

## 4. Defects & Non-Blocking Nits

- **Blocking defects:** **0**.
- **Minor non-blocking nits:**
  1. `N1` (`PROOF.md` §2 Theorem Part 3, bullet 3): Mixes the quantifiers `For all k >= 4` and `(for 2m >= 4)` in a single bullet (`(M(C_3), \sigma^{(3)})-freeness \subsetneq (M(C_{2m}), \sigma^{(2m)})-freeness (for 2m >= 4) and (M(C_3), \sigma^{(3)}) \not\hookrightarrow (M(C_k), \sigma^{(k)})`). Unambiguous and mathematically true, just slightly awkward phrasing.
  2. `N2` (`verify.py` L26–40, L342–349): `self_audit_ast()` checks float constants and banned operators, though not explicit `ast.Call` to `float`/`eval`/`exec` (manual inspection confirms none exist); `min_d4_inj` tests the $S \setminus \{\mathbf{0}\}$ half of injective-$C_3$-free functions on $\mathbb{F}_2^4$, relying on `min_d4` for the $S$ half (exact since $f_4(\mathbf{0}) = 1$ makes removing $\mathbf{0}$ only decrease distance, so $\min(8, 7) = 7$).
  3. `N3` (`verify.py` §3): Exhaustively tests $C_3, C_4, C_5$ on $n = 3$ (not $C_6, C_7$); our clean-room check confirmed $C_6, C_7$ on $n = 1, 2, 3$ as well.

---

## 5. Gate 3 Novelty Advisory

- Gate 2 was performed by `watch-4`; Gate 3 should be assigned to a **disjoint watcher** (`watch-1`, `watch-2`, or `watch-3`).
- **Literature pointer for Gate 3:** Page 3 of `arXiv:1008.4401v2` itself cites `[BCSX09]` (Bhattacharyya–Chen–Sudan–Xie, STACS 2009) for the fact that for $M = M(C_k)$ and $\sigma \neq 1^k$, $(M(C_k), \sigma)$-freeness degenerates to a finite set of properties (linear/affine subspaces etc.), yet `1008.4401v2` (2010) still posed Section 6 as open without observing that this degeneracy immediately refutes the labeled-homomorphism characterization. Gate 3 should check 2010–2026 citers of `1008.4401` / `ECCC TR10-136` (and any journal version or follow-up by Bhattacharyya, Grigorescu, Nordström, Xie, Hatami, Lovett, etc.) specifically for whether anyone explicitly noted this cycle-matroid refutation of Section 6.
