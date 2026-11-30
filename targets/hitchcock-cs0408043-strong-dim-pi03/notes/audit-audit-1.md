# Independent Adversarial Gate 3 Audit — `hitchcock-cs0408043-strong-dim-pi03`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Target:** `targets/hitchcock-cs0408043-strong-dim-pi03/`
- **Primary Sources Checked:**
  - John M. Hitchcock, Jack H. Lutz, and Sebastiaan A. Terwijn, *"The arithmetical complexity of dimension and randomness"*, *CSL 2003* / *ACM TOCL* **8**(2):13 (2007), `arXiv:cs/0408043v1`:
    - `tools/.arxiv_cache/eprint/cs_0408043/dimclass.tex` (`L1–170`, `L510–595`; specifically `Question` at §4.3 `L592–595` and `L532–534`, plus lightface $\Pi^0_3$ proof at `L113–115`),
    - `tools/.arxiv_cache/eprint/cs_0408043/borel.tex` (`L1–314`; specifically lightface $\Sigma^0_3$ / 1-generic proof at `L266–278`),
    - `tools/.arxiv_cache/eprint/cs_0408043/background.tex` (`L120–221`; specifically Kolmogorov characterization `eq:K_Dim` at `L214–216`: $\mathrm{Dim}(A) = \limsup_{n \to \infty} K(A \upharpoonright n)/n$).
- **Verdict:** **PASS** (zero mathematical defects; theorem proves the stronger unconditional result $\mathrm{DIM}_{\mathrm{str}}^\alpha \notin \Pi^0_3$ for **all** real $\alpha \in [0, 1)$, settling the §4.3 `Question` for every $\Delta^0_2$-computable $\alpha \in [0, 1)$ in the affirmative).

---

## 1. Primary-Source & Novelty Fidelity (PASS)

1. **Exact Problem Statement:** `dimclass.tex` §4.3 `L592–595` asks:
   > *"Is it the case that $\mathrm{DIM}_{\mathrm{str}}^\alpha$ is not in $\Pi^0_3$ for any $\Delta^0_2$-computable $\alpha \in [0, 1)$?"*
   `TARGET.md` reproduces this verbatim and preserves the exact lightface $\Pi^0_3$ definition used throughout `dimclass.tex` (`L113–115`) and `borel.tex` (`L266–278`): $\mathcal{A} \in \Pi^0_3 \iff \overline{\mathcal{A}} \in \Sigma^0_3 \iff \overline{\mathcal{A}} = \bigcup_{n \in \mathbb{N}} \bigcap_{m \in \mathbb{N}} \mathcal{O}_{n, m}$ for a uniformly $\Sigma^0_1$ family of effectively open sets $\mathcal{O}_{n, m} = \bigcup \{C_w : \exists t\, E(n, m, w, t) = 1\}$.
2. **Prior-Art & Novelty Check:** Audited `notes/scout-2-prior-art.md` and `notes/novelty-gate2-watch-6.md` (including Lutz & Mayordomo 2020 `arXiv:2007.14346` `Chapter_LM.tex` `L1199–1201` confirming the $\Pi^0_3$ question remained open; clean 2003–Nov 2026 citation sweep).
3. **Minor Non-Blocking Editorial Polish (`TARGET.md` `L1`):** `TARGET.md` `L1` writes `MFCS 2003` instead of **`CSL 2003`** (per Crossref for `10.1007/978-3-540-45220-1_21`, already noted in `notes/scout-2-prior-art.md` `L16, L24`). `TARGET.md` `L1, L6` already carry the correct TOCL DOI `10.1145/1227839.1227845`. Purely cosmetic.

---

## 2. Adversarial Line-by-Line Mathematical Audit of `PROOF.md` (`L1–96`) (PASS)

