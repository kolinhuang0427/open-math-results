# Adversarial Pro Gate 3 Audit (`audit-2`) — `targets/zimand-1006.1315-mutually-alpha-independent/`

- **Auditor:** `audit-2` (`Gemini Pro Next` / independent blind Pro Gate 3)
- **Target:** `targets/zimand-1006.1315-mutually-alpha-independent/` (Marius Zimand, *"Counting dependent and independent strings"*, `arXiv:1006.1315v1` `main.tex` `L564–570`, `L950–953`, `L1005–1007` / *MFCS 2010*, LNCS 6281:689–700, `DOI:10.1007/978-3-642-15155-2_60` / *Fundamenta Informaticae* **131**(3–4):485–497 (2014), `DOI:10.3233/fi-2014-1027`)
- **Verdict:** **PASS**

---

## 1. Primary-Source Statement Fidelity (`tools/.arxiv_cache/eprint/1006.1315/main.tex`)

Verified verbatim against `tools/.arxiv_cache/eprint/1006.1315/main.tex`:
- **Plain Kolmogorov complexity (`L598–611`):** $C(x) = \min\{|p| : U(p) = x\}$ relative to a fixed universal Turing machine $U$, with $C(x) \le |x| + c_U$.
- **Mutual $\alpha$-independence (`L564`, `L586`, `L639–642`):** A tuple $(x_1, \dots, x_t) \in (\{0,1\}^n)^t$ (allowing repeated elements, explicitly treated as a multiset at `L955`) is mutually $\alpha$-independent ($\alpha \in \mathbb{N}$) iff
  $$C(x_{\pi(1)} x_{\pi(2)} \cdots x_{\pi(t)}) \ge C(x_1) + \cdots + C(x_t) - \alpha \qquad \forall \pi \in S_t.$$
- **Zimand's Theorem & Open Problem (`L569`, `L950–953`, `L1005–1007`):** Zimand proved $t \le \operatorname{poly}(n) 2^\alpha$ for $\alpha > 7\log n + 6$ and explicitly posed tightness as an open problem (`L1007`): *"The size of a mutually $\alpha$-independent tuple of $n$-bit strings is at most $\poly(n) 2^{\alpha}$. We do not know how tight this bound is and leave this issue as an interesting open problem."*
- `TARGET.md` and `PROOF.md` reproduce all definitions, theorems, and citations verbatim with zero statement drift.

---

## 2. Adversarial Line-by-Line Mathematical Audit (`PROOF.md` `L1–122`)

- **Setup, grouping, and elimination of $C(x) = 0$ (`L23–30`):** Choosing $n > |U(\varepsilon)|$ (if $U(\varepsilon)\downarrow$) and $m := n + c_U + 1 \ge 4$ guarantees $1 \le C(x) \le m - 1$ for every $x \in \{0,1\}^n$ (eliminating pathological zero-complexity repetitions). Permuting $(x_1, \dots, x_t)$ via $\pi^*$ into lexicographically sorted, grouped form $X = u_1^{m_1} \cdots u_r^{m_r}$ ($u_1 <_{\mathrm{lex}} \dots <_{\mathrm{lex}} u_r$, $m_j \ge 1$, $\sum m_j = t$, $r \le 2^n$) ensures pairwise distinct shortest programs $p_1, \dots, p_r$ with $|p_j| = C(u_j) \in \{1, \dots, m-1\}$. Valid for arbitrary repeats (including $t > 2^n$ when $\alpha \gg 2^n$; never assumes $t \le 2^n$).
- **Mode `0` ($r \le R_0 := 32 m \lceil \log_2 m \rceil$, `L33–40`):** Encodes `'0' + \gamma(n) + \gamma(r)` + $r$ pairs of $\lceil \log_2 m \rceil$-bit program lengths and raw $p_j$ + $\gamma(m_1)\cdots \gamma(m_r)$ (Elias gamma $|\gamma(v)| = 2\lfloor \log_2 v \rfloor + 1$). Every length $|p_j| \le m - 1 \le 2^{\lceil \log_2 m \rceil} - 1$ fits cleanly; decoding recovers $X$ unambiguously, yielding $C(X) \le \sum_{j=1}^r C(u_j) + r\lceil \log_2 m \rceil + \sum_{j=1}^r (2\lfloor \log_2 m_j \rfloor + 1) + O(\log(nr))$.
- **Mode `1` ($r > R_0$, `L42–62`):**
  - Exact stars-and-bars composition count $\binom{r+m-2}{m-2}$ ($m - 2 \ge 2$, $r > 256$) and per-length unordered subset index $I_k \in \{0, \dots, \binom{2^k}{t_k} - 1\}$ for $t_k > 0$ (including edge case $t_k = 2^k$, where $\lceil \log_2 1 \rceil = 0 \le 1 + (\log_2 e) 2^k$). Simulating $U$ on $\bigcup_{k=1}^{m-1} S_k$ and sorting lexicographically recovers $(u_1, \dots, u_r)$ uniquely.
  - Verified all upper-bound steps: header `'1'+\gamma(n)+\gamma(r)` $= O(n)$ since $r \le 2^n$; histogram bound $\lceil \log_2 \binom{r+m-2}{m-2}\rceil \le 1 + (m-2)\log_2(e(r+m-2)/(m-2)) \le m\log_2(2r) + O(m)$ (in fact $\le m\log_2(2r) + 2$ for $m \ge 4, r > m$); subset bound $\lceil \log_2 \binom{2^k}{t_k} \rceil \le 1 + t_k k - t_k \log_2 t_k + (\log_2 e) t_k$ from $t_k! \ge (t_k/e)^{t_k}$; and Jensen's inequality on convex $z \mapsto z\log_2 z$ giving $\sum_{k=1}^{m-1} t_k \log_2 t_k \ge r\log_2(r/(m-1))$. Combined bound `L62` is exact.
