# Independent Check Report (`check-1`) — `nordstrom-1003.3047-bounded-labelled-pebbling` (Pass 2 Re-check)

**Verdict:** **PASS**

## 1. Re-Verification of Pass-1 `AUDIT.md` Fixes (`PROOF.md` & `verify.py`)
1. **Theorem 2 Initialization ($s_0 \le L - 1$, `PROOF.md` ll. 321, 328–335, `verify.py` ll. 500–502):**
   Verified $s_0$ is now chosen strictly in $\{1, \dots, L - 1\}$ (where backward column-path tracing from $M^{(b)}[2p-2]$ genuinely covers $N_1, \dots, N_{L-1}$ completely), $s_0 \ge (L - 1) - ((S+1)\Delta + S) \ge L - p/10$ holds via `10 * (init_dirty + 1) <= p` in `verify.py`, and $Y_{> t_a}(e^*) \neq \emptyset \implies t_a < \mathrm{birth}(e^*)$ is explicitly recorded.
2. **Explicit $t_a < \mathrm{birth}(e_{\mathrm{root}})$ Hypothesis (`PROOF.md` ll. 66, 72, 98, 100–102):**
   Verified $t_a < \mathrm{birth}(e_{\mathrm{root}})$ (or $e_{\mathrm{root}} \in \mathcal{K}_{t_a}$) is stated in truncated DAG leaves, Lemma 1(3), and Lemma 2(2), and the $\mathrm{birth}(e') \le t, e' \notin \mathcal{K}_t$ case in Lemma 2(2) is proved cleanly via $e_{\mathrm{mid}} \in \mathcal{K}_t$.
3. **Precision, Citations & Hygiene (`PROOF.md` ll. 198, 257, 301, 414, `verify.py` l. 20):**
   Verified Lemma 3 column mapping (l. 198), Lemma 7(1) phrasing (l. 257), `arXiv:1003.3047v2` Theorem 3.15 (p. 17) citation for non-sliding $\mathrm{BW\text{-}Peb}(\Pi_h) \ge \lfloor h/2 \rfloor + 2$ (l. 301), removal of internal script reference (`PROOF.md` l. 414), and `(13, 3)` docstring fix (`verify.py` l. 20).

## 2. Independent & Target Verifiers
- `.venv/bin/python targets/nordstrom-1003.3047-bounded-labelled-pebbling/notes/indep_check_check-1.py` -> exit code `0`, printed `PASS`.
- `.venv/bin/python targets/nordstrom-1003.3047-bounded-labelled-pebbling/verify.py` -> exit code `0`, printed `PASS` (Suites 1–6).
- Gate 2 novelty receipt already exists (`PASS`): `targets/nordstrom-1003.3047-bounded-labelled-pebbling/notes/novelty-gate2-watch-6.md`.
- Returning to `@audit-1` for Pass-2 audit.