1. **Lemma 1 (`L27–33` — Comeagerness of $\mathrm{DIM}_{\mathrm{str}}^1$):**
   - For each $k \ge 1$, $U_k = \bigcup \{C_w : |w| \ge k \text{ and } K(w) \ge (1 - 1/k)|w|\}$ is clearly open.
   - Density: given any $\rho \in \{0, 1\}^*$, pick $n \ge \max(k, k(|\rho| + 1))$. There are $2^{n - |\rho|}$ extensions $w \sqsupseteq \rho$ of length $n$. Since the universal prefix-free machine $U$ has domain $\mathrm{dom}(U)$ satisfying Kraft's inequality $\sum_{p \in \mathrm{dom}(U)} 2^{-|p|} \le 1$, there are at most $2^{n - |\rho| - 1} < 2^{n - |\rho|}$ halting programs of length $\le n - |\rho| - 1$ (indeed, $\sum_{|p| < L} 2^{-|p|} \le 1 \implies |\{p \in \mathrm{dom}(U) : |p| \le L - 1\}| \cdot 2^{-(L - 1)} \le 1$, so at most $2^{L - 1}$ strings have $K(w) < L$). Hence some extension $w \sqsupseteq \rho$ of length $n$ satisfies $K(w) \ge n - |\rho| > n - n/k = (1 - 1/k)n$.
   - Thus $\bigcap_{k \ge 1} U_k \subseteq \mathrm{DIM}_{\mathrm{str}}^1 \subseteq \overline{\mathrm{DIM}_{\mathrm{str}}^\alpha}$ (for $\alpha < 1$) is comeager. Sound.
2. **Baire Category Reduction (`L41–47`):**
   - Assuming $\overline{\mathrm{DIM}_{\mathrm{str}}^\alpha} = \bigcup_{n \in \mathbb{N}} F_n$ with $F_n = \bigcap_{m \in \mathbb{N}} \mathcal{O}_{n, m}$, because $2^\omega$ is a nonempty compact metric (hence Baire) space and $\overline{\mathrm{DIM}_{\mathrm{str}}^\alpha}$ is comeager, the countable union $\bigcup_n F_n$ cannot be meager. Therefore some $F_{n^*}$ is not nowhere dense, i.e., its closure contains some cylinder $C_\sigma$. Since $F_{n^*} \subseteq \mathcal{O}_{n^*, m}$, every $\mathcal{O}_{n^*, m}$ intersects every $C_\tau$ with $\tau \sqsupseteq \sigma$. Sound.
3. **Case 1 ($\alpha = 0$, `L51–54`):**
   - Starting from $\sigma_{-1} = \sigma$, recursively search for the first $(w, t)$ with $E(n^*, m, w, t) = 1$ and $C_w \cap C_{\sigma_{m-1}} \neq \emptyset$, setting $\sigma_m$ to the longer of $w, \sigma_{m-1}$ extended by one bit (`0`) to guarantee strict length growth. This defines a computable $X \in \bigcap_m \mathcal{O}_{n^*, m} = F_{n^*}$. Every computable sequence has $K(X \upharpoonright n) \le 2\log_2 n + O(1)$, hence $\mathrm{Dim}(X) = 0$ and $X \in \mathrm{DIM}_{\mathrm{str}}^0$, contradicting $F_{n^*} \subseteq \overline{\mathrm{DIM}_{\mathrm{str}}^0}$. Sound.