- **Multiplicity accounting $\Delta_{\mathrm{mult}}$ (`L64–75`):**
  - $|J_{\le 4}| \le 2^1 + 2^2 + 2^3 + 2^4 = 30$. For all $m' \ge 1$, $\frac{1}{2}m' - 2\log_2 m' + 4$ attains its unique minimum at $m' = 4/\ln 2 \in (5, 6)$ with value $2\log_2(e\ln 2) \approx 1.828 > 1.8 > 0$, giving $(m' - 1) - (2\lfloor \log_2 m' \rfloor + 1) \ge \frac{1}{2}m' - 6$.
  - For $j \in J_{\ge 5}$ ($C(u_j) \ge 5$): $m_j = 1$ gives $-1 = \frac{1}{2}m_j - \frac{3}{2}$, and $m_j \ge 2$ gives $5(m_j - 1) - (2\lfloor \log_2 m_j \rfloor + 1) \ge m_j \ge \frac{1}{2}m_j$ (equality at $m_j = 2$, derivative $4 - \frac{2}{x\ln 2} > 2.55 > 0$). Summing yields $\Delta_{\mathrm{mult}} \ge \frac{1}{2}t - \frac{3}{2}r - 180$.
- **Cases 1 & 2 (`L77–91`):**
  - Case 1 ($r \le R_0 = O(n\log n)$) gives $t \le 2\alpha + O(n\log^2 n)$.
  - Case 2 ($y := r/m > 32\lceil\log_2 m\rceil \ge 64$): verified $e \cdot 2^{3/2} \approx 7.688 < 8$, $m\log_2(2m) \le \frac{3}{2}m\log_2 m < \frac{3}{64}r < \frac{1}{16}r$, $m\log_2 y < \frac{1}{64}r\log_2 y$, and $\frac{63}{64}\log_2 y - \frac{49}{16} - \frac{1}{3}\log_2 y = \frac{125}{192}\log_2 y - \frac{49}{16} \ge \frac{27}{32} > 0$ for all $y \ge 64$. Thus $\frac{1}{2}t + \frac{1}{3}r\log_2(r/m) \le \alpha + O(n)$.
  - Verified the inversion `L89` across all $\alpha \ge 1$: writing $u := \alpha/n + 2 \ge 2$, $\frac{u}{\log_2 u} \ge \frac{e\ln 2}{2} u^{1/2} > \frac{1}{2} u^{1/2}$ universally; hence for $\alpha \ge n$ and $C' \ge 12$, $r/m \ge (\alpha/n + 2)^{1/2}$ gives $r\log_2(r/m) > \frac{C'}{2}\alpha$, while for $\alpha < n$, $r > C' n\log_2 n$ gives $r/m \ge \log_2 n$ and $r\log_2(r/m) > 2 C' n\log_2 n > 3\alpha + O(n)$. Also verified both corollaries on `L20` ($\alpha \ge n\log_2^2 n \implies t = O(\alpha)$, and $\alpha \ge n^{1+\varepsilon}, r = t \implies t = O_\varepsilon(\alpha/\log_2 \alpha)$).
