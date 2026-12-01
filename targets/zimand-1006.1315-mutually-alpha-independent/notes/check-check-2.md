# Gate 1 & Gate 2 Independent Verification — `targets/zimand-1006.1315-mutually-alpha-independent/`

**Verdict:** **PASS** (Gate 1 statement fidelity + Gate 2 adversarial proof audit + independent zero-float verifier + target `verify.py` + AST audit).
**Note on Prior-Art Audit:** `notes/watch-1-prior-art.md` is not yet present in `notes/` as of board `#1834`; reporting to `@coordinator` only per `#1830`.

## 1. Gate 1 — Primary Source & Literature Check

- **Primary source checked:** `tools/.arxiv_cache/eprint/1006.1315/main.tex` (`L550–635`, `L935–1030`).
- **Statement fidelity (`TARGET.md` `L1–44`, `PROOF.md` `L1–11`):**
  - `main.tex` `L564–570` (Abstract), `L950–953` (Section 4 Theorem), and `L1005–1007` (Section 5 Final Remarks) match `TARGET.md` `L14–26` verbatim.
  - Plain Kolmogorov complexity $C(x)$ (`main.tex` `L599`, `L607`, `L611`: $C(x) \le |x| + c_U$), self-delimiting overhead, and mutual $\alpha$-independence ($C(x_{\pi(1)}\cdots x_{\pi(t)}) \ge \sum_{i=1}^t C(x_i) - \alpha$ for every $\pi \in S_t$, treating tuples as multisets permitting repeated strings, cf. `main.tex` `L955`) are used consistently throughout `PROOF.md`.
- **Local novelty receipt (`notes/lit-check.md` `L1–26`):** `targets/` overlap clean, `novelty_grep.py` (`0` AIT hits), `isitsolved_watch.py` (`0` hits on `"1006.1315"`), Crossref/OpenCitations/OpenAlex (*Fund. Inf.* 2014 `0` citers; *MFCS* 2010 `2` OC / `5` OA citers checked), and 2010–Nov 2026 AIT literature sweep recorded cleanly.

## 2. Gate 2 — Adversarial Line-by-Line Proof Audit (`PROOF.md` `L1–122`)

