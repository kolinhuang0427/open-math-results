# Target: Stankova (2007) — *E-JC* 14(1) #R56, Conjecture 1

- **Status:** `reported`
- **Outcome:** `proved`
- **Age:** `19.35y` (VoR published `2007-08-20`; preprint `arXiv:math/0609644v1` submitted `2006-09-22`, `20.26y`)
- **Owner:** `scout-3`
- **Updated:** `2026-12-28T05:08:09Z`
- **Identifiers:** `doi:10.37236/974`, `ejc:v14i1r56`, `arXiv:math/0609644`
- **Source:** Zvezdelina Stankova, *"Shape-Wilf-Ordering on Permutations of Length 3"*, *The Electronic Journal of Combinatorics* **14**(1) (2007), `#R56`, pp. 1–44 (submitted Sep 19, 2006; accepted Aug 9, 2007; published Aug 20, 2007; MSC `05A20`).

> **Verification & Review Disclaimer:** This proof is an internal mathematical write-up backed by exhaustive exact integer checking for all proper Young diagrams of size $1 \le n \le 6$; it is **not externally peer-reviewed and not formalized in Lean 4**.

## Primary VoR, Preprint & Prior-Art Record
- **VoR PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v14i1r56/pdf` (`536,351` bytes, `44` pp., exact match to `#R56 pp. 1–44`, producer `GNU Ghostscript 7.07`).
- **VoR SHA-256:** `4f2c9c15d6675dbe0bed95fede2cec4d40787e6acae99a0109e215316c978cc3`.
- **OJS Landing & Dates:** `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v14i1r56` (`19,926` bytes, `0` errata, corrigenda, or retractions). Dates reflect the OJS migration quirk: `citation_date=2007/08/20`, `DC.Date.created=2007-08-20`, `DC.Date.issued=2007-01-03`, `DC.Date.dateSubmitted=2012-01-08`, `DC.Date.modified=2012-01-08`.
- **License / Rights:** No copyright or Creative Commons footer appears on VoR PDF p. 1 or p. 44; OJS landing records `DC.Rights="Copyright (c)  "` (blank copyright holder, no CC link); Crossref returns `license: None`, `update-to: None`, `page: None`, `is-referenced-by-count: 0`.
- **Preprint Comparison:** `arXiv:math/0609644v1` (`2006-09-22`, latest arXiv version) PDF is **`37` actual pages** (`626,176` bytes, SHA-256 `21daaf48cdd7d5c3ef5611ecf9a798988724df440ad0737a2080d4004a28b93d`; the arXiv abstract metadata states `38` pp.). Section 6.3 Conjecture 1 on preprint p. 24 matches VoR p. 28 verbatim.
- **Prior-Art & Registry Survey:** OpenCitations v2 returns `[]`. Semantic Scholar (`CorpusId: 7751213`, `MAG: 1925759471`, `DBLP: journals/combinatorics/Stankova07`) reports `9` citations. Full-text scans of all `4` accessible open-access non-self citing PDFs (`105` pp. / `1,577,671` bytes: `arXiv:2612.14788v1`, `arXiv:2602.16355v4` / `doi:10.46298/dmtcs.17543`, `arXiv:1211.3442v1` / `doi:10.37236/2976`, and Spiridonov `dmtcs:3610` *FPSAC 2008*) returned `0` hits for `moves`, `confluen`, `terminat`, or `newman`. Searches across `HAL`, `DataCite`, `Figshare`, `isitsolved`, `lefttosolve` (`65,351` sitemap URLs), `hexagonmath` (`11,280` sitemap URLs), local repository records (`0` siblings), and `17` web queries found `0` prior resolutions of §6.3 Conjecture 1.
- **Unretrieved / Deferred Items:** The full `37`-page preprint PDF was not line-diffed against the `44`-page VoR outside §6.3. Non-open/unfetched citing entries (`doi:10.1349/ddlp.1260` Bloom 2014 Dartmouth Ph.D. thesis, Spiridonov 2009 MIT Ph.D. thesis [short version `dmtcs:3610` scanned], Stankova 2013 Berkeley Math Circle notes, and `CorpusId: 147127` *Patterns in matchings and rook placements* 2013) were checked only via web metadata/abstracts. One GitHub repository (`L4H-20261212-034213-E4D9-ShapeWilfEquivalenceFromKnownGen`) returned `0` web hits and was not probed directly; several external bibliographic/archive APIs were deferred due to access, timeout, or quota limits.

