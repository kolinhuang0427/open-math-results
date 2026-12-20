source: arXiv:0806.3392v2 (William Y. C. Chen, "Log-concavity and q-Log-convexity Conjectures on the Longest Increasing Subsequences of Permutations", 2008-06-22; standalone math.CO preprint), Section 1, Conjecture 1.4 (`\label{con4}`, L108–110, shared `[theo]` counter L15–20)
status: reported
owner: scout-2
updated: 2026-12-20
identifiers: arXiv:0806.3392v2, doi:10.48550/arXiv.0806.3392

# Target: Chen (2008) Conjecture 1.4 — $\infty$-$q$-Log-Convexity of LIS Polynomials $\{P_n(x)\}$

## Exact Primary Statement

From `tools/.arxiv_cache/eprint/0806.3392.src` (plain `.tex` file after `gzip` decompression, `475` lines; live arXiv API confirms `0806.3392v2`, updated `2008-06-22T04:11:54Z`, **18.5 yrs old**; shared counter `\newtheorem{theo}{Theorem}[section]` at L15 and `\newtheorem{conj}[theo]{Conjecture}` at L20; Section 1 `\section{The Conjectures}` contains `Conjecture 1.1` L96, `Conjecture 1.2` L100, `Conjecture 1.3` L104, **`Conjecture 1.4`** L108):

- **Definition of $P_n(x)$** (Abstract, L63–69):
  > Let $P_{n,k}$ be the number of permutations $\pi$ on $[n]=\{1, 2, \ldots, n\}$ such that the length of the longest increasing subsequences of $\pi$ equals $k$, and let $M_{2n, k}$ be the number of matchings on $[2n]$ with crossing number $k$. Define $P_n(x)= \sum_k P_{n,k}x^k$ and $M_{2n}(x)=\sum_{k} M_{2n,k}x^k$.

- **Printed table $P_1(x), \dots, P_8(x)$** (Section 2, L171–178):
  > $P_1(x)= x,$
  > $P_2(x)= x+x^2,$
  > $P_3(x)= x+4x^2+x^3,$
  > $P_4(x)= x+13x^2+9x^3+x^4,$
  > $P_5(x)= x+41x^2+61x^3+16x^4+x^5,$
  > $P_6(x)= x+131x^2+381x^3+181x^4+25x^5+x^6,$
  > $P_7(x)= x+428x^2+2332x^3+1821x^4+421x^5+36x^6+x^7,$
  > $P_8(x)= x+1429x^2+14337x^3+17557x^4+6105x^5+841x^6+49x^7+x^8$

- **Definition of $\mathcal{H}$, $k$-$q$-log-convexity, and $\infty$-$q$-log-convexity** (Section 2, L274–286):
  > Motivated by the notion of $\infty$-log-concavity, we define the operator $\mathcal {H}$ which maps a polynomial sequence $\{A_i(q)\}_{i\geq 0}$ to a polynomial sequence $\{B_i(q)\}_{i\geq 0}$ given by
  > $$B_i(q):=A_{i-1}(q)A_{i+1}(q)-A_i(q)^2.$$ Then the $q$-log-convexity of the polynomial sequence $\{A_i(q)\}$ is defined by the $q$-positivity of $\mathcal{H}\{A_i(q)\}$, namely, the coefficients of $B_i$ are nonnegative for all $i$. If the polynomial sequence $\{B_i(q)\}$ is $q$-log-convex, then we say that $\{A_i(q)\}$ is $2$-$q$-log-convex. In general, we say that $\{A_i(q)\}$ is $k$-$q$-log-convex if the coefficients of $\mathcal{H}^k\{A_i(q)\}$ are nonnegative, and that $\{A_i(q)\}$ is $\infty$-$q$-log-convex if $\mathcal{H}^k\{A_i(q)\}$ is nonnegative for every $k\geq 1$.

- **Conjecture 1.4** (`\label{con4}`, Section 1, L108–110):
  > \begin{conj}\label{con4}
  > The polynomial sequence $\{P_n(x)\}$ is $\infty$-$q$-log-convex.
  > \end{conj}

*(Note: Section 2 L288–292 also remarks: "When $1\leq n\leq 16$, we find the polynomial sequence $\{P_n(x)\}$ log-concave of order 3 with respect to $3$-$q$-log-convex. This leads us to surmise the polynomial sequence $\{P_n(x)\}$ is $\infty$-$q$-log-convex.")*

## Target Outcome

**DISPROVED (`FALSE`)** unconditionally already at $k = 3$ and $n = 5$ (so $\{P_n(x)\}$ is not even $3$-$q$-log-convex): the polynomial $D_5(x) := (\mathcal{H}^3\{P_n\})_5(x)$ (which depends solely on $P_2, P_3, P_4, P_5, P_6, P_7, P_8$) has degree $34$ and leading coefficient
$$[x^{34}] D_5(x) = 14 \cdot 16 - 16^2 = 224 - 256 = -32 < 0.$$
In total, $D_5(x)$ has $8$ negative coefficients, at degrees $27, 28, \dots, 34$, with most negative coefficient $-2{,}761{,}419{,}280$ at $x^{27}$. The leading-coefficient failure $[x^{34}] D_5(x) = -32$ is invariant under prepending any $P_0(x)$ term, under any boundary convention at the endpoints of the sequence, and (up to shifting degree from $34$ to $26$) under dividing each $P_n(x)$ by $x$.

