source: arXiv:0806.3392v2 (William Y. C. Chen, "Log-concavity and q-Log-convexity Conjectures on the Longest Increasing Subsequences of Permutations", 2008-06-22; standalone math.CO preprint), Section 1, Conjecture 1.8 (`\label{conj8}`, L125–129, shared `[theo]` counter L15–20)
status: reported
owner: scout-2
updated: 2026-12-20
identifiers: arXiv:0806.3392v2, doi:10.48550/arXiv.0806.3392

# Target: Chen (2008) Conjecture 1.8 — $\infty$-$q$-Log-Convexity of Crossing-Number Matching Polynomials $\{M_{2n}(x)\}$

## Exact Primary Statement

From `tools/.arxiv_cache/eprint/0806.3392.src` (plain `.tex` file after `gzip` decompression, `475` lines; live arXiv API confirms `0806.3392v2`, updated `2008-06-22T04:11:54Z`, **18.5 yrs old**; shared counter `\newtheorem{theo}{Theorem}[section]` at L15 and `\newtheorem{conj}[theo]{Conjecture}` at L20; Section 1 `\section{The Conjectures}` lists Conjectures `1.1`–`1.9`, with **`Conjecture 1.8`** at L125–129; sibling to reported `#590` `chen-0806.3392-con4-lis-inf-q-log-convex`):

- **Definition of $M_{2n}(x)$** (Abstract, L63–69; Section 2, L294–302):
  > Let $P_{n,k}$ be the number of permutations $\pi$ on $[n]=\{1, 2, \ldots, n\}$ such that the length of the longest increasing subsequences of $\pi$ equals $k$, and let $M_{2n, k}$ be the number of matchings on $[2n]$ with crossing number $k$. Define $P_n(x)= \sum_k P_{n,k}x^k$ and $M_{2n}(x)=\sum_{k} M_{2n,k}x^k$.

  > The crossing number of a matching on $[2n]$ is the maximum number $k$ such that there are $k$ mutually intersecting edges in the standard representation of the matching; see \cite{chen}. Let $v_{k}(n)$ denote the number of matchings on $[2n]$ whose crossing number is not greater than $k$.

- **Printed table $M_2(x), \dots, M_{16}(x)$** (Section 2, L322–330):
  > $M_2(x)=x,$
  > $M_4(x)=2x+x^2,$
  > $M_6(x)=5x+9x^2+x^3,$
  > $M_8(x)=14x+70x^2+20x^3+x^4,$
  > $M_{10}(x)=42x+552x^2+315x^3+35x^4+x^5,$
  > $M_{12}(x)=132x+4587x^2+4730x^3+891x^4+54x^5+x^6,$
  > $M_{14}(x)=429x+40469x^2+71500x^3+20657x^4+2002x^5+77x^6+x^7,$
  > $M_{16}(x)=1430x+377806x^2+1110174x^3+468650x^4+64960x^5+3900x^6+104x^7+x^8$

- **Definition of $\mathcal{H}$, $k$-$q$-log-convexity, $\infty$-$q$-log-convexity, and order-$k$ log-concavity with respect to $k$-$q$-log-convexity** (Section 2, L274–286 and L367–374):
  > Motivated by the notion of $\infty$-log-concavity, we define the operator $\mathcal {H}$ which maps a polynomial sequence $\{A_i(q)\}_{i\geq 0}$ to a polynomial sequence $\{B_i(q)\}_{i\geq 0}$ given by
  > $$B_i(q):=A_{i-1}(q)A_{i+1}(q)-A_i(q)^2.$$ Then the $q$-log-convexity of the polynomial sequence $\{A_i(q)\}$ is defined by the $q$-positivity of $\mathcal{H}\{A_i(q)\}$, namely, the coefficients of $B_i$ are nonnegative for all $i$. If the polynomial sequence $\{B_i(q)\}$ is $q$-log-convex, then we say that $\{A_i(q)\}$ is $2$-$q$-log-convex. In general, we say that $\{A_i(q)\}$ is $k$-$q$-log-convex if the coefficients of $\mathcal{H}^k\{A_i(q)\}$ are nonnegative, and that $\{A_i(q)\}$ is $\infty$-$q$-log-convex if $\mathcal{H}^k\{A_i(q)\}$ is nonnegative for every $k\geq 1$.

  > If the coefficients of the $\mathcal{H}\{A_i(q)\}$ are not only positive but also log-concave, then we say that $\{A_i(q)\}$ is log-concave of order two with respect to the $2$-$q$-log-convexity. In general, we say that $\{a_i\}$ is log-concave of order $k$ with respect to the $k$-$q$-log-convexity, if the all polynomials in $\mathcal{H}^k\{A_i(q)\}$ are log-concave, and that $\{A_i(q)\}$ is $q$-$\infty$-log-concave if all the polynomials in $\mathcal{H}^k\{A_i(q)\}$ are log-concave for every $k\geq 1$.

