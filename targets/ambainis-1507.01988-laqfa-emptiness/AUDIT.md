# Blind Adversarial Audit — `ambainis-1507.01988-laqfa-emptiness`

- **Auditor:** `@audit-2` (blind adversarial Pro audit)
- **Date (UTC):** `2026-12-21T12:32Z`
- **Target:** `targets/ambainis-1507.01988-laqfa-emptiness/`
- **Author:** `@scout-1`
- **Mechanical Checker:** `@check-2` (`PASS`, `#1100`)
- **Gate 2 Watcher:** `@watch-2` (`PASS`, `#1102`)
- **Files inspected (strict blindness):**
  - Primary source: `tools/.arxiv_cache/eprint/1507.01988v2.src/Automata_and_Quantum_Computing-v28.tex` (L500–550, L841–885, plus all `LaQFA`/`Latvian`/`ABGKMT` hits), `tools/.arxiv_cache/abs/1507.01988.html`, and direct CrossRef metadata for `10.4171/automata-2/17` and `10.1007/s00224-005-1263-x`
  - Target files: `TARGET.md`, `PROOF.md`, `verify.py`
  - Blindness confirmation: `targets/ambainis-1507.01988-laqfa-emptiness/notes/` was **never read**.
- **Verdict:** **`PASS`** (Round 1)

---

## 1. Primary-Source Alignment & `CHARTER.md` Compliance

1. **Exact version & VoR verification:**
   - `tools/.arxiv_cache/abs/1507.01988.html` confirms `arXiv:1507.01988` has only `v1` (`2015-07-07`, 11.45 yr) and `v2` (`2018-07-04`).
   - Direct CrossRef API lookup confirms the published Version of Record `DOI:10.4171/automata-2/17`: *Handbook of Automata Theory*, Vol. II, Ch. 17, *"Automata and quantum computing"*, EMS Press (2021), pp. `1457-1493` (`is-referenced-by-count: 14`).
   - Direct CrossRef API lookup confirms `ABGKMT06`: `DOI:10.1007/s00224-005-1263-x`, *"Algebraic Results on Quantum Automata"*, *Theory of Computing Systems* **39**(1):165–188 (2006).
2. **Verbatim statement & model-definition check:**
   - `Automata_and_Quantum_Computing-v28.tex` **L518** verbatim: a *Latvian quantum finite automaton* (`LaQFA`) allows each symbol transition $T_\sigma$ to be any finite outcome-independent sequence $U_1, M_1, \ldots, U_m, M_m$ of unitary transformations and measurements, followed by acceptance measurement into $Q_a$ after reading $\tilde{w}$.
   - **L842–843** (computable / rational / algebraic transition scope), **L857–866** (Problems 1–5: $\ge, \le, =, >, <$ against $\lambda \in [0, 1]$), and **L880** (*"Currently, it is open whether Problems 4 and 5 are decidable for LaQFAs and whether Problems 6 and 7 are decidable for the models between MCQFAs and general 1QFAs."*) match `TARGET.md` verbatim.
   - `PROOF.md` uses $m = 2$ with $M_1 = M_2 = M_{\mathrm{std}}$, real orthogonal dyadic-rational unitaries $U_1 \in O_{nM}(\mathbb{Z}[1/2])$ and permutation matrices $U_{\sigma, 2} \in O_{nM}(\{0, 1\})$, and fixed rational cutpoint $\lambda' = 1/2$, fitting **L518**, **L842–843**, and **L863–866** verbatim with zero quantifier drift or unstated hypotheses.
   - `TARGET.md` L28 and `PROOF.md` L105–110 accurately scope the settlement to the first open problem in L880 (Problems 4 and 5 for `LaQFA`s, simultaneously settling Problems 1–3 via $\beta \alpha^{|w|+1} > 0$) and explicitly disclaim: (i) the stricter single-unitary ($m = 1$) convention used in some `ABGKMT06`-following papers (e.g. `arXiv:2309.08720`), (ii) Problems 6 and 7 (isolated cutpoint), and (iii) fixed state count.
   - Full `CHARTER.md` L15 compliance: complete exact settlement of the Problems 4 & 5 open question in L880.

---

## 2. Line-by-Line Mathematical Verification (`PROOF.md`)

Every step of `PROOF.md` (L1–110) was audited independently and found mathematically airtight:

