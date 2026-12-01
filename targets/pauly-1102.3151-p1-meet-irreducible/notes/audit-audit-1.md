# Gate 3 Independent Adversarial Audit — `targets/pauly-1102.3151-p1-meet-irreducible/`

- **Auditor:** `audit-1` (`Gemini Pro Next`; blind mathematical audit completed before reading `notes/check-check-1.md` and `notes/indep_check_check-1.py`)
- **Target:** `targets/pauly-1102.3151-p1-meet-irreducible/` (Arno Pauly, *Many-one reductions and the category of multivalued functions*, `arXiv:1102.3151v2` `multivalued-mscs-arxiv.tex` `Question~\ref{question:1p1}` `L716–719` / *MSCS* **27**(3):376–404, 2017, `DOI:10.1017/S0960129515000262`)
- **Verdict:** **PASS** (zero blocking defects across both Theorem 1 Construction B and Theorem 2 Construction A; minor non-blocking citation/wording nits and VoR disclosure logged in Section 5).

---

## 1. Primary-Source Statement & Definition Fidelity

Verified verbatim against `tools/.arxiv_cache/eprint/1102.3151_tex/multivalued-mscs-arxiv.tex`:

- **Definitions (`L122–147`, `L420–426`, `L602–605`, `L658–675`):**
  - Outer category $\mathbf{mult}_{|\{0,1\}^*}$ of arbitrary multi-valued functions $f : \subseteq \{0, 1\}^* \rightrightarrows \{0, 1\}^*$ (no polynomial output-length bound or single-bit restriction).
  - Reduction category $\mathcal{P}_1$: polynomial-time computable partial functions $f : \subseteq \{0, 1\}^* \to \{0, 1\}^*$ (`L660`), with $f \le_m^p g$ iff $\exists H, K \in \mathcal{P}_1$ such that $H\langle x, y \rangle \in f(x)$ whenever $y \in g(K(x))$ (`L663`).
  - Meet $\oplus$: $(f \oplus g)(\langle x, y \rangle) = 0 f(x) \cup 1 g(y)$ (`L422`, `L604` noting the source typo `1g(x)` for `1g(y)` clarified at `L635`), satisfying $\inf_{\le_m^p}\{f, g\} = f \oplus g$ (`L425–426`).
  - Degree $1$ (`Prop~\ref{proppolytype1bottom}`, `L672–675`): least element in $\mathfrak{P}_1 \setminus \{0\}$, consisting precisely of all multi-valued functions admitting a polynomial-time computable choice function.
- **Open Question (`Question~\ref{question:1p1}`, `L713–719`):** *"Is $1 \in \mathcal{P}_1$ meet-irreducible?"* (where $\mathcal{P}_1$ denotes the degree lattice $\mathfrak{P}_1$, matching `L710`). Exhibiting $\mathbf{f}, \mathbf{g} \in \mathfrak{P}_1$ with $\mathbf{f} > 1$, $\mathbf{g} > 1$, and $\mathbf{f} \oplus \mathbf{g} = 1$ refutes `question:1p1` unconditionally.

---

## 2. Adversarial Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md` `L1–74`)

1. **Lemma 1 — Tower Recognizer (`L17–24`):**
   - $t_0 := 2$, $t_{k+1} := 2^{t_k}$ ($2, 4, 16, 65536, 2^{65536}, \dots$).
   - Loop invariant $\mathrm{cur} = t_k \le n$ with early exit when $\mathrm{cur} > b = \lfloor \log_2 n \rfloor$ (since then $t_{k+1} = 2^{\mathrm{cur}} \ge 2^{b+1} > n$, placing $n$ strictly between $t_k$ and $t_{k+1}$) correctly decides $n \in \{t_k : k \ge 0\}$ and returns $k$ (and parity $k \bmod 2$) in $O((\log n)^2)$ time given binary $n$ (and $O(n)$ time scanning $x$). **PASS.**

