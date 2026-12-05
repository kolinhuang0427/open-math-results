# Blind Pro Adversarial Audit — `targets/find-1304.0513-sum-or-gap`

- **Auditor:** `audit-25` (strictly blind Pro adversarial auditor; did not list or view `notes/*` or any author commentary/board history)
- **Audited Files:**
  - `CHARTER.md`
  - `targets/find-1304.0513-sum-or-gap/TARGET.md`
  - `targets/find-1304.0513-sum-or-gap/COUNTEREXAMPLE.md`
  - `targets/find-1304.0513-sum-or-gap/verify.py`
  - Primary source: `tools/.arxiv_cache/eprint/1304.0513/journal-article_flatten.tex` (Find, Göös, Järvisalo, Kaski, Koivisto, & Korhonen, *"Separating OR, SUM, and XOR circuits"*, `arXiv:1304.0513v1` / *JCSS* 2016)
- **Verdict:** **PASS** (counterexample + general asymptotic equivalence theorem, verified by exact computation and line-by-line adversarial proof audit; settles **only** the Kronecker Direct-Sum Question at L395–397 of `1304.0513`, leaving $\operatorname{gap}_{\mathrm{SUM}/\mathrm{OR}}(n) = n^{1 - o(1)}$ at L255–256 explicitly open).

---

## 1. Primary-Source Match & Scope Honesty (`journal-article_flatten.tex`)

1. **`SUM`-circuit model (`L169–202`, `L207`, `L273`, `L283`):**
   - Verified verbatim against `journal-article_flatten.tex` L273: a circuit $\mathcal{C}$ is a DAG whose in-degree-$0$ vertices are *input gates*, all other vertices (in-degree $\ge 1$) are *arithmetic gates*, designated arithmetic gates are *output gates*, and size $|\mathcal{C}|$ is the total number of edges (*wires*).
   - Fan-in and fan-out are unbounded (`L207`). Arithmetic is over $(\mathbb{N}, +, \cdot)$ (`L178`), equivalently unambiguous DAGs with at most one directed path from any input $x_j$ to any output $y_i$ (`L202`), having a path iff $M_{i,j} = 1$.
   - Fan-in-$1$ arithmetic gates (e.g., output gates) are permitted by L273 and L283 (trivial depth-1 circuit of size $|A|$); moreover, even under a hypothetical ban on fan-in-$1$ arithmetic gates, all Layer-1 gates in Lemma 3 for `PARTITION_24` have fan-in $\in [2, 9]$, all Layer-2 gates have fan-in $q + 1 \ge 3$, and because all $25$ rows of $B \otimes B$ are distinct, any fan-in-$1$ Layer-3 output gate could be merged into its unique Layer-2 predecessor without collapsing distinct outputs, strictly reducing wire count.
2. **Binary / partition rank $\mathrm{rank}_{\mathrm{SUM}}(B)$ (`L366`):**
   - Verified verbatim: minimum $r$ such that $B = P Q^\top$ over $(\mathbb{N}, +, \cdot)$, equivalently minimum number of pairwise disjoint all-1 rectangles partitioning the $1$-entries of $B$.
3. **Kronecker product convention (`L347–363`):**
   - Verified: $x \mapsto (B \otimes A) x$ matches $X \mapsto A X B^\top$ under column-stacking $x_{b, j} = X_{j, b}$, i.e., $(B \otimes A)_{(a, i), (b, j)} = B_{a, b} A_{i, j}$. Standard Kronecker product is strictly associative entry-by-entry: $B \otimes (B \otimes H_q) = (B \otimes B) \otimes H_q$ and $(I_N \otimes B) \otimes (B \otimes H_q) = I_N \otimes ((B \otimes B) \otimes H_q)$.
4. **Verbatim open question (`Section 3.3`, `L395–397`):**
   - Quoted verbatim in both `TARGET.md` (L33) and `COUNTEREXAMPLE.md` (L6):
     > *"Do we have $C_{\mathrm{SUM}}(B \otimes A) \geq \mathrm{rank}_{\mathrm{SUM}}(B) \cdot C_{\mathrm{SUM}}(A)$ for all $A$, $B$?"*
   - In `1304.0513` (L207, L340, L366, L409), matrices are taken to be square of the same dimension $n \times n$. `COUNTEREXAMPLE.md` refutes **both**:
     - the unequal-size square form $(B, A_q)$ ($5 \times 5$ and $124{,}035 \times 124{,}035$ at $q = 157$), and
     - the equal-size square form $(\widetilde{B}_q, A_q) = (I_N \otimes B, B \otimes H_q)$ (both $124{,}035 \times 124{,}035$ at $q = 157$).
   - Both matrices have **no zero rows, no zero columns, and all rows and columns pairwise distinct**.