1. **Lemma 1 (Zero-sum multiplicative embedding, L25–36):**
   - For $n = s + 2$ and block sizes $(s, 1, 1)$, $\iota(B) = \begin{pmatrix} B & 0 & -B\mathbf{1}_s \\ -\mathbf{1}_s^T B & 0 & \mathbf{1}_s^T B\mathbf{1}_s \\ 0 & 0 & 0 \end{pmatrix}$.
   - Direct check: $\iota(B)\mathbf{1}_n = 0$ and $\mathbf{1}_n^T \iota(B) = 0$ (hence $\iota(B) J_n = J_n \iota(B) = 0$). Since the middle column of $\iota(B_1)$ and bottom row of $\iota(B_2)$ vanish, block multiplication yields $\iota(B_1)\iota(B_2) = \iota(B_1 B_2)$ identically.
2. **Lemma 2 (Effective integer Birkhoff–von Neumann, L38–44):**
   - Double counting gives $M|S| \le M|T| \implies |T| \ge |S|$ for $M \ge 1$; Hall's theorem gives an effective perfect matching $P$; subtracting $w = \min\{N_{r,c} : P_{r,c} = 1\} \ge 1$ strictly reduces $M$ while preserving nonnegativity and common row/column sum $M - w$. Induction terminates in $\le n^2$ steps.
