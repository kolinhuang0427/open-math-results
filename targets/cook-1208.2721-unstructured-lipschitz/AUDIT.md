# Independent Adversarial Audit: `cook-1208.2721-unstructured-lipschitz`

- **Auditor:** `audit-1`
- **Date:** 2026-11-29
- **Verdict:** **PASS**

## Files Inspected (Strict Independence)
- Primary source: `tools/.arxiv_cache/eprint/1208.2721/lfmmToct.tex` (`arXiv:1208.2721v3`, camera-ready *ACM ToCT* 2014 `10.1145/2635822`), §4 lines 1575–1986 (`d:lipschitz`, `t:separation`, `lem:parity`, `d:nesting`, `lem:point`, `lem:volume`, `cor:volume`, `thm:main`, and §4.1 Remark item 2 at line 1983).
- Candidate artifacts: `TARGET.md`, `PROOF.md`, `verify.py`.
- Independent checks: `notes/check-check-3.md` (`PASS`), `notes/novelty-gate2-watch-6.md` (`PASS`, `2026-11-29T04:37:11Z`).
- Author commentary/screening notes were **not** read.

---

## 1. Statement Faithfulness — PASS

- **Verbatim source check:** `TARGET.md` faithfully reproduces Definition `d:lipschitz` (L1636–1648), Theorem `thm:main` (L1913–1915), and Remark item 2 (L1983: *"An even more natural target function has an unstructured $f$ as input, and $F'' = \mathrm{Bit}(f^{(N)}(\mathbf{0}), 1)$. We leave open the question of whether the method can be adapted to work in this case."*).
- **Model & quantifiers:** In Cook–Filmus–Lê §4 (L1596–1617), a length-preserving oracle $\alpha\colon \{0,1\}^* \to \{0,1\}^*$ is queried on length $n = |X|$ via $\alpha_n$-gates in both $\mathsf{CC}(\alpha)$ and $\mathsf{NC}^k(\alpha)$, with oracle nesting depth $O(\log^{k-1} n)$ in $\mathsf{NC}^k(\alpha)$ (`d:nesting`, L1706–1711). No upper bound on Boolean gate count or depth is assumed in `thm:main` (only oracle gate count $\le n^a$ and oracle nesting depth $< \sqrt{n}$). `PROOF.md` matches this exact model.
- **Scope solved:** Theorem 1 solves the weakly 1-Lipschitz case for every $a > 0$, all sufficiently large $n$, nesting depth $< T = \lfloor \sqrt{n / ((a+2)\log_2 n)} \rfloor$, and **every** $N \ge T$ simultaneously. Corollary 2 lifts this directly to the **strictly 1-Lipschitz** case for the exact same target function $F''$ (without needing a `chop` wrapper), separating uniform $\mathsf{CC}(f)$ from uniform and nonuniform $\mathsf{NC}(f)$ (Theorem `t:separation`(i) via $F''$), as well as yielding a single strictly 1-Lipschitz oracle $\alpha$ separating uniform $\mathsf{CC}(\alpha) \setminus \mathsf{NC}(\alpha)$ via decoupled lengths $\alpha_n$.
- Note on depth threshold: `thm:main` achieves nesting depth $< \sqrt{n}$ on a structured majority-blob input of length $n + m\ell = \Theta(n)$, whereas `PROOF.md` achieves nesting depth $< T = \Theta(\sqrt{n / (a \log n)})$ on an unstructured $n$-bit oracle. This still beats every polylogarithmic nesting depth $\omega(\log^k n)$ and faithfully resolves Remark item 2's question of whether the method adapts to unstructured $F''$.

---

## 2. Adversarial Line-by-Line Proof Verification — PASS

### Theorem 1 (`PROOF.md` L16–19, §3 L42–99)
1. **Cyclic-block map & Claim 1 (L44–55):**
   - Partitioning $u = (u_0, \dots, u_{T-1}, u_{\mathrm{pad}})$ with $b = \lfloor n/T \rfloor$, $p_{\mathrm{pad}} = n - Tb \ge 0$, and $\mathrm{Bit}(u, 1) =$ LSB of $u_0$ is well-defined for large $n$ ($T \ge 3$, $b \ge \sqrt{(a+2)n\log_2 n} - 1 \ge 1$).
   - Index convention $f(u) = (g_T(u_{T-1}), g_1(u_0), g_2(u_1), \dots, g_{T-1}(u_{T-2}), 0^{p_{\mathrm{pad}}})$ means output block $j \bmod T$ is computed by $g_j(u_{j-1})$ for all $j \in \{1, \dots, T\}$. Each input bit of $u$ enters at most one $g_j$ (zero if in $u_{\mathrm{pad}}$), so Claim 1 (weak 1-Lipschitz preservation) is immediate and exact.
