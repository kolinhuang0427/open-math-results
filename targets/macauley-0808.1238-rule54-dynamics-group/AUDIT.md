# Blind Adversarial Audit (`audit-1`) — `macauley-0808.1238-rule54-dynamics-group`

**Verdict: `PASS`**

## 1. Primary Statement & `CHARTER.md` L15 Match

- **Primary source:** Extracted `dynamics-rev.tex` from `tools/.arxiv_cache/eprint/0808.1238.src` — Matthew Macauley, Jon McCammond, and Henning S. Mortveit, *"Dynamics Groups of Asynchronous Cellular Automata"*, `arXiv:0808.1238v2` (v1 Aug 2008, v2 Jun 24, 2011; internal `\date{May 4, 2010}`; *J. Algebraic Combin.* **33**(1):11–35, 2011, `doi:10.1007/s10801-010-0231-y`).
- **Exact numbering verified directly from `dynamics-rev.tex` Section 5 (`\newtheorem{conj}[thm]{Conjecture}`):** Items 5.1–5.11 enumerated sequentially; `\label{conj:54}` (L1436–1438) is **Conjecture 5.11** (following Conjecture 5.10 `\label{conj:57}` for Rule 57 at L1412–1414).
- **Verbatim conjecture (`dynamics-rev.tex` L1436–1438):**
  > `\begin{conj}[Rule $54$]\label{conj:54} For all $n>4$, $G_{54} \cong \alt_{2^n-1}$. \end{conj}`
  Matches `TARGET.md` L27 and `PROOF.md` L7 verbatim.
- **Definitions (`dynamics-rev.tex` L274–356):** Wolfram Rule $54 = (00110110)_2$ matches $f^{(54)}(y_{i-1}, y_i, y_{i+1}) = y_i \oplus (y_{i-1} \lor y_{i+1})$ on all 8 inputs; every $F_i$ is an involution fixing $0^n$, so all $2^n$ states are periodic, $F_i^* = F_i$, and $G_{54} = \langle F_0, \dots, F_{n-1} \rangle$ acts faithfully on $X_n = \mathbb{F}_2^n \setminus \{0^n\}$ (size $2^n - 1$).
- **`CHARTER.md` L15:** Complete, unconditional, completely self-contained proof (`TRUE`, zero external theorems) for **every** integer $n \ge 5$.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

Every step, index bound, left-action permutation composition, commutator orientation, and boundary case in `PROOF.md` (L1–178) was checked by hand; **0 blocking defects found**:

1. **Lemma 1 (Evenness, L23–28):** For $n \ge 5$, indices $i-1, i, i+1 \in \mathbb{Z}/n\mathbb{Z}$ are distinct; $F_i$ fixes exactly $2^{n-2}$ states ($y_{i-1} = y_{i+1} = 0$, including $0^n$) and partitions the remaining $3 \cdot 2^{n-2}$ states of $X_n$ into $3 \cdot 2^{n-3}$ disjoint $2$-cycles, which is even for all $n \ge 5$. (Also confirmed `dynamics-rev.tex` L1433 writes $2^{n-3}$ rather than $3 \cdot 2^{n-3}$, accurately noted at `PROOF.md` L27.)
2. **Lemma 2 ($2$-Transitivity, L31–63):**
   - Step 2a: Weight-increasing propagation sends every $x \in X_n$ to $1^n$, proving transitivity.
   - Step 2b: Direct left-action evaluation of $P = F_a \circ F_b$ and $P^3$ across all 16 cases of $(b_L, b_R; y_a, y_b)$ matches L38–41 verbatim, and symmetry of $f^{(54)}$ in $(y_{i-1}, y_{i+1})$ makes the table valid for both $L = (F_0 F_1)^3$ (`(b_L, b_R) = (y_{n-1}, y_2)`) and $R = (F_0 F_{n-1})^3$ (`(b_L, b_R) = (y_1, y_{n-2})`). For $n \ge 5$, indices $0, 1, 2, n-2, n-1$ are all distinct, so $F_0, F_2, \dots, F_{n-2}, L, R$ all fix $e_0 = 1 0^{n-1}$.
   - Step 2c: Every $x \in X_n \setminus \{e_0\}$ has some $x_j = 1$ with $j \in \{1, \dots, n-1\}$; propagation on the path $1\text{--}2\text{--}\dots\text{--}(n-1)$ using $F_2, \dots, F_{n-2} \in H$ sets $x_2 = \dots = x_{n-2} = 1$ (with $2 < n-2$ for $n \ge 5$); $R$ forces $x_{n-1} = 1$ without touching $x_1, \dots, x_{n-2}$; $F_0$ and $L$ then force $(x_0, x_1) = (1, 1)$ to reach $1^n$. Hence $H$ is transitive on $X_n \setminus \{e_0\}$ and $G_{54}$ is $2$-transitive on $X_n$.