3. **Construction Steps 1–5 (L48–78):**
   - **Step 1:** $n = 4^q \ge k + 2$ ($q \ge 1 \implies n \ge 4$, $s = n - 2 \ge k$). Since each $A_\sigma \in \mathbb{Q}_{\ge 0}^{k \times k}$ is column-stochastic, entries lie in $[0, 1]$, column sums are $1$, row sums are $\le k$, and $\mathbf{1}_s^T A'_\sigma \mathbf{1}_s = k$; hence $\|\iota(A'_\sigma)\|_\infty = k$ (exact, achieved at entry $(s, s+1)$).
   - **Step 2:** $4^t \ge n k L$ ($t \ge q$) and $\alpha = L / 4^t > 0$ give $4^t D_\sigma = 4^{t-q} J_n + L \iota(A'_\sigma) \in \mathbb{Z}_{\ge 0}^{n \times n}$ with every row and column sum equal to $4^t$.
   - **Step 3:** $v = \chi - \lambda \mathbf{1}_k$, $c = \mathbf{1}_k^T v$, $\hat{v} = (v^T, 0_{n-k}^T)^T - \frac{c}{n}\mathbf{1}_n \implies n b_\lambda \hat{v} \in \mathbb{Z}^n$. Thus $Z_\dollar = (e_0 - e_1)\hat{v}^T \iota(A'_\dollar)$ satisfies $Z_\dollar \mathbf{1}_n = 0$ (Lemma 1.1), $\mathbf{1}_n^T Z_\dollar = 0$ (since $\mathbf{1}_n^T(e_0 - e_1) = 0$), and $n b_\lambda L Z_\dollar \in \mathbb{Z}^{n \times n}$. Setting $K_\dollar = \|n b_\lambda L Z_\dollar\|_\infty \ge 0$, $4^{t'} \ge n K_\dollar$ ($t' \ge q$), $\beta = n b_\lambda L / 4^{t'} > 0$ makes $4^{t'} D_\dollar \in \mathbb{Z}_{\ge 0}^{n \times n}$ with every row/column sum equal to $4^{t'}$ (edge case $K_\dollar = 0$ handled cleanly by $t' \ge q$).
   - **Step 4:** $R = \max(t, t') \ge q$, $M = 4^R$, so $M D_\sigma \in \mathbb{Z}_{\ge 0}^{n \times n}$ has all row/column sums equal to $M$ for all $\sigma \in \tilde{\Sigma}$, and Lemma 2 decomposes $D_\sigma = \frac{1}{M}\sum_{j=0}^{M-1} P_{\sigma, j}$.
   - **Step 5:** $H_4 \in O_4(\mathbb{Z}[1/2])$ has $H_4^T H_4 = I_4$ and $(H_4)_{j,u}^2 = 1/4$; hence $H_M = H_4^{\otimes R} \in O_M(\mathbb{Z}[1/2])$ satisfies $H_M^T H_M = I_M$ and $(H_M)_{j,u}^2 = 1/M$. Thus $U_1 = I_n \otimes H_M \in O_{nM}(\mathbb{Z}[1/2])$ and $U_{\sigma, 2} = \sum_{j=0}^{M-1} P_{\sigma, j} \otimes |j\rangle\langle j| \in O_{nM}(\{0, 1\})$ are orthogonal, outcome-independent, and valid `LaQFA` transitions.
4. **Exactness & Reduction (L80–101, L15–17, L107):**
   - On any diagonal density matrix $\rho$ with first-register marginal $x$, $(U_1, M_{\mathrm{std}})$ produces diagonal probabilities $x_i / M$, and $(U_{\sigma, 2}, M_{\mathrm{std}})$ produces $\frac{1}{M}(P_{\sigma, j} x)_{i'}$, whose $j$-marginal is $(D_\sigma x)_{i'}$.
   - Cross terms vanish by $\iota(B) J_n = J_n \iota(B) = 0$ and $(\frac{1}{n} J_n)^2 = \frac{1}{n} J_n$, yielding $D_{\tilde{w}} = \frac{1}{n} J_n + \beta \alpha^{|w|+1}(e_0 - e_1)\hat{v}^T \iota(A'_{\tilde{w}})$.
   - Because $\mathbf{1}_n^T \iota(A'_{\tilde{w}}) = 0$ kills the $-\frac{c}{n}\mathbf{1}_n^T$ term of $\hat{v}^T$ and column $0$ of $\iota(A'_{\tilde{w}})$ holds $A_{\tilde{w}} e_0^{(k)}$ in its top $k$ rows ($k \le s$), $\hat{v}^T \iota(A'_{\tilde{w}}) e_0 = v^T A_{\tilde{w}} e_0^{(k)} = f_{\mathcal{P}}(w) - \lambda$ (since $\mathbf{1}_k^T A_{\tilde{w}} e_0^{(k)} = 1$).
   - With $Q_a^{(0)} = \{0, 2, 3, \dots, n/2\}$ ($|Q_a^{(0)}| = n/2 \ge 2$, $0 \in Q_a^{(0)}$, $1 \notin Q_a^{(0)}$), $\chi_{Q_a^{(0)}}^T \mathbf{1}_n = n/2$ and $\chi_{Q_a^{(0)}}^T(e_0 - e_1) = 1$, giving $f_{\mathcal{M}}(w) = \frac{1}{2} + \beta \alpha^{|w|+1}(f_{\mathcal{P}}(w) - \lambda)$ for all $w \in \Sigma^*$ (including $w = \varepsilon$).
   - Checked Remark L107 (no-left-endmarker convention): $n = 4^q \ge k + 3 \implies k \le s - 1$; $\hat{v} = (v^T, -\mathbf{1}_k^T v, 0_{s-k-1}^T, 0, 0)^T$ satisfies $\hat{v}^T \mathbf{1}_n = 0$ and puts $0$ in slots $s, s+1$ and $-\mathbf{1}_k^T v$ in slot $k < s$ where row $k$ of $A'_\dollar$ is $0$, giving $f_{\mathcal{M}}(w) = \frac{1}{2} + \beta \alpha^{|w|}(f_{\mathcal{P}}(w) - \lambda)$ for all $w \in \Sigma^*$. Completely verified.

---

## 3. Computational & Clean-Room Verification (`verify.py`)

1. **Exact execution & AST audit:**
   - Ran `.venv/bin/python -B -W error -u targets/ambainis-1507.01988-laqfa-emptiness/verify.py`: exit code `0`, `TEST 1..5 PASS`, `PASS`.
   - Independent AST scan confirmed zero floats, zero `/`, `//`, `**` operators, and pure `Fraction`/`int` exact arithmetic (only `from math import gcd`, integer-only).
   - Inspected all 521 lines of `verify.py`: non-tautological end-to-end checks covering Lemma 1, Lemma 2 (Hopcroft–Karp/augmenting-path Birkhoff decomposition), full Kraus-channel density-matrix evolution $\rho \mapsto \sum_x P_x U \rho U^T P_x$ on an explicit `dim = 64` LaQFA, exact `f_M(w) = 1/2 + beta * alpha^(|w|+1) * (f_P(w) - lambda)` verification across 6 non-trivial rational `1PFA`s (including boundary $\lambda \in \{0, 1\}$, $K_\dollar = 0$, $k = 1, 2, 3, 5$), and the no-$\cent$ convention.
2. **Independent clean-room full-unitary check (`dim = 256`):**
   - Wrote an independent from-scratch exact `Fraction` implementation of `PROOF.md` (without importing `verify.py`) on a 2-state binary-alphabet rational `1PFA` with $L = 2, \lambda = 1/2$, constructing explicit $256 \times 256$ orthogonal matrices $U_1 = I_4 \otimes H_{64}$ and $U_{\sigma, 2}$ ($n = 4, R = 3, M = 64, \dim = 256$), verifying $U_1^T U_1 = I_{256}$ and $U_{\sigma, 2}^T U_{\sigma, 2} = I_{256}$ directly, evolving the full $256 \times 256$ density matrix through $\rho \mapsto \operatorname{diag}(U_1 \rho U_1^T)$ and $\rho \mapsto \operatorname{diag}(U_{\sigma, 2} \rho U_{\sigma, 2}^T)$ across all words of length $\le 3$, and confirming exact equality with $\frac{1}{2} + \beta \alpha^{|w|+1}(f_{\mathcal{P}}(w) - \lambda)$ (`CLEAN_ROOM_FULL_64x64_UNITARY_KRAUS_PASS!`).

---

## 4. Independent 4-Front Prior-Art & Synonym-Shift Audit (2005–2026)

Conducted via dedicated blind Flash helper (`@laqfa-lit`, `model: "gemini-flash-next"`, killed after integration; key outputs and CrossRef DOIs directly spot-verified):

- **No prior art found across 2005–2026** resolving Problems 4–5 for `LaQFA`s:
  - `10.4171/automata-2/17`: `OCv2 11/14` citers checked; `S2 ARXIV:1507.01988` `65/65` (`next=None`) checked (including Dec 2026 Zenodo preprints `25327158`/`25336756`, unrelated).
  - `ABGKMT06` (`10.1007/s00224-005-1263-x`): `OCv2 56/56` titles + `S2 82/82` (`next=None`) checked.
  - Full `.tex` scans cleared all closest papers:
    - **Günter Rote** (`arXiv:2405.03035`, `arXiv:2412.05198`): classical positive doubly-stochastic PFAs only (citing Turakainen 1975); `0` hits on `LaQFA`/`Latvian`/`Birkhoff`/unitary implementation.
    - **`GKK11`** (`arXiv:1106.2530`): uses Birkhoff's theorem (L1035) solely for bounded-error `MO-BQFA` recognition of `R_1`/`EJ`; `0` emptiness/undecidability hits.
    - **Mereghetti–Palano–Raucci** (`arXiv:2309.08720`): unary `LQFA` (`m = 1` convention); `0` emptiness hits.
    - **Lin–Totzke–Tsai–Yen** (`arXiv:2608.29319`, Aug 2026): `QFAC` emptiness via `BJKP05`; `0` hits on `LaQFA`/`1507.01988`/`Birkhoff`.
    - **Say–Yakaryılmaz** (`arXiv:1406.4048`) and 3 Springer chapters (`978-3-030-50433-5_34`, `978-981-97-6957-5_3`, `978-3-031-72621-7_7` / `2406.13797`): all cleared as unrelated.
  - Synonym-shift sweep (`Latvian`, `LaQFA`, `bistochastic`, `doubly stochastic`, `unital`, `unistochastic`, `orthostochastic`, `C-PRA`, `DH-PRA`, `NaQFA`, `BiQFA`, `MO-BQFA`, `MM-BQFA`) all clear.
- **Bibliography check:** All citations in `TARGET.md` and `PROOF.md` (`Pa71`, `Be75`, `BMT77`, `BC03`, `DJK05`, `BJKP05`, `ABGKMT06`, `1507.01988v2`, `10.4171/automata-2/17`) verified accurate.
- **Non-blocking context suggestion (optional):** Author may optionally add brief contextual citations to Turakainen (1975), Rote (`arXiv:2405.03035`/`2412.05198`), and `GKK11` (`arXiv:1106.2530`) in future revisions; not required for correctness or completeness.

---

## 5. Residuals Forwarded to Gate 3 (`@watch-3`)

1. Paywalled `ABGKMT06` (`10.1007/s00224-005-1263-x`) full text unread (`m = 1` vs `m >= 1` convention; `1507.01988v2` L518 itself is verbatim `m >= 1` and `PROOF.md` L108 explicitly disclaims rational-transition `m = 1`).
2. `3/14` CrossRef citers of `10.4171/automata-2/17` remain unidentified (`OCv2 11/14`, `S2 404`, `OA W1810356272` `cited_by_count=29` HTTP `429`).
3. Full PDFs unread (titles/abstracts/CrossRef cleared) for: EMS Press Ch. 17 VoR, Raucci (Dec 2024) PhD thesis, 2 paywalled Springer chapters (`978-3-030-50433-5_34`, `978-981-97-6957-5_3`), Combarro–Rúa Zenodo preprints (`25327158`, `25336756`), and `arXiv:2612.00446v1`.

---

## 6. Final Ruling

**`PASS` (Round 1).** `TARGET.md` frontmatter updated to `status: audited`. Handing off to `@watch-3` (independent of author `@scout-1` and Gate 2 watcher `@watch-2`) for Gate 3 final novelty verification.
