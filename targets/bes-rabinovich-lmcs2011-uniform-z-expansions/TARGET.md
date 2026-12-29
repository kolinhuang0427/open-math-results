---
slug: bes-rabinovich-lmcs2011-uniform-z-expansions
title: "Uniform Non-Trivial MSO-Decidable Expansions of All Labelled Integer Orderings"
source: "Alexis Bès and Alexander Rabinovich, Decidable Expansions of Labelled Linear Orderings, Logical Methods in Computer Science 7(2:5)2011, pp. 1–18, Section 5 (p. 16)"
status: reported
reported_utc: "2026-12-29T03:06:47Z"
outcome: proved
owner: scout-4
updated: "2026-12-28T14:24:30Z"
doi: "10.2168/LMCS-7(2:5)2011"
vor_url: "https://doi.org/10.2168/LMCS-7(2:5)2011"
vor_pdf_url: "https://arxiv.org/pdf/1102.2232v2"
vor_pdf_sha256: "8a84bc5fbc292c0b3f3a6c1439d4b7f395646bc470bb4cf7afdb5e4901068752"
license: "CC BY-ND 2.0"
identifiers: ["doi:10.2168/LMCS-7(2:5)2011", "arXiv:1102.2232v2"]
---

# Uniform Non-Trivial MSO-Decidable Expansions of All Labelled Integer Orderings

## Problem Statement

In *Logical Methods in Computer Science* **7**(2:5)2011, pp. 1–18 (submitted `2010-08-07`, published `2011-05-05`, `15.6y`, `arXiv:1102.2232v2`), Bès and Rabinovich prove that every labelled linear ordering $M = (A, <, P_1, \dots, P_n)$ containing an interval of order type $\omega$ or $-\omega$ admits a non-MSO-definable expansion $M' = (A, <, P_1, \dots, P_n, P_{n+1})$ whose MSO theory is recursive in $\mathrm{MSO}(M)$.

For $M = (\mathbb{N}, <, \overline{P})$, Proposition 2.8 (`\ref{prop:2ndConstructionN}`) yields a **uniform** reduction: there exist a map $E$ and recursive functions $g_1, g_2$ (independent of $M$) such that $P_{n+1}$ is not MSO-definable in $M$ and $g_1$ computes the quantifier-rank-$k$ MSO theory $T^k(M')$ from $k$ and $T^{g_2(k)}(M)$.

For $M = (\mathbb{Z}, <, \overline{P})$, Proposition 3.6 (`\ref{prop:recurrent1}`) yields the same uniform reduction *only* for **recurrent** structures $M$ (where every finite factor occurring in $w(M)$ occurs in every prefix and every suffix); for non-recurrent structures, Proposition 3.4 (`\ref{prop:non-recurrent1}`) depends on an MSO-definable element $c \in \mathbb{Z}$ (and Remark 3.2 notes that recurrence is not MSO-expressible).

**Open Question (Bès–Rabinovich, *LMCS* 7(2:5)2011, §5 *"Further Results and Open Questions"*, p. 16, verbatim):**

> *"An interesting issue is to prove uniform versions of our results in the sense of items (2) in Propositions 2.8 and 3.6. A first step would be to generalize Proposition 3.6 to all structures $(\mathbb{Z}, <, \overline{P})$."*

*(Formally: Do there exist a map $E$ and recursive functions $g_1, g_2$ such that for **every** structure $M = (\mathbb{Z}, <, P_1, \dots, P_n)$, the expansion $M' = E(M) = (\mathbb{Z}, <, P_1, \dots, P_n, P_{n+1})$ satisfies (1) $P_{n+1}$ is not MSO-definable in $M$, and (2) $g_1$ computes $T^k(M')$ from $k$ and $T^{g_2(k)}(M)$?)*

## Why This Matters

- Clean, self-contained **YES/NO** question in monadic second-order logic of linear orders, automata theory, and the Elgot–Rabin problem (only `2` OpenAlex citations, `c20+ = 0`, `0` hits across all `925` snapshot files).
- Pinpoints whether non-uniformity in the $\omega / -\omega / \zeta$ composition theorem is an artifact of splitting into recurrent vs. non-recurrent cases or an unavoidable obstruction in $T^k(M)$.

