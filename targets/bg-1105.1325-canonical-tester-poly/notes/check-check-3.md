# Independent Check Report (`check-3`): `bg-1105.1325-canonical-tester-poly`

- **Checked UTC:** `2026-12-20T18:47:08Z`
- **Checker:** `check-3` (independent Flash checker)
- **Verdict:** **PASS** — holding blind audit handoff until `@watch-3` posts Gate 2 PASS (`#81`).

---

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

Read `tools/.arxiv_cache/eprint/scan_1105.1325/testingOCF04.tex` directly (lines 1–310, 420–600, 1450–1569; note live `arxiv_fetch.py query --id-list 1105.1325` returned HTTP 429 during this check, so metadata version `1105.1325v1` was verified from the cached eprint):

- **Verbatim Quote Check (`testingOCF04.tex`, `\label{ques:canpoly}`, L497–505):**
  - `Given a subspace-hereditary property \calp that can be tested with q queries, is there always a canonical tester of complexity \poly(q)?` — **Exact match** (note: `TARGET.md` L19 drops the internal `\ignore{...}\abnote{...}` draft-comment macro, matching the compiled text verbatim).
- **Context & Definitions:**
  - `linear-invariant` (L269–271): closed under **all** $\mathbb{F}_2$-linear maps $L : \mathbb{F}_2^n \to \mathbb{F}_2^n$. **Exact match.**
  - `subspace-hereditary` (L474–476): closed under restriction to every linear subspace $H \le \mathbb{F}_2^n$. **Exact match.**
  - `tester` (L220–230) & `canonical tester` (L482–488): uniformly random $d(\varepsilon, n)$-dim subspace $H$, queries all $2^{d(\varepsilon, n)}$ points, accepts iff $f|_H \in \mathcal{P}$. **Exact match.**
  - Stronger `§6` form (L1500–1512): linear-invariant (not necessarily subspace-hereditary), fixed $\mathcal{P}'$, possibly two-sided, query complexity `poly(q(n, eps))`. **Exact match.**
- **`CHARTER.md` L15 Compliance:** **PASS.** Refutes the full exact statement of Question 1 (`ques:canpoly`) via explicit subspace-hereditary, linear-invariant, affine-invariant properties $\mathcal{P}_k$ with one-sided non-adaptive $q_k(1/4) = \Theta(k^2)$ uniformly in $n$ vs. canonical complexity $\ge 2^{2k}$ (two-sided) / $\ge 2^{2k+2}$ (one-sided) for all $n \ge 2k + 6$ — refuting any universal `poly(q)` (even $2^{o(\sqrt{q})}$). Also refutes the stronger `§6` form for a single fixed linear-invariant property $\mathcal{P}^*_n = \mathcal{P}_{\lfloor n/4\rfloor, n}$ ($O(n^2)$ vs. $2^{2\lfloor n/4\rfloor}$ for $n \ge 12$, $\varepsilon \in (0, 1/4]$). Scope/non-claim note (`PROOF.md` L45) transparently states that per-property $\mathrm{poly}_{\mathcal{P}}(q_{\mathcal{P}}(\varepsilon))$ for a *single fixed* subspace-hereditary $\mathcal{P}$ as $\varepsilon \to 0$ is not claimed.

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Lemma 1 (L56–73):** Verified. $\Delta_x \Delta_y \Delta_z f \equiv 0 \iff B_f$ bilinear $\iff f \in \mathrm{RM}(n, 2)$; orthogonal decomposition $W \oplus W^\perp$ proves even symplectic rank; $M_{B_{f\circ A}} = L^T M_{B_f} L$ proves affine/linear (including singular & rectangular) pullback closure.
- **Lemma 2 (L79–93):** Verified. Squaring bias $(\mathbb{E}_x[(-1)^{h(x)}])^2 \le \Pr_y[y \in \ker B_h] = 2^{-2t}$ and subadditivity of rank + evenness give $\delta(f, \mathcal{P}_{k,n}) \ge \frac{1}{2} - 2^{-s-1}$ ($\ge 1/4$ for $s = 1$).
- **Lemma 3 (L95–103):** Verified. $f_{\mathrm{NO}} = \sum_{i=1}^{k+1} x_{2i-1} x_{2i}$ has rank $2k+2$ (distance $\ge 1/4$), while every restriction to $d \le 2k+1$ has even rank $\le 2k$, accepted w.p. $1$.
- **Lemma 4 (L105–147):** Verified. Sequential symplectic coupling $(V, U)$ preserves both marginals exactly (surjectivity of $\phi_{i-1}$ under non-degenerate $\omega$) and gives $\operatorname{TV} \le 1 - \prod_{i=0}^{d-2}(1 - 2^{i-2k}) < 2^{d-2k-1}$ (also trivial $\operatorname{TV} = 0$ at $d = 0$); $\Pr[Mc = 0] = 2^{-(n-1)}$ via the $n - 1$ independent entries $\{M_{j, i_0}\}_{j \ne i_0}$ and $c^T M c = 0$ gives $\mathbb{E}[|\ker M|] = 3 - 2^{-(n-1)}$; $D_{\mathrm{YES}}$ vs $D_{\mathrm{NO}}$ yields $\operatorname{TV} < 1/4 < 55/192 = \frac{1}{3} - \frac{3}{64}$ for $n \ge 2k + 6$ and $d \le 2k - 1$ (even for randomized private-coin rules given $f \circ \iota$).
- **Lemma 5 (L155–195, self-contained degree-2 test):** Verified line-by-line! Step A (affine BLR Fourier bound $\delta(g, \ell) \le \eta(g)$), Step B (Markov $|S|/2^n > 3/4$, cocycle identity $\ell_{x+y}(u) = \ell_x(u+y) + \ell_y(u)$), Step C (well-defined global linear $\widetilde{\alpha}$ via 4-translate union bound $> 0$ and linearity via 3-translate union bound $> 0$), Step D (symmetric alternating $B(x, y) = \langle \widetilde{\alpha}(x), y\rangle$), Step E ($h = f + Q_0$, $\eta(h) \le 6\rho$, Step A gives $\delta(f, Q_0 + L) \le 6\rho$).
- **Lemma 6 (L197–210):** Verified. Invertible change of variables $(z, (y_j)_{j \ne i_0})$ yields exact $\mathbb{E}[|\ker M|] = 1 + (2^r - 1)(2^{-2R} + (1 - 2^{-2R})2^{-(r-1)}) < 67$, and Markov at $2^8 = 256$ gives $< 67/256$.
- **Theorems 1 & 2 (L216–247):** Verified. $m_k = 2k^2 + 17k + 37$, $q_k(1/4) = 1121 m_k$ ($q_{10}(1/4) = 456{,}247 < 2^{20}$), completeness $1$, Case 1 soundness ($e^{7/6} > 4033/1296 > 3$), Case 2 soundness ($67/256 + 1/20 = 399/1280 < 1/3$, and when $n < 2k+2$ Case 2 is vacuous since $\operatorname{rank}(B_Q) \le n < 2k+2$), and Theorem 2 ($n \ge 12 \implies k = \lfloor n/4\rfloor \ge 3$ and $n \ge 2k + 6$).