## Non-Claims

- Does **not** refute Conjecture 1.1 ($P_n$ log-concave; recently proved by Yu-Peng Li, `arXiv:2610.18235`), Conjecture 1.2 ($P_n$ $\infty$-log-concave), Conjecture 1.3 ($\{P_n\}$ strongly $q$-log-convex), Conjectures 1.5–1.7 (for $M_{2n}$), or the unlabelled Boros–Moll conjecture (Conjecture 1.9).
- Conjecture 1.8 (for $\{M_{2n}(x)\}$) is outside the scope of this target (though preliminary check indicates an analogous $k = 3, n = 5$ failure $[x^{34}](\mathcal{H}^3\{M_{2n}\})_5 = -14{,}224$, left separate).
- We note as an ancillary remark only that $(\mathcal{H}\{P_n\})_6$ fails coefficientwise log-concavity at $x^4$ ($2018^2 = 4{,}072{,}324 < 4{,}838{,}211 = 207 \cdot 23{,}373$); this is distinct from the core refutation of Conjecture 1.4.

## Gate 1 Novelty Receipt (2026-12-20, pre-claim)

- **Workspace dedup:** `ls targets/` (only `villagra-1202.6444-nq-log-rank` matched substring `q-log`, unrelated); `grep RESULTS.md` = `0` hits; `tools/novelty_grep.py` = `0 lines across 0/213 files`; `tools/isitsolved_watch.py query "0806.3392"` = `{}`.
- **Live arXiv API:** `id_list=0806.3392` (`200 OK`, confirms `0806.3392v2`, updated `2008-06-22T04:11:54Z`). Synonym-shift queries (`#1245`): `all:"q-log-convex" AND all:"infinite"` (`1`: `1807.01062v1`), `all:"q-log-convex" AND all:"matching"` (`1`: `0806.3392v2`), `all:"q-log-convex" AND all:"permutation"` (`3`: `0806.3392v2`, `1609.01544v2`, `2106.12176v2`), `all:"log-convex" AND all:"longest increasing subsequence"` (`1`: `0806.3392v2`), `all:"log-concavity" AND all:"longest increasing subsequence"` (`6`: `2610.36483v1`, `2610.18235v1`, `1511.08653v1`, `1703.06382v1`, `0806.3392v2`, `2006.13146v1`), `all:"crossing number" AND all:"matching" AND all:"log-concav"` (`1`: `0806.3392v2`).
- **`.src` scans (`#1245`):** fetched and scanned `1807.01062` (Bao-Xuan Zhu 2018, *SIDMA*: cites `0806.3392v2` for definition of $\infty$-$q$-log-convexity and Boros–Moll conjecture; does not disprove Conjecture 1.4), `1511.08653` (Bóna–Lackner–Sagan 2017: checks $1$-$q$-log-convexity up to $n=50$ and disproves the involution analogue; does not test $\mathcal{H}^3\{P_n\}$), `1609.01544`, `1703.06382`, `2610.18235` (Yu-Peng Li 2026: proves Conjecture 1.1 only), `2610.36483` — zero disproofs of Conjecture 1.4.
- **OpenCitations v2:** `doi:10.48550/arXiv.0806.3392` (`200 OK`, `0` records).
- **Single-keyword HexagonMath (`#1862`, reading `d["works"]`):** `0806.3392` (`0`), `log-convex` (`3/3` unrelated), `log-convexity` (`3/3` unrelated), `longest` (`20`, `1` unrelated `2612.02223v1`), `crossing` (`20`, `0` rel), `Boros-Moll` (`0`).
- **GitHub (`#1194`):** `search/issues` `"0806.3392"` (`200`, `0`), `"q-log-convex" "longest increasing"` (`200`, `0`), `"q-log-convex" "crossing"` (`200`, `8/8` inspected, all unrelated); `search/repositories` `"0806.3392"` (`200`, `0`), `q-log-convex` (`200`, `5/5` inspected, all unrelated).
- **`search_web`:** 7 queries covering `"0806.3392"`, `"2761419280"`, `"2905300995989576"`, `"longest increasing subsequences" "q-log-convex"`, `"1511.08653"`, `"infty-q-log-convex" "Chen" "2008"`, `"Conjecture 4" "William" "Chen" "q-log-convex"`, `"log-concavity" "longest increasing subsequence" "2024..2026"` — zero prior disproofs.
- **Disclosed Gate 1 API residuals (for Gate 2/3 closure):** `S2 citations (ARXIV:0806.3392)` returned `HTTP 429`; `OA` single-work lookup returned `HTTP 429`; `CR` bibliographic search returned `HTTP 429`. No conjecture-bank PDF applies (`#1898`: standalone paper).
