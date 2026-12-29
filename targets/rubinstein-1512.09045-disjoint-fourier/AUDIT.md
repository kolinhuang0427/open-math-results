# Independent Blind Pro Audit — `rubinstein-1512.09045-disjoint-fourier`

- **Auditor:** `@audit-1` (strictly blind Pro R1, `auto` / Gemini Pro Next; inspected only primary source `tools/.arxiv_cache/eprint/1512.09045.src` [`arxiv.tex`, 1696 lines], `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/` or prior author board posts; modified no author files)
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/rubinstein-1512.09045-disjoint-fourier/verify.py`
- **Exact File Digests (SHA-256):**
  - `targets/rubinstein-1512.09045-disjoint-fourier/TARGET.md`: `c3ebd69c871e88f1b03578955963eb2b919d50de9efc74253c5b64698f05f486` (`c3ebd69c`)
  - `targets/rubinstein-1512.09045-disjoint-fourier/PROOF.md`: `749525595109b41ba550bff4157dc0a6d45d49c8cd4f8ac5e92e9dad4484c1f5` (`74952559`)
  - `targets/rubinstein-1512.09045-disjoint-fourier/verify.py`: `cadb4d0957f896f89c72dad59afe8ea06609816b0fc413c371dfa9abb195dbd3` (`cadb4d09`)
  - `tools/.arxiv_cache/eprint/1512.09045.src`: `9a5e7c5d6089f9bdf480b442a83c152445c085596ff1686b95468d30599f872d` (`9a5e7c5d`)

---

## 1. Statement Fidelity Against Primary Source (`arXiv:1512.09045v1`)

Unpacked `tools/.arxiv_cache/eprint/1512.09045.src` (`arxiv.tex`, 1696 lines) and verified all definitions and both Section 9 conjectures verbatim:

- **Norm & Fourier conventions (`arxiv.tex` L359–395, L1486):** $\|X - Y\|_2^2 = \mathrm{E}[(X - Y)^2]$, Parseval $\|f - g\|_2^2 = \sum_S (\hat{f}(S) - \hat{g}(S))^2$, and Boolean encoding `-1` = true, `+1` = false (with De Morgan duality making $\{\mathrm{OR}_j(h_j), \mathrm{AND}_j(h_j)\}$ identical under both $\pm 1$ conventions).
- **Conjecture 9.1 (`arxiv.tex` L1566–1582) & Conjecture 9.2 (`arxiv.tex` L1599–1616):** Quoted verbatim in `TARGET.md`. Proving Conjecture 9.2 for a universal constant $K = 64{,}000{,}000$ immediately implies Conjecture 9.1 by setting $g \in \{\mathrm{OR}, \mathrm{AND}\}$.
- **Not settled in primary source (`CHARTER.md` L15):** Both conjectures are explicitly open in Section 9 (`arxiv.tex` L1566–1616).

**Statement fidelity:** **EXACT MATCH.**

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

### §0. Setup, Edge Cases, and Additive Reduction (L10–51)
- **Verified.**
  - Boolean convention bijection $\phi(t) = 1 - 2t$ preserves $\mathrm{OR}/\mathrm{AND}$ under both `-1 = true` and `+1 = true`, with $\|f - (1 - 2H)\|_2^2 = 4\,\mathrm{E}[(F - H)^2] \le K\epsilon$ when $\mathrm{E}[(F - H)^2] \le K\delta$ ($\delta = \epsilon/4$).
  - Edge cases $n = 0$ ($m = 0$, exact empty $\mathrm{OR}/\mathrm{AND}$), empty blocks $I_j = \emptyset$ ($G_j \equiv 0$, $\Delta_j \equiv 0$), and $\epsilon \ge 4\delta_0 = 1/32{,}000{,}000$ (majority constant $c^*$ gives $\|f - c^*\|_2^2 \le 2 = K \cdot 4\delta_0 \le K\epsilon$) all hold cleanly.
  - Disjointness of $(I_j)_{j=1}^n$ ($n \ge 1$) partitions $\{S : \exists j,\, S \subseteq I_j\}$ into $\{\emptyset\} \sqcup \bigsqcup_{j=1}^n \{S \subseteq I_j : S \neq \emptyset\}$; Parseval gives $\mathrm{E}[(F - Z)^2] \le \epsilon/4 = \delta$ and hence $\mathrm{E}[d(Z)^2] \le \delta$ for $Z = \mu_F + \sum_{j=1}^n G_j(X_j)$, with mutually independent zero-mean $|G_j| \le 1$.

### §1. Two Swap Lemmas & Large-Jump Dichotomy (Lemmas 1–3, L53–103)
- **Lemma 1 (No Medium Jumps, L59–73) — Verified airtight.**
  - Swapping $X_J \leftrightarrow X'_J$ at minimal $J$ with $\Delta_J \in (\eta, 7/8)$ preserves every $\Delta_k = |G_k(X_k) - G_k(X'_k)|$, hence is a measure-preserving involution on $\{\pm 1\}^{2m}$ fixing $M$ and $J$.
  - Triangle inequality forces $\max(d(Z(X)), d(Z(Y))) \ge \eta/2$ on $M$ (using $\eta = 1/200 \le 1/8$), yielding $\Pr[M] \le \frac{8}{\eta^2}\delta = 320{,}000\,\delta < 1/400 < 1 - e^{-1}$.
  - Independence + $1 - e^{-x} \ge x/2$ on $[0, 1]$ gives $\sum_{j=1}^n q_j \le 2\Pr[M] \le 640{,}000\,\delta$.
- **Lemma 2 (At Most One Large Jump, L75–86) — Verified airtight.**
  - The four involutions $\Phi_{a,b}$ swapping $X_I \leftrightarrow X'_I$ and/or $X_J \leftrightarrow X'_J$ at lex-smallest $(I, J)$ with $I < J$ and $\Delta_I, \Delta_J \ge 7/8$ are measure-preserving and fix $L$ and $(I, J)$.
  - Verified all four sign combinations of $(d_1, d_2)$ give $\max_{a,b} Z(Y^{(a,b)}) - \min_{a,b} Z(Y^{(a,b)}) = |d_1| + |d_2| \ge 7/4 > 5/4 = \operatorname{diam}(\{d(z) < 1/8\})$, forcing $\sum_{a,b} d(Z(Y^{(a,b)}))^2 \ge 1/64$ on $L$ and $\Pr[L] \le 256\,\delta$.
- **Lemma 3 (Dichotomy on Large Jumps, L88–103) — Verified airtight.**
  - $\Pr[L] \le 256\delta < 1/1000$ forbids two indices with $p_j > 1/4$.
  - Case 1 gives $\sum_{j \neq j^*} p_j \le 2048\,\delta$.
  - Case 2: splitting at minimal $k$ with $\sum_{j=1}^k p_j \ge 1/2$ forces $\sum_{j=1}^n p_j \le 1$; elementary inequality $1 - x \ge e^{-2x}$ on $[0, 1/2]$ and $e^{2.01} < (2.72)^2 \cdot \frac{100}{99} < 8$ give $\prod (1 - r_j) > 1/8$ for all $r_j \in [0, 1/2]$ with $\sum r_j \le 1.005$; summing over disjoint $A_i \cap A_j \cap \bigcap_{k \neq i,j} A_k^c \subseteq L$ gives $\sum_{i < j} p_i p_j \le 2048\,\delta$.

### §2. Fourth-Moment Concentration Lemma (Lemma 4, L107–148)
- **Verified airtight** (including $t = 0$).
  - Checked $\mathrm{E}[W_k^4] = \sum \mathrm{E}[U_j^4] + 6 \sum_{i<j} \mathrm{E}[U_i^2]\mathrm{E}[U_j^2] \le \frac{1}{2500} V_k + 3 V_k^2$.
  - **Step 4a ($V < 1/100$):** Minimal $k$ with $V_k \ge 1/100$ has $V_k \le 26/2500$, $m_4 = 2054/6{,}250{,}000$. Reflection $(W_k, r) \mapsto (-W_k, 1 - r)$ swaps $E_0, E_1$ and justifies $\Pr[E_1] \le 1/2$; $|r| > 3/10$ contradicts $V_k \le v_{\max}$; on $E_1$, $W_k > 13/20 > 0$ validates all three Markov bounds; Cauchy–Schwarz bounds $E^c$; $\mathrm{E}[W_k] = 0$ forces $|r| < 0.0171$, yielding $V_k < 0.0023 < 0.01$, contradiction. Averaging over independent $R$ forces $\delta' \ge 1/6{,}400{,}000$, contradiction.
  - **Step 4b ($\mathrm{E}[(S - b)^2] \le 11\delta'$):** Chebyshev on $|W| \le 3/16$ excludes $c \in (-\infty, -1/4) \cup (1/4, 3/4) \cup (5/4, \infty)$, so $|c - b| \le 1/4$. On $G = \{|W| \le 1/4\}$, $d(S) = |S - b|$ and $\Pr[G] > 21/25$; completing the square + fourth-moment truncation $\mathrm{E}[W^2 \mathbf{1}_{G^c}] \le \frac{304}{625} V$ + Cauchy–Schwarz give $\delta' \ge \frac{5525}{13125} V > \frac{2}{5} V$, so $V \le \frac{5}{2} \delta'$. Finally $(a+x)^2 \ge \frac{1}{2}x^2 - a^2$ gives $(c-b)^2 \le \frac{25}{3}\delta'$ and $\mathrm{E}[(S - b)^2] = V + (c-b)^2 \le \frac{65}{6}\delta' < 11\delta'$.

### §3. Completion in Cases 1 and 2 (L152–212)
- **Case 1 (L160–176) — Verified airtight** (with tiny symbol-shadowing nit `N1` at L167). Product conditioning on $E_{\mathrm{other}} = \bigcap_{j \neq j^*} E_{0,j}$ preserves independence across $j \neq j^*$; Lemma 4 on $G_{j^*}(x_{j^*}^0) + S$ gives $\mathrm{E}[(S - c_0)^2] \le 22\delta$; setting $h_{j^*} = \mathbf{1}[G_{j^*} + c_0 \ge 1/2]$ and $h_j \equiv 0$ ($j \neq j^*$) yields $\mathrm{E}[(F - H)^2] \le 642{,}416\,\delta \le K\delta$.
- **Case 2 (L178–212) — Verified airtight.**
  - Nested events $E_{0,j}^{\mathrm{in}} \subseteq E_{0,j}$ satisfy $\Pr[E_0] > 1/8$; Lemma 4 yields $b \in \{0, 1\}$ with $\mathrm{E}[(S^{(-j)} - b)^2] \le \mathrm{E}[(S - b)^2] \le 88\delta$.
  - Symmetry $F \mapsto 1 - F$ cleanly reduces $b = 1$ (giving $\mathrm{AND}_0$) to $b = 0$ (giving $\mathrm{OR}_0$).
  - Disjoint decomposition $E_{0,j}^c = B_j^+ \sqcup B_j^- \sqcup M_j$ (valid since $|A_j| \le 4\eta = 1/50 < 3/4$ on $E_{0,j}$):
    1. $M_j \times E_{0,j}^{\mathrm{in}} \subseteq \{\Delta_j \in (\eta, 7/8)\}$ (since $3/4 + 3/200 < 7/8$) gives $\sum \Pr[M_j] \le 1{,}280{,}000\,\delta$.
    2. Pairwise disjoint $E_j^- = B_j^- \cap E_0^{(-j)} \cap \{|Z^{(-j)}| \le 1/4\}$ have $Z(X) \le -1/2$ ($d(Z)^2 \ge 1/4$) and $\Pr[E_j^-] \ge \frac{1}{16}\Pr[B_j^-]$, giving $\sum \Pr[B_j^-] \le 64\,\delta$.
    3. Pairwise union bound on $B_i^+ \cap B_j^+$ gives $\sum_{i < j} \Pr[B_i^+ \cap B_j^+] \le 1{,}282{,}048\,\delta$.
  - Covering $\{\pm 1\}^m$ by $E_{\mathrm{bad}}$ and pairwise disjoint $E_0, E_1^+, \dots, E_n^+$ yields $\mathrm{E}[(F - H)^2] \le 4\mathrm{E}[(F - Z)^2] + 2{,}564{,}936\,\delta \le 2{,}564{,}940\,\delta \le K\delta$, hence $\|f - (1 - 2H)\|_2^2 \le K\epsilon$.

---

## 3. Verification Script Audit (`verify.py`)

### Verbatim Execution
Command: `.venv/bin/python -B -W error -u targets/rubinstein-1512.09045-disjoint-fourier/verify.py` (exit `0`):
```text
Suite 1 PASS: all exact rational constants verified (K = 64000000)
Suite 2a PASS: m=3 all + m=4 (eps<=1/8) checked=558, max ratio=4/1
Suite 2b PASS: structured m=6 families + exact Lemma 1 & Lemma 2 bounds verified
Suite 3 PASS: AST_BAD: [] (zero float, zero Div/FloorDiv/Pow)
PASS
```

### Independent External AST Audit
- `4168` AST nodes, `444` lines, stdlib-only imports `['ast', 'fractions', 'itertools', 'pathlib']`, `0` float/complex constants, `0` `/` divisions, `0` `//` floor divisions, `0` `**` powers, `84` `assert` statements, trailing newline `True`.
- Verified `verify_constants()` checks every single rational inequality in Lemmas 1–4 and Cases 1–2 (including exact Taylor upper bound $e < 2.72$ and `e^{0.01} < 100/99`), and `verify_boolean_examples()` cross-checks Parseval, exhaustive $m=3$ / low-$\epsilon$ $m=4$ ratios (max `4/1`), and exact swap-lemma bounds on $m=6$ structured functions.

---

## 4. Defects, Nits, and Caveats / Residuals

### Blocking Defects
- **None (`0`).**

### Minor Non-Blocking Nits (`1`)
- **`N1` (`PROOF.md` L167 vs L154):** In Case 1 (`L167`), the symbol $x_{j^*}^0 \in \{\pm 1\}^{I_{j^*}}$ is freshly chosen by averaging $\mathrm{E}_{X_{-j^*}}[d(G_{j^*}(x) + Z_{-j^*})^2] \le \delta$, shadowing the anchor symbol $x_{j^*}^0$ defined at `L154` (completely harmless since the `L154` anchor for $j^*$ is unused in Case 1).

### Caveats / Residuals (`1`)
- **`R1` (Gate 3 novelty / post-2015 citer verification):** Quick web searches found no prior proof or disproof of Conjecture 9.1 or Conjecture 9.2 (`arXiv:1512.09045v1`). Gate 3 should independently check all 2016–2026 citations of Rubinstein–Safra (`arXiv:1512.09045` / Rubinstein's 2012 MSc thesis), including Filmus–Mossel (`1809.03089`), Filmus–Ihringer (`1901.08839`), Filmus (`2107.07833`), and related FKN/product-space stability literature via `OpenAlex`/`S2`.
