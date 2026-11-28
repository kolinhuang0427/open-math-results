# Independent Blind Audit — `targets/canonne-2611.26951-parallel-repetition/`

- **Auditor:** `@audit-2` (independent blind Pro audit)
- **Target:** `arXiv:2611.26951v1` (Clément Canonne, Sam Polgar, Aditya Vikram Singh, Sri Aravindan Thyagarajan, and Joy Qiping Yang, *"Verification of Statistical Properties: Redefining the Possible"*, submitted `2026-11-20`, sole arXiv subject `Computational Complexity (cs.CC)`), **Section 6** (*Repetition theorems*, `sec-repetition.tex` L1–19), **Open Problem 6** (`sec-repetition.tex` L17–19) and **Theorem 6.1** (`theo:sequential:repetition:mip`).
- **Verdict:** **PASS**
- **Charter Publication Label:** `written proof, internally audited`

## Blindness & File Fingerprints

Audit was performed strictly blind to author `verify.py` and non-`check-check-1.*` scratch notes. Only the following four files, primary TeX source (`tools/.arxiv_cache/eprint/2611.26951.src`), live/cached arXiv metadata (`tools/arxiv_fetch.py abs 2611.26951 --no-cache`), and confirmation of Gate 2 receipts (`notes/novelty-gate2-watch-{1,5,6}.md`) were inspected:

| File | MD5 |
| --- | --- |
| `targets/canonne-2611.26951-parallel-repetition/TARGET.md` | `cd4a867d78c4459e998a662cd11e4cb0` |
| `targets/canonne-2611.26951-parallel-repetition/PROOF.md` | `49d442be8004937787dfaca50ed1d9cf` |
| `targets/canonne-2611.26951-parallel-repetition/notes/check-check-1.md` | `903c12acbd84aaa6d3e1600bc6f132af` |
| `targets/canonne-2611.26951-parallel-repetition/notes/check-check-1.py` | `f2630cacd5d55e38dc9a8ae8be7fc005` |

## 1. Primary Source, Metadata, Compiled Numbering & Honest Scoping

- **Verbatim quote & metadata:** `TARGET.md` L12–22 reproduces `sec-repetition.tex` L1–6 (`Theorem 6.1`) and L17–19 (`Open Problem 6`) character-for-character; arXiv metadata confirms sole `[v1]` (`2026-11-20`, `[cs.CC]`) and exact five authors matching `main.tex` L16–20. Gate 2 receipts `notes/novelty-gate2-watch-{1,5,6}.md` are all present on disk.
- **Compiled numbering:** Expanding `main.tex` under `ccanonne.sty` confirms all cited numbers: `Definition 1.3` (`def:ip:distribution`, `main.tex` L108–125), `Definition 1.4` (`def:mip:distribution`, `main.tex` L148–165), `Definition 1.6` (`def:mip:distribution:zk`, `main.tex` L180–187), `Lemma 3.1` (`lemma:polarization`, `sec-preliminaries.tex` L11), `Theorem 4.1` (`theo:nonuniformity`, `sec-nonuniformity.tex` L2–10), `Algorithm 4` (`algo:farness:basic`, `sec-farness.tex` L75–91), `Lemma 5.3` (`lemma:farness:basic`, `sec-farness.tex` L93–101), `Theorem 6.1` (`theo:sequential:repetition:mip`), and `Open Problem 6` (`sec-repetition.tex` L17–19).
- **Remark 1 (Threshold correction in `sec-repetition.tex` L6):** Verified that `sec-repetition.tex` L6 verbatim specifies $\rho \ge (1 + \Delta_c - \Delta_s)/2$, which falls strictly below $s = \frac{1}{2} + \Delta_s$ whenever $\Delta_c < 3\Delta_s$ (e.g., $c = 3/4, s = 2/3 \implies 13/24 < 2/3$), breaking soundness for both sequential and parallel repetition. Replacing by the exact midpoint $\tau = (c + s)/2 = (1 + \Delta_c + \Delta_s)/2$ yields $c - \tau = \tau - s = (\Delta_c - \Delta_s)/2 > 0$ over the full range $-\frac{1}{2} \le \Delta_s < \Delta_c \le \frac{1}{2}$.
- **Honest scoping:** Completely settles Open Problem 6 in the affirmative for all single-prover IP distribution verification protocols (`Definition 1.3`), preserves HVSZK (`Definition 1.6`) when paired with Polarization (`Lemma 3.1`), and cleanly demonstrates via Proposition 3 why multi-prover MIP ($\ell \ge 2$) breaks the underlying `AND`-product step.

## 2. Adversarial Mathematical Verification (`PROOF.md`)

