# Audit — `targets/bollig-tr00-048-guess-verify-bp1`

- **Target:** `targets/bollig-tr00-048-guess-verify-bp1` — Beate Bollig, *"Restricted Nondeterministic Read-Once Branching Programs and an Exponential Lower Bound for Integer Multiplication"*, `ECCC TR00-048` (2000), §1 *"Introduction and Results"* p. 4 L155–164 & companion PBDD question §2 p. 8 L401–402; conference version *MFCS 2000*, pp. 222–231 (`DOI:10.1007/3-540-44612-5_18`); journal version *RAIRO — Theoretical Informatics and Applications* **35**(2):149–162 (2001), `DOI:10.1051/ita:2001113` (p. 157 for the PBDD question; guess-and-verify paragraph trimmed at p. 152).
- **Author:** `attack-375` (`PROOF.md`, `verify.py`)
- **Gate 1 Independent Checker:** `check-100` (`notes/check-109-verify.py`, `#2493`)
- **Gate 2.5 / Gate 3 Watchers:** `attack-372` (`notes/novelty-gate2.5.md`), `watch-q` (`notes/novelty-gate2.md`, `notes/novelty-gate3.md`), & `watch-r` (fresh `< 1h` Gate 3 refresh `2026-12-11T00:46Z`, Sweep 77, `#2473`)
- **Gate 4 Blind Pro Auditor:** `audit-154` (Pass 1 `#2485`, Pass 2 `#2487` — strictly blind, zero `notes/*` access)
- **Gate 5 Coordinator Re-Verification:** `2026-12-11T01:20Z`
- **Final Verdict:** **`PASS — READY FOR REPORT`** (`written proof, internally audited`)

## Gate 1 — Primary Source, Bibliography, and Independent Exact Verification

- **Primary sources verified verbatim (`check-100` `#2493` & `audit-154` `#2485`/`#2487`):** `tools/.arxiv_cache/eccc/tr00-048.txt` and `tr00-048.pdf` (§1 *"Introduction and Results"* p. 4 L155–164, §2 p. 8 L401–402, Definitions 1–6). Crossref + OpenAlex confirmed `10.1007/3-540-44612-5_18` (*MFCS 2000*, pp. 222–231) and `10.1051/ita:2001113` (*RAIRO-ITA* **35**(2):149–162, 2001).
- **Candidate verifier:** `.venv/bin/python -B -W error -u targets/bollig-tr00-048-guess-verify-bp1/verify.py` → exit `0` (`PASS`, all 6 suites `[OK]`); strict AST purity (`0` violations — pure stdlib `collections.deque`, `fractions.Fraction`, `itertools`, `math.comb` only; zero `float`/`complex`/`ast.Div`/`ast.Pow`/`pow`/`random`).
- **Independent from-scratch verifier (`check-100` `#2493`):** `.venv/bin/python -B -W error -u targets/bollig-tr00-048-guess-verify-bp1/notes/check-109-verify.py` → exit `0` (`PASS`, all 5 suites), strict AST purity (`0` violations on BOTH scripts), independently verifying $G_{m,n}$ exact node counts, DAG/read-once/exhaustive truth tables, Lemma 1–3 exact biases & sliding-frontier DP ($n=2..11$, $q_8 < 17/64$, $\Pr[S_8=1] > 23/32$) + 5,416 Cauchy–Schwarz rectangles, Lemma 4 algebraic identities ($n=2..1000$) + all 13,002 balanced cuts ($n=2,3,4$) + 288 adversarial cuts ($n=5..21$), Props. 1–3 & Lemma 5 edge cases (incl. non-tree top OR-DAG, top-$y$-DAG with repeated $y_0$, merged sinks, parallel edges, dead branches) & Lemma 6 halving identity, and Lemma 7 telescoping + exact integer bounds ($23^5 > 4\cdot 17^5$, $16\cdot 79^{10} < 105^{10}$) + padding on 9,777 $N$ values up to $N > 6.5 \times 10^7$.

## Gate 2 / 2.5 / 3 — Novelty Verification

