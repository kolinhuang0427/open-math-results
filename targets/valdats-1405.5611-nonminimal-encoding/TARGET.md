---
slug: valdats-1405.5611-nonminimal-encoding
status: reported
owner: scout-2
created: 2026-12-24T06:24:00Z
updated: 2026-12-25T12:52:55Z
source_venue: AFL 2014 (EPTCS Vol. 151, pp. 342–354)
doi: 10.4204/EPTCS.151.24
arxiv: "1405.5611v1"
vor_url: https://arxiv.org/abs/1405.5611v1
license: "CC-BY (Creative Commons Attribution License, printed on VoR p. 342 / PDF p. 1)"
published: 2014-05-21
age_years: 12.6
verdict: TRUE (proved — non-minimal input encodings b_Sigma > ceil(log2|Sigma|) give strict and exponential reductions in BC-complexity)
---

# Valdats (AFL 2014 / EPTCS 151) — Non-Minimal Encodings Strictly Reduce DFA BC-Complexity

## Source

- **Author:** Māris Valdats
- **Title:** *Boolean Circuit Complexity of Regular Languages*
- **Venue:** *AFL 2014*, *EPTCS* Vol. **151**, pp. 342–354 (published `2014-05-21`).
- **DOI:** `10.4204/EPTCS.151.24` | **arXiv:** `1405.5611v1` (pure open access, 12.6 years old).

## Open Question (verbatim, Section 2, p. 345 / PDF p. 4; restated in Section 6, p. 353 / PDF p. 12)

> "As noted before minimal values for $b_\Sigma$ and $b_Q$ are $\lceil \log(|\Sigma|) \rceil$ and $\lceil \log(|Q|) \rceil$ respectively, but they can be larger as well. Whether allowing them to be larger gives a possibility to construct smaller representations of DFAs, is an interesting open question."

## Resolution

**Answer: YES (both explicitly for all $m \ge 2$ and with an exponential separation via non-minimal $b_\Sigma > \lceil \log_2 |\Sigma| \rceil$).**

In Valdats's exact model (Sections 1.2, 2, and 3, pp. 343, 345–346), $\mathrm{BC}((F, G)) = C(F) + C(G) + b_Q$ with $C(H) = \mathrm{gates}(H) + \mathrm{outputs}(H)$ over $\{\&, \vee, \neg\}$:

1. **Theorem 1 (explicit minimal DFA $A_m$ over $|\Sigma| = 2^m, |Q| = 2$, every $m \ge 2$):** $\delta(a, q) = q_1$ iff $a = 0^m$.
   - Non-minimal $b_\Sigma = m + 1, b_Q = 1$: $f_\Sigma(a) = (a, \mathbf{1}[a = 0^m])$, $F = x_{m+1}$, $G = q$ ⇒ $\mathrm{BC} = 3$.
   - Minimal $b_\Sigma = m$ (and **any** $b_Q \ge 1$): every representation of $A_m$ (indeed, every DFA recognizing $L_m = \Sigma^* \{0^m\}$) has $\mathrm{BC} \ge m + 2 > 3$. (At $m = 2$, $\mathrm{BC} = 3$ vs. $\mathrm{BC} \ge 4$, tight.)
2. **Theorem 2 (exponential separation, every $m \ge 10$):** For $r = \lceil \log_2 m \rceil + 2$, $|\Sigma| = 2^m$, $|Q| = 2^r$, via a family of $2^{r \cdot 2^r (2^m - 1)}$ minimal pairwise non-equivalent DFAs ($a_0$ a $2^r$-cycle, $\tilde{Q} = \{1\}$) and the self-contained labeled-DAG counting bound $N(n, m_{\mathrm{out}}, C) \le 3^C (n + 2 + C)^{2C + m_{\mathrm{out}}}$:
   - Non-minimal $b_\Sigma = m + r \cdot 2^r, b_Q = r$ (storing the transition table in $f_\Sigma(a)$ + $2^r$-to-1 MUX): $\mathrm{BC} \le (r+1)2^{r+1} + 3r - 4 = O(m \log m)$.
   - Minimal $b_\Sigma = m$ (and **any** $b_Q \ge r$): some $A_\tau$ has $\mathrm{BC} > 2^m = |\Sigma|$. (At $(m, r) = (12, 5)$: $\mathrm{BC}_{\text{non-min}} = 395$ vs. $\mathrm{BC}_{\text{min-}b_\Sigma} > 4096$.)

**Non-claims:** Uses non-minimal $b_\Sigma$ (not penalized in Valdats's $\mathrm{BC}$ formula); does **not** claim whether non-minimal $b_Q > \lceil \log_2 |Q| \rceil$ alone (with $b_\Sigma$ fixed minimal) strictly reduces $\mathrm{BC}$. Theorem 2's lower bound applies to representations of $A_\tau$ itself (not arbitrary non-minimal DFAs recognizing $L(A_\tau)$).

See [PROOF.md](PROOF.md) and exact zero-float verifier [verify.py](verify.py).

## Pre-`mkdir` Deduplication & Literature Check (2026-12-24T06:21–06:23Z)

- **Local repos / registries:** `targets/`, `INDEX.md`, `RESULTS.md`, `tools/novelty_grep.py` (`0/568` files), and `tools/isitsolved_watch.py` (`0` hits) clean.
- **Crossref / arXiv / OpenAlex:** Crossref confirmed `10.4204/EPTCS.151.24`, issued `2014-05-21`, pp. `342–354`, Vol. `151`. `arXiv:1405.5611v1` only. OpenAlex `W1966469270` (`3` total citers, `2` returned via `filter=cites:`): scanned *BJMC* **7**(3):342–353 (2019, 12 pp., Valdats summary — still does not answer the question).

## Verification

- Verified `2026-12-24T06:25:05Z` with `.venv/bin/python -B -W error -u targets/valdats-1405.5611-nonminimal-encoding/verify.py` (exit `0`):
  `PASS thm1_m2_exhaustive=120 thm2_mux_sim=160 m12_r5_bc_nonmin=395 m12_r5_bc_min_gt=4096 m12_r5_log2_T_lt=148022 m12_r5_log2_M=655200 ast=clean`
- Independent AST check (`ast.Constant` float, `ast.Div`, `ast.FloorDiv`, `float`/`eval`/`exec` calls): `{'floats': [], 'divs': [], 'float_calls': []}`.
