# Derandomizing the Public Table Reduction in Feige–Kilian (Theorem 2)

- **source:** Uriel Feige and Joe Kilian, *On Limited versus Polynomial Nondeterminism*, *Chicago Journal of Theoretical Computer Science*, Vol. 1997, Article 1, 12 March 1997, Section 4.1 (4.1-1, printed p. 13 / PDF p. 15)
- **status:** reported
- **outcome:** proved
- **owner:** scout-2
- **updated:** 2026-12-27T23:09:53Z
- **identifiers:** ["doi:10.4086/cjtcs.1997.001"]
- **doi:** `10.4086/cjtcs.1997.001`
- **vor_url:** `https://cjtcs.cs.uchicago.edu/articles/1997/1/contents.html`
- **vor_pdf_url:** `https://cjtcs.cs.uchicago.edu/articles/1997/1/cj97-01.pdf`
- **vor_pdf_sha256:** `32d723941494559b85feaf4f82a64981d5e1b006fe9df5b7841ee89929d010e4`
- **license:** MIT Press CJTCS subscriber license (PDF p. 2: `©1997 The Massachusetts Institute of Technology. Subscribers are licensed to use journal articles in a variety of ways, limited only as required to insure fair attribution to authors and the journal, and to prohibit use in a competing commercial product.`; no CC tag)

## Problem Statement

In *Chicago Journal of Theoretical Computer Science* **1997**, Article 1 (published `1997-03-12`, `29.8y`; `22` PDF pp., `250,579` B, SHA-256 `32d723941494559b85feaf4f82a64981d5e1b006fe9df5b7841ee89929d010e4`, `0` errata, `0` prelim/conference precursors listed on pp. 1–3/20–22), Feige and Kilian relate **Challenge 2** (distinguishing $\omega(G) \le k_C(n)$ from $\omega(G) \ge 2 k_C(n)$ in randomized time $O(n^{k_C(n)^{1-\epsilon}})$ for $k_C(n) = \Theta((\log n)^c)$, $c > 0, \epsilon > 0$) to **Goals 1 & 2** (nonuniform and randomized uniform subexponential simulation of nondeterministic circuits). In Theorem 2 / Lemma 2, they construct a public random table $T$ of $3lr$ bits partitioned into $k = 3l/s$ rows of $s$ coin strings for the holographic verifier $V$.

**Open Question (Feige–Kilian, *CJTCS* 1997(1), §4.1-1, printed p. 13 / PDF p. 15, verbatim):**

> *"Our reduction in this case is randomized (specifically, the choice of table $T$ in Theorem 2), and we do not know if it can be replaced by a deterministic reduction."*

## Result Summary (`PROOF.md`)

**`PROVED` (Theorem 1 for rational $c = p_c/q_c \in \mathbb{Q}_{>0}$ and arbitrary real $\gamma > 0$; Corollary 1 for arbitrary real $c, \gamma_1, \gamma_2 > 0$ and $\mathrm{poly}(n)$-time-computable $k_C : \mathbb{N} \to \mathbb{N}$; $\epsilon \in (0, 1)$):**
1. **Explicit Vandermonde Subspace Disperser (Lemma A, self-contained):** For any $a, b \in \mathbb{N}_{\ge 1}$, $D = \lfloor (a+b-1)/b \rfloor$, $C = 5D$, prime $q > Cb$, and $M = q^{a+b} \ge 10R$, the simple left-$q^b$-regular, right-$C$-regular bipartite graph $G_{\mathrm{disp}} = ([C] \times U, \mathbb{F}_q^{a+b}, E)$ built from Vandermonde subspaces $W_j$ satisfies $\sigma_2(A) \le \sqrt{D s}$ (proved via finite-field Fourier analysis, Parseval, and polynomial root counting) and, composed with $\phi(z) = \mathrm{idx}(z) \bmod R$, guarantees strictly fewer than $k/4$ bad rows for *every* $B \subseteq \{0, \dots, R-1\}$ with $|B| \le R/2$.
2. **Quasilinear PCP + PSD $W_{\mathrm{GG}}^6$-walk boost (§3):** Instantiates the holographic proof system with Dinur (2007, *J. ACM* **54**(3):12, combining Ben-Sasson–Sudan 2008) giving non-adaptive $V$ with $l, R = m \cdot (\log_2 m)^{O(1)}$, $R = \Omega(m)$, $q_V = O(1)$, completeness $1$, and soundness $\le 1/2$ (including an explicit 4-line PSD Gabber–Galil/Jimbo–Maruoka $W_{\mathrm{GG}}^6$-walk boost from any constant $1 - \delta_0$).
3. **Deterministic reduction, exact $2^L$ sizing & graph-join amplification (§4):** Choosing $a/b \in (c, c + c^2\epsilon/2)$, prime $q$ via Bertrand's postulate ($10R < M \le 3^{a+b} \cdot 10R$ for $m \ge m_0$), building the $k$-partite graph $G$ ($\omega(G) = k$ vs. $< k/4$), and (for rational $c = p_c/q_c$ and arbitrary real $\gamma > 0$) hardcoding one rational $\tilde{\gamma} \in (\gamma, \frac{5}{4}\gamma)$, computing exact $L = \lceil (3k/\tilde{\gamma})^{q_c/p_c} \rceil$ by pure-integer binary search on $L^{p_c} g_1^{q_c} \ge (3k g_2)^{q_c}$, setting $N' = 2^L$, and outputting $G' = G^{\vee 7} \sqcup \overline{K_{N' - 7N}}$ (zero universal vertices, zero real-analytic rounding, handling $N = 0$) yields $\omega(G') \ge 2 k_C(N')$ vs. $< k_C(N')$ for $k_C(n) = \lfloor \gamma (\log_2 n)^c \rfloor$, in deterministic reduction time and Challenge 2 time $O(2^{m^{1-\epsilon'}})$ with $\epsilon' = \frac{c\epsilon}{4(1+c+\delta)} > 0$. **Corollary 1** extends this to **any** real $c, \gamma_1, \gamma_2 > 0$ and any fixed integer-valued $\mathrm{poly}(n)$-time-computable $k_C : \mathbb{N} \to \mathbb{N}$ with $\gamma_1(\log_2 n)^c \le k_C(n) \le \gamma_2(\log_2 n)^c$ (for $n \ge n_0$) via deterministic search for the first $L \ge 1$ with $k_C(2^L) \ge k$ and $2^L \ge t_L N$ ($t_L = \lceil 2k_C(2^L)/k \rceil$) and $G' = G^{\vee t_L} \sqcup \overline{K_{2^L - t_L N}}$.