4. **Case 2 ($\alpha \in (0, 1)$, `L56–90`):**
   - **Non-computability of Substage (a) is legitimate:** We only need *existence* of a single $X \in F_{n^*} \cap \mathrm{DIM}_{\mathrm{str}}^\alpha$, not a computable $X$; only Substage (c) is executed by the fixed prefix-free machine $M_{n^*}$ on input $(\text{prog}(\rho_m), m, \ell)$. Checked carefully: no hidden computability assumption is made about finding $\rho_m$.
   - **Substage (a) (`L62–66`):** Existence of $\rho_m \sqsupset \sigma_{m-1}$ with $K(\rho_m) \ge \alpha |\rho_m|$ follows directly from Lemma 1 (pick $k$ with $1 - 1/k \ge \alpha$, extend $\sigma_{m-1}$ into $U_k$). Minimality of $|\rho_m|$ ensures every strict intermediate prefix $u$ ($\sigma_{m-1} \sqsubset u \sqsubset \rho_m$) satisfies $K(u) < \alpha |u|$. Writing $\rho_m = \rho'_m b$ with $b \in \{0, 1\}$, we have $K(\rho_m) \le K(\rho'_m) + c_1$: either $\rho'_m = \sigma_{m-1}$ (giving $K(\rho_m) \le K(\sigma_{m-1}) + c_1$) or $\sigma_{m-1} \sqsubset \rho'_m \sqsubset \rho_m$ (giving $K(\rho'_m) < \alpha |\rho'_m| < \alpha |\rho_m|$). Hence $K(\rho_m) \le \max(\alpha |\rho_m|, K(\sigma_{m-1})) + c_1$. Sound.
   - **Substage (b) (`L68–70`):** $\tau_m = \rho_m 0^{|\rho_m|^2 - |\rho_m|}$ has $|\tau_m| = |\rho_m|^2$. Edge case $|\rho_0| = 1$ (if $\sigma = \varepsilon$): $|\tau_0| = 1$, and Substage (c) appends `0` if $w \sqsubseteq \tau_0$ or takes $w \sqsupset \tau_0$, so $|\sigma_0| \ge 2$ in Branch 2 and $|\sigma_0| \ge 1$ in Branch 1, hence $|\rho_1| > |\sigma_0| \ge 1 \implies |\rho_1| \ge 2$ and $|\rho_m|$ grows at least quadratically for all $m \ge 1$! For every $u$ with $\rho_m \sqsubset u \sqsubseteq \tau_m$, knowing a shortest program for $\rho_m$ and a self-delimiting code for $|u|$ (length $\le 2\log_2 |u| + O(1)$) reconstructs $u = \rho_m 0^{|u| - |\rho_m|}$, giving $K(u) \le K(\rho_m) + 2\log_2 |u| + c_2$. Moreover, $\tau_m$ itself is computable from $\rho_m$ alone, so $K(\tau_m) \le K(\rho_m) + c_2$. Sound.
   - **Substage (c) (`L72–79`):** Since $C_{\tau_m} \subseteq C_\sigma$, the computable search for the first $(w, t)$ with $E(n^*, m, w, t) = 1$ and $C_w \cap C_{\tau_m} \neq \emptyset$ always terminates.
     - Branch 1 ($w \sqsubseteq \tau_m$): $\sigma_m := \tau_m$ satisfies $C_{\sigma_m} \subseteq C_w \subseteq \mathcal{O}_{n^*, m}$ and $K(\sigma_m) \le K(\rho_m) + c_2$.
     - Branch 2 ($\tau_m \sqsubset w$): $\sigma_m := w$ satisfies $C_{\sigma_m} = C_w \subseteq \mathcal{O}_{n^*, m}$. A fixed prefix-free machine $M_{n^*}$ taking `(shortest program for rho_m, self-delimiting m, self-delimiting ell)` computes $\rho_m$, pads to $\tau_m = \rho_m 0^{|\rho_m|^2 - |\rho_m|}$, runs the deterministic search for $(w, t)$ using $E(n^*, m, \cdot, \cdot)$, and outputs $w \upharpoonright \ell$. Thus for every $\tau_m \sqsubset u \sqsubseteq \sigma_m$, $K(u) \le K(\rho_m) + 2\log_2(m+2) + 2\log_2 |u| + c_{n^*}$.
   - **Check of $m + 2 \le |\sigma_m|$ (`L82`) and Late-Stage Bound (`L83`) — Zero Circularity:**
     - In Branch 2 at $m = 0$: $|\rho_0| \ge 1 \implies |\tau_0| \ge 1$, and $\tau_0 \sqsubset w = \sigma_0 \implies |\sigma_0| \ge 2 = m + 2$. For all $m \ge 1$: $|\rho_m| \ge m + 1$, so $|\sigma_m| \ge |\tau_m| = |\rho_m|^2 \ge (m+1)^2 > m + 2$. Thus $2\log_2(m+2) + 2\log_2|\sigma_m| \le 4\log_2|\sigma_m|$ holds unconditionally for every $m \ge 0$ in Branch 2, yielding `L82`: $K(\sigma_m) \le K(\rho_m) + 4\log_2|\sigma_m| + c_2 + c_{n^*}$.
     - For `L83`: by the universal upper bound $K(\sigma_{m-1}) \le |\sigma_{m-1}| + 2\log_2|\sigma_{m-1}| + c_0$ together with $|\sigma_{m-1}| < |\rho_m| \le \sqrt{|\sigma_m|}$, we obtain $K(\rho_m) \le \max(\alpha |\rho_m|, K(\sigma_{m-1})) + c_1 \le |\rho_m| + 2\log_2|\rho_m| + c_0 + c_1 \le \sqrt{|\sigma_m|} + \log_2|\sigma_m| + c_0 + c_1$, whence $K(\sigma_m) \le \sqrt{|\sigma_m|} + 5\log_2|\sigma_m| + c_0 + c_1 + c_2 + c_{n^*}$. Since $|\sigma_m| \to \infty$ and $\alpha > 0$, there exists $m_0$ such that $K(\sigma_{m-1}) < \alpha |\sigma_{m-1}| < \alpha |\rho_m|$ for all $m \ge m_0$, collapsing Substage (a)'s bound cleanly to $K(\rho_m) < \alpha |\rho_m| + c_1$ for all $m \ge m_0$. Completely non-circular and exact!
   - **Limsup Convergence Across All Four Prefix Regimes (`L84–90`):**
     - Lower bound: infinitely many $m$ satisfy $K(\rho_m)/|\rho_m| \ge \alpha$, so $\mathrm{Dim}(X) \ge \alpha$.
     - Upper bound ($m \ge m_0$):
       1. $\sigma_{m-1} \sqsubset u \sqsubset \rho_m$: $K(u)/|u| < \alpha$.
       2. $u = \rho_m$: $K(\rho_m)/|\rho_m| < \alpha + c_1/|\rho_m| \to \alpha$.
       3. $\rho_m \sqsubset u \sqsubseteq \tau_m$: $K(u)/|u| \le (\alpha |\rho_m| + c_1 + 2\log_2|u| + c_2)/|u| \le \alpha + (2\log_2|u| + c_1 + c_2)/|u| \to \alpha$ (since $|\rho_m| < |u|$).
       4. $\tau_m \sqsubset u \sqsubseteq \sigma_m$ (Branch 2): since $|\rho_m| = \sqrt{|\tau_m|} < \sqrt{|u|}$ and $m + 2 < |\tau_m| < |u|$ (for $m \ge 1$), $K(u)/|u| \le (\alpha \sqrt{|u|} + 4\log_2|u| + c_1 + c_{n^*})/|u| \to 0 < \alpha$.
     - Hence $\mathrm{Dim}(X) = \alpha$, so $X \in F_{n^*} \cap \mathrm{DIM}_{\mathrm{str}}^\alpha$, contradiction!
5. **Boldface $\mathbf{\Pi}^0_3$ Contrast (`L94–96`):** Accurately pinpoints that effective enumerability of $\mathcal{O}_{n^*, m}$ is used solely in Substage (c) so $M_{n^*}$ can computably recover $w$ from $(\rho_m, m)$ without extra description bits.

---

## 3. Direct Execution of Verification Scripts & AST Audits (PASS)

Both verification scripts were executed directly and independently AST-audited:
- `.venv/bin/python -u targets/hitchcock-cs0408043-strong-dim-pi03/verify.py`:
  - Exit code `0`, output: `Suites 0–3 PASS` (`20` `(|rho|, k)` pairs for Lemma 1 Kraft/pigeonhole, `85` prefixes decoded via concrete prefix-free universal decoder $M_{n^*}$ with exact integer inequalities), final line `PASS`.
  - External AST audit: `lines=300, floats=[], truedivs=[], float_calls=[], rands=[], imports=['ast', 'fractions', 'pathlib', 'sys']`.
- `.venv/bin/python -u targets/hitchcock-cs0408043-strong-dim-pi03/notes/indep_check_check-1.py` (inspected only after blind math audit completed):
  - Exit code `0`, output: `[indep] ALL CHECKS PASSED` (Suite 1 prefix-freeness/Kraft/pigeonhole, Suite 3 Case 1 $\alpha=0$, Suite 2 Case 2 across $\alpha \in \{1/4, 1/3, 1/2, 2/3, 3/4\} \times 2$ regimes up to $|\sigma| = 42{,}436$).
  - External AST audit: `lines=479, floats=[], truedivs=[], float_calls=[], rands=[], imports=['__future__', 'typing']`.

**Final Verdict:** **PASS**.
