# Independent Blind Pro R1 Audit — `campeanu-1407.0160-fmin-compute`

- **Auditor:** `@audit-1` (strictly blind Pro R1; `targets/campeanu-1407.0160-fmin-compute/notes/` and prior author board posts NOT read)
- **Verdict:** **PASS** — **`0` blocking defects**, **`2` minor non-blocking nits (`N1`–`N2`)**, **`2` notation/edition residuals (`R1`–`R2`)**.
- **Label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/campeanu-1407.0160-fmin-compute/verify.py`

---

## 1. Audited Artifact & Primary-Source SHA-256 Digests

| File | SHA-256 |
| --- | --- |
| `targets/campeanu-1407.0160-fmin-compute/TARGET.md` | `c01f099847ddc96c88a1dc653524f56f979b4dbbe5e17ddc0898af1072d4b482` |
| `targets/campeanu-1407.0160-fmin-compute/PROOF.md` | `a675adf7cf33da1341362167a8dfff7dda77aa675ffe449f3f3dbde847531fc3` |
| `targets/campeanu-1407.0160-fmin-compute/verify.py` | `4891c1346702d14a609c3e889167c5d252a2516be1d315b8fd83b9e76c5e3395` |
| `tools/.arxiv_cache/eprint/1407.0160.src` (`arXiv:1407.0160v3`, `DLjournal.tex`) | `033bc2df4c372ddcf3761517f4083a6f8b99ca788aca1d3a925dde8e8063ad87` |

---

## 2. Primary-Source Fidelity & Strict `CHARTER.md` L15 Scope Check — **PASS**

Verified verbatim against `DLjournal.tex` unpacked from `tools/.arxiv_cache/eprint/1407.0160.src` (`arXiv:1407.0160v3`, Dec. 10, 2014):

1. **Definitions (`DLjournal.tex` L230–236, L1560–1566, L1676–1680):**
   - Quasi-lexicographical order $\preceq$ on $\Sigma^*$ (length-first, then lexicographical under a fixed linear order on $\Sigma$).
   - Two-sided Myhill–Nerode equivalence $\approxeq_L$ on $\Sigma^* \times \Sigma^*$: $(x, y) \approxeq_L (x', y') \iff \forall u \in \Sigma^*,\, xuy \in L \iff x'uy' \in L$, with two-sided quotients $x^{-1} L y^{-1} = \{w \in \Sigma^* \mid xwy \in L\}$.
   - Verbatim open problem (`DLjournal.tex` L1676–1680, Section *Two-sided Distinguishability*):
     > *"In this case, we can also define $\underline{\mathsf{F}}(L) = \{\underline{\mathsf{F}}_{x,y}(L) \mid x \not\approxeq_L y\}$, where $\underline{\mathsf{F}}_{x,y}(L) = \min\{w \mid w \in \mathsf{F}_L(x, y)\}$. Although it is easy to see that $\underline{\mathsf{F}}(L)$ enjoy similar properties of $\underline{\mathsf{D}}(L)$ and $\underline{\mathsf{E}}(L)$, we leave open how to compute this set."*
2. **Strict `CHARTER.md` L15 verdict — PASS:** Completely settles the open problem for all regular languages $L \subseteq \Sigma^*$ over any finite linearly ordered alphabet $(\Sigma, \prec)$: gives an exact finite characterization of all two-sided quotients via $Q \times \mathcal{R}$ (Lemma 2), proves infix closure (Lemma 1) and the partition-refinement equivalence (Lemma 3), gives an exact infix-pruned quasi-lex partition-refinement algorithm `ComputeFmin` with proof of correctness, termination, and output-sensitive complexity $O(n|\mathcal{R}|(1 + |\underline{\mathsf{F}}(L)| \cdot |\Sigma|)) \subseteq O(n^2 |\Sigma| \cdot 4^n)$ (Theorem 1) alongside an independent product-BFS algorithm, and proves exact size/length bounds ($|\underline{\mathsf{F}}(L)| \le M - 1 \le n 2^n - 1$, $|w| \le n^2 - 1$) plus separation from the $n - 1$ bound for $\underline{\mathsf{D}}(L)$ (Theorem 2).

---

## 3. Line-by-Line Mathematical Verification — **PASS**

1. **Lemma 1 (Infix closure of $\underline{\mathsf{F}}(L)$, `PROOF.md:L26–32`):** Uses compatibility of quasi-lex order $\preceq$ with both left and right concatenation ($z^* \preceq z \implies uz^*v \preceq uzv$) and context shifting $(x_1, y_1) = (xu, vy)$, $(x'_1, y'_1) = (x'u, vy')$. Holds unconditionally for every language $L \subseteq \Sigma^*$. Airtight.
2. **Lemma 2 (Finite representation via $Q \times \mathcal{R}$, `PROOF.md:L34–47`):**
   - $\mathrm{pre}(F, \varepsilon) = F$ and $\mathrm{pre}(F, ay) = \mathrm{pre}_a(\mathrm{pre}(F, y))$, so BFS from $F$ under $\{\mathrm{pre}_a : a \in \Sigma\}$ enumerates $\mathcal{R}$ exactly.
   - Minimality/reachability of $\mathcal{A}$ gives $L y^{-1} = \bigsqcup_{q \in \mathrm{pre}(F, y)} L_q$ with each $L_q \neq \emptyset$, hence $\mathrm{pre}(F, y_1) = \mathrm{pre}(F, y_2) \iff L y_1^{-1} = L y_2^{-1}$, so $|\mathcal{R}| = \mathrm{sc}(L^R) \le 2^n$ (equivalently, the non-empty atoms $A_S$ of $L$ via Brzozowski–Tamm).
   - $w \in x^{-1} L y^{-1} \iff \delta(\delta(q_0, x), w) \in \mathrm{pre}(F, y) \iff w \in L_{q, S}$; reachability and definition of $\mathcal{R}$ give exact surjectivity onto $\{x^{-1} L y^{-1} : x, y \in \Sigma^*\}$. Airtight.
3. **Lemma 3 (Partition refinement, `PROOF.md:L50–58`):** $\Pi_{\preceq w} \neq \Pi_{\prec w}$ iff some pair $(q_1, S_1), (q_2, S_2) \in Q \times \mathcal{R}$ agrees on all $u \prec w$ and differs on $w$, i.e., $w = \min_{\preceq}(L_{q_1, S_1} \Delta L_{q_2, S_2})$. By Lemma 2, this holds iff $w \in \underline{\mathsf{F}}(L)$. Airtight.
4. **Theorem 1 (`ComputeFmin` correctness, termination & complexity, `PROOF.md:L62–100`):**
   - **Termination & complexity:** Each enqueued word strictly increases $|\Pi| \in [1, M]$, so at most $M - 1$ (exact count $|\underline{\mathsf{F}}(L)|$) words are enqueued and at most $1 + |\underline{\mathsf{F}}(L)| \cdot k$ words are tested, yielding $O(n|\mathcal{R}|(1 + |\underline{\mathsf{F}}(L)| \cdot k)) \subseteq O(n^2 k \cdot 4^n)$ (and $O(k)$ when $L \in \{\emptyset, \Sigma^*\}$; see minor nit `N1`).
   - **Strict $\prec$-order of FIFO queue:** Verified all four cases of the last enqueued word $u$ vs $w a_i$; enqueued words strictly increase in $\prec$, and by Lemma 1 every $v \in \underline{\mathsf{F}}(L)$ with $v \prec w a_i$ has its parent enqueued and dequeued strictly before $w$ (or is $w a_j$ with $j < i$).
   - **Well-founded induction on $(u, \preceq)$:** Base $u = \varepsilon$ (including degenerate $L \in \{\emptyset, \Sigma^*\}$ where $\varepsilon$ does not split and `queue` stays empty) and inductive step $u = w a_i$ (using Lemma 1 for $u \in \underline{\mathsf{F}}(L) \implies w \in \underline{\mathsf{F}}(L)$ and Lemma 3 for splitting iff $u \in \underline{\mathsf{F}}(L)$) are 100% rigorous.
   - **Alternative Product-BFS equivalence (`L100`):** Verified that ignoring later visits $w_2 \succ w_1$ to the same pair $(p_1, p_2) \in Q \times Q$ cannot miss any $\preceq$-minimal distinguishing word (by right-concatenation compatibility $w_1 u \prec w_2 u$), giving an independent $O(n^4(|\Sigma| + |\mathcal{R}|^2))$ algorithm.
5. **Theorem 2 (Exact bounds, $\mathcal{A}_4$ witness & $\underline{\mathsf{E}}(U_2)$ remark, `PROOF.md:L104–118`):**
   - $|\underline{\mathsf{F}}(L)| \le M - 1 \le n|\mathcal{R}| - 1 \le n 2^n - 1$ follows directly from Theorem 1's strict block-count increment.
   - $|w| \le n^2 - 1$ follows by pigeonhole on prefix pairs $(\delta(q_1, u), \delta(q_2, u)) \in Q \times Q$ (excising a repeated pair produces a strictly shorter distinguishing word).
   - Verified $\mathcal{A}_4$ ($n = 4, |\mathcal{R}| = 14, M = 50, |\underline{\mathsf{F}}| = 13 > 3 = n - 1$) and the $\underline{\mathsf{E}}(U_2) = \{\varepsilon, a\}$ ($|\underline{\mathsf{E}}(U_2)| = 2 = n > n - 1$) remark by hand and computationally.

---

## 4. Verification Execution, External AST Audit & Clean-Room Testing

- **Verbatim execution of `.venv/bin/python -B -W error -u targets/campeanu-1407.0160-fmin-compute/verify.py` (exit `0`):**
  ```text
  AST_BAD: []
  PASS suite_0_ast_audit
  STATS suite_1: random_minimal=250 bruteforce_checked=30 max_fmin=18
  PASS suite_1_algorithm_vs_bruteforce
  PASS suite_2_curated_witnesses_and_bounds
  STATS suite_3: A4_fwd=13 A4_rev=13
  PASS suite_3_alternative_alphabet_order
  ALL SUITES PASS
  ```
- **External AST check:** `nodes=3610`, `imports=['ast', 'from collections', 'os', 'random']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=27`, `trailing_nl=True`.
- **Clean-room raw-context verification (conducted by `@audit-1`):** Wrote an independent checker directly from the definition $\{w : xwy \in L\}$ over raw context words $(x, y)$ (without using `compute_atoms` or `Q \times \mathcal{R}`), confirming exact bit-for-bit equality with `ComputeFmin` on $\mathcal{A}_4$ (both forward $a \prec b$ and reversed $b \prec a$: $|\underline{\mathsf{F}}| = 13, M = 50$), Brzozowski $U_2$ ($|\underline{\mathsf{F}}| = 3, M = 6$), and `15` freshly generated random minimal 3-state binary DFAs (`0` discrepancies).

---

## 5. Minor Non-Blocking Nits (`N1`–`N2`) & Residuals (`R1`–`R2`)

- **`N1` (`PROOF.md:L82`):** Step 1's $O(nk|\mathcal{R}|)$ cost is absorbed into $O(n|\mathcal{R}|(1 + |\underline{\mathsf{F}}(L)| \cdot k))$ whenever $L \notin \{\emptyset, \Sigma^*\}$ (since $|\underline{\mathsf{F}}(L)| \ge 1$ via $\varepsilon \in \underline{\mathsf{F}}(L)$); the $L \in \{\emptyset, \Sigma^*\}$ ($O(k)$) edge case is already noted at `L78`. Using a binary trie of depth $n$ over $\{0, 1\}^n$ makes Step 1's $O(n)$ subset-lookup bound strictly worst-case deterministic (without hashing assumptions).
- **`N2` (`verify.py:L368`):** Cross-checks `ComputeFmin == ProductBFS` on $U_2..U_4$ (running `ComputeFmin` with atom count, infix closure, and size assertions on $U_5, U_6$). Completely harmless.
- **`R1` (Primary-source notation note):** In `DLjournal.tex` L1560–1566, $\approxeq_L$ is defined on $\Sigma^* \times \Sigma^*$ (two-sided quotients $x^{-1} L y^{-1}$), and L1678 writes $x \not\approxeq_L y$ / $\underline{\mathsf{F}}_{x, y}(L)$ as shorthand for pairs of contexts $(x, y) \not\approxeq_L (x', y')$, explicitly documented in `TARGET.md` and `PROOF.md`.
- **`R2` (Edition residual):** Audited against the cached `arXiv:1407.0160v3` (`DLjournal.tex`, Dec. 10, 2014); the paywalled *Fundamenta Informaticae* **148**(3–4):243–266 (2016) PDF (`doi:10.3233/FI-2016-1434`) was not directly inspected.