2. **Radius sequence (L57–64):**
   - For $r = n^a + 2 > 1$ and $k \le T - 2$, under $2^b \ge ((b+1)(n^a+2))^{T-1}$, the invariant $V(b, d_k) \ge 2^b / ((b+1)(n^a+2))^k$ guarantees $V(b, d_k) \ge (b+1)(n^a+2) > r$.
   - Lemma B (`cor:volume`, L1905–1908) yields $d' \ge 0$ with $r \le V(b, d_k)/V(b, d') < (b+1)r$. Because $r > 1$, $V(b, d') < V(b, d_k)$, forcing $d' \le d_k - 1$; hence $d_{k+1} = d' + 1$ satisfies $1 \le d_{k+1} \le d_k$ and preserves both $V(b, d_k)/V(b, d_{k+1}-1) \ge n^a + 2 > n^a + 1$ and $V(b, d_{k+1}) > V(b, d') > V(b, d_k)/((b+1)(n^a+2))$.
   - Exponent check: for $T \ge 3$ and $n \ge \max(4, 2^{1/a})$, $b + 1 \le n$, $n^a + 2 \le 2n^a$, and $1/\log_2 n \le 1/2$, so
     $$(T-1)\log_2((b+1)(n^a+2)) \le T((a+1)\log_2 n + 1) \le \frac{a+3/2}{\sqrt{a+2}}\sqrt{n\log_2 n}.$$
     Since $\sqrt{a+2} - \frac{a+3/2}{\sqrt{a+2}} = \frac{1}{2\sqrt{a+2}} > 0$, this is strictly bounded above by $\sqrt{(a+2)n\log_2 n} - 1 \le b$ for all sufficiently large $n$. Airtight.
3. **Stagewise adversary (L66–86):**
   - **Base stage ($k = 1$):** $Q_1$ depends only on non-oracle circuit structure. Setting $g_j^{(1)} \equiv 0^b$ on $\mathrm{dom}(g_j^{(1)}) = \{0^b\} \cup \{u_{j-1} : u \in Q_1\}$ for $j \in \{2, \dots, T\}$ keeps $|\mathrm{dom}(g_j^{(1)})| \le 1 + |\mathcal{G}_1| \le n^a + 1$. Since $V(b, d_0) = 2^b > (n^a+1)V(b, d_1 - 1)$, $y_1 \in \{0,1\}^b$ exists with $d(y_1, q) \ge d_1$ for all $q \in \mathrm{dom}(g_2^{(1)})$ (in particular $y_1 \neq 0^b$ since $0^b \in \mathrm{dom}(g_2^{(1)})$ and $d_1 \ge 1$). Defining $g_1^{(1)} \equiv y_1$ (constant on $\{0,1\}^b$, total weakly 1-Lipschitz) determines all outputs of $\mathcal{G}_1$ and gives $x_1 = (0^b, y_1, 0^b, \dots, 0^b, 0^{p_{\mathrm{pad}}})$. Handles edge cases $Q_1 = \emptyset$ and repeated queries without issue.
   - **Inductive stage ($k \to k+1$, $1 \le k \le T - 2$):** Invariant (4) fixes $Q_{k+1}$. Extending $g_j^{(k)}$ to $g_j^{(k+1)} \equiv 0^b$ on $\mathrm{dom}(g_j^{(k)}) \cup \{u_{j-1} : u \in Q_{k+1}\}$ for $j \ge k+2$ preserves consistency ($g_j^{(k)} \equiv 0^b$ on its domain) and keeps $|\mathrm{dom}(g_j^{(k+1)})| \le 1 + \sum_{s=1}^{k+1} |\mathcal{G}_s| \le n^a + 1$. The Hamming ball $B(0^b, d_k)$ has size $V(b, d_k) > (n^a+1)V(b, d_{k+1}-1)$, guaranteeing $y_{k+1} \in B(0^b, d_k)$ with $d(y_{k+1}, q) \ge d_{k+1}$ for all $q \in \mathrm{dom}(g_{k+2}^{(k+1)})$. By Invariants (2)–(3) at stage $k$, Lemma A (`lem:point`, L1880) applies to $g_{k+1}^{(k)}$ at $x = y_k$ with distance bound $d_k$ and target $y_{k+1}$ ($\|y_{k+1}\| \le d_k$), yielding a total weakly 1-Lipschitz extension $g_{k+1}^{(k+1)}$ with $g_{k+1}^{(k+1)}(y_k) = y_{k+1}$ that agrees with $g_{k+1}^{(k)}$ on all prior queries (and on $0^b$, since $0^b \in \mathrm{dom}(g_{k+1}^{(k)})$). Every gate in $\bigcup_{s=1}^{k+1} \mathcal{G}_s$ is now determined, and evaluating $f$ on $x_k = (0^b, y_1, \dots, y_k, 0^b, \dots, 0^b, 0^{p_{\mathrm{pad}}})$ yields block $0 = g_T(0^b) = 0^b$, block $1 = g_1(0^b) = y_1$, blocks $2..k = g_j(y_{j-1}) = y_j$, block $k+1 = g_{k+1}(y_k) = y_{k+1}$, and blocks $(k+2)..(T-1) = g_j(0^b) = 0^b$, i.e. $x_{k+1}$. All five invariants hold.