5. **Scope honesty (`TARGET.md` & `COUNTEREXAMPLE.md`):**
   - `TARGET.md` clearly separates the two open problems from `1304.0513`: (i) Main Separation Conjecture $\operatorname{gap}_{\mathrm{SUM}/\mathrm{OR}}(n) = n^{1 - o(1)}$ (`L255–256`) and (ii) Kronecker Direct-Sum Open Question (`L395–397`).
   - `COUNTEREXAMPLE.md` explicitly and accurately states in its header (L1, L5–10) and Section 5 (L206–208) that **only** the Kronecker Direct-Sum question (`L395–397`) is settled and that $\operatorname{gap}_{\mathrm{SUM}/\mathrm{OR}}(n) = n^{1 - o(1)}$ (`L255–256`) remains **open**.

---

## 2. Hostile Mathematical Audit of Every Lemma, Theorem, and Proposition

- **Lemma 1 (Projective plane incidence matrix $H_q$):** **PASS.**
  - For every prime power $q \ge 2$, the normalized vectors $(1, a, b), (0, 1, b), (0, 0, 1)$ exhaust all $N = q^2 + q + 1$ one-dimensional subspaces of $\mathbb{F}_q^3$. Because the standard dot product $\mathbf{v} \cdot \mathbf{u}$ has Gram matrix $I_3$ ($\det = 1 \neq 0$ in every characteristic), $\mathbf{v} \mapsto \mathbf{v}^\perp$ is a bijection onto $2$-dimensional subspaces, every row and column of $H_q$ has weight $q + 1 \ge 3$, $|H_q| = (q + 1) N$, and any two distinct rows share $\dim(L_1 \cap L_2) = 1$, i.e. exactly one $1$-column, proving $(1, 1)$-freeness.
