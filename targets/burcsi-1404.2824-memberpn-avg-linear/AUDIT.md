# Independent Blind Pro Audit — `burcsi-1404.2824-memberpn-avg-linear`

- **Auditor:** `@audit-1` (strictly blind Pro R1, `auto` / Gemini Pro Next; inspected only primary source `tools/.arxiv_cache/eprint/1404.2824.src` [`PNF_enumeration_arxiv.tex`, 807 lines], 2020 journal restatement `tools/.arxiv_cache/eprint/2003.03222.src` [`Final_JV_genalgo-els_final.tex`, 1215 lines], `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/` or prior author board posts; modified no author files)
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/burcsi-1404.2824-memberpn-avg-linear/verify.py`
- **Exact File Digests (SHA-256):**
  - `targets/burcsi-1404.2824-memberpn-avg-linear/TARGET.md`: `3549cfbe1640d53af15b221f97a0df45ad90f1b29d2ec7fb6d27dfbd28ce1e3c` (`3549cfbe`)
  - `targets/burcsi-1404.2824-memberpn-avg-linear/PROOF.md`: `19ffcf781fc6194fe92b1cab58a19cb550fb069de1eaaf8f0649d732345d38a8` (`19ffcf78`)
  - `targets/burcsi-1404.2824-memberpn-avg-linear/verify.py`: `9b796096c17e8e8a266170b01c559c3ed4b93724141aa990c66397716f0ce91f` (`9b796096`)
  - `tools/.arxiv_cache/eprint/1404.2824.src`: `0568e11f5b1d078a2ee28d708cdb7f2c6cdd8d04e4e2c35eeed4b53abe2a34b1` (`0568e11f`)
  - `tools/.arxiv_cache/eprint/2003.03222.src` (2020 *TCS* restatement): `2bf1e7e555e55ec7edf56368d17f2158066221890b0d976f2ab6ef261ba6e009` (`2bf1e7e5`)

---

## 1. Statement Fidelity Against Primary Sources (`1404.2824v1` & `2003.03222v2`)

Checked verbatim against both `PNF_enumeration_arxiv.tex` (`1404.2824v1`, *FUN 2014*) and `Final_JV_genalgo-els_final.tex` (`2003.03222v2`, *TCS* **842**:86–99, 2020):

- **Verbatim Conjecture (`1404.2824v1` L627–629; `2003.03222v2` L833–835 & L880):**
  - `1404.2824v1`: *"The membership tester `MemberPN(w)` for prefix normal words [runs] in average case $O(n)$-time."*
  - `2003.03222v2`: *"The membership tester `MemberPNF(w)` for $\mathcal{L}_{\mathrm{PN}}$ runs in $O(n)$-time on average, where the average is taken over all words of length $n$."*
- **Exact Algorithm (`2003.03222v2` Algorithm `\ref{algo:member3}`, L849–864; `1404.2824v1` L591–622):**
  - Decomposes $w \in \{0, 1\}^n$ into maximal $1^*0^*$ blocks $(s_1, t_1)\cdots(s_c, t_c)$ in $O(n)$ time; rejects if for some $2 \le i \le c$, either $s_i > s_1$ (Test (a)) or ($s_{i-1} + t_{i-1} + s_i \le s_1 + t_1$ and $s_{i-1} + s_i > s_1$) (Test (b)); otherwise invokes a worst-case $O(n^2)$ membership tester.
- **Not settled in primary sources (`CHARTER.md` L15):** Explicitly left as an open conjecture in both 2014 and 2020 papers (in fact both papers observed the increasing Table (a) ratios `2.500..2.708` without noticing that `n M_a(n) / 2^n` is already uniformly bounded by a constant).

**Statement fidelity:** **EXACT MATCH.**

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

### Step 1: Exact Characterization and Soundness of Phase I (L17–32)
- **Verified** (with one minor parenthetical wording nit `N1` at `L24`).
- The unique $1^*0^*$ block decomposition covers all $w \in \{0, 1\}^n$ ($n \ge 1$), including $1^n$, $0^n$, and words starting with `0`.
- Partitioning survivors $S_a(n)$ of Test (a) (`s_i <= s_1` for all $i \ge 2$) by $s_1 \in \{0, \dots, n\}$: $s_1 = n$ gives $1^n$ (`1` word), and $s_1 = L \in \{0, \dots, n - 1\}$ forces $w = 1^L 0 u$ where $u \in \{0, 1\}^{n - L - 1}$ avoids $1^{L+1}$ (since the leading `0` separates $1^L$ from all runs of `1` in $u$). Setting $r = L + 1$ yields the exact disjoint-union identity `(1)`:
  $$M_a(n) = 1 + \sum_{r=1}^{n} a_r(n - r),$$
  and since Test (b) only adds rejections, $M(n) \le M_a(n)$.

### Step 2: Exponential Bound on $p_r(m) = a_r(m) / 2^m$ (L34–55)
- **Verified airtight.**
- For fixed $r \ge 1$ and $m \ge r$, every $u \in \{0, 1\}^m$ avoiding $1^r$ contains at least one `0`; splitting at its last `0` followed by $j - 1 \in \{0, \dots, r - 1\}$ trailing `1`s yields the exact partition recurrence $a_r(m) = \sum_{j=1}^r a_r(m - j)$, i.e., $p_r(m) = \sum_{j=1}^r 2^{-j} p_r(m - j)$.
- Strong induction for $p_r(m) \le 2 q_r^m$ with $q_r = 1 - 2^{-(r+1)} \in (0, 1)$:
  - Base $0 \le m \le r - 1$: Bernoulli's inequality gives $q_r^{r-1} \ge 1 - (r - 1)/2^{r+1} > 1 - 2^r / 2^{r+1} = 1/2$ (since $2^r \ge 1 + r > r - 1$ for all $r \ge 1$), so $2 q_r^m \ge 2 q_r^{r-1} > 1 = p_r(m)$ (including $r = 1, m = 0$).
  - Inductive step $m \ge r$: $2 q_r = 2 - 2^{-r} \ge 3/2 > 1$, so $\sum_{j=1}^r (2 q_r)^{-j} = \frac{1 - 2^{-r} q_r^{-r}}{1 - 2^{-r}} < 1$ because $0 < q_r < 1 \implies q_r^{-r} > 1$. Hence $p_r(m) < 2 q_r^m$.
- $1 - x \le e^{-x}$ gives $p_r(m) \le 2 \exp(-m \cdot 2^{-(r+1)})$.

### Step 3: Uniform Bound $n M_a(n) / 2^n < 50$ for All $n \ge 1$ (L57–74)
- **Verified airtight.**
- Splitting `(1)` divided by $2^n$ at $h = \lfloor n / 2 \rfloor$:
  1. Tail ($r > h$): $\sum_{r=h+1}^n 2^{-r} p_r(n - r) \le \sum_{r=h+1}^\infty 2^{-r} = 2^{-h}$ (verified at $n = 1, h = 0$ as well).
  2. Main sum ($1 \le r \le h$): $n - r \ge n/2 \implies (n - r) 2^{-(r+1)} \ge n \cdot 2^{-(r+2)} =: x_r$, so $n \sum_{r=1}^h 2^{-r} p_r(n - r) \le 8 \sum_{r=1}^h x_r e^{-x_r}$. Partitioning $A = \{n \cdot 2^k : k \in \mathbb{Z}\} = A_- \sqcup A_+$ at $1$ gives $\sum_{u \in A_-} u e^{-u} \le 2 u_0 \le 2$ (using $e^{-u} \le 1$, $u_0 \in (1/2, 1]$) and $\sum_{u \in A_+} u e^{-u} < 4/u_1 < 4$ (using $e^u > u^2/2$ for $u > 0$, $u_1 = 2 u_0 \in (1, 2]$), so $8 \sum_{r=1}^h x_r e^{-x_r} < 48$ (including the empty sum for $n = 1$).
  3. Small-$n$ terms: verified $n / 2^n \le 1/2$ ($2^n \ge 2n$ for all $n \ge 1$) and $n / 2^{\lfloor n/2 \rfloor} \le 3/2$ (base $n = 1..5$: $1, 1, 3/2, 1, 5/4$; for $n \ge 6$, $n < 2(n - 2)$ implies monotone decrease along parity chains).
- Summing gives $n M(n) / 2^n \le n M_a(n) / 2^n < 2 + 48 = 50$ for every integer $n \ge 1$.

### Step 4: Average-Case $O(n)$ Running Time (L76–79)
- **Verified.** $T_{\mathrm{avg}}(n) \le C_1 n + \frac{M(n)}{2^n} C_2 n^2 < (C_1 + 50 C_2) n = O(n)$ for $n \ge 1$, and $O(1)$ for $n = 0$.

---

## 3. Verification Script Audit (`verify.py`) & Clean-Room Checks

### Verbatim Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/burcsi-1404.2824-memberpn-avg-linear/verify.py` (exit `0`):
```text
TEST 1 PASS: brute-force n=1..14, soundness, Eq.(1), Table (a)&(b) exact
TEST 2 PASS: DP n=1..200, all n*M_a/2^n < 3 < 50, Table (a) matched
TEST 3 PASS: exact recurrence & Lemma (2) for r=1..20, m=0..40
TEST 4 PASS: Step 3 exact rational bounds for n=1..200
PASS
```
- **Independent External AST Check:** `nodes=1656`, `lines=223`, `imports=['fractions']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=22`, `trailing_nl=True`.
- **Clean-room Table (a)/(b) brute-force check at $n = 16, 18$:**
  - $n = 16$: $M_a = 10780$ ($16 M_a / 2^{16} = 2.631836$), $M_b = 8627$ ($16 M_b / 2^{16} = 2.106201$, independently confirming the paper's `1.106` is a typo for `2.106`).
  - $n = 18$: $M_a = 38674$ ($18 M_a / 2^{18} = 2.655533$), $M_b = 30488$ ($18 M_b / 2^{18} = 2.093445$, matching Table (b)'s `2.093`).

---

## 4. Defects, Nits, and Caveats / Residuals

### Blocking Defects
- **None (`0`).**

### Minor Non-Blocking Nits (`1`)
- **`N1` (`PROOF.md` L24, parenthetical in Step 1 soundness of Test (a)):** States that the prefix of length $s_i$ *"contains at most $s_1$ ones"*. When $s_1 + t_1 < s_i$, the prefix of length $s_i$ can contain more than $s_1$ ones (e.g., $w = 10111$ has $s_1 = 1, t_1 = 1, s_2 = 3$, and its prefix `101` of length $3$ has $2 > s_1$ ones). The exact parenthetical is *"contains at most $s_i - 1$ ones"* (since $s_1 < s_i$ and $t_1 \ge 1$ place a `0` at index $s_1 + 1 \le s_i$), which still proves $1^{s_i}$ ($s_i$ ones) violates prefix normality. Test (b)'s parenthetical (`ell <= s_1 + t_1`) is exact, and the average-case $O(n)$ proof itself depends only on the exact survivor count $M_a(n)$ of the literal algorithm.

### Caveats / Residuals (`2`)
- **`R1` (Gate 3 novelty / post-2020 citer verification):** Verified verbatim that the conjecture remained open in both `arXiv:1404.2824v1` (2014) and `arXiv:2003.03222v2` (*TCS* 2020); quick web searches found no 2020–2026 proof. Gate 3 should independently check all 2020–2026 citations of *FUN 2014* (`10.1007/978-3-319-07890-8_7`) and *TCS 2020* (`10.1016/j.tcs.2020.07.035`), including the non-arXiv `OCv2` citers (`10.1007/978-3-032-09524-4_5`, `10.1007/978-3-030-81508-0_12`, `10.1007/978-981-96-1093-8_40`, `10.1016/j.jcta.2025.106101`).
- **`R2` (Model scope):** Proves average-case $O(n)$ time in the standard unit-cost word-RAM model matching both primary papers; worst-case running time remains $O(n^2)$.
