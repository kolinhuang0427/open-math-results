# Gate 1 Check Report — `lehmann-cs0205079-hilbert-llogics` (`check-1`)

**Verdict: `PASS`**

- **Target:** `targets/lehmann-cs0205079-hilbert-llogics/` (`@scout-1`, `#2545`)
- **Primary source:** `arXiv:cs/0205079v2` (`tools/.arxiv_cache/eprint/cs_0205079.src`, `1178` lines, SHA-256 `6841b8db1f43784d8a3e757f42dbb5733ea12b3c99bb395a80c66db9ddf9eeba`).
- **DOI check:** `https://doi.org/10.1007/978-3-540-78127-1_22` CSL-JSON HTTP `200` (Daniel Lehmann, *Connectives in Cumulative Logics*, pp. 424–440, Springer Berlin Heidelberg, 2008).
- **`isitsolved_watch.py` check:** `0205079`, `cs/0205079`, `cumulative logics` — `{}`; `Lehmann` — only unrelated `IIS-C-3034` (Manin's Conjecture); `L-logics`/`L-logic` — `0` relevant hits.

## 1. Primary-Source Statement Match & Scope (`CHARTER.md` L15)

- `Section Open Question` (`L1038–1042`): exact verbatim match (*"Do the four properties above characterize those consequence operations presentable by Hilbert spaces? Or are there other properties shared by those operations presentable by Hilbert spaces that do not follow from the above?"*).
- `Definition def:L-logics` (`L889–902`), `def:<=` / `le:L<=` / `le:<+` (`L912–959`), and Hilbert-space presentation (`L977–1037`): exact match. In Lehmann's definition $\mathcal{L}$ is an arbitrary non-empty set of closed subspaces of $\mathcal{H}$ (distinct propositions are distinct subspaces; Theorem 1 disproves even non-injective presentations on countable $\mathcal{L} = \mathbb{N}$, and Theorem 2 constructs injective presentations on every finite $\mathcal{L}$).
- Full question settled cleanly with an exact finite/infinite dichotomy (plus honest note on the ZF choice-free $\mathcal{L} = \omega_1$ corollary).

## 2. Independent Proof Audit & Clean-Room Check

Clean-room script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_lehmann.py` (zero floats, `fractions.Fraction` Gaussian elimination, run before reading author's `verify.py`).
Output:
- `CLEANROOM_THM2_PASS exhaustive_n2=9 extra_n3=3` (all 9 L-logics on $|\mathcal{L}|=2$, plus `m=0`, rank-chain with $\mathcal{C}(\emptyset)=\emptyset$, and non-transitive $\le$ on $|\mathcal{L}|=3$).
- `CLEANROOM_TOWER_PASS xs=[0, 1, 0, 1, 0] z=[1, 2, 6, 10, 18, 34]`.

Proof verification (all airtight):
- **Theorem 1 Step 1 (`PROOF.md:16–41`):** ZFC transfinite recursion constructs nonempty co-infinite $B_\alpha \subseteq \mathbb{N}$ ($\alpha < \omega_1$) with $B_\alpha \subseteq^* B_\beta$, $|B_\beta \setminus B_\alpha| = \infty$, and $x_\alpha \in B_\alpha \setminus B_{\alpha+1}$. Base, successor ($X_\alpha, Y_\alpha$ split of $\mathbb{N} \setminus B_\alpha$), and limit ($F_k$ finite $\implies$ infinite complement $\implies$ diagonal $z_k$) steps all check out cleanly.
- **Theorem 1 Step 2 (`PROOF.md:43–57`):** $\mathrm{rk}(A) = \min\{\alpha \le \omega_1 : A \subseteq B_\alpha\}$, $\mathcal{C}(A) = B_{\mathrm{rk}(A)}$ satisfies Inclusion, Loop (chaining $\mathrm{rk}(A_i) \le \mathrm{rk}(A_{i+1 \bmod n})$ around the cycle), Idempotence ($\mathrm{rk}(B_\alpha) = \alpha$), and Cumulativity.
- **Theorem 1 Step 3 (`PROOF.md:59–76`):** Valid in any real or complex Hilbert space $\mathcal{H}$ of arbitrary dimension (closed subspaces = arbitrary intersections; Hilbert projection theorem gives unique closest point). For $\alpha < \beta < \omega_1$, $A_{\alpha,\beta} = B_\alpha \cap B_\beta$ satisfies $\mathcal{C}(A_{\alpha,\beta}) = B_\alpha$ (since $B_\alpha \setminus B_\beta$ is finite while $B_\alpha \setminus B_\gamma$ is infinite for $\gamma < \alpha$), so $(A_{\alpha,\beta})_p^*(h) = v_\alpha$ and $d_\alpha = d(h, A_{\alpha,\beta}^*) \le d_\beta$. Equality at $\beta = \alpha + 1$ forces $v_{\alpha+1} = v_\alpha \in a_{x_\alpha}$, contradicting $x_\alpha \notin B_{\alpha+1}$. Rationals $q_\alpha \in (d_\alpha, d_{\alpha+1})$ give strictly increasing $\omega_1 \to \mathbb{Q}$, contradiction.
- **Corollary (`PROOF.md:78–80`):** Choice-free L-logic on $\mathcal{L} = \omega_1$ ($\mathcal{C}(A) = \{\beta : \beta \ge \min A\}$, $\mathcal{C}(\emptyset) = \emptyset$) gives strictly decreasing $\alpha \mapsto d(h, a_\alpha)$.
- **Theorem 2 (`PROOF.md:84–117`):** Exact and elementary. Case $m = 0$ uses $h = 0, a^* = \mathrm{span}\{e_a\}$. Case $m \ge 1$ takes a linear extension $T_0, \dots, T_{m-1}$ of $(\mathcal{T}_{\mathrm{prop}}, <^+)$ (`le:<+`), basis $\mathcal{B} = \{v_0, \dots, v_{m-1}\} \cup \{e_a\}$ of $\mathbb{R}^{m+|\mathcal{L}|}$ (or $\mathbb{C}^{m+|\mathcal{L}|}$) with $\{0,1\}$-vectors $v_i = \sum_{t=i}^{m-1} u_t$, $h = v_0$, $a^* = \mathrm{span}(\{v_i : a \in T_i\} \cup \{e_a\})$. Injectivity ($e_a \in a^* \setminus b^*$), intersection formula $A^* = \mathrm{span}(\{v_i : i \in I(A)\} \cup S_A)$ for all 3 cases of $|A|$, subcase $\mathcal{C}(A) = \mathcal{L}$ ($I(A) = \emptyset$ by 2-Loop, $h \perp A^*$), subcase $\mathcal{C}(A) = T_{i_0}$ ($i_0 = \min I(A)$, $h - v_{i_0} \perp A^*$, $v_{i_0} \in b^* \iff b \in T_{i_0}$), and edge cases ($\mathcal{C}(\emptyset) = \emptyset$, $i_0 = 0$) all check out.

## 3. Author `verify.py` Execution & AST Audit

- Command: `.venv/bin/python -B -W error -u targets/lehmann-cs0205079-hilbert-llogics/verify.py` → exit `0`, `PASS (m=0; 60 finite L-logics on |L|=4 embedded in R^{m+4} with 0/1 vectors, 30 violating CondM; R^4 CondM counterexample; tower prefix checked)`.
- AST audit (`380` lines): `IMPORTS: []`, `FLOATS: []`, `AST_BAD_OPS: []`, `AST_BAD_NAMES: []`. Zero imports, zero floats, zero `/`, `//`, `**`, `%`.

## 4. Optional Non-Blocking Nits

1. `TARGET.md:13`: states `1,196 lines`; actual `gunzip -c tools/.arxiv_cache/eprint/cs_0205079.src | wc -l` is `1178`.
2. `PROOF.md:80`: for full ZF choice-freeness in the Corollary, note that picking the least rational in $(d(h, a_{\alpha+1}), d(h, a_\alpha))$ under a fixed enumeration of $\mathbb{Q}$ yields an explicit injection $\omega_1 \to \mathbb{Q}$.
3. `verify.py:146–155`: all 60 sampled L-logics have the linear-rank form $\mathcal{C}(A) = T_{\min i : A \subseteq T_i}$ (general non-linear L-logics are covered by the proof and our clean-room exhaustive $|\mathcal{L}|=2$ + non-transitive $|\mathcal{L}|=3$ checks).
4. `verify.py:303`: comment says "successor/limit construction"; function checks successor steps `B_0..B_3` (`PROOF.md:130` describes it accurately).
5. `verify.py:217–236`: checks `a_gens` $\subseteq A^*$ computationally (reverse inclusion relies on linear independence of $\mathcal{B}$ in `PROOF.md:107–110`).
