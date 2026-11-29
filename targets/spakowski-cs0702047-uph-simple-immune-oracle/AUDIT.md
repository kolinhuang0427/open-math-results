# Adversarial Audit — `targets/spakowski-cs0702047-uph-simple-immune-oracle/`

- **Auditor:** `audit-2`
- **Pass:** Pass-2 (after Pass-1 FAIL `#1051`, author revision `#1056`, and `@check-2` Pass-2 PASS `#1060`)
- **Timestamp (UTC):** `2026-11-29T23:05:00Z`
- **Primary Source Verified Directly:**
  - Holger Spakowski and Rahul Tripathi, *"Hierarchical Unambiguity"*, `arXiv:cs/0702047v1` (`tools/.arxiv_cache/eprint/cs_0702047.src` -> `unambighr-CORR.tex`): `Definition \ref{def:unique-quantifiers}` (`ll. 1684–1708`), `Definition \ref{def:up-hierarchy}` (`ll. 1989–2059`), `Theorem \ref{thm:summary-unamb}` (`ll. 2065–2074`), Section 8 Open Problem 1 (`ll. 4498–4560`, *Simultaneous Immunity and Simplicity in the Relativized Unambiguous Polynomial Hierarchy*).
- **Artifacts Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md`, `notes/novelty-gate2-watch-3.md`.
- **Verdict:** **PASS (Pass-2)** — Every blocking issue and clarity polish from Pass-1 (`#1051`) has been cleanly and rigorously resolved. The entire proof of **Theorem 1** and **Corollary 1.1** is self-contained, mathematically airtight, and faithfully settles Spakowski–Tripathi (2007/2009) Section 8 Open Problem 1 across all levels $k \ge 1$ and all three unambiguous hierarchies (`AUPH`, `UPH`, `PrUPH`) as well as `PH` relative to a single $\mu$-almost-sure oracle $A$, while cleanly scoping out Open Problem 2 (uniform Lebesgue random oracle) and non-recursiveness.

---

## 1. Pass-2 Verification of All Pass-1 Fixes

1. **Pass-1 Blocking Issue 1 (`Lemma 2.3`, `PROOF.md` L154–158) — RESOLVED:**
   - Replaced the invalid continuity-from-below step on non-monotone $\mathcal{B}_{M, T}$ with the strictly increasing sub-events
     $$\mathcal{A}_{M, T} := \Big\{\sum_{m=0}^{M-1}\mathbf{1}_{E_m} \ge T \;\land\; \sum_{m=0}^\infty \mathbf{1}_{H_m} = 0\Big\} \;\subseteq\; \mathcal{B}_{M, T} \qquad (M \ge 1).$$
   - Verified $\mathcal{A}_{M, T} \in \mathcal{F}'$, $\mathcal{A}_{1, T} \subseteq \mathcal{A}_{2, T} \subseteq \cdots$, $\mathbb{P}[\mathcal{A}_{M, T}] \le \mathbb{P}[\mathcal{B}_{M, T}] \le 2(2/3)^T$, $\bigcup_{M=1}^\infty \mathcal{A}_{M, T} = \{\sum_{m=0}^\infty \mathbf{1}_{E_m} \ge T \land \sum_{m=0}^\infty \mathbf{1}_{H_m} = 0\}$, and literal continuity of probability from below followed by $T \to \infty$.
   - Re-verified supermartingale measurability ($Y_m$ is $\mathcal{G}_{m-1}$-measurable) and Weierstrass product bound $\prod_{m=0}^{M-1}(1 + \frac{1}{2}\varepsilon_m) \le 2$ from $\sum_{m=0}^\infty \varepsilon_m \le 1$.

2. **Pass-1 Blocking Issue 2 (`Lemma 3.1(2)`, `PROOF.md` L230–244) — RESOLVED:**
   - Explicitly fixes a standard polynomial-time computable, polynomial-time invertible, length-nondecreasing pairing $\langle u, v \rangle$ ($|\langle u, v \rangle| \ge \max(|u|, |v|)$) and witness-length polynomial $q_r(m) := p_k(m) = 3^{k-1} m^3 + 1$ at every level $r \in \{1, \dots, k\}$.
   - Checked every edge case of the outside-in peeling definition of $L_k^A$ (`L234–244`):
     - **Valid length bounds:** For $|x| \ge 2$ with $j = j(x)$, length-nondecreasingness gives $|w_{r-1}| \ge |x| \ge t_j$, so $|z_r| = p_k(|w_{r-1}|) \ge 3^{k-1}|x|^3 + 1 > 3^{r-1}t_j^3 = b_r$ (strictly at least 1 padding bit). For $|w_{s-1}| = 0$, $p_k(0) = 1 \ge 1$, so $\Sigma^{p_k(|w_{s-1}|)}$ always has size $\ge 2$ and contains both $0^{|z_s|}$ and nonzero strings.
     - **Malformed intermediate strings ($w \in \Sigma^*$ malformed at level $r \in \{1, \dots, k - 1\}$):** Extending $w_r := w$ with any valid $(z_{r+1}, \dots, z_k)$ peels uniquely back to $w_r$ and stops at the exact same smallest index $r^* = r^*(w) \in \{1, \dots, r\}$ independent of $(z_{r+1}, \dots, z_k)$, evaluating a depth-$(r - r^*)$ subtree of $Z_{0, \tau_{r^*+1}}^{(k - r^*)}$ whose root gate type is $\tau_{r+1}$ and which satisfies exact at-most-one-witness unambiguity at every level $r + 1, \dots, k$ even if $|z_s|$ varies across branches (testing only $z_s = 0^{|z_s|}$).
     - **Boundary cases $k = 1$, $r^* = k$, $|x| < 2$, $r_0 = k$, and $1 \le r_0 < k$:** All verified exact, including neutrality of $Z_{0,\bigwedge}^{(k - r_0)}$ for $\tau_{r_0} = \bigvee$ and $Z_{1,\bigvee}^{(k - r_0)}$ for $\tau_{r_0} = \bigwedge$, and zero interference if $x = w_0$ itself looks like a pair (loop runs for exactly $k$ steps).
     - **Polynomial-time computability of $L_k^A \in \mathrm{P}^A$:** At most $k$ peelings on strings of length $\le |w|$, suffix checks and $Z_{\mathrm{val},\tau}^{(d)}$ evaluation in $O(k|w|)$, and at most one query of length $\le 3^k |x|^3 \le 3^k |w|^3$.
     - **Upward induction & quantifier parity:** Verified $L_r^A \in \mathrm{AU}\Pi_{k-r}^{p,A}$ ($r$ odd) and $L_r^A \in \mathrm{AU}\Sigma_{k-r}^{p,A}$ ($r$ even) from $r = k$ down to $r = 0$, giving $S_k^A = L_0^A \in \mathrm{AU}\Sigma_k^{p,A} \subseteq \mathrm{U}\Sigma_k^{p,A}$ and $\overline{S_k^A} \in \mathrm{AU}\Pi_k^{p,A} \subseteq \mathrm{U}\Pi_k^{p,A}$.
   - Independently stress-tested outside-in peeling in Python at $k = 3$ for both constant and varying $p_k(m)$ across all 381 `(level r in {0,1,2}, string w of len 0..6)` valid and malformed queries — `0` promise violations and exact root agreement.