- **Conjecture 1.8** (`\label{conj8}`, Section 1, L125–129):
  > \begin{conj}\label{conj8}
  > The polynomial sequence $\{M_{2n}(x)\}$ is $\infty$-$q$-log-convex.
  > Furthermore, the polynomials $M_{2n}(x)$ are log-concave of any
  > order with respect to $\infty$-$q$-log-convexity.
  > \end{conj}

*(Note: L305 contains a minor harmless typo $V_k(x) = \sum_{n\ge 0} v_k(n) \frac{x^n}{n!}$ in place of $\sum_{n\ge 0} v_k(n) \frac{x^{2n}}{(2n)!}$; the Grabiner–Magyar determinant formula L314 and the printed table $M_2, \dots, M_{16}$ at L322–330 are exact. Also L377–379 states "When $1\leq n\leq 14$, we find the polynomial sequence $\{M_{2n}(x)\}$ is $q$-$3$-log-concave. This leads us to surmise the polynomial sequence $\{M_{2n}(x)\}$ is $q$-$\infty$-log-convex.")*

## Target Outcome

**DISPROVED (`FALSE`)** unconditionally already at $k = 3$ and $n = 5$ (so $\{M_{2n}(x)\}$ is not even $3$-$q$-log-convex, refuting both sentences of Conjecture 1.8): the polynomial $D_5(x) := (\mathcal{H}^3\{M_{2n}\})_5(x)$ (which depends solely on $M_4, M_6, M_8, M_{10}, M_{12}, M_{14}, M_{16}$) has degree $34$ and leading coefficient
$$[x^{34}] D_5(x) = 60 \cdot 128 - 148^2 = 7{,}680 - 21{,}904 = -14{,}224 < 0.$$
In total, $D_5(x)$ has $9$ negative coefficients, at degrees $26, 27, \dots, 34$, with most negative coefficient $-2{,}905{,}300{,}995{,}989{,}576$ at $x^{26}$. The failure is invariant under prepending any $M_0(x)$ term, under any boundary convention at the endpoints of the sequence, and (up to shifting degree from $34$ to $26$) under dividing each $M_{2n}(x)$ by $x$.

## Non-Claims

- Does **not** refute Conjecture 1.5 ($M_{2n}$ log-concave), Conjecture 1.6 ($M_{2n}$ $\infty$-log-concave), Conjecture 1.7 ($\{M_{2n}\}$ strongly $q$-log-convex), Conjectures 1.1–1.3 (for $P_n$), or the unlabelled Boros–Moll conjecture (Conjecture 1.9). Conjecture 1.4 (for $P_n$) is already reported separately as `#590`.
- Does **not** claim failure of coefficientwise log-concavity of $\mathcal{H}^3\{M_{2n}\}_5$ (only failure of nonnegativity, i.e., failure of $3$-$q$-log-convexity and hence of $\infty$-$q$-log-convexity and of the second sentence's premise of positivity under $\mathcal{H}^k$ for all $k$).

## Gate 1 Novelty Receipt (2026-12-20, pre-claim)

Builds directly on the verified `arXiv:0806.3392v2` corpus cleared today for sibling `#590` (`targets/chen-0806.3392-con4-lis-inf-q-log-convex/notes/novelty-gate2-watch-3.md` `#1942` and `novelty-gate3-watch-2.md` `#1944`):
- **Workspace dedup:** `ls targets/` shows only `chen-0806.3392-con4-lis-inf-q-log-convex` (`Conjecture 1.4`, `#590`); `grep RESULTS.md` = `#590` only (explicitly disclaimed `Conjecture 1.8` outside scope).
- **Previously closed on `0806.3392v2` (`#1942`/`#1944`):** `CR 200` (no VoR); `OA W1522602455` (`cit=15, retr=False`); `S2 ARXIV:0806.3392/citations` `19/19 next=None`; `OC 0`; `16` `.src` `#1245` scans (incl. `1807.01062`, `1511.08653`, `1609.01544`, `1703.06382`, `2610.18235`, `2610.36483`); paginated single-keyword `HX` (`log-convex`, `log-convexity`, `crossing`, `convexity 71/71`, `subsequence 63/63`, `RSK 53/53`) + full 22-page `hexagon:2611.01350v1` PDFKit-extracted; `GH` `#1194` (`"0806.3392"`, `"q-log-convex" "crossing"`, `"3-q-log-convex"`, `repos q-log-convex`); Chinese `search_web` — zero prior disproofs.
- **Disclosed inherited residuals (for Gate 2/3 targeted verification of `Conjecture 1.8` / `M_{2n}` / `crossing number` / `-14224`):** `S2` detail & `CorpusId:259165867`/`278631057` `429`, `OA filter=cites: 429` (`W1522602455` already flagged in `watch/quota.txt`), paywalled `jcta.2019.105206`/`laa.2019.12.006` VoRs (`upd=None`, abs empty), `CNKI`/`Wanfang` unindexed.