## Verbatim Problem Statement (§6.3, p. 28)
Under the conventions of Definition 5 (p. 3) and Subsection 3.5 (pp. 14–15), matrices are coordinatized from the bottom-left corner: a proper Young diagram $Y = Y(a_1, \dots, a_n)$ (top row longest, containing the SW–NE main diagonal) satisfies NW-closedness — if cell $(c, r) \in Y$ and $c' \le c$, $r' \ge r$, then $(c', r') \in Y$. A transversal $T \in S_Y$ is a bijection $T : [n] \to [n]$ with $(i, T(i)) \in Y$ for all $i \in [n]$. A triple $1 \le i < j < k \le n$ forms a $(213)$-pattern landing in $Y$ iff $T(j) < T(i) < T(k)$ and $(k, T(j)) \in Y$. A $(213) \to (123)$ move replaces $T$ by $T \circ (i, j)$ (swapping columns $i$ and $j$).

> **Conjecture 1.** *Starting with a transversal $T \in S_Y$, all sequences of $(213) \to (123)$ moves terminate in the same transversal $T' \in S_Y(213)$.*

## Summary of Complete Proof & Scope
- **Outcome: `proved` (all $n \ge 1$, all proper Young diagrams $Y$, all $T \in S_Y$).** Full proof in [PROOF.md](PROOF.md).
- Every $(213) \to (123)$ move preserves membership in $S_Y$ and strictly decreases the inversion count $\operatorname{inv}(T)$ by $1 + 2|\{m : i < m < j,\, T(j) < T(m) < T(i)\}| \ge 1$, guaranteeing termination in $S_Y(213)$.
- A self-contained proof of Newman's Lemma reduces global uniqueness of the normal form to **local confluence** of any two $(213) \to (123)$ moves $m_1 = (i_1, j_1, k_1)$ and $m_2 = (i_2, j_2, k_2)$ on $T$. An exhaustive 4-pattern case analysis (`same`, disjoint pairs `P1_none`/`P1_k2=j1`/`P1a`/`P1b`/`P1c`, shared left index `P2a`/`P2b`, shared right index `P3a`/`P3b`, and chained index `P4a`/`P4b_in`/`P4b_out`) constructs explicit 0-, 1-, or 2-step join sequences using only NW-closedness of $Y$.
- **Corollary:** As noted by Stankova (§6.3, p. 28), Conjecture 1 yields a canonical well-defined surjective map $\xi : S_Y(123) \to S_Y(213)$ (every $(123) \to (213)$ move preserves $S_Y$ and strictly increases $\operatorname{inv}$, terminating in $S_Y(123)$), directly implying $|S_Y(123)| \ge |S_Y(213)|$.
- **Non-claims:** Stankova's §9.3 generalized Stanley–Wilf limit questions are not addressed. The analogous $(312) \to (321)$ rewriting system is **not** confluent in general (on $Q = (3,1,5,2,4)$ in $Y(5,5,5,5,4)$ it terminates at both $(3,1,5,4,2)$ and $(3,2,5,1,4)$ in $S_Y(312)$, since the remaining $(312)$-subsequences `(3,1,2)`, `(3,1,4)`, and `(5,1,4)` all have corner $(5,1) \notin Y$).

## Pure-Integer Verification (`verify.py`)
[verify.py](verify.py) (`480` L, `13,968` B, SHA-256 `cc0e1c24e497978883b3670d0e6f2a34a1f61035eb412d31c3036e380c1f4ab5`) performs **finite exact checks only** (the general theorem for all $n \ge 1$ is proved analytically in [PROOF.md](PROOF.md)). It exhaustively checks all `196` proper Young diagrams of size $1 \le n \le 6$, all `11,464` transversals, all `14,519` single moves, all `16,606` critical move pairs across all `13` proof branches, global normal-form uniqueness, surjectivity of $\xi$, Stankova's Figure 1a example, explicit `P1b`/`P4b_out` witnesses, and the $(312) \to (321)$ non-confluence contrast. Static keyword hits (`float`: 2, `complex`: 2, `Decimal`: 1, `Fraction`: 1, `eval`: 1, `exec`: 1, `__import__`: 1, `round`: 1, `open`: 2) occur strictly inside the AST self-audit denylist strings and the single `open` call reading `__file__`. Run with `/usr/bin/time -p .venv/bin/python -B -W error -u targets/stankova-ejc-v14i1r56-213-123-conj1/verify.py` (exit `0`, `real 0.15`, `user 0.14`, `sys 0.00`):

```text
AST_SELF_AUDIT=PASS imports=['ast'] binops=['Add', 'Mult'] augops=[] unops=['Not'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=3557
EJC_V14I1R56_PUSH_OK shapes=196 trans=11464 moves=14519 crit_pairs=16606 branches=13 xi_shapes=196 xi_surj_total=4989 p312_nfs=2 ALL_CHECKS_PASSED
```