4. **Final split & fixed-point invariance (L88–99):**
   - At $k = T - 1$, all oracle gates of $C$ (nesting depth $\le T - 1$) are determined by $f^{(T-1)}$, fixing $C(f)$.
   - By Invariants (2)–(3), $g_T^{(T-1)} \equiv 0^b$ on its domain (which includes $0^b$) and $d(y_{T-1}, q) \ge d_{T-1} \ge 1$ for all $q \in \mathrm{dom}(g_T^{(T-1)})$. Lemma A (`lem:point`) with $d = 1$ at $y_{T-1}$ and targets $\mathbf{y}^{(0)} = 0^b$, $\mathbf{y}^{(1)} = 0^{b-1}1$ (both weight $\le 1$) produces total weakly 1-Lipschitz extensions $g_T^{(T, 0)}, g_T^{(T, 1)}$ agreeing with $g_T^{(T-1)}$ on its entire domain (including $0^b$).
   - By Claim 1, $f_0, f_1$ are total weakly 1-Lipschitz and satisfy $C(f_0) = C(f_1)$.
   - At iterate $T$, $f_i^{(T)}(\mathbf{0}) = f_i(x_{T-1}) = (\mathbf{y}^{(i)}, y_1, \dots, y_{T-1}, 0^{p_{\mathrm{pad}}}) =: x_T^{(i)}$.
   - Crucially, because $g_1^{(T-1)} \equiv y_1$ is **constant** on $\{0,1\}^b$, $g_1^{(T-1)}(\mathbf{y}^{(i)}) = y_1$, so $f_i(x_T^{(i)}) = x_T^{(i)}$ is an exact fixed point! Hence $f_i^{(N)}(\mathbf{0}) = x_T^{(i)}$ and $\mathrm{Bit}(f_i^{(N)}(\mathbf{0}), 1) = \mathrm{Bit}(\mathbf{y}^{(i)}, 1) = i$ for **all** $N \ge T$ simultaneously. Airtight.