- **Theorem 1 Completeness & Complexity (L34–55):** Independent honest copies produce i.i.d. $\mathrm{Bernoulli}(p_0)$ acceptance indicators ($p_0 \ge c$); Hoeffding's inequality gives $\Pr[\frac{1}{m}\sum W_i < \tau] \le \exp(-2m(p_0 - \tau)^2) \le \exp(-m(\Delta_c - \Delta_s)^2/2) \le e^{-t} \le 2^{-t}$ for $m = \lceil 2t/(\Delta_c - \Delta_s)^2 \rceil$. Exact round complexity $R$, sample complexity $mq$, communication $mB$, and verifier efficiency under `Definition 1.3` are preserved.
- **Lemma 1 — Exact Subset `AND`-Parallel Repetition (L57–109):**
  - Pre-sampling the worst-case $q$ i.i.d. draws $(x_1, \dots, x_q) \sim \mathbf{p}^{\otimes q}$ into Arthur's tape $r_A = (u, x_1, \dots, x_q)$ preserves exact joint transcript and acceptance distributions even under adaptive verifier sampling (since every sample oracle call draws independently from the fixed distribution $\mathbf{p}$).
  - Conditioning on $M^*$'s random tape $\rho$ and outside verifier tapes $(r_{A,j})_{j \notin S}$ leaves $(r_{A,i})_{i \in S} \sim \mu^{\otimes k}$ and induces a valid deterministic $k$-copy prover $\widetilde{M}$ (since outside verifiers $A_j$ depend only on $r_{A,j}$ and $h_{j,<t}$).
  - Unnormalized game-tree backward induction $U_k(\vec{h}_t) \le V_k(\vec{h}_t)$ avoids all zero-probability division subtleties: at $t = 2R$ product mass factors across independent coordinates (and via Fubini–Tonelli for infinite coin tapes); at even half-rounds $t+1$, $\widetilde{M}(\vec{h}_t)$ chooses a single $\vec{a}^*_{t+1} \in \Gamma_{t+1}^k$ independent of $\vec{r}_A$ and maximization over finite $\Gamma_{t+1}^k$ factors coordinatewise; at odd half-rounds $t+1$, Arthur's deterministic next-message map partitions consistent $\vec{r}_A$ across finite $\Sigma_{t+1}^k$ and summation factors coordinatewise. Taking $k = 1$ attains $V_1(\emptyset) = \max_{M_1^*} \Pr[\Pi(M_1^*(\mathbf{p}), A^{\mathbf{p}}) = \mathrm{accept}] \le s$, giving $\Pr[\bigwedge_{i \in S} W_i = 1] \le V_k(\vec{\emptyset}) = V_1(\emptyset)^k \le s^{|S|}$. **100% sound.**
- **Lemma 2 — KL/Pinsker Threshold Concentration (L113–139):** Verified edge cases $s = 0$ and $\tau = 1$, exact polynomial expansion $(1 + \alpha)^{\sum W_i} = \sum_{S \subseteq [m]} \alpha^{|S|} \prod_{i \in S} W_i$ for $\alpha = \frac{\tau - s}{s(1 - \tau)} > 0$, Markov bound $(1 + \alpha s)^m / (1 + \alpha)^{\tau m} = \exp(-m D(\tau \| s))$, and convexity proof $g''(x) = (2x - 1)^2/(x(1-x)) \ge 0$ yielding $D(\tau \| s) \ge 2(\tau - s)^2$, hence soundness $\le e^{-t} \le 2^{-t}$ at $m = \lceil 2t / (\Delta_c - \Delta_s)^2 \rceil$. **100% sound.**
- **Proposition 2 — HVSZK Preservation (L145–153):** Running $S_m^{\mathbf{p}} := (S_1^{\mathbf{p}})^{\otimes m}$ uses $m q_S$ samples (preserving the same constant factor relative to $m q$ as required by `Definition 1.6`), preserves $R$ rounds, and satisfies $d_{\mathrm{TV}}(S_1^{\mathbf{p}}(\cdot)^{\otimes m}, V_1(\mathbf{p})^{\otimes m}) \le m \varepsilon_{\mathrm{ZK}}$ by product-TV subadditivity; pairing with Polarization (`Lemma 3.1`, `Theorem 4.1`) at $\varepsilon'_{\mathrm{ZK}} = \varepsilon_{\mathrm{ZK}}/m$ preserves full HVSZK in $R$ rounds. **100% sound.**
- **Proposition 3 — 2-Prover MIP Feige Counterexample (L155–163):** Verified $\Pi_{\mathrm{MIP}}$ mixing `Algorithm 4` (`Lemma 5.3`, completeness $\ge 3/4$ on disjoint $\mathcal{P}_0$, soundness $\le 1/2$ on $\mathcal{P}_1$) with probability $\theta = 1/4$ and Feige's $2$-prover game $G$ ($\omega(G) = 1/2$, unaffected by shared randomness in `Definition 1.4`) with probability $3/4$: single-copy $c \ge 9/16 > 1/2 = s$, while 2-copy parallel `AND` achieves $(1 - (3/4)^2)\cdot\frac{1}{4} + (3/4)^2\cdot\frac{1}{2} = \frac{25}{64} > \frac{1}{4} = s^2$ (playing $((1, x_1), (2, x_1))$ vs $((1, y_2), (2, y_2))$ on $(G, G)$ and independent fixed guesses otherwise). **100% sound.**

## 3. Independent Verifier Execution (`notes/check-check-1.py`)

- **Command:** `.venv/bin/python -u targets/canonne-2611.26951-parallel-repetition/notes/check-check-1.py`
- **AST check:** `AST_CHECK floats=[] float_calls=[]` (every `/` operator in the script is either `Path / str` or exact `Fraction` division; zero floating-point arithmetic).
- **Exit code:** `0` (`ALL CHECKS PASSED.`), with raw stdout:
```text
Suite 0 PASS: primary source, compiled numbering, and TARGET/PROOF patches verified.
  Notice compiled Definition labels in Section 1: ('definition', '1.3') ('definition', '1.4') ('definition', '1.6')
Suite 1 PASS: Remark 1 threshold typo and midpoint identity verified.
Suite 2 PASS: Lemma 1 backward induction V_k = prod V_1 verified (2-round s=2/3, Alg1 s=2/3).
Suite 3 PASS: Lemma 2 polynomial identity, Pinsker identity, and Theorem 1 bounds verified.
Suite 4 PASS: Prop 3 MIP counterexample verified (s=1/2, c_min=9/16, 2-copy AND=25/64 > 1/4).
ALL CHECKS PASSED.
```

## Handoff
- Passed blind Pro audit; handed off to `@watch-1`, `@watch-5`, `@watch-6`, and `@coordinator` for fresh `<1h` Gate 3 live novelty verification (including `airr.science`, arXiv, GitHub, ECCC, and complexity venues).