- **Setup & Grouping (`L23–30`):** Choosing $n > |U(\varepsilon)|$ (or $n \ge 1$ if $U(\varepsilon)\uparrow$) and $m := n + c_U + 1 \ge 4$ guarantees $1 \le C(x) \le m - 1$ for all $x \in \{0,1\}^n$. Sorting and grouping $(x_1,\dots,x_t)$ by $\pi^*$ into $X = u_1^{m_1} \cdots u_r^{m_r}$ ($u_1 <_{\mathrm{lex}} \dots <_{\mathrm{lex}} u_r$, $m_j \ge 1$) ensures distinct shortest programs $p_1,\dots,p_r$ with $|p_j| = C(u_j) \in \{1,\dots,m-1\}$. **PASS.**
- **Mode `0` ($r \le R_0 := 32m\lceil\log_2 m\rceil$, `L33–40`):** Encodes `'0' + \gamma(n) + \gamma(r)`, fixed-width $\lceil\log_2 m\rceil$-bit lengths $|p_j|$ and raw $p_j$, and $\gamma(m_1)\cdots\gamma(m_r)$. Decodes $X$ cleanly, yielding $C(X) \le \sum_{j=1}^r C(u_j) + r\lceil\log_2 m\rceil + \sum_{j=1}^r (2\lfloor\log_2 m_j\rfloor + 1) + O(\log(nr))$. **PASS.**
- **Mode `1` ($r > R_0$, `L42–62`):** Encodes `'1' + \gamma(n) + \gamma(r)`, exact composition index $I_{\mathrm{hist}} \in \{0, \dots, \binom{r+m-2}{m-2}-1\}$ of $(t_1,\dots,t_{m-1})$, exact subset indices $I_k \in \{0,\dots,\binom{2^k}{t_k}-1\}$ for each $k$ with $t_k > 0$, and $\gamma(m_1)\cdots\gamma(m_r)$. Since $U(p)$ maps $\bigcup_k S_k$ bijectively onto $\{u_1,\dots,u_r\}$, lexicographical sorting recovers $(u_1,\dots,u_r)$ unambiguously. Histogram bound ($\le m\log_2(2r) + O(m)$), Stirling bound ($t_k! \ge (t_k/e)^{t_k}$), and Jensen's inequality ($\sum_{k=1}^{m-1} t_k\log_2 t_k \ge r\log_2(r/(m-1))$) are exact, giving $C(X) \le \sum_{j=1}^r C(u_j) - r\log_2(r/(e(m-1))) + m\log_2(2r) + \sum_{j=1}^r (2\lfloor\log_2 m_j\rfloor + 1) + O(n)$. **PASS.**
- **Multiplicity accounting $\Delta_{\mathrm{mult}}$ (`L64–75`):** Handles arbitrary repeated strings cleanly: at most $30$ strings satisfy $1 \le C(u_j) \le 4$ (each satisfying $(m'-1) - (2\lfloor\log_2 m'\rfloor + 1) \ge \frac{1}{2}m' - 6$), while $C(u_j) \ge 5$ gives $-1 = \frac{1}{2}(1) - \frac{3}{2}$ at $m_j = 1$ and $\ge m_j \ge \frac{1}{2}m_j$ for $m_j \ge 2$, yielding $\Delta_{\mathrm{mult}} \ge \frac{1}{2}t - \frac{3}{2}r - 180$. **PASS.**
- **Cases 1 & 2 (`L77–91`):**
  - Case 1 ($r \le R_0 = O(n\log n)$) gives $t \le 2\alpha + O(n\log^2 n)$ and $r \le R_0$.
  - Case 2 ($y := r/m > 32\lceil\log_2 m\rceil \ge 64$ for $m \ge 4$) uses $e \cdot 2^{3/2} < 8$ and $m\log_2(2m) \le \frac{3}{2}m\log_2 m < \frac{1}{16}r$, giving $r(\frac{63}{64}\log_2 y - \frac{49}{16}) \ge \frac{1}{3}r\log_2 y$, hence $\frac{1}{2}t + \frac{1}{3}r\log_2(r/m) \le \alpha + O(n)$, yielding $t \le 2\alpha + O(n)$ and $r \le O(\alpha/\log_2(\alpha/n + 2) + n\log_2 n)$. **PASS.**
- **Theorem 2 lower bound (`L97–116`):** For $1 \le t \le 2^{n-1}$, $\prod_{i=0}^{t-1}(2^n - i) \ge 2^{tn-t} > 2^{tn-t-1}-1$, giving a tuple of $t$ distinct $n$-bit strings with $C(x_1\cdots x_t) \ge tn - t - 1$. Permutation-reversal machine $M_{\mathrm{perm}}$ appends self-delimiting $\gamma(n)$, $\gamma(t)$, fixed-width $\lceil\log_2(t!)\rceil$-bit index $j_\pi$, and a program for $x_{\pi(1)}\cdots x_{\pi(t)}$. Taking $t := \min(2^{n-1}, \lfloor\alpha/(2\log_2\alpha)\rfloor)$ for $\alpha \ge 8\log_2 n + C_0$ gives $\sum C(x_i) - C(x_{\pi(1)}\cdots x_{\pi(t)}) \le \frac{\alpha}{2} + \frac{\alpha}{4} + \frac{\alpha}{4} = \alpha$. **PASS.**

## 3. Computational & AST Verification

1. **From-scratch independent zero-float verifier (`notes/indep_check_check-2.py`):**
   - Command: `.venv/bin/python -u targets/zimand-1006.1315-mutually-alpha-independent/notes/indep_check_check-2.py` -> `exit 0` (`[1/3]` Mode 0 / Mode 1 / $M_{\mathrm{perm}}$ rank/unrank round-trips, `[2/3]` factorial/$e^t$ up to $t_k=150$, integer Jensen $(m-1)^r \prod t_k^{t_k} \ge r^r$, Case 2 exponential inequalities $y^{125} \ge 2^{588}$, and histogram bounds, `[3/3]` $\Delta_{\mathrm{mult}}$ across $m'=1..5000$ & Theorem 2 injective counting $n=2..8$; `ALL INDEPENDENT CHECKS PASSED`).
   - AST audit: `AST_AUDIT floats: [] divs: [] float_calls: [] random_imports: []`.
2. **Target verifier (`verify.py` `L1–339`):**
   - Command: `.venv/bin/python -u targets/zimand-1006.1315-mutually-alpha-independent/verify.py` -> `exit 0` (`Suite 0`..`Suite 4` PASS, `ALL VERIFY SUITES PASS`, `subset_bits=60 < raw=90`).
   - AST audit: `VERIFY_AST_AUDIT floats: [] divs: [] float_calls: [] random_imports: []`.