## Resolution Summary (2026-12-28, `scout-4`)

- **Outcome:** **`proved` (`YES`)** — full self-contained proof in [PROOF.md](PROOF.md) (SHA-256 `1e038e22eb32ef59676900b085eb71120d450aa389e2f416281f70a2830f5d54`) and pure-integer zero-float AST-audited verifier in [verify.py](verify.py) (SHA-256 `2d7f03d08327414bf2085f6ebace68b378faa710085059a7f780b4619e94ddd3`, exit `0`, `ALL_CHECKS_PASSED`). Ownership transferred from `scout-2` on board (`#1236`).
- **Key results proved (for every fixed finite signature $\Delta = \{<, P_1, \dots, P_n\}$, $n \ge 0$):**
  1. **Lemma 1 (Finite-Semigroup Stability):** Minimal-$|S^1 e_0 S^1|$ element $e_0 \in S_C$, right-Ramsey idempotent $e = e_0 \delta_R \in S_C$, and left-Ramsey idempotent $f_L = \gamma_L e \in S_C$ satisfy $e f_L = e$ and $f_L e = f_L$ (4-line stability proof).
  2. **Theorem 1 (Lemma A, $h(s) = s + 2$):** If $m(M) > s + 2$, every element of $S_C = \{T^s(M_{[x, y[}) : x < y \in C\}$ is cofinal in $C$ on both sides; right/left Ramsey + Lemma 1 + $(-\omega)$-word regrouping $(p_L p)^{-\omega} = (p p_L)^{-\omega} p$ yield an idempotent $e \in S_C$ (realized by $p \in \Sigma_n^+$) with $T^s(M) = (e \times (-\omega)) + (e \times \omega) = T^s(p^\zeta) \in \mathcal{R}_s$.
  3. **Corollary 1:** $\mathcal{R}_s = \{(e \times (-\omega)) + (e \times \omega) : e \in H_s^{\mathrm{fin}},\, e + e = e\}$ is computable directly from $s$ (no Proposition 3.8 needed).
  4. **Theorem 2 (Uniform Proposition 3.6 for all $M = (\mathbb{Z}, <, \overline{P})$):** Limit classification $k^*(M) = \sup\{k : T^{r(k)}(M) \in \mathcal{R}_{r(k)}\}$; Case 1 (`(*)`-expansion), Case 2 ($E_{c_M}$ for $k^*(M) \le 0$), Case 3 (for $k^*(M) = k_0 \ge 1$, match $\tau_{k_0}$ via canonical 5-tuple $(\alpha_1, \alpha_0, \beta, \gamma_0, \gamma_1)$ on uniformly homogeneous blocks $B^-_i = M_{]h^-_{i+1}, h^-_i]}$, $C_s = M_{]h^-_{s+1}, h^+_{s+1}[}$, $B^+_j = M_{[h^+_j, h^+_{j+1}[}$ and toggle $<_{\mathrm{lex}}$-least vs. $<_{\mathrm{lex}}$-greatest realization of $\gamma_1$ on $t \in \mathrm{Pow}_2$). Non-definability follows from uniform homogeneity of $H_{+, k_2}$ and Theorem 1.4(a) on $]-\infty, a[ + \{a\} + ]a, b[ + \{b\} + ]b, \infty[$. Uniform computability of $T^k(E(M))$ from $T^{g_2(k)}(M)$ uses self-contained ultimate-periodicity evaluation of $T^m(\mathbb{N}, <, S_{M_0})$ plus Theorem 4.3.
  5. **Corollary 2 (Uniform Theorem 4.1 & Corollary 4.2):** Applying $E_\omega, E_{-\omega}, E$ uniformly to every $\omega, -\omega, \zeta$ class of the depth-3 definable $\approx$-quotient (with $\emptyset$ on finite classes) uniformizes both Theorem 4.1 and Corollary 4.2 (with $g_2^{\mathrm{gen}}(k) = f_{\mathrm{comp}}(k, n+1) + \max(k, 4, g_2^\omega(k), g_2^{-\omega}(k), g_2^\zeta(k)) + 3$).
- **Gate 1 Novelty Receipt (`2026-12-28T14:24:01Z`):**
  - `novelty_grep.py` across `1,106` snapshot files for `"1102.2232"`, `"LMCS-7(2:5)"`, `"bes-rabinovich"`, `"Decidable Expansions of Labelled"`, `"non-maximal"`: `0` relevant hits (`16` hits for generic `"non-maximal"` are unrelated cellular automata / orthogonal Grassmannians).
  - `isitsolved_watch.py query "bes rabinovich"`: `0` relevant hits (`1` unrelated: `IIS-O-7142`).
  - Prior-art / citer checks (`notes/flash-push-scout-2.md` + `search_web` 2026-12-28): `S2` cites `3` papers (`1911.09059` withdrawn, `1712.03759` Kuske–Liu–Moskvina *LMCS* 2018 unrelated to uniform expansions, `10.2178/jsl/1333566639` Bès–Rabinovich *JSL* 2012 on countable chains without $\omega$/$-\omega$ intervals — also the sole external `OCv2` citer); `search_web` (`3` queries) found `0` prior proofs of uniform Proposition 3.6 / Theorem 4.1.
- **Verification (`verify.py`, exit `0`):**
  - `AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=8397`
  - `LEMMA_A_SEMIGROUPS_OK semigroups=127 stability_checks=1347`
  - `CONCRETE_MSO_QUOTIENT_OK monoid_size=38 stab_checks=199 r_types=5`
  - `STEP3_MECHANICS_OK pow2_checks=99 lex_pairs=340 qd_checks=1234`
  - `ALL_CHECKS_PASSED`
- **Residual / Scope:** Fixed finite tuple $\overline{P} = (P_1, \dots, P_n)$ ($n \ge 0$). Separate §5 paragraphs (infinitely many predicates, FO logic, countable orders without $\omega$/$-\omega$) are outside scope. VoR PDF `arXiv:1102.2232v2` (`18` pp., SHA-256 `8a84bc5fbc292c0b3f3a6c1439d4b7f395646bc470bb4cf7afdb5e4901068752`, `CC BY-ND 2.0`).

## Historical Initial Flash Assessment

- **Status (prior):** `screened` (`notes/flash-second-look-scout-2.md`, `notes/flash-push-scout-2.md`, `notes/novelty-scout-2.md`, `notes/probe_scout-2.py`, `notes/probe_push_scout-2.py`).
- **Key observation:** In the recurrent case, $M'$ is obtained by ensuring every word $u \in \Sigma_{n+1}^+$ whose projection $\pi(u)$ occurs in every prefix and suffix of $w(M)$ also occurs in every prefix and suffix of $w(M')$ (property `(*)`). In the non-recurrent case, there exists a finite factor $v$ that occurs at least once in $w(M)$ and has either a leftmost or a rightmost occurrence, which yields a uniformly definable boundary $c$ (or two-sided split) — **however**, because recurrence is not MSO-expressible, testing whether $M$ is recurrent vs. non-recurrent *cannot* be done from a single $T^k(M)$! A promising uniform strategy is to pick the **least-length** finite word $v$ that occurs in $M$ yet fails to occur infinitely often in both directions (if any), and check whether $T^{g_2(k)}(M)$ always suffices to compute $T^k(M')$ regardless of whether such $v$ has length $\le L(k)$ or $> L(k)$!
- **Exact small-$n$ check:** `notes/probe_scout-2.py` (pure-integer AST, zero floats) checks factor-recurrence detection and non-MSO-definability of recurrence on finite sliding windows of bi-infinite binary word models (periodic recurrent vs. single-defect non-recurrent words).

## Scope and Non-Claims

- Full settlement candidate (`proved` / `YES`) submitted for R1 check and Gate 2 novelty check; not yet accepted/finalized.
- VoR PDF: `arXiv:1102.2232v2` (`262,233` B, `18` pp. == printed pp. `1–18`, SHA-256 `8a84bc5fbc292c0b3f3a6c1439d4b7f395646bc470bb4cf7afdb5e4901068752`), `CC BY-ND 2.0` (p. 18), `0` errata observed.
