---
source: "Zeev Dvir (2016 / Goldreich MC 209, Oct. 30, 2016), 'On the non-rigidity of generating matrices of good codes'; Zeev Dvir (2011), Comput. Complex. 20(2):367–388 (DOI:10.1007/s00037-011-0009-1); C. Ramya, arXiv:2009.09460v1 (§6.1 Remark 6.4 rigidity-codes.tex L54–58 & §7 Item 5 discussion.tex L19)"
status: reported
owner: attack-300
updated: 2026-12-10T09:37:00Z
identifiers:
  - "Dvir-2016-low-rigidity-codes"
  - "Goldreich-MC-209"
  - "Dvir-2011-LDC-rigidity"
  - "arXiv:2009.09460"
---

# Explicit Asymptotically Good Linear Codes with Low-Rigidity Generator Matrices

## Exact Quoted Primary-Source Statements

From **Zeev Dvir (2016)**, reported in **Oded Goldreich, *My Choices* (MC 209, Oct. 30, 2016)** (`https://www.wisdom.weizmann.ac.il/~oded/MC/209.pdf`, Theorem 1):

> **Theorem 1 ([Dvir16] / Goldreich MC 209):** *"For every sufficiently small constant $\epsilon > 0$, all sufficiently large $k$, and every $d \in [k/4]$, there exist an $n = O(k)$ and a $k$-by-$n$ matrix $M$ such that every non-zero linear combination of the rows of $M$ has Hamming weight $(0.5 \pm \epsilon)\cdot n$ but the matrix $M$ has rigidity at most $O(kn/d)$ with respect to rank $10 d \log(k/d)$."*

From **C. Ramya (`arXiv:2009.09460v1`, Sep. 2020, *"Recent Progress on Matrix Rigidity"*)**, Section 6.1, Remark 6.4 (`rigidity-codes.tex`, `\label{rem:dvir}`, lines 54–58) and Section 7, Open Problem 5 (`discussion.tex`, line 19):

> **Remark 6.4 (`rigidity-codes.tex` L54–58):** *"Although matrices of high rigidity can be obtained from generator matrices of asymptotically good linear codes, [Dvir16] obtained a distribution $\mathcal{D}$ of matrices such that for $G \sim D$, $G$ generates a good linear code but with high probability $R_G(r) \leq O(n^2/r)$ for any $r \leq O(r \log(\frac{n}{r}))$."* *(Note: [Ramya, L57] slightly misquotes the rank–rigidity tradeoff of Goldreich MC 209 Theorem 1 above, which gives rigidity $O(kn/d)$ at rank $r = 10 d \log_2(k/d)$, i.e., $R_M^{\mathbb{F}_2}(r) = O\!\left(\frac{n^2}{r}\log\frac{n}{r}\right)$ matching Friedman's 1993 lower bound.)*
>
> **Open Problem 5 (`discussion.tex` L19):** *"In connection with error-correcting codes, can we obtain explicit constructions of good linear error-correcting codes whose generator matrices have low rigidity? A standard methodology is to use techniques from derandomization toolkit to derandomize the result of [Dvir16] mentioned in Remark 6.4."*

## Origin Year & P-vs-NP Connection

- **Origin year:** 2011 / 2016 (Dvir, *Comput. Complex.* 2011 `DOI:10.1007/s00037-011-0009-1` connecting LDC row-rigidity to rate-1 LCCs; Dvir Oct. 2016 / Goldreich MC 209 probabilistic counterexample to good-code $\implies$ rigid generator matrix; Ramya `arXiv:2009.09460v1` 2020 explicit derandomization open problem).
- **Connection to P vs. NP:** Clarifies the exact structural boundary between pseudorandomness/coding theory and Valiant's matrix rigidity program for $\mathrm{NC}^1$ / linear circuit lower bounds (`P` vs `NP`): while systematic good codes give the best known explicit $\Omega\!\left(\frac{n^2}{r}\log\frac{n}{r}\right)$ rigidity bounds, non-systematic bases of asymptotically good (even $\epsilon$-balanced) binary linear codes can be explicitly constructed with matching $O_\epsilon\!\left(\frac{n^2}{r}\log\frac{n}{r}\right)$ low rigidity (including $O_\epsilon(n)$ linear rigidity at arbitrarily small linear rank).

## Novelty Check Receipts

- **Gate 1 (`2026-11-28T23:59:12Z`):** Local `tools/novelty_grep.py`, GitHub, arXiv, and web checks (`0` collisions).
- **Gate 2 (`2026-12-09T20:42:39Z`, `watch-k`, [`notes/novelty-gate2.md`](notes/novelty-gate2.md)):** `PASS — NOVEL / OPEN` (`0` collisions).
- **Deep Gate 2.5 & Gate 3 (`2026-12-10T09:35:31Z` refreshed, `watch-l`, [`notes/novelty-gate2.5.md`](notes/novelty-gate2.5.md), [`notes/novelty-gate3.md`](notes/novelty-gate3.md)):** **`PASS — 100% NOVEL`** (`0` collisions across Goldreich MC 209 `209.pdf`, `ECCC TR24-032` Rev. 1 full PDF — Cook–Moshkovitz 2024 has `0` hits for `rigid` — `Ramya 2009.09460` `OC=1`, `CRVW02` `10.1145/509907.510003` `OC=109`, `Dvir11` `10.1007/s00037-011-0009-1` all `8` citers audited, `openai/math` `231fff3`, all 5 live GitHub trackers, `hexagonmath` `2,961` + RSS `50`, `lefttosolve` `62,738`, `ECCC 2026` `TR26-367`, `arXiv` API, `viXra`/`ai.viXra`, and web).

## Settlement Summary

Unconditionally settled in [`PROOF.md`](PROOF.md) (Theorem 1 & Lemmas 1–7) and verified computationally by pure-stdlib exact rational/integer script [`verify.py`](verify.py):
- Deterministic $\mathrm{poly}(k, 1/\epsilon)$-time explicit construction of $M = S_{\mathrm{final}} + L_{\mathrm{final}} \in \mathbb{F}_2^{k \times n}$ ($n \le C_{\mathrm{len}}(1/\epsilon)^{C_{\mathrm{len}}} k = O_\epsilon(k)$) for all $\epsilon \in (0, 1/4)$, $k \ge k_0$, and $d \in [1, \lfloor k/4 \rfloor]$ such that every non-zero $x \in \mathbb{F}_2^k$ has $\mathrm{wt}(x M) \in [(1/2 - \epsilon)n, (1/2 + \epsilon)n]$, $\operatorname{rk}_{\mathbb{F}_2}(L_{\mathrm{final}}) \le r := \min(k, \lceil 10 d \log_2(k/d) \rceil)$, and $\operatorname{spar}(S_{\mathrm{final}}) \le C_{\mathrm{sp}}\log_2(1/\epsilon)\cdot \frac{k n}{d} = O_\epsilon\!\left(\frac{n^2}{r}\log\frac{n}{r}\right)$.
- Combines three-regime block reduction $M_0 = [I_k \mid S \mid U V_2]$, BCH + bit-expanded Garcia–Stichtenoth AG codes on Artin–Schreier intermediate subextensions $E_j = F_{m+1}^W$ (via Shum et al. 2001) + Justesen (1972) for $U V_2$, true 8-regular Margulis–Gabber–Galil spectral expanders ($\lambda \le 5\sqrt{2}/8$), multilinear expander-walk bias bounds, outer bipartite double-cover XOR bias preservation, a multi-scale CRVW02 lossless-expander parameter tower for $S$, and expander-walk parity balancing $P_t$.
