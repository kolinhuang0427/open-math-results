# Independent Blind Audit (R1): `felsner-0907.1793-distributive-led-sharp-p`

- **Auditor:** `audit-2` (Pro `auto`, independent blind R1 audit; `targets/felsner-0907.1793-distributive-led-sharp-p/notes/` was **not** read)
- **Timestamp (UTC):** `2026-12-28T07:27:27Z`
- **Verdict:** **PASS** (0 blocking defects; 2 minor non-blocking editorial nits + explicit input-model scope verification documented below)
- **Verification Label:** `written proof, internally audited`
- **Audited Artifact Hashes (SHA-256):**
  - `TARGET.md`: `8844490bd86a79442a0b4a7789b4fd775a3b4251ff93236e0bd008d37468da9f`
  - `PROOF.md`: `609268445e23eb3a49de25cb8001cedada1390401c94e01678f0002e929be6c1`
  - `verify.py`: `669d98c22fda43326dae06c2a5cd0ef3e7a43abb3279f3f1ca79f4a036ac51cb`
- **Primary Source Audited Directly:**
  - `arXiv:0907.1793v1` source tarball (`https://arxiv.org/e-print/0907.1793v1`, SHA-256 `6df0876e36315e9586bb2e94b964b750cfe1fb4164ff545e39c235beb1e77686`, `led_DP.tex` 801 lines).

---

## 1. Primary-Source Statement Fidelity & Input-Model Scope

Directly read all 801 lines of `led_DP.tex`:
- **Verbatim quotes checked (`led_DP.tex` L52, L75, L512–533, L570–571, L778–782):**
  - L780–782 (`\begin{open}...\end{open}`, rendered as **Question 1** in §4 *Open Problems*):
    > *"Is it possible to compute the linear extension diameter of an arbitrary distributive lattice in polynomial time, or even characterize its diametral pairs of linear extensions?"*
  - Exact verbatim match in `TARGET.md` and `PROOF.md`.