### Corollary 2 (`PROOF.md` L21–23, §4 L103–113)
- For $m = n - 1$ and $h\colon \{0,1\}^m \to \{0,1\}^m$ weakly 1-Lipschitz, placing the parity bit at the MSB (bit $n$, keeping bit $1 =$ LSB inside $X$) gives $\widehat{h}(c \circ X) = (\mathrm{Par}(c \circ X) \oplus \mathrm{Par}(h(X))) \circ h(X)$.
- Direct case analysis confirms $\widehat{h}$ is strictly 1-Lipschitz (`lem:parity`), and induction on $N \ge 0$ confirms $\widehat{h}^{(N)}(0^n) = c_N \circ h^{(N)}(0^m)$ because the lower $m$ bits do not depend on $c$.
- Replacing every $\widehat{h}$-gate in $C$ with a single $h$-gate plus Boolean parity/XOR gates preserves both oracle gate count ($\le n^a \le m^{a+1}$ for sufficiently large $n$) and oracle nesting depth ($< T'$), and Theorem 1 places no restriction on Boolean gate count or depth. Thus $C'$ contradicts Theorem 1 on $\{0,1\}^m$ with exponent $a+1$.
- For the final sentence (L113), in Cook–Filmus–Lê's oracle model (§4 L1604, L1614), circuits on input length $n$ only query $\alpha_n$, so lengths are independent and standard diagonalization over uniform $\mathsf{NC}$ machines at fresh sufficiently large lengths $n_i$ yields a single strictly 1-Lipschitz $\alpha\colon \{0,1\}^* \to \{0,1\}^*$ with $L''(\alpha) \in \mathsf{CC}(\alpha) \setminus \mathsf{NC}(\alpha)$.

---

## 3. Verification Script Audit — PASS

- Re-ran `.venv/bin/python targets/cook-1208.2721-unstructured-lipschitz/verify.py`: exited `0`, output `PASS in 3.96s`.
- Script checks actual theorem hypotheses (not toy proxies):
  1. Exhaustive verification of Lemma A (`lem:point`) on $\{0,1\}^5$ over all single-bit flips.
  2. Exhaustive verification of weak 1-Lipschitz (`Phi`) and strict 1-Lipschitz (`parity_lift`) over all $2^n$ inputs and $n$ single-bit flips for $n \in \{12, 13, 14, 15\}$ (covering both $p_{\mathrm{pad}} = 0$ and $p_{\mathrm{pad}} > 0$).
  3. Full adaptive adversary simulation on adaptive circuits up to $n = 256, Q = 100$ (both weak and strict), verifying gate-by-gate agreement $C(f_0) = C(f_1)$, exact iterate trajectory $x_m$, fixed-point invariance across all $N \in [T, 2T + 10]$, and $\mathrm{Bit}(f_i^{(N)}(\mathbf{0}), 1) = i$.
  4. Asymptotic volume/exponent inequality check across $a \in \{1, 2, 3\}$ and $n \in [10^4, 10^7]$.
- Independent script by `check-3` (`notes/check-check-3.md`) also passed across 3 additional suites.

---

## 4. Novelty & Literature Verification — PASS

- Gate 2 watcher receipt (`notes/novelty-gate2-watch-6.md`, `2026-11-29T04:37:11Z`): **PASS**.
- Independent auditor spot-check:
  - Confirmed via arXiv API that `arXiv:1208.2721v3` (`lfmmToct.tex`, July 2013, camera-ready for *ACM ToCT* 2014 `10.1145/2635822`) is the final arXiv version.
  - Checked all 22 Semantic Scholar citing papers of *ACM ToCT* 2014 (`10.1145/2635822`) through November 2026 (including Komarath–Sarma–Sunil 2015, Cook–Pitassi–Robere–Rossman 2016, Lê 2019 PhD thesis, Gál–Robere 2020, Manuell `2108.06273`, Cavalar–Lê `2111.14974`, Gonczarowski et al. `2212.08709`, Thomas `2404.02142`, and 2024–2026 papers `2403.04530`, `2404.14730`, `2605.16791`, `2611.15615`). None settles §4.1 Remark item 2 ($F'' = \mathrm{Bit}(f^{(N)}(\mathbf{0}), 1)$).

---

## 5. Non-Blocking Editorial Nits

1. `PROOF.md` L105 writes `"(since n^a <= m^{a+1} for n >= 4)"` with $m = n - 1$. That inequality requires $n$ sufficiently large depending on $a$ (e.g. $n \ge 2a + 2$, since $(1 + \frac{1}{n-1})^a < 2 < n - 1$), which is already granted by Corollary 2's hypothesis (*"For every $a > 0$ and all sufficiently large $n$"*, L22). Non-fatal.
2. `PROOF.md` L91 and L94–98 use the paper's custom LaTeX macro `\vc{x}`, `\vc{y}^{(i)}` (undefined in standard Markdown/MathJax; meant $\mathbf{x}, \mathbf{y}^{(i)}$). Purely cosmetic.