- **Theorem 2 lower bound (`L97–117`):**
  - Injective counting: $\prod_{i=0}^{t-1}(2^n - i) \ge 2^{tn - t} > 2^{tn - t - 1} - 1$ for all $1 \le t \le 2^{n-1}$ gives a tuple of $t$ distinct $n$-bit strings with $C(x_1 \cdots x_t) \ge tn - t - 1$.
  - Permutation-reversal machine $M_{\mathrm{perm}}$ takes $\gamma(n) + \gamma(t) + \operatorname{bin}_{\lceil\log_2(t!)\rceil}(j_\pi) + p_y$ (plain complexity: $p_y$ sits at the end of the tape, requiring zero extra delimiter bits), yielding $C(x_1\cdots x_t) \le C(x_{\pi(1)}\cdots x_{\pi(t)}) + \lceil\log_2(t!)\rceil + 2\lfloor\log_2 n\rfloor + 2\lfloor\log_2 t\rfloor + c_{\mathrm{perm}}$.
  - Setting $t := \min(2^{n-1}, \lfloor\alpha / (2\log_2 \alpha)\rfloor)$ for $\alpha \ge 8\log_2 n + C_0$ with $C_0 := \max(16, 2^{4(c_U+3)}, 8(c_{\mathrm{perm}}+2))$ yields $t\log_2 t \le \alpha/2$, $(c_U+1)t + 2\log_2 t + c_{\mathrm{perm}} + 2 \le (c_U+3)\frac{\alpha}{2\log_2\alpha} + c_{\mathrm{perm}} + 2 \le \alpha/4$, and $2\log_2 n \le \alpha/4$, summing to $\le \alpha$. For $8\log_2 n + C_0 \le \alpha \le n \cdot 2^{n-1}$ ($n \ge 3$), $\alpha/(2\log_2\alpha) < 2^{n-1}$, so $t = \Omega(\alpha/\log_2\alpha)$.

*Minor non-blocking editorial nits (zero impact on correctness):* `L89` introduces an unused symbol $M_{\alpha, n} := \max(n, \alpha)$; `L98` introduces an unused constant $C_1$; `L108` writes *"and the concatenated string $y$"* as standard shorthand for a shortest $U$-program $p_y$ producing $y$.

---

## 3. Direct Verification, AST Audit, and Novelty Check

- **Target `verify.py`** (`.venv/bin/python -u targets/zimand-1006.1315-mutually-alpha-independent/verify.py`): `EXIT=0`, `ALL VERIFY SUITES PASS` (`Suite 0` AST clean, `Suite 1` Mode 0/Mode 1 exact round-trip `subset_bits=60 < raw=90`, `Suite 2` conservative $e_{\mathrm{lo}} = 2.71828182 < e$ Stirling + binomial + exhaustive integer Jensen, `Suite 3` multiplicity $m'=1..5000$ + stronger integer Mode 1 dominance $y^{42y-64} \ge 8^{64y}(2m)^{64}$, `Suite 4` injective counting + exhaustive $5!=120$ permutation-reversal check).
- **Independent `notes/indep_check_check-2.py`** (`.venv/bin/python -u targets/zimand-1006.1315-mutually-alpha-independent/notes/indep_check_check-2.py`): `EXIT=0`, `ALL INDEPENDENT CHECKS PASSED`.
- **Independent AST audit (both scripts):** `ISSUES: []` (zero floats, zero `ast.Div`, zero `float()`/`round()`, zero `random`).
- **Novelty & VoR Check:** Independent `search_web` checks plus inspection of `notes/watch-1-prior-art.md` and `notes/novelty-gate2-watch-6.md` confirm *Fundamenta Informaticae* **131**(3–4):485–497 (2014) retained Zimand's $\operatorname{poly}(n)2^\alpha$ bound unchanged and `L1007` remained genuinely open through November 2026.

---

## 4. Gate 3 Verdict

**PASS** — `targets/zimand-1006.1315-mutually-alpha-independent/` is mathematically airtight, independently verified with zero-float exact scripts, faithful to `arXiv:1006.1315v1` / *Fund. Inf.* 2014, and genuinely novel. Cleared for publication.