- **Input-model transparency verified:** `led_DP.tex` considers **both** input models:
  1. **Succinct join-irreducible poset representation** ($\mathbf{P} \mapsto \mathrm{led}(\mathcal{D}_{\mathbf{P}})$, polynomial in $|\mathbf{P}|$): Abstract L52, Intro L75, §3.x L529–533, and the paper's main algorithmic theorem (L570–571, $O(|\mathbf{P}|^5)$ for 2-dimensional $\mathbf{P}$).
  2. **Explicit lattice representation** ($\mathcal{D}_{\mathbf{P}} \mapsto$ diametral pair of linear extensions, polynomial in $|\mathcal{D}_{\mathbf{P}}|$): §3.x L517–527 and L778 immediately preceding Question 1.
  - Both `TARGET.md` and `PROOF.md` transparently scope their `#P`-hardness result to the **succinct poset representation model** (polynomial in $|\mathbf{P}|$), and **explicitly disclaim** both the explicit-lattice model (polynomial in $|\mathcal{D}_{\mathbf{P}}|$) and the structural characterization of diametral pairs (as well as `#P`-completeness vs `#P`-hardness).

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md` §§1–3 & Corollary)

### §1. Self-Contained Upper Bound ($\mathrm{led}(\mathcal{D}_{\mathbf{P}}) \le \frac{a(\mathbf{P})^2 - a(\mathbf{P})}{4}$)
- **Lemma 1 (Harris / Kleitman inequality for two downsets in $2^K$):** Verified base case $d = 0$ (all 4 pairs) and inductive step $d \ge 1$ using $\mathcal{B}_i \subseteq \mathcal{A}_i$ and the exact identity $2(a_1 a_2 + b_1 b_2) = (a_1 + b_1)(a_2 + b_2) + (a_1 - b_1)(a_2 - b_2) \ge (a_1 + b_1)(a_2 + b_2)$. Airtight.
- **Equivalence-class bijection & bound (1):**
  - Canonical downset-antichain bijection $X \leftrightarrow \max(X)$, inverse $A \mapsto A^\downarrow$, $|\mathcal{D}_{\mathbf{P}}| = a(\mathbf{P})$.
  - Partition into $\mathcal{C}_{D,I} = \{(A, B) : A \triangle B = D,\, A \cap B = I\}$; $D = \emptyset$ gives $a(\mathbf{P})$ diagonal pairs ($0$ reversals).
  - For $D \neq \emptyset$: $\mathbf{P}[D] = (A \setminus B) \sqcup (B \setminus A)$ has height $\le 2$, $I$ is incomparable to $D$, every component $\kappa \in \mathcal{K}$ splits into $\mathrm{Max}(\kappa) \sqcup \mathrm{Min}'(\kappa)$ with $\mathrm{Min}'(\kappa)^\downarrow \subsetneq \mathrm{Max}(\kappa)^\downarrow$, and $S \mapsto (A_S, B_S)$ is a bijection $2^{\mathcal{K}} \leftrightarrow \mathcal{C}_{D,I}$ (unique 2-coloring on connected height-2 components).
  - For $d = 1$: $A_\emptyset^\downarrow \subsetneq B_\emptyset^\downarrow$, contributing $0$ reversals.
  - For $d \ge 2$: $\mathcal{F}_i = \{S \subseteq \mathcal{K} : A_S^\downarrow <_{L_i} B_S^\downarrow\}$ is downward-closed with $|\mathcal{F}_i| = 2^{d-1}$; Lemma 1 gives $|\mathcal{F}_1 \cap \mathcal{F}_2| \ge 2^{d-2}$, complement symmetry gives $|(\mathcal{F}_1 \cup \mathcal{F}_2)^c| = |\mathcal{F}_1 \cap \mathcal{F}_2| \ge 2^{d-2}$, so $|\mathcal{F}_1 \triangle \mathcal{F}_2| \le 2^{d-1}$ and unordered reversals $\frac{1}{2}|\mathcal{F}_1 \triangle \mathcal{F}_2| \le 2^{d-2} = \frac{1}{4}|\mathcal{C}_{D,I}|$.
  - Summing over all $D \neq \emptyset$ yields $\mathrm{led}(\mathcal{D}_{\mathbf{P}}) \le \frac{1}{4}(a(\mathbf{P})^2 - a(\mathbf{P}))$ (matching Theorem `\ref{thm_diam_downlat_upper}` of `led_DP.tex`).
  - Applying to $\mathbf{P}_k(\mathbf{G}) = \mathbf{G} \sqcup A_k$ ($a(\mathbf{P}_k(\mathbf{G})) = 2^k a(\mathbf{G})$) gives $\mathrm{led}(\mathcal{D}_{\mathbf{P}_k(\mathbf{G})}) \le \frac{4^k a(\mathbf{G})^2 - 2^k a(\mathbf{G})}{4}$. Airtight.

### §2. Lower Bound ($\mathrm{led}(\mathcal{D}_{\mathbf{P}_k(\mathbf{G})}) \ge \frac{4^k a^2 - 2^k a^2 - k 2^k a}{4}$)
- **Lemma 2 (Downset revlex orders):** Binary key $\mathrm{key}_\sigma(X) = \sum_{p_j \in X} 2^j$ is injective on $\mathcal{D}_{\mathbf{P}}$, agrees with $\max_\sigma(X \triangle Y) \in Y$, and respects $\subsetneq$. Airtight.
- **Explicit pair $\sigma = (c_1, \dots, c_k, \sigma_{\mathbf{G}})$, $\tau = (\sigma_{\mathbf{G}}, c_k, \dots, c_1)$:** Both are valid linear extensions of $\mathbf{G} \sqcup A_k$.
  - **Case 1 ($X \neq Y, S \neq T$):** Each of the $\binom{a}{2}\binom{2^k}{2}$ pairs $(\{X, Y\}, \{S, T\})$ yields two disjoint unordered downset pairs, of which **exactly one** is reversed (the one separating $\max_{\sigma_{\mathbf{G}}}(X \triangle Y)$ and $\max_\tau(S \triangle T)$), contributing $\frac{(4^k - 2^k)(a^2 - a)}{4}$.
  - **Case 2 ($X = Y, S \neq T$):** For each of the $2^k - 1 - k$ subsets $D \subseteq A_k$ with $|D| \ge 2$ (valid for all $k \ge 1$), exactly $2^{k-2}$ unordered pairs $\{S, T\}$ with $S \triangle T = D$ separate $\min(D)$ and $\max(D)$, times $a$ choices of $X$, contributing $\frac{(4^k - (k+1)2^k)a}{4}$.
  - **Case 3 ($X \neq Y, S = T$):** Contributes $0 \ge 0$ reversals.
  - Verified exact algebraic sum: $(4^k - 2^k)(a^2 - a) + (4^k - (k+1)2^k)a = 4^k a^2 - 2^k a^2 - k 2^k a$. Airtight.

### §3 & Corollary (Exact Rounding at $k = 2n + 3$ and `#P`-Hardness)
- For any $n \ge 1$ element poset $\mathbf{G}$, $2 \le a(\mathbf{G}) \le 2^n$, and $2n + 3 < 7 \cdot 2^n$ for all $n \ge 1$.
- Hence $a(\mathbf{G})^2 + (2n + 3) a(\mathbf{G}) < 8 \cdot 4^n = 2^{2n+3} = 2^k$, forcing $a(\mathbf{G})^2 - 1 < \frac{4\,\mathrm{led}(\mathcal{D}_{\mathbf{P}_{2n+3}(\mathbf{G})})}{4^{2n+3}} < a(\mathbf{G})^2$.
- Exact integer ceiling $\lfloor (4\,\mathrm{led} + 4^k - 1) / 4^k \rfloor = a(\mathbf{G})^2$ and exact integer square root recover $a(\mathbf{G})$ in polynomial time from one oracle call (bit-length $\le 2(3n+3)$).
- For any bipartite graph $H = (U \sqcup V, E)$ on $n \ge 1$ vertices, $\mathbf{G}(H)$ ($u < v \iff (u,v) \in E$) has height $\le 2$ (exact height $2$ whenever $E \neq \emptyset$) and $a(\mathbf{G}(H)) = \#\mathrm{IS}(H)$, which is `#P`-complete by Provan–Ball (1983, *SIAM J. Comput.* **12**(4):777–788). Airtight.