- **Lemma 2 ($(1, 1)$-free tensor lower bound $C_{\mathrm{SUM}}(M \otimes H) \ge \mathrm{rank}_{\mathrm{SUM}}(M) \cdot |H|$):** **PASS.**
  - Audited against all adversarial DAG topologies: arbitrary depth $\ge 3$, direct input-to-output wires (length-$0$ path $v = y_{a, i}$), output gates feeding other output gates ($y_{a, i} \leadsto y_{a', i}$ when $M_a \subseteq M_{a'}$), dead/unused gates, hypothetical empty-support gates, and multi-edges (impossible on any active input-to-output path by unambiguity).
  - Crucially, `COUNTEREXAMPLE.md` explicitly imposes both hypotheses needed to ensure $y_{a, i} \notin F$ for all $(a, i)$ — namely, $M$ has no zero rows and every row of $H$ has weight $\ge 2$ (tightening an unstated edge case in `1304.0513`'s own proof of Theorem `thm:st-free-lb` where $|A_i| \le t$ would put outputs inside $F$).
  - Verified all three steps: (1) monotonicity of membership in $F$ along any path forces a unique edge $w \in W$ on each unique $x_{b, j} \leadsto y_{a, i}$ path; (2) $v \notin F$ forces two distinct $j_1 \neq j_2$ in the $[N]$-projection of $\mathrm{supp}(v)$, so $(1, 1)$-freeness of $H$ forces pairwise disjointness of $W(1), \dots, W(N)$; (3) $u \in F$ forces pairwise disjointness of $\{W_j(i) : j \in H_i\}$, and unambiguity plus uniqueness of the $W$-edge forces $\{R_j(w) : w \in W_j(i)\}$ to be an exact pairwise-disjoint all-1 rectangle partition of $M$, giving $|W_j(i)| \ge \mathrm{rank}_{\mathrm{SUM}}(M)$ and summing to $|\mathcal{C}| \ge |W| \ge \mathrm{rank}_{\mathrm{SUM}}(M) \cdot |H|$.
- **Lemma 3 (3-layer unambiguous `SUM`-circuit upper bound $R |H| + (|P| + |Q|) N$):** **PASS.**
  - Verified: strictly layered simple DAG on disjoint vertex layers of sizes $nN, RN, RN, mN$; no duplicate edges; in-degree-$0$ vertices are precisely the $nN$ inputs $x_{b, j}$; every Layer-1, Layer-2, and Layer-3 vertex has in-degree $\ge 1$ because $Q$ has no zero columns and $H, M$ have no zero rows; exact wire count $|Q|N + R|H| + |P|N$; exact integer path count from $x_{b, j}$ to $y_{a, i}$ is $\sum_{c=1}^R P_{a, c} H_{i, j} Q_{b, c} = (PQ^\top)_{a, b} H_{i, j} = (M \otimes H)_{(a, i), (b, j)} \in \{0, 1\}$.
- **Lemma 4 ($\mathrm{rank}_{\mathrm{SUM}}(B) = 5$):** **PASS.**
  - Checked all five cases $a \in \{0, 1, 2, 3, 4\}$ line by line, including rectangles supported only on Row $5$ ($U_t = \{5\}$): $T = B[\{1, 2, 3, 4\}, [5]]$ is the vertex-edge incidence matrix of $K_4 \setminus \{34\}$, hence $(1, 1)$-free with $|T| = 10$, column weights $2$, and row weights $(3, 3, 2, 2)$. Every case reaches an airtight contradiction.
  - Independently verified via meet-in-the-middle over all $81$ nonempty all-1 rectangles of $B$: zero partitions of size $\le 4$ exist.
- **Lemma 5 (Explicit 24-rectangle partition of $B \otimes B$ with $|P| = 59, |Q| = 98, |P| + |Q| = 157$):** **PASS.**
  - Parsed all $24$ rows directly from the markdown table in `COUNTEREXAMPLE.md` (L148–171), confirmed exact identity with `PARTITION_24` in `verify.py`, verified $P Q^\top = B \otimes B$ over $\mathbb{Z}$ across all $625$ entries (zero overlaps, all $225$ ones hit exactly once, all $400$ zeros hit $0$ times), $|P| = 59$, $|Q| = 98$, $|P| + |Q| = 157$, $|U_c| \ge 1$, $|V_c| \ge 2$, and no zero rows/columns.
- **Theorem 1, Theorem 2, and Section 4 Numerics:** **PASS.**
  - Theorem 2 squeeze-theorem argument is exact: for any $B \in \{0, 1\}^{m \times m}, A \in \{0, 1\}^{k \times k}$ with no zero rows or columns, optimal factorizations $A = P_A Q_A^\top$ and $B \otimes A = P_{BA} Q_{BA}^\top$ are $\{0, 1\}$-valued with no zero columns, so Lemmas 1–3 squeeze $C_{\mathrm{SUM}}(B \otimes A_q) / (\mathrm{rank}_{\mathrm{SUM}}(B) C_{\mathrm{SUM}}(A_q))$ to $\mathrm{rank}_{\mathrm{SUM}}(B \otimes A) / (\mathrm{rank}_{\mathrm{SUM}}(B) \mathrm{rank}_{\mathrm{SUM}}(A))$ as prime power $q \to \infty$.
  - Theorem 1: verified primality of $q = 157$, $N = 157^2 + 157 + 1 = 24{,}807$, $5N = 124{,}035$, $|H_{157}| = 158 \cdot 24{,}807 = 3{,}919{,}506$, $\mathrm{rank}_{\mathrm{SUM}}(I_N \otimes B) = 5N$ (every all-1 rectangle lies in one diagonal block), and exact inequalities:
    - Unequal-size $(B, A_{157})$: $97{,}962{,}843 < 97{,}987{,}650$ (gap $24{,}807$ wires).
    - Equal-size $(\widetilde{B}_{157}, A_{157})$: $2{,}430{,}164{,}246{,}301 < 2{,}430{,}779{,}633{,}550$ (gap $615{,}387{,}249$ wires).
  - Parenthetical remark (L56) on Obuchi's $\lim_k \mathrm{rank}_{\mathrm{SUM}}(B^{\otimes k})^{1/k} = 4 \implies \inf_{A, B} C_{\mathrm{SUM}}(B \otimes A) / (\mathrm{rank}_{\mathrm{SUM}}(B) C_{\mathrm{SUM}}(A)) \le 4/5$: verified mathematically (via Theorem 2 applied to $(B, B^{\otimes k} \otimes H_q)$ and telescoping $\prod_{k=1}^{K-1} \mathrm{rank}_{\mathrm{SUM}}(B^{\otimes(k+1)})/\mathrm{rank}_{\mathrm{SUM}}(B^{\otimes k})$); none of Theorems 1–2 depend on external literature.
- **Section 5 (Unambiguous $T$-Frontier Partition & Single-Threshold Barrier):** **PASS.**
  - Verified both parts: Part 1 follows from monotonicity of $|\mathrm{supp}(\cdot)|$ and unambiguity; Part 2 holds across both regimes $T < \min_t |L_t|$ (splitting each column into $\le k$ disjoint $1$-wide pieces inside its $k$ planted $R_{t_r}$ sets, each contained in width-$(>T)$ rectangle $R_{t_r} \times L_{t_r}$) and $T \ge \min_t |L_t|$ (splitting each weight-$(>T)$ row into $\lceil |M_{i, \cdot}| / T \rceil = O(\log N)$ height-$1$ blocks of width $\le T$).

---

## 3. Mechanical & AST Verification

1. **Official script execution:** Ran `.venv/bin/python -u targets/find-1304.0513-sum-or-gap/verify.py` -> **EXIT 0**, all 6 checks passed:
   - `CHECK_1_AST_ZERO_FLOAT_AND_TRUEDIV_OK`
   - `CHECK_2_EXACT_RANK_SUM_B_EQ_5_PASS`
   - `CHECK_3_EXACT_24_PARTITION_PASS`
   - `CHECK_4_EXHAUSTIVE_PG2_SMALL_PRIMES_PASS`
   - `CHECK_5_EXPLICIT_DAG_CIRCUIT_q=2_PASS` and `q=3_PASS`
   - `CHECK_6_Q157_CONCRETE_COUNTEREXAMPLE_PASS`
2. **Independent AST audit of `verify.py`:** Confirmed ZERO float literals, ZERO `float()` / `truediv` calls, ZERO `ast.Div` (`/` or `/=`), pure stdlib imports only (`ast`, `pathlib.Path`, `itertools.permutations`). Every docstring claim (L10–29) matches code behavior, including exactness of the `by_bit[lsb]` pruning condition (since `lsb` is the minimum set bit of `rem_mask`, any subset `em <= rem_mask` containing `lsb` must have `lsb` as its own lowest set bit).
3. **Independent in-memory adversarial checks (no scratch files created):**
   - Parsed `COUNTEREXAMPLE.md` Lemma 5 table directly and verified exact match with `verify.py` `PARTITION_24` and $P Q^\top = B \otimes B$ over $\mathbb{Z}$.
   - Verified $\mathrm{rank}_{\mathrm{SUM}}(B) = 5$ independently by meet-in-the-middle over all $81$ nonempty all-1 rectangles of $B$ (no $\le 4$-partition exists).
   - Built explicit simple DAGs directly from $(P, Q, H_q)$ for $q \in \{2, 3, 5\}$ ($175 \times 175$, $325 \times 325$, $775 \times 775$): confirmed zero duplicate edges, strict topological ordering, exact in-degree-$0$ set equal to the $25N$ inputs, exact wire counts ($1{,}603$; $3{,}289$; $9{,}331$), and exact integer path counts matching $B \otimes (B \otimes H_q)$ entry-by-entry.
   - Verified equal-size Kronecker associativity $(I_7 \otimes B) \otimes (B \otimes H_2) = I_7 \otimes ((B \otimes B) \otimes H_2)$ entry-by-entry.
   - Verified primality of $157$, all Section 4 integers, and cross-product unique intersection on $5{,}000$ random distinct line pairs in $\mathrm{PG}(2, 157)$.

---

## 4. Non-Blocking Expository Notes (Optional Polish)

None of the following affect mathematical correctness or validity of the refutation:
1. **Theorem 1(3) equality justification (`COUNTEREXAMPLE.md` L49, L188):** The proof of Theorem 1 shows the upper bound $\le 24/25$ for both $(B, A_q)$ and $(\widetilde{B}_q, A_q)$, while the equality of the two $\limsup$s relies on $C_{\mathrm{SUM}}(I_N \otimes X) = N \cdot C_{\mathrm{SUM}}(X)$ (true by monotonicity, `1304.0513` Eq. (3) L354–357, since gates with nonempty support cannot feed two disjoint diagonal blocks). Adding a one-sentence citation/justification makes Proof of Theorem 1 completely explicit.
2. **Question label (`COUNTEREXAMPLE.md` L6):** `journal-article_flatten.tex` L30/L395 uses the unnumbered theorem environment `Direct sum question` rather than "Question 1" (the quoted statement is verbatim).
3. **Inline comment typo (`verify.py` L119):** The inline comment says `det(T[:, :4]) = -2`, whereas the docstring (L14) and assertion (L126) correctly state `+2`.
4. **Internal name in Section 5 (`COUNTEREXAMPLE.md` L208) & legacy path (`TARGET.md` L51):** `COUNTEREXAMPLE.md` L208 mentions internal agent name `scout-7` in its Section 5 remark on the still-open conjecture, and `TARGET.md` L51 has a legacy macOS `file:///Users/kolinhuang/...` link.