2. **Lemma 2 — Inverse Polynomial Bound on Projections (`L26–31`):**
   - Any polynomial-time pairing $\langle \cdot, \cdot \rangle$ with $\pi_1, \pi_2 \in \mathcal{P}_1$ bounds $|x| = |\pi_1(z)|$ and $|y| = |\pi_2(z)|$ by a common polynomial $C_0(|z| + 1)^{d_0}$ on $z = \langle x, y \rangle$. Valid for both bijective and non-surjective injective pairings (since $\mathcal{P}_1$ allows partial poly-time functions on $\dom(f \oplus g) = \operatorname{im}(\langle \cdot, \cdot \rangle)$). **PASS.**

3. **Theorem 1 — Construction B (`f_pad, g_pad`, `L35–55`):**
   - **Total & Linear-Time Decidable Graphs:** $f_{\mathrm{pad}}(x) = \{0^{2^{|x|}}\}$ on even towers $|x| = t_{2i}$ (else $\{0\}$), $g_{\mathrm{pad}}(y) = \{0^{2^{|y|}}\}$ on odd towers $|y| = t_{2j+1}$ (else $\{0\}$). Both are total ($\neq 0$ in $\mathfrak{P}_1$), single-valued, and graph-decidable in $O(|x| + |u|)$ via Lemma 1 + all-zero scan + binary power-of-2 bit-length check $\log_2 |u| = |x|$.
   - **$\mathbf{f}_{\mathrm{pad}} > 1, \mathbf{g}_{\mathrm{pad}} > 1$:** Any poly-time choice function running in time $\le C(|x| + 1)^d$ cannot output length $2^{t_{2i}}$ on $0^{t_{2i}}$ once $2^{t_{2i}} > C(t_{2i} + 1)^d$; hence $\mathbf{f}_{\mathrm{pad}} \neq 1$, and being nonzero gives $\mathbf{f}_{\mathrm{pad}} > 1$ (`Prop~\ref{proppolytype1bottom}`). Symmetrically $\mathbf{g}_{\mathrm{pad}} > 1$.
   - **$\mathbf{f}_{\mathrm{pad}} \oplus \mathbf{g}_{\mathrm{pad}} = 1$:** On $z = \langle x, y \rangle$, compute $x = \pi_1(z), y = \pi_2(z)$ and test $|x| = t_{2i}$ and $|y| = t_{2j+1}$. If either fails, `00` or `10` is immediately valid. If both hold, distinct parity guarantees $2i \neq 2j + 1$, so the smaller tower index satisfies $2^{\min(|x|, |y|)} = t_{\min+1} \le t_{\max} = \max(|x|, |y|) \le C_0(|z| + 1)^{d_0}$ (Lemma 2), allowing $I_{\mathrm{pad}} \in \mathcal{P}_1$ to print the smaller side's witness in $\mathrm{poly}(|z|)$ time. **PASS.**

4. **Theorem 2 — Construction A (`f_1, g_1`, 1-Bit `{0,1}` Outputs, `L59–74`):**
   - **Decidable Graphs & Totality:** $f_1, g_1 : \{0, 1\}^* \to \{0, 1\}$ are total, single-valued, `{0,1}`-valued, and graph-decidable in $\mathrm{DTIME}(2^{O(n)})$ via clocked universal TM simulation $U_{\mathrm{sim}}(r, c, x, 2^{|x|})$ indexed by a standard pairing bijection $i \leftrightarrow \langle r, c, m \rangle$.
   - **$\mathbf{f}_1 > 1, \mathbf{g}_1 > 1$:** Any valid choice function $h \in \mathcal{P}_1$ for $f_1$ must be total and `{0,1}`-valued. Taking $(T_r, c)$ computing $h$ in time $\le (|x| + 2)^c$, universal simulation overhead is polynomial in $(|x| + 2)^c$ (e.g. $\le C_r (|x| + 2)^{2c}$ for a constant $C_r$ depending only on $T_r$). Choosing $m$ large enough makes $i = \langle r, c, m \rangle$ satisfy $C_r (t_{2i} + 2)^{2c} < 2^{t_{2i}}$, so $U_{\mathrm{sim}}$ completes without `TIMEOUT` and $f_1(0^{t_{2i}}) = \{1 - h(0^{t_{2i}})\}$, contradiction. Symmetrically for $g_1$ on $0^{t_{2j+1}}$.
   - **$\mathbf{f}_1 \oplus \mathbf{g}_1 = 1$:** On $z = \langle x, y \rangle$, when both $|x| = t_{2i}$ and $|y| = t_{2j+1}$, the smaller side $s = \min(|x|, |y|)$ satisfies $2^s \le \max(|x|, |y|) \le C_0(|z| + 1)^{d_0}$, so executing the exact same deterministic $2^s$-step universal simulation $U_{\mathrm{sim}}$ takes $O(2^s \cdot \mathrm{poly}(s)) = \mathrm{poly}(|z|)$ time and agrees identically with $f_1(x)$ (or $g_1(y)$), including on `TIMEOUT` inputs where both output `0`. **PASS.**

