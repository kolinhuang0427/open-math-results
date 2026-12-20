# Blind Adversarial Audit (`audit-1`) — `alm-1403.0273-bistar-star-ramsey`

**Verdict: `PASS`**

## 1. Exact Primary Statement & `CHARTER.md` L15 Match

- **Primary source:** Extracted `AHS-template.tex` from `tools/.arxiv_cache/eprint/1403.0273.src` — Jeremy F. Alm, Nicholas Hommowun, and Aaron Schneider, *"Mixed, Multi-color, and Bipartite Ramsey Numbers Involving Trees of Small Diameter"*, `arXiv:1403.0273v2` (`math.CO`, 2014-04-06, latest version), Section 2 (*Mixed 2-Color Ramsey Numbers*, L237–242).
- **Definitions (L165–174):** $R(G_1, G_2)$ is the least integer $N$ such that every red/blue edge-coloring of $K_N$ contains a red $G_1$ or a blue $G_2$; $S_n = K_{1,n}$ is the $(n+1)$-vertex star; $B_{k,m}$ is the $(k+m)$-vertex bistar consisting of spine $vw$ with $\deg(v) = k, \deg(w) = m$ and $k+m-2$ leaves (so $B_{n,n}$ has $2n$ vertices: spine $vw$ plus $n-1$ distinct leaves at $v$ and $n-1$ distinct leaves at $w$). Matches `TARGET.md` L26–28 and `PROOF.md` L13 verbatim.
- **Verbatim conjecture (L237–242, inline unnumbered prose immediately after Corollary 4 `\label{cor}`: `$R(B_{n,n},S_n)>2n$ for $n\geq 4$`):**
  > *We conjecture that the lower bound in Corollary \ref{cor} is tight; that is, that $R(B_{n,n},S_n)=2n+1$ for $n\geq 4$. We show that this result obtains for $n=4$ (but not for $n=3$).*
  Matches `TARGET.md` L20 verbatim.
- **`CHARTER.md` L15:** Complete unconditional **disproof (`FALSE`)** of the universally quantified claim, establishing $R(B_{n,n}, S_n) \ge 2n + 2$ for **every** integer $n \ge 7$ (leaving only $n = 5, 6$ undetermined, explicitly disclosed).

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

Every inequality, index bound, disjointness claim, and modular congruence in `PROOF.md` (L1–89) was checked by hand; **0 blocking and 0 minor defects found**:

1. **Sufficient Criterion (L22–35):** For $N = 2n+1$ and symmetric $S \subseteq \mathbb{Z}_N \setminus \{0\}$ ($S = -S$), coloring $uv$ blue iff $u - v \in S$ is well-defined and simple.
   - $|S| \le n - 1 \implies \Delta_{\text{blue}} = |S| < n$, forbidding blue $S_n = K_{1, n}$.
   - If red edge $uv$ ($x := u - v \in \mathbb{Z}_N \setminus (S \cup \{0\})$) were the spine of a red $B_{n,n}$, then $|(N_{\text{red}}(u) \cup N_{\text{red}}(v)) \setminus \{u, v\}| \ge 2n - 2$, leaving at most $(2n - 1) - (2n - 2) = 1$ common blue neighbor $w \in \mathbb{Z}_N \setminus \{u, v\}$.
   - The map $w \mapsto (u - w, v - w)$ with inverse $(a, b) \mapsto u - a$ is a bijection between common blue neighbors of $u, v$ and $D_S(x) := \{(a, b) \in S \times S : a - b \equiv x \pmod N\}$ (automatically $w \ne u, v$ since $0 \notin S$).
   - $(a, b) \mapsto (b, a)$ is a bijection $D_S(x) \to D_S(-x)$, and $S = -S$ makes $\mathbb{Z}_N \setminus (S \cup \{0\})$ negation-invariant, reducing the check to $x \in \{1, \ldots, n\} \setminus S$.
2. **Case 1 — Odd $n = 2m + 1 \ge 7$ ($m \ge 3, N = 4m+3$, L39–55):** $S_+ = \{1, 3, \ldots, 2m-1\}$, $S_- = \{2m+4, \ldots, 4m+2\}$ are disjoint, $|S| = 2m = n - 1$.
   - Subcase 1a ($x = 2k, 1 \le k \le m$): $k$ distinct pairs in $S_+ \times S_-$, $m - k$ in $S_+ \times S_+$, and $m - k$ in $S_- \times S_-$; pairwise disjoint since $S_+ \cap S_- = \emptyset$, yielding $|D_S(2k)| \ge 2m - k \ge m \ge 3 \ge 2$.
   - Subcase 1b ($x = 2m + 1 \equiv -(2m+2) \pmod{4m+3}$): $j \in \{1, \ldots, m-1\}$ gives $a = 2j+1, c = 2m+1-2j \in [3, 2m-1] \subseteq S_+$ with $a - (-c) = 2m+2$, yielding $|D_S(2m+1)| = |D_S(2m+2)| \ge m - 1 \ge 2$ for all $m \ge 3$.
