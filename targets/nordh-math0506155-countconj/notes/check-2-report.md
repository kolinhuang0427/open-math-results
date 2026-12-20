# `check-2` Report — `nordh-math0506155-countconj`

**Verdict: `PASS`** (zero blocking defects, zero minor defects).

## 1. Primary Source & Statement Verification

Extracted `tools/.arxiv_cache/eprint/math_0506155.src` (`perfskolrevised.tex`, 1,375 lines):

- **Numbering (`perfskolrevised.tex` L175–545):** Section 3 (`\section{Enumerative aspects}`, L361) contains `\begin{conj} ... \label{countconj}` (L542–545), which is the 4th `\begin{conj}` in the paper and item #13 in the shared `elsart` theorem counter (matching `TARGET.md` L16 verbatim).
- **Verbatim conjecture (`perfskolrevised.tex` L541–545):**
  > Moreover, the following conjecture is strongly suggested by the data in Table \ref{nrskol}.
  > `\begin{conj}`
  > The number of perfect Skolem-type sequences of order $n$ is always of the form $4k +1$.
  > `\label{countconj}`
  > `\end{conj}`
  Exact match with `TARGET.md` L19–25 and `PROOF.md` L7.
- **Definitions & Table `\ref{nrskol}` (`perfskolrevised.tex` L137–169, L432, L470–485):** Ordinary-set perfect Skolem-type sequence definition matches `TARGET.md` L27 and `PROOF.md` L9 verbatim. All 13 entries of Table `\ref{nrskol}` (`1, 1, 5, 29, 145, 957, 8397, 85169, 944221, 11639417, 160699437, 2430145085, 39776366397`) match `TARGET.md` L27 verbatim.
- **`CHARTER.md` L15 compliance:** **YES.** Complete, unconditional, self-contained proof (**TRUE**) for all integers $n \ge 1$ (and trivially $n = 0$).

## 2. Line-by-Line Analytical Verification

- **Lemma 1 (`PROOF.md` L15–32):** $\mu(\pi) = \prod_{C \in \pi} (-1)^{|C|-1}(|C|-1)!$. Base cases $S(0)=1, S(1)=1, S(2)=0$; for $s \ge 3$, grouping by the block $R \ni 1$ leaves only $|R|=s$ and $|R|=s-1$ ($s-1$ choices), yielding $(-1)^{s-1}(s-1)! + (s-1)(-1)^{s-2}(s-2)! = 0$. Factorization over blocks of $\tau$ gives $\prod_{j=1}^q S(|B_j|) = \mathbf{1}[\tau = \hat{0}]$. **Exact.**
- **Lemma 2 (`PROOF.md` L36–64):** Checked all cases $k = 0, 1$, and $k \ge 2$ for disjoint $A, B \subset \mathbb{Z}$, $|A|=|B|=k, m = \lfloor k/2 \rfloor$:
  - Möbius expansion $c_{\mathrm{abs}}(A, B) = \sum_{\pi \in \Pi(A)} \mu(\pi) N(\pi)$ kills blocks $|C| \ge 3$ ($\mu$ even) and $s \ge 2$ singletons ($s! \mid N(\pi)$), leaving only $m$-edge partial matchings $P$ of $A$ ($s \in \{0,1\}$).
  - For each pair $p_j = \{a_1 < a_2\}$ and $q_j = \{b_1 < b_2\}$: `(a_1,a_2)->(b_1,b_2)` works iff $a_2-a_1=b_2-b_1$ or $a_1+a_2=b_1+b_2$; `(a_1,a_2)->(b_2,b_1)` works iff $a_1+a_2=b_1+b_2$ (since $a_2-a_1 > 0 > b_1-b_2$). Mutual exclusivity holds because adding the two equalities gives $2a_2 = 2b_2$, contradicting $A \cap B = \emptyset$. Hence the count per block is $2$ (if $a_1+a_2=b_1+b_2$), $1$ (if $\mathrm{diff}(p_j)=\mathrm{diff}(q_j)$), or $0$ — i.e., $\mathbf{1}[\mathrm{diff}(p_j)=\mathrm{diff}(q_j)] \pmod 2$.
  - Grouping ordered tuples $(q_1,\dots,q_m)$ by unordered $Q$ multiplies by $\prod_d (\mathrm{mult}_D(d))! \equiv \mathbf{1}[D \text{ has no repeats}] \pmod 2$. **Exact.**