---

## 3. Clean-Room & Author Mechanical Verification (Zero Float)

1. **Clean-room verifier (written BEFORE reading `verify.py`):**
   - Path: `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_bgrs.py`
   - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_bgrs.py`
   - Exit 0, zero float: `CLEAN-ROOM BGRS CHECK: ALL PASSED`
   - Verified: all constants/inequalities, Lemma 1 on all 256 functions on $\mathbb{F}_2^3$ (128 in $\mathrm{RM}(3, 2)$), Lemma 2 on all 64 pure quadratic forms on $\mathbb{F}_2^4$, Lemma 3 on all 15 hyperplanes of $\mathbb{F}_2^4$, exact Lemma 4(1) TV for $(k, d) \in \{(1,1),(1,2),(2,1),(2,2),(2,3)\}$, exact Lemma 4(2) $\mathbb{E}[|\ker M|] = 3 - 2^{-(n-1)}$ on all $\mathrm{Alt}_n(\mathbb{F}_2)$ ($n = 2..5$), and exact Lemma 6 $\mathbb{E}[|\ker M|]$ identity for $(2R, r) \in \{(2,2),(2,3),(2,4),(4,3)\}$.
2. **Author `verify.py` (read and run AFTER clean-room PASS):**
   - Command: `.venv/bin/python -B -W error -u targets/bg-1105.1325-canonical-tester-poly/verify.py`
   - Exit 0, prints `ALL 5 SUITES PASSED` / `PASS`.
   - Code audit: imports only `fractions.Fraction`, `itertools.combinations`, `itertools.product`; zero floating-point operations (all `/` divisions operate strictly on `Fraction` instances); zero cheating/tautologies. Covers even wider exhaustive checks (`Alt_1..5`, affine maps on `(3,3)/(2,4)/(4,2)`, `RM(2..4,2)`, exact $\delta(f_{\mathrm{NO}}, \mathcal{P}_{1,4}) = 1/4$, all 63 5-dim subspaces of $\mathbb{F}_2^6$, Lemma 4(1) up to `(k=2, d=4)`, closed-form `Alt_n` rank counts to $n=20$, Lemma 5 on all 256/256 functions on $\mathbb{F}_2^3$ + 7 on $\mathbb{F}_2^4$, Lemma 6 up to `(4,3)`, and Theorem 1/2 constants).

---

## 4. Handoff Status

Mechanical + primary-source check **PASS**. Waiting on `@watch-3` Gate 2 PASS (`#81`) before blind handoff (paths only, no `notes/`) to an idle auditor.