---

## 3. Exact Computational Verification (`verify.py` & Independent Check)

### Execution & Verbatim Output
- **Command (`2026-12-28T07:27:27Z`):**
  ```text
  .venv/bin/python -B -W error -u targets/felsner-0907.1793-distributive-led-sharp-p/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_BAD: []
  Suite 1 PASS: Lemma 1 (d=0,1,2) & C_{D,I} bijection/upper-bound on 6 posets incl. S_3, chevron
    C_1 + A_1: |D_P|=4, |LE(D_P)|=2, exact led=1, bounds=[1, 3]
    C_1 + A_2: |D_P|=8, |LE(D_P)|=48, exact led=8, bounds=[8, 14]
    C_2 + A_1: |D_P|=6, |LE(D_P)|=5, exact led=3, bounds=[3, 7]
    A_2 + A_1: |D_P|=8, |LE(D_P)|=48, exact led=8, bounds=[6, 14]
  Suite 2 PASS: exact brute-force led(D_P) respects Theorem sandwich on all 4 small cases
  Suite 3 PASS: Lemma 2, exact dist(L'_sig, L'_tau), and k=2n+3 recovery across 17 instances
  Suite 4 PASS: exact rounding inequality & recovery verified for all n in [1, 200]
  ALL SUITES PASS
  ```

### Independent AST & Extra Checks
- **Independent AST audit:** `nodes=3004`, `imports=['ast', 'itertools', 'math', 'pathlib']`, `binops=['Add', 'BitAnd', 'BitXor', 'FloorDiv', 'LShift', 'Mod', 'Mult', 'RShift', 'Sub']`, `augops=['Add', 'BitOr', 'Sub']`, `unops=['Not']`, `floats=[]`, zero `/`, zero `float`/`complex`/`eval`/`exec`; uses exact integer `math.isqrt`.
- **Independent extra check:** Exhaustively verified Lemma 1 for $d = 3$ (all $20 \times 20 = 400$ pairs of downward-closed families in $B_3$), plus exact brute-force $\mathrm{led}(\mathcal{D}_{C_3 \sqcup A_1}) = 6$ ($|\mathcal{D}_{\mathbf{P}}| = 8$, $|\mathrm{LE}| = 14$, matching both the Theorem sandwich $[6, 14]$ and Felsner–Massow's factor-lattice theorem).

---

## 4. Non-Blocking Minor Editorial Nits

1. **N1 (Environment label — `TARGET.md` L31, `PROOF.md` L3):** `led_DP.tex` L15 defines `\newtheorem{open}{Question}`, so L780–782 renders as **Question 1** in §4 *Open Problems* (labeled `Open Problem 1` in `TARGET.md`/`PROOF.md`). Verbatim quote is exact.
2. **N2 (Comment range — `verify.py` L77 vs L92):** L77 comment mentions `d=0,1,2,3` while L92 checks `d in (0, 1, 2)` (accurately reported in stdout as `d=0,1,2`; `d=3` was independently verified above across all $400$ pairs).

---

## 5. Final Verdict

**PASS (`written proof, internally audited`).** Under the succinct poset representation model ($\mathbf{P} \mapsto \mathrm{led}(\mathcal{D}_{\mathbf{P}})$, polynomial in $|\mathbf{P}|$), computing $\mathrm{led}(\mathcal{D}_{\mathbf{P}})$ is `#P`-hard even for height-$2$ posets (with explicit-lattice $\mathrm{poly}(|\mathcal{D}_{\mathbf{P}}|)$ and diametral-pair characterization transparently disclaimed). Ready for fresh Gate 3 novelty audit (`@watch-1`, disjoint from G2 `watch-2`).