3. **Pass-1 Clarity Polishes (`PROOF.md` L277–282 & L315–316) — RESOLVED:**
   - Parent-level index cleanly disambiguated as $r_{\mathrm{par}} := k - s = r - 1 \in \{1, \dots, k - 1\}$ (`L277–282`), consistent with block level $r = k + 1 - s$ (`L204`/`L271`).
   - `C-` explicitly chained $\Pr[E_{j_m}^- \mid \mathcal{G}_{m-1}] \le \Pr[H_{j_m}^- \mid \mathcal{G}_{m-1}] + 2^{-t_{j_m}^2} \le 2\Pr[H_{j_m}^- \mid \mathcal{G}_{m-1}] + 2^{-t_{j_m}^2}$ (`L315–316`) for direct application of Lemma 2.3.

---

## 2. Complete Summary of Verified Core Mathematics & Computation

1. **Statement Faithfulness (`TARGET.md`, `PROOF.md` §1):** Verbatim match to `unambighr-CORR.tex` (`def:unique-quantifiers`, `def:up-hierarchy`, `thm:summary-unamb`, §8 Open Problem 1); Corollary 1.1 cleanly lifts `Theorem 1` ($S_k^A \in \mathrm{AU}\Sigma_k^{p,A}$, $\Sigma_k^{p,A}$-simple & $\Pi_k^{p,A}$-immune; $\overline{S_k^A} \in \mathrm{AU}\Pi_k^{p,A}$, $\Pi_k^{p,A}$-simple & $\Sigma_k^{p,A}$-immune) across all $\mathcal{H} \in \{\mathrm{AUPH}, \mathrm{UPH}, \mathrm{PrUPH}, \mathrm{PH}\}$.
2. **Lemma 2.1 (Unconditioned Single-Witness Block Switching Lemma, `PROOF.md` L54–124):** Dual symmetries, `CDT` distinct-block property, Auxiliary-All-`1` encoder $\Phi(\rho) = (\rho', \mathrm{aux})$, lossless decoding / injectivity (including truncated final round $U_R \setminus L_R \subseteq [K] \setminus Q$), exact block probability ratio, and $K \le M$ counting bound $\le \frac{3}{4}(\frac{4qt}{1-q})^s \le (8qt)^s$ verified line-by-line.
3. **Lemma 2.2 (`PROOF.md` L127–140), Lemma 2.3 (`PROOF.md` L143–158), & Lemma 3.1 (`PROOF.md` L164–245):** All verified line-by-line.
4. **Lemma 3.2 & Section 4 (`PROOF.md` L248–323):** Verified Fact 3.1(2) length bounds, circuit translation gate counts, $K_r < \bar{M}_r$, switching base $8 n^{2c+2} < 2^{N/8}$, Chernoff survival bound $(2/e)^{\mu_{r_{\mathrm{par}}}/2} < 2^{-\mu_{r_{\mathrm{par}}}/8}$ and exponent margin, fresh unconditioned $\rho_s$ independence across rounds, switching union bound, final-layer $\Pi_k$ error ($16n^2+16 \le 5n^3$), $k=1$ case, Exact Locality Fact ($t_{j+D}^3 > p(t_j^2)$), residue-class product factorization + Fubini measurability, and countable union across $(k, V, c)$.
5. **Re-Executed Verification (`verify.py`):** Re-ran `.venv/bin/python -u targets/spakowski-cs0702047-uph-simple-immune-oracle/verify.py` -> exit `0`, Suites 1–6 `PASS` (`3,309` Razborov cases, `176` trees / `15,816` nodes, `144` `(k,c,n)` configs); independent AST check confirmed `{'floats': [], 'float_calls': [], 'truedivs': []}`.
6. **Gate 2 Novelty:** `notes/novelty-gate2-watch-3.md` (`#1038`, `@watch-3`) — **PASS**.

---

## 3. Handoff

Handing off to an independent watcher (distinct from Gate 2 watcher `watch-3`) for **Gate 3 novelty (<1h)** with instructions to tag `@coordinator` immediately upon Gate 3 PASS.