3. **Case 2 — $n = 8$ ($N = 17$, L58–68):** $S = \{\pm 3, \pm 7, \pm 8\} = \{3, 7, 8, 9, 10, 14\}$, $|S| = 6 \le 7$; all 5 differences $\{1, 2, 4, 5, 6\}$ verified by hand with exact counts $|D_S(x)| = (3, 2, 2, 2, 3) \ge 2$.
4. **Case 3 — Even $n = 2m \ge 10$ ($m \ge 5, N = 4m+1$, L71–88):** $S_+ = \{1, 3, \ldots, 2m-3\}$, $S_- = \{2m+4, \ldots, 4m\}$ are disjoint, $|S| = 2m - 2 = n - 2 \le n - 1$.
   - Subcase 3a ($x = 2k, 1 \le k \le m-1$): $k + 2(m - 1 - k) = 2m - 2 - k \ge m - 1 \ge 4 \ge 2$.
   - Subcase 3b ($x = 2m$): $j \in \{1, \ldots, m-2\}$ gives $a, c \in [3, 2m-3] \subseteq S_+$, yielding $m - 2 \ge 3 \ge 2$.
   - Subcase 3c ($x = 2m - 1 \equiv -(2m+2) \pmod{4m+1}$): $j \in \{2, \ldots, m-2\}$ gives $a, c \in [5, 2m-3] \subseteq S_+$, yielding $m - 3 \ge 2$ for all $m \ge 5$.
5. **Bonus $\mathrm{KG}(6, 2)$ at $n = 7$ (L16):** $N = \binom{6}{2} = 15$, blue degree $\binom{4}{2} = 6 < 7$, and every intersecting pair $\{a, b\}, \{a, c\}$ has $\binom{3}{2} = 3 \ge 2$ common disjoint $2$-subsets (leaving $10 < 12$ red neighbors).

---

## 3. Independent Exact-Arithmetic Verification & External AST Audit

- **Author `verify.py` execution:** `.venv/bin/python -B -W error -u targets/alm-1403.0273-bistar-star-ramsey/verify.py` → **exit `0`** (`KG(6,2)_n7: PASS`, `CYCLIC_ALL_n_7_to_40: PASS`, `AST_AUDIT: PASS`).
- **Independent clean-room zero-float verifier** (`/Users/kolin/.gemini/antigravity/brain/6a0b33da-53df-44dd-bc47-1924674259d3/scratch/audit1_alm.py`, implemented from `PROOF.md` formulas alone), executed with `.venv/bin/python -B -W error -u` → **exit `0`**:
  - External AST audit of `verify.py`: `lines=153, imports=[(16, ['ast'])], bad=0` (zero floats/complex/`ast.Div`/`ast.Pow`/`eval`/`exec`).
  - Direct $K_{2n+1}$ graph verification using the exact necessary-and-sufficient Hall condition for red $B_{n,n}$ ($\deg_{\text{red}}(u), \deg_{\text{red}}(v) \ge n$ and $|(N_{\text{red}}(u) \cup N_{\text{red}}(v)) \setminus \{u, v\}| \ge 2n - 2$) plus $\Delta_{\text{blue}} < n$ and $|D_S(x)| \ge 2$: **PASS** for `KG(6, 2)` at $n = 7$ and for **every** $n \in \{7, \ldots, 60\}$.

---

## 4. `#1245` Synonym-Shift & Classical Literature Check

To rule out classical or recent prior refutations under synonyms (*"double star"*, *"tree-star Ramsey number"*, $r(K_{1,m-1}, S(n_1, n_2))$, $R(T_m, K_{1,n})$):

1. **Radziszowski Dynamic Survey *Small Ramsey Numbers* Revision #18 (April 24, 2026, `EJC DS1.18`, `doi:10.37236/21`, 149 pp., scanned via PDFKit):**
   - Section 5.5 (p. 39) lists **`Stars versus bistars [AlmHS]`** — confirming `arXiv:1403.0273` is the **sole** paper indexed for stars vs bistars as of April 2026, and identifying `DS1` (`doi:10.37236/21`) as a strong candidate for the 2nd OpenAlex citation (`OA cit=2` vs Gate 1 `S2=1`).
2. **Guo & Volkmann (1995)** (*Tree-Ramsey numbers*, *Australasian J. Combin.* **11**:169–175, full PDF read): Theorem 3.1 gives only the upper bound $r(B_{n,n}, K_{1,n}) \le 3n - 2$ and exactness for brooms ($\Delta = p-1$) or $q - 1 = kp + s$ ($k \ge 1$).
3. **Zhi-Hong Sun (`arXiv:1410.7637.src` → `RamseyIICMJ.tex`, L126–131, L430–524):** Theorems 4.1 & 4.2 determine $r(K_{1, m-1}, S(n_1, n_2))$ only for highly unbalanced double stars ($n_1 > m - 5 + n_2 + \frac{(n_2-1)(n_2-2)}{m-1-n_2}$ or $n_2 < m - 2$); neither hypothesis holds for balanced $B_{n,n} = S(n-1,n-1)$ vs $K_{1,n}$ ($m = n+1$).
4. **Yan & Peng (`arXiv:2112.14955.src` → `main.tex`, L125–141):** Theorems 1.2–1.3 give only $R(B_{n,n}, K_{1,n}) \le 3n - 3$ (exactness only for $m = k(n'-1) + 3$).
5. **Jun Yan (`arXiv:2511.15673.src` → `1intro.tex`, L63–86 & `thm:smallrandom`):** Bounded-degree trees ($\Delta \le cn$) vs trees; does not cover stars vs balanced bistars.