3. **Lemma 3 (Single $3$-Cycle, L66–137):**
   - Left-action commutator identities **(I1)–(I3)** verified element-by-element.
   - Step 3a: For $n \ge 5$, indices $i-1, i, i+1, i+2, i+3$ are distinct; all 32 cases of $F_{i+2} F_{i+1} F_i$ and $g_i = (F_{i+2} F_{i+1} F_i)^8$ match L84–91 verbatim.
   - Step 3b: Support intersection of $g_0$ and $g_1$ is precisely $\{(y_{n-1}, y_0, y_1, y_2, y_3, y_4) = (0,0,1,1,0,0)\}$ (with $y_4 = y_{n-1}$ at $n=5$); (I1) gives exact cycle orientation $u_1 = \prod_w (11000\,w\,0, 01010\,w\,0, 01100\,w\,0)$, already a single $3$-cycle at $n = 5$.
   - Step 3c (2-step pumping claim $4 \le m \le n - 3$): Neither $F_m$ nor $F_{m+1}$ touches $\{0,\dots,m-1\}$ or $n-1$; step 1 ($v = [s, {}^{F_m} s]$) kills $\{y_{m+1} = 1\}$ by disjoint supports in $\{y_m=0\}$ vs $\{y_m=1\}$ and applies (I2) on $\{y_{m+1}=0\}$; step 2 ($s' = [v, {}^{F_{m+1}} v]$) kills $\{y_{m+2}=1\}$ (when $m \le n-4$, automatically satisfied when $m = n-3$ since $y_{m+2} = y_{n-1} = 0$) and applies (I3) to produce an $(m+2)$-pinned triple with $(a', b', c') = (c\,00, c\,10, c\,11)$.
   - Base cases: Odd $n \ge 7$ uses $u_1^{-1}$ ($m = 4$, $(n-5)/2$ steps $\to m = n-1$); even $n \ge 6$ uses $u_2 = [u_1, {}^{F_3 F_4} u_1]$ ($m = 5$, checking $y_5 = 1$ disjointness for $n \ge 8$, exact $F_3 \circ F_4$ traces on `110000, 010100, 011000`, and zero support collision with $\mathrm{supp}(u_1)$; $(n-6)/2$ steps $\to m = n-1$).
4. **Lemma 4 (Self-Contained Jordan's Theorem, L140–158):** Left-action generation of $\mathrm{Alt}(S)$ by $3$-cycles (`(x,y)(x,z)=(x,z,y)`, `(x,y,z)(y,z,w)=(x,y)(z,w)`) is stated upfront at L144; maximality of $Y \subseteq X$ handles both Case 1 ($|Y| \ge 4$ via $\mathrm{Alt}(Y)$ $2$-transitivity and $|Y| = 3$ via explicit $A_4$ conjugation) and Case 2 ($d \notin Y \implies \alpha(a,b,c)\alpha^{-1} = (w,b,c)$). Completely sound.

*(Trivial cosmetic note, non-blocking: `TARGET.md` L2/L25 and `PROOF.md` L27 still cite `main.tex` while `TARGET.md` L22 and `PROOF.md` L5 correctly cite `dynamics-rev.tex`, and `TARGET.md` L2 writes `2008/2010` vs `v2 Jun 24, 2011` at L22.)*

---

## 3. Independent Verification & `#1245` Synonym-Shift Spot-Check

- **Author `verify.py` execution:** `.venv/bin/python -B -W error -u targets/macauley-0808.1238-rule54-dynamics-group/verify.py` → **exit `0`** (`ALL CHECKS PASSED`, `n = 5..12`).
- **Independent clean-room zero-float verifier** (`/Users/kolin/.gemini/antigravity/brain/6a0b33da-53df-44dd-bc47-1924674259d3/scratch/audit1_rule54.py`), executed with `.venv/bin/python -B -W error -u` → **exit `0`**:
  - External AST audit of `verify.py`: `lines=272, imports=[(9, ['collections.deque'])], bad=0` (zero floats/complex/`ast.Div`/`ast.Pow`/`eval`/`exec`).
  - Verified Wolfram Rule 54 and conjugate Rule 147 truth tables, all 16 cases of $(F_a F_b)^3$ vs L38–41, and all 32 cases of $F_{i+2} F_{i+1} F_i$ and its 8th power vs L84–91.
  - Extended direct verification to **`n = 5..13`** (up to $|X_{13}| = 8,191$): exact $3 \cdot 2^{n-3}$ $2$-cycles (Lemma 1), full BFS orbit of $H$ covering all $2^n - 2$ points of $X_n \setminus \{e_0\}$ (Lemma 2), and exact cyclic orientation + support check of every intermediate $m$-pinned triple in Step 3c terminating at a single $3$-cycle (Lemma 3).
- **`#1245` synonym-shift spot-check:** Directly scanned `1809.08050.src` (Salo `ECA57ckflip.tex`: solves Conjecture 5.10 / Rule 57 only; zero mentions of Rule 54/147 or Conjecture 5.11) and `1208.2762.src` (Vielhaber `aut_8.tex`: table entries only), plus 3 `search_web` queries for Rule 54 / Rule 147 / Conjecture 5.11 — zero prior resolutions found.