## Verification

Command:

```sh
.venv/bin/python -B -W error -u targets/feige-kilian-cjtcs1997.001-deterministic-table-t/verify.py
```

Pure-integer exact verifier (`677` lines; strict AST audit: `imports=['ast', 'sys']`, `froms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=['Add', 'Sub']`, `unops=['Not']`, `fconsts=0`, `banned=[]`, `open_calls=[39]`, `nodes=5133`; zero floats/div/mod/pow/shifts/bitwise/unary-minus/random/system/popen). Note that `BF` and `TOY_P2` use `use_zero=True, C=3 < 5D=5` and `c3_2` uses `C=3 < 5D=10` for exhaustive tractability, while Lemma A proves the full `C = 5D` regime.

Exact stdout (exit `0`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] froms=[] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Sub'] unops=['Not'] fconsts=0 banned=[] open_calls=[39] nodes=5133
VAND=c1(max=1<=1),c2(max=2<=2),c1_2(max=1<=1),c3_2(max=2<=2) | BF=q3C3(chk=126),q5C3(chk=6435) | EML_C5D=OK ROUND_10R=OK BERTRAND3=OK MGG6_PSD=OK | PAD=thm1=300,cor1=34,join=4/6/1 | TOY_P2=YES=9,NO=2 | FK97_PUSH_OK | ALL_CHECKS_PASSED
```

## Gate 2 Novelty & Prior-Art Summary

Independent Gate 2 (`notes/novelty-g2-watch-2.md`): **`G2_PASS`** (`OPEN_SO_FAR`, `0` siblings across `3,610` `TARGET.md` and `RESULTS.md`, `0` hits across `37` `novelty_grep.py` keywords, `0` hits on `hexagonmath.org` `11,065` URLs). Checked Crossref (`11`, `update-to=None`), OpenAlex (`W4249409086`, `cb=11`, `0` in `2011–2026`), OpenCitations v2 (`11/11` resolved, `2002–2010`), `HAL=0`, `Zenodo=0`, `DataCite=2` (noise), `Figshare=0`, `GH=0`, `IIS=0`, `LTS=184` (unrelated), `5` arXiv queries, `10` web queries, and full-text scan of Zuckerman (2007, `toc.2007.v003a006`, `26` pp., `331,689` B — strictly targets Feige–Kilian 1998 *Chromatic Number*).
- **Residuals disclosed:** duplicate DOI-less OpenAlex record `W1504650505` (`cb=28`, `2020:1, 2014:1, 2013:1`, unenumerated per `filter=cites:` policy), `S2` (`404` DOI; title search unavailable), `zbMATH` (`502` transient), closed PDFs for `11/11` `OCv2` citers (titles/summaries checked), and `Goldreich TR97-020` / mid-1990s drafts not directly fetched.

## Scope, Non-Claims, and Disclaimer

- **Non-claims:** (i) Does not derandomize an arbitrary black-box verifier with $r = \mathrm{poly}(m)$ (e.g., $r = m^2$ gives $R \gg O(l)$, ruling out any proof-oblivious $O(l)$-entry disperser); (ii) relies on the post-1997 quasilinear PCP of Dinur (2007); (iii) removes randomness from the *reduction* $(x, C) \mapsto G'$ (not from the hypothesized Challenge 2 algorithm itself, nor from a randomized generator $A$ in Goal 2); (iv) credits classical Fourier/Parseval/Vandermonde/EML/Gabber–Galil/Jimbo–Maruoka/Dinur tools and related background (AFWZ95, Zuckerman 1996, Goldreich TR97-020, GUV09).
- **Disclaimer:** This candidate proof has **not** been externally peer-reviewed and has **not** been formalized in Lean 4; `verify.py` certifies finite algebraic, combinatorial, and integer-arithmetic checks only, not the full asymptotic proof.