- **Lemma 3 (`PROOF.md` L68–79):** Reflection $\rho(x) = n+1-x$ on $[n]$ ($n \ge 1$) is a difference-preserving involution. Any fixed pair $(P_1, P_2)$ has $\rho(e) = e$ for every edge (since differences within $P_1$ and within $P_2$ are distinct), forcing $P_1, P_2 \subseteq C_n = \{\{a, n+1-a\} : 1 \le a \le \lfloor n/2 \rfloor\}$. Since $|P_1|+|P_2| = r+m = \lfloor n/2 \rfloor = |C_n|$ and $P_1, P_2$ are vertex-disjoint, $P_1 \sqcup P_2 = C_n$, matching $S_n = \{n+1-2a : 1 \le a \le \lfloor n/2 \rfloor\}$ bijectively and uniquely (including $n=1 \implies S_1 = \emptyset, V_1(\emptyset,\emptyset) = 1$). **Exact.**
- **Theorem 1 (`PROOF.md` L83–130):**
  - Parity split $E = \{2,4,\dots,2n\}, O = \{1,3,\dots,2n-1\}$ gives $|D_E| = |D_O| = r \in [0, \lfloor n/2 \rfloor]$ with $D_E \cap D_O = \emptyset$.
  - Case 1 ($r=0$): induction on $n \ge 1$ forcing $\{1,2n\}$ uniquely yields $f_n(\emptyset,\emptyset) = 1$. **Exact.**
  - Case 2 ($r \ge 1$): `EO` differences (odd) never collide with `EE`/`OO` differences (even); $k = n - 2r \ge 0$, $m = \lfloor k/2 \rfloor = \lfloor n/2 \rfloor - r$. Applying Lemma 2, exchanging finite sums, and pulling back via $\phi_E(j)=2j, \phi_O(j)=2j-1$ yields $f_n(D_E, D_O) \equiv \sum_{\widetilde{D}} V_n(\widetilde{D}_E, \widetilde{D}) V_n(\widetilde{D}_O, \widetilde{D}) \pmod 2$. By Lemma 3, any odd term forces $\widetilde{D}_E = S_n \setminus \widetilde{D} = \widetilde{D}_O$, contradicting $D_E \cap D_O = \emptyset$ and $|D_E| = r \ge 1$. Hence $f_n(D_E, D_O) \equiv 0 \pmod 2$.
  - Reversal $i \mapsto 2n+1-i$ swaps $E$ and $O$ while preserving differences, pairing distinct $(D_E, D_O) \leftrightarrow (D_O, D_E)$ with combined contribution $2 f_n(D_E, D_O) \equiv 0 \pmod 4$. Thus $|\mathcal{S}_n| \equiv 1 \pmod 4$ for all $n \ge 1$ (and $|\mathcal{S}_0| = 1$). **Exact.**

## 3. Independent Zero-Float Verification & Author Script

- **Independent script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_nordh0506.py` (written purely from `perfskolrevised.tex` and `PROOF.md`, before reading `verify.py`). Verifies Lemma 1 for all $k=1..5$ and all partitions $\tau$, Lemma 2 on $13$ disjoint pairs up to $k=5$, Lemma 3 for all $n=1..8$ and all $r+m=\lfloor n/2 \rfloor$, and exact enumeration of all perfect Skolem-type sequences for $n=1..7$ (matching Table `\ref{nrskol}` counts, $f_n(\emptyset,\emptyset)=1$, and evenness + reversal symmetry of all $0, 0, 2, 6, 16, 44, 118$ nonempty classes).
- **Run command:** `.venv/bin/python -B -W error -u` on both scripts — **both exit code `0`**:
  ```text
  [PASS] Lemma 1: Mobius inversion on Pi_k for all k=1..5 (all partitions tau)
  [PASS] Lemma 2: c_abs(A,B) == sum M(A,D)M(B,D) (mod 2) on 13 disjoint pairs (k=0..5)
  [PASS] Lemma 3: exact V_n(U, W) == 1[U u W == S_n, disjoint] (mod 2) for all n=1..8, all r+m=floor(n/2)
  [PASS] n=1: |S_1|=1 (==1 mod 4), f(empty,empty)=1, all 0 nonempty classes even & rev-paired
  [PASS] n=2: |S_2|=1 (==1 mod 4), f(empty,empty)=1, all 0 nonempty classes even & rev-paired
  [PASS] n=3: |S_3|=5 (==1 mod 4), f(empty,empty)=1, all 2 nonempty classes even & rev-paired
  [PASS] n=4: |S_4|=29 (==1 mod 4), f(empty,empty)=1, all 6 nonempty classes even & rev-paired
  [PASS] n=5: |S_5|=145 (==1 mod 4), f(empty,empty)=1, all 16 nonempty classes even & rev-paired
  [PASS] n=6: |S_6|=957 (==1 mod 4), f(empty,empty)=1, all 44 nonempty classes even & rev-paired
  [PASS] n=7: |S_7|=8397 (==1 mod 4), f(empty,empty)=1, all 118 nonempty classes even & rev-paired
  ALL INDEPENDENT CHECK-2 SUITES PASSED
  === AUTHOR VERIFY ===
  PASS: Lemma 1 (Mobius function on Pi_k) verified for all 1 <= k <= 5
  PASS: Lemma 2 (c_abs mod 2 factorization) verified on 251 disjoint pairs (0 <= k <= 4)
  PASS: Lemma 3 (V_n(U, W) mod 2) verified for 1 <= n <= 7 (232 (U, W) pairs incl. overlapping)
  PASS: n=1 total=1 (mod 4 = 1), 0 nonempty (D_E, D_O) classes all even and reversal-symmetric
  ... (n=2..7 matching exact counts 1, 5, 29, 145, 957, 8397) ...
  ALL CHECKS PASSED
  ```
- **External AST audit** (checking for `float` constants/calls, `ast.Div`, `ast.Pow`, `pow`, and `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`/`cmath`/`statistics` imports):
  ```text
  check2_nordh0506.py: bad=[]
  verify.py: bad=[]
  ```