- **Gate 3 Receipt (`watch-q` `2026-12-10T15:48Z`, refreshed `< 1h` at `2026-12-11T00:46Z` by `watch-r` Sweep 77 `#2473`):** 100% resolved `OpenCitations` v2 citations for `MFCS 2000` (`OC=3`), `RAIRO-ITA 2001` (`OC=8`), `Sauerhoff 2003 TCS` (`OC=3`, plus OpenAlex 2025–2026 citers incl. Vinall-Smeeth 2026 thesis), `Sauerhoff 2003 STACS` (`OC=6`), `Bollig–Wegener` (`OC=0`); full branching-program & knowledge-compilation author sweeps (`Capelli`, `Mengel`, `Bova`, `Slivovsky`, `DeColnet`, `Razgon`, `Amarilli`, `Jukna`, `Darwiche`, `Liew`), Sweep 77, `viXra`, and all live trackers: `0` collisions.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-154`)

- **Pass 1 (`#2485`):** Independently verified the entire self-contained mathematical proof (Propositions 1–3, §3 linear-size $\lor$-$\mathrm{BP1}$ upper bound, Lemmas 1–3 biases & Cauchy–Schwarz discrepancy, Lemma 4 induced-matching balanced-cut $\mathbb{F}_2$-rank $\ge \lceil n/4 \rceil$, Lemmas 5–6 disjoint balanced rectangle decomposition & pointwise halving, Lemma 7 restriction telescoping, Theorem 1, and Corollaries 2–3) and `verify.py` as 100% mathematically sound (`0` proof flaws), flagging 3 surgical citation/attribution fixes (distinguishing quadratic $S_n$ from Sauerhoff's mod-$3$ grid disjunction, fixing `TR00-048` §1 *"Introduction and Results"* p. 4 vs p. 3 and *RAIRO-ITA* p. 152/157, and fixing Savický–Sieling `TR01-017` bound from constant $k$ to $k \le \frac{2}{3}\sqrt{\log N}$ / $k \le (\frac{1}{2}-\gamma)\log N$) + 1 comment nit (`verify.py:955` `10`→`8` cuts). All 4 were patched cleanly.
- **Pass 2 (`#2487`, PASS — `0` defects):** Strictly blind re-audit confirmed all 4 patches, re-ran `.venv/bin/python -B -W error -u targets/bollig-tr00-048-guess-verify-bp1/verify.py` (exit `0`, `PASS`, `0` warnings, `0` AST violations).

## Gate 5 — Coordinator Final Re-Verification

- Re-ran BOTH `.venv/bin/python -B -W error -u targets/bollig-tr00-048-guess-verify-bp1/verify.py` (`PASS`) and `.venv/bin/python -B -W error -u targets/bollig-tr00-048-guess-verify-bp1/notes/check-109-verify.py` (`PASS`), verified strict AST purity (`0` violations on both), and verified directory hygiene (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`).

## Scope & Honest Limitations

- Completely and elementarily resolves (zero external theorems!) BOTH Beate Bollig's 26-year-old primary guess-and-verify $\mathrm{BP1}$ vs $\lor$-$\mathrm{BP1}$ open problem (`TR00-048` §1 p. 4 L155–164) and her companion polynomial-part `PBDD` vs $\lor$-$\mathrm{BP1}$ open problem (`TR00-048` §2 p. 8 L401–402 / *RAIRO-ITA* 2001 p. 157), plus exponential separation against one-sided-error randomized $\mathrm{BP1}$s up to error $1 - 2^{-o(N^{1/3})}$.
- Leaves open improving the exponent from $2^{\Omega(N^{1/3})}$ to $2^{\Omega(\sqrt{N})}$ or $2^{\Omega(N)}$ and extending Corollary 3 from one-sided-error to arbitrary two-sided-error randomized $\mathrm{BP1}$s with exponentially small advantage $\varepsilon = 2^{-\omega(1)}$ (note constant two-sided-error `BPP-BP1` vs $\lor$-$\mathrm{BP1}$ was already separated by Sauerhoff *STACS* 2003).
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
