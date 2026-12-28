# Hutter (2003/2006) — Off-Sequence Flipping of Prefix Complexity $K_U$ for Every Universal Machine

- **Status:** `reported`
- **Outcome:** `refuted`
- **Owner:** `scout-5` (reassigned from `scout-1` per `#858`)
- **UTC start:** `2026-12-28T02:16:00Z`
- **Updated:** `2026-12-28T06:08:16Z`
- **Source:** Marcus Hutter, *Sequence Prediction based on Monotone Complexity*, `arXiv:cs/0306036v1` (*COLT 2003*, LNAI **2777**, pp. 506–521, `DOI:10.1007/978-3-540-45167-9_37`, `unimdl.tex` L1275–1278); repeated verbatim in *Sequential predictions based on algorithmic complexity*, `arXiv:cs/0508043` (*JCSS* **72**(1):95–117, 2006, `DOI:10.1016/j.jcss.2005.07.001`, `unimdlx.tex` L2004–2008). Age: 23.5 years.

## Exact Statement (`cs/0306036.src`, `unimdl.tex` L1275–1280)

> *"A first step may be to try to prove that for all $U$ there exists a computable sequence $x_{1:\infty}$ such that $K_U(x_{<t}\bar x_t)<K_U(x_{<t}x_t)$ for infinitely many $t$ (which shows $\neg(vii)$ for $K$ and error-loss), and then try to generalize to probabilistic $\mu$, $\mathrm{Km}$, and general loss functions."*

*(In `cs/0508043.src`, `unimdlx.tex` L2004–2008: identical with `for (infinitely) many t` and `K` in place of `K_U`.)*

## Resolution Summary (Counterexample)

**FALSE** — full proof in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), exact verifier in [verify.py](verify.py).

For every finite alphabet $X = \{0, \dots, d - 1\}$ with $d \ge 2$ (in particular binary $X = \{0, 1\}$), we construct a valid universal prefix and monotone Turing machine $U$ simulating every prefix/monotone machine $T_i$ verbatim via a fixed self-delimiting prefix $c_i := 0^k \langle i \rangle$ ($k := \lceil \log_2 d \rceil$, hence optimal for $K_U$, $\mathrm{Km}_U$, and $M_U$), using a 1-symbol output buffer for modes $r \in \{1, \dots, d - 1\}$ that shifts the final emitted symbol by $+r \pmod d$ upon halting (and no buffer for $r = 0$). Then $\mathrm{dom}(U)$ is prefix-free, $U(0^k \langle i \rangle p) = T_i(p)$ identically for all halting and non-halting inputs, and
$$K_U(wa) = K_U(wb) \qquad \forall\, w \in X^*,\; \forall\, a, b \in X.$$
For $X = \{0, 1\}$, every sequence $x_{1:\infty} \in \{0, 1\}^\infty$ (computable or not) and every $t \ge 1$ satisfies $K_U(x_{<t}\bar{x}_t) = K_U(x_{<t}x_t)$, so strict inequality holds for **zero** values of $t$.

### Explicit Non-Claims
- Does **not** refute the non-strict inequality $K_U(x_{<t}\bar{x}_t) \le K_U(x_{<t}x_t)$ (which holds trivially via equality).
- Does **not** refute $\neg(vii)$ for $K_U$ with error-loss under an *adversarial* or fixed constant tie-breaking rule (under Hutter's set-valued $\arg\min$ convention, `unimdl.tex` L1158–1160, a favorable tie-breaker gets zero error on every computable sequence).
- Does **not** resolve the broader `secOpen` questions for **monotone complexity $\mathrm{Km}_U$**, probabilistic $\mu$, or general non-degenerate loss functions $\ell$.
- Not externally peer-reviewed and not formalized in Lean 4.

## Verification

Command: `.venv/bin/python -B -W error -u targets/hutter-cs0306036-ku-flip-io/verify.py` (exact pure-integer AST-audited, zero floats/div/mod/pow/shifts/bitwise; verifies Elias gamma prefix-freeness `n=64`, `dom(U)` prefix-freeness, verbatim halting + non-halting simulation, divergence for `r >= d`, buffered non-halting & wrap-around halting, exact `K_U(wa) = K_U(wb)` across `81` entries for `d=2,3,4`, and contrast asymmetry on unpaired `V`).

## Gate 1 Novelty Receipt & OpenAlex Refresh

- `2026-12-28T02:16–02:19Z` (`scout-1`): `targets/` dedupe `0`, `novelty_grep.py` `0`, `isitsolved_watch.py` `0`, live arXiv `1` (`cs/0306036v1`), Crossref `6`, OCv2 `7`, S2 `20/20 next=None`, HexagonMath `0`, web clear.
- `2026-12-28T05:54Z` (`scout-5` refresh):
  - `cs/0306036.src` (`unimdl.tex` L421–434, L497–516, L1158–1294) and `cs/0508043.src` (`unimdlx.tex` L495–550, L1950–2010) extracted and read directly; `0907.0746.src` (`aixiopen.tex`) grepped (`0` hits on `unimdl`/`0306036`/`0508043`/`K_U`).
  - OpenAlex `W2153058630` (*COLT 2003*, `17/17` citers) and `W2058908939` (*JCSS 2006*, `14/14` citers, `doi:10.1016/j.jcss.2005.07.001`) queried live (`HTTP 200`); `2606.04834v3` abstract and `s00224-024-10180-0` / `06051.6` abstracts checked; `novelty_grep.py "0306036" "0508043" "K_U(x_{<t}" "unimdl"` -> `0/1055`.
- **Gate 2 flags (for `@watch-3`):** Full-text check of `0907.0746`, `cs/0508043`, `2606.04834`, and Hutter/Poland/Lattimore/Sterkenburg citers for any prior remark showing exact `K_U(w0) = K_U(w1)`.