---

## 3. Computational & AST Verification (Directly Executed)

1. **Primary verifier (`targets/pauly-1102.3151-p1-meet-irreducible/verify.py`):**
   - Command: `.venv/bin/python -u targets/pauly-1102.3151-p1-meet-irreducible/verify.py`
   - Output: `exit 0`, Suites 1–4 `ALL VERIFICATION SUITES PASS`.
   - External AST audit: `{'floats': [], 'truedivs': [], 'floordivs': [], 'float_calls': [], 'rands': []}`.
2. **Independent verifier (`targets/pauly-1102.3151-p1-meet-irreducible/notes/indep_check_check-1.py`):**
   - Command: `.venv/bin/python -u targets/pauly-1102.3151-p1-meet-irreducible/notes/indep_check_check-1.py`
   - Output: `exit 0`, `[1/4]`–`[4/4]` `ALL CHECKS PASSED`.
   - External AST audit: `{'floats': [], 'truedivs': [], 'floordivs': [94, 104, 111, 112, 240, 244, 245, 287, 299, 316, 322], 'float_calls': [(276, 'pow')], 'rands': []}` (`L276` is exact integer `pow(len(x) + 2, c)` with integer `c >= 1`, and `//` calls are exact integer quotients; zero floats, zero `/`, zero `random`).

---

## 4. Prior-Art & Novelty Status

- Reviewed `notes/watch-1-prior-art.md` (`GENUINELY OPEN + EXACT MODEL MATCH`, `22` OA / `5` OC citers audited) and `notes/novelty-gate2-watch-6.md` (`PASS (NOVEL / CLEAR)`).

---

## 5. Non-Blocking Citation/Wording Nits & Disclosures

1. **Section number in `arXiv:1102.3151v2` (`TARGET.md` `L3`):** Counting all `\section` commands in `multivalued-mscs-arxiv.tex` (`L71` Introduction, `L100` Background, `L120` Many-one reductions in a categorical setting, `L596` Examples, `L774` Outlook), `\subsection{Polynomial-time many reductions (Type 1)}` (`L658`) is **Section 4.2** rather than `Section 3.2`. (All labels and line numbers `L658–724`, `L716–719` are already exact.)
2. **Minor label/line references (`COUNTEREXAMPLE.md` `L8, L55, L61`):** `L55` cites `Lemma~\ref{defoplus} (L426)` (`\label{defoplus}` is attached to the Definition at `L421`; the unlabeled Lemma $\inf_{\le_m}\{f,g\} = f \oplus g$ follows immediately at `L425–426`); `L8, L61` write `Theorem 681` to denote the theorem at source line `L681`.
3. **Minor wording precision (`COUNTEREXAMPLE.md` `L22, L63`):** In `L22`, $O((\log n)^2)$ is the time given the binary length $n = |x|$ (scanning string $x$ itself takes $O(n)$, still linear-time / poly-time). In `L63`, taking a standard Cantor pairing bijection $i \leftrightarrow \langle r, c, m \rangle$ makes decoding $\mathrm{poly}(\log(i+2))$ with $r, c, m \le i$.
4. **VoR access disclosure (carry into `RESULTS.md`):** Cambridge Core *MSCS* **27**(3):376–404 (2017) (`DOI:10.1017/S0960129515000262`) is paywalled/Cloudflare-gated; full text was verified from `arXiv:1102.3151v2` (updated `2015-12-30` after online VoR) plus Crossref VoR metadata/abstract per `watch-1` and `watch-6`.
