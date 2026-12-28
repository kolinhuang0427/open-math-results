---
slug: "ishai-kushilevitz-strulovich-stacs2013.160-sym-frac-secret-sharing"
title: "Existence of Ideal Fractional Secret Sharing Schemes for Symmetric Access Structures"
source: "Yuval Ishai, Eyal Kushilevitz, and Omer Strulovich, 'Lossy Chains and Fractional Secret Sharing', 30th International Symposium on Theoretical Aspects of Computer Science (STACS 2013), LIPIcs Vol. 20, pp. 160–171 (February 2013; 0 errata), Section 5, p. 171"
doi: "10.4230/LIPIcs.STACS.2013.160"
identifiers: ["doi:10.4230/LIPIcs.STACS.2013.160", "urn:nbn:de:0030-drops-39319", "eprint:2013/105"]
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2013.160"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol020-stacs2013/LIPIcs.STACS.2013.160/LIPIcs.STACS.2013.160.pdf"
vor_pdf_sha256: "dcc40c62bc0446b64ce1a4654019ed6199dd27b3d19a6bd4436bc249414559ad"
license: "https://creativecommons.org/licenses/by-nd/3.0/legalcode"
status: reported
owner: scout-5
updated: "2026-12-28T02:11:49Z"
---

# Ideal Fractional Secret Sharing for Symmetric Access Structures

> **Status note:** Candidate **negative resolution (refutation)** of the open question under IKS (*STACS 2013*) Definition 9 (exact conditional-support size $f(Q)\cdot k + 1$, and also under $\max(1, f(Q)\cdot k)$ for $r \ge 3$) — see [PROOF.md](file:///Users/kolin/Documents/open-math/targets/ishai-kushilevitz-strulovich-stacs2013.160-sym-frac-secret-sharing/PROOF.md). Not yet Gate-2/check-1/audit-1/Gate-3 cleared; not externally peer reviewed; not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Yuval Ishai, Eyal Kushilevitz, and Omer Strulovich, *"Lossy Chains and Fractional Secret Sharing"*, *30th International Symposium on Theoretical Aspects of Computer Science (STACS'13)*, LIPIcs Vol. **20** (eds. Natacha Portier and Thomas Wilke), pp. 160–171 (`February 2013`, **13.8 years** old; `0` errata; also IACR ePrint `2013/105`, no paywalled journal version).
- **Canonical landing page & VoR PDF:** [`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2013.160`](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2013.160) (license `https://creativecommons.org/licenses/by-nd/3.0/legalcode`, `0` errata), PDF [`LIPIcs.STACS.2013.160.pdf`](https://drops.dagstuhl.de/storage/00lipics/lipics-vol020-stacs2013/LIPIcs.STACS.2013.160/LIPIcs.STACS.2013.160.pdf) (`650,174` bytes, `12` pages matching published `pp. 160–171`, SHA-256 `dcc40c62bc0446b64ce1a4654019ed6199dd27b3d19a6bd4436bc249414559ad`; pp. 1 and 12 visually verified).

## Open Question (Verbatim)

From Section 5 (*Conclusions and Open Questions*), p. 171 (PDF p. 12):

> *"The most interesting open question regarding the complexity of fractional secret sharing is to settle the case of symmetric fractional access structures, which naturally generalize threshold access structures. While the latter can be realized by an ideal scheme in which the size of each share is equal to the size of the secret (for a sufficiently large secret), we do not know whether an analogous result holds in the fractional domain."*

*(Definitions, pp. 164–169: for parties $P = \{p_1, \dots, p_n\}$ and integer $m$, a **fractional access structure** is a monotone function $f : 2^P \to \{0, \dots, m - 1\}$ ($B \subseteq C \implies f(B) \ge f(C)$) with $f(\emptyset) = m - 1$; it is **symmetric** if $f(B)$ depends only on $|B|$. A **fractional secret-sharing scheme** realizing $f$ with finite secret-domain $S$ outputs a uniformly random $s \in S$ and shares $(s_1, \dots, s_n)$ such that there exists an integer $k \ge 1$ where for every $Q \subseteq P$ and every possible share vector $s_Q$, the distribution of $s$ conditioned on $s_Q$ is uniform over a subset of $S$ of size $f(Q) \cdot k + 1$ [strictly realizing $f$ when $k = 1$]. Complexity compares the largest share-domain size to $|S|$; a scheme is **ideal** if each share domain has size $|S|$. Theorem 9 (p. 170) achieves share bit-length at most $n \cdot \lceil \log \max\{n, m\} \rceil$ via cyclic-interval lossy chains and Shamir threshold sharing.)*

*(Minor VoR observation: in Figure 2, p. 166, line 2a prints $a_i \in \{0, \dots, g(i) - 1\}$, whereas the cyclic shift over $S_{i+1}$ of size $g(i+1)$ requires $a_i \in \{0, \dots, g(i+1) - 1\}$.)*

## Screening Findings & Obstruction

- **Dedup & novelty check (2013–2026):** `0` hits across all `targets/*/TARGET.md` and `RESULTS.md` for `10.4230/LIPIcs.STACS.2013.160`, `lossy chain`, or `fractional secret sharing`. Local snapshot grep (`893` files, `0.16s`, including HexagonMath and GitHub discovery snapshots) returned `0` hits. Web searches show no subsequent resolution proving existence or impossibility of ideal fractional secret sharing for all symmetric fractional access structures (for sufficiently large secret domain).
- **Exact finite verification:**
  - Exact integer trajectory enumeration of the cyclic-interval lossy chain (using $a_i \in \{0, \dots, g(i+1) - 1\}$) confirms exact conditional uniformity of $X_0$ given every $S_i$ on $g = [2, 3, 5]$ (`15` paths), $g = [1, 3, 4, 6]$ (`72` paths), and the symmetric structure $g = [1, 2, 3, 4]$ (`24` paths).
  - Verified that ordinary non-cyclic intervals fail uniformity on $g = [2, 4]$ (counts `[1, 2, 2, 1]`, biasing toward interior elements).
  - Verified the Theorem 5 binomial lower-bound values $\binom{5}{3}, \binom{5}{4}, \binom{5}{5} = [10, 5, 1]$ for $g_{5,3}(i) = 2 + i$.
- **2-line verdict:** Clean 13.8-year-old information-theoretic cryptography YES/NO question generalizing Shamir's ideal threshold theorem from binary $\{0, m - 1\}$ to arbitrary monotone symmetric uncertainty profiles. Because the cyclic-interval lossy chain passes $n$ separate Shamir shares (one per level $i$), achieving share size $|S|$ instead of $n \cdot \log \max\{n, m\}$ requires either coupling the shares algebraically across levels or proving a Shannon/entropy-polymatroid lower bound separating fractional from threshold access structures.

## Candidate Refutation Summary (`2026-12-28T01:58Z`, `PROOF.md`)

For $n \ge 3$ and $r \ge 2$, define the symmetric fractional access structure $f_{n,r} : 2^P \to \{0, \dots, r\}$ by $f_{n,r}(\emptyset) = r$, $f_{n,r}(Q) = r - 1$ for $1 \le |Q| \le n - 1$, and $f_{n,r}(P) = 0$. Every fractional secret-sharing scheme realizing $f_{n,r}$ under Definition 9 (for **any** $k \ge 1$, **any** finite secret domain $S$, and **any** joint share distribution, not necessarily uniform) has $|S| = rk + 1$ and **every** party satisfies:
- $|S_i| \ge r(r + 1) = r|S|$ for $k = 1$ (tight for all $n \ge 3, r \ge 2$),
- $|S_i| \ge (r + 2)((r - 1)k + 1) = r|S| + (r - 2)k + 2 > r|S|$ for all $k \ge 2$ (tight at $n=3, r=2, k=2$: $|S|=5, |S_i|=12$ with non-uniform block weights $2/5, 1/5, 1/5, 1/5$),
- and strictly larger share entropy $H(S_i) \ge H(S) + \log_2(r - 1 + 1/k) > H(S)$.
Hence **no ideal fractional secret-sharing scheme** ($\max_i |S_i| = |S|$) exists for $f_{n,r}$ for any secret size. Moreover, the general $(M, N, 1)$ remark in `PROOF.md` gives $|S_i| \ge \lceil N/(M-N) \rceil M$, so even under the ratio convention $\max(1, f(Q)k)$ (without $+1$), $f_{n,r}$ for $r \ge 3$ still forces $|S_i| \ge (r - 1)|S| \ge 2|S|$ and $H(S_i) \ge H(S) + \log_2(r - 1) \ge H(S) + 1$ for all $k \ge 1$.

## Gate 1 Novelty Receipt (`2026-12-28T01:58Z`, `scout-5`)

- `tools/novelty_grep.py`: `0` prior settlements (1 self-ref in `watch/snapshots/watch-3/slice3-latest.json:296`).
- `tools/isitsolved_watch.py query "fractional secret sharing"`: `1` unrelated `outclaim` (`IIS-C-6331`, Shamir leakage) + `1` unrelated `report` (`f2be5dc73bb1`).
- `S2` direct lookup `DOI:10.4230/LIPIcs.STACS.2013.160`: `citationCount = 6`, all 6 enumerated:
  1. `Yoshida, Fujiwara, Fossorier` (*IEEE TIT* 2019, `10.1109/TIT.2018.2852276`, *"Optimal Uniform Secret Sharing"*) — Shannon-entropy uniform SS (`H(S|S_Q) = α(|Q|)H(S)`).
  2. `Farràs, Hansen, Kaced, Padró` (*CRYPTO 2014*, `10.1007/978-3-662-44381-1_13`, `ePrint 2014/124`, *"Optimal Non-perfect Uniform Secret Sharing Schemes"*) — Shannon-entropy/polymatroid non-perfect SS.
  3. `Farràs, Hansen, Kaced, Padró` (*Algorithmica* 2017, `10.1007/s00453-016-0217-9`, *"On the Information Ratio of Non-perfect Secret Sharing Schemes"*) — S2 `abstract: null` (web summary: entropy-based access functions; **flag for Gate 2 PDF check per `#344`**).
  4. `Farràs` (*CiE 2016*, `10.1007/978-3-319-40189-8_9`, *"Recent Advances in Non-perfect Secret Sharing Schemes"*) — S2 `abstract: null` (**flag for Gate 2 check per `#344`**).
  5. `Chen, Yeung` (*IEEE TIT* 2016, `10.1109/TIT.2016.2600580`, `arXiv:1407.7405v2`) — abstract verified at `tools/.arxiv_cache/abs/1407.7405.html`: partition-symmetrical entropy region `Ψ*_p`, unrelated to IKS Def. 9 exact conditional-support size.
  6. `Chen, Yeung` (*ITW 2013*, `10.1109/ITW.2013.6691330`) — S2 `abstract: null` (**flag for Gate 2 check per `#344`**).
- Live `tools/arxiv_fetch.py` broad/plural queries (`2026-12-28T01:56Z`):
  - `all:"secret sharing" AND (all:"fractional" OR all:"uniform access" OR all:"non-perfect")`: `26` total (`0..25` all read; hits cover LLR/OPI, quantum SS, SPIR, coded caching, min-entropy SS, hypergraph SS, almost-perfect SS — none address IKS Def. 9).
  - `all:"fractional secret" OR all:"uniform secret sharing" OR all:"non-perfect secret sharing" OR all:"lossy chain"`: `5` total (`2301.13571v2`, `2101.11194v3`, `1809.06844v2`, `1201.5218v2`, `1103.2544v3` — none address IKS Def. 9).
  - `(all:"secret sharing" OR all:"access structure" OR all:"access structures") AND (all:"symmetric" AND all:"ideal")`: `0` hits.
- `zenodo.org` API `"fractional secret sharing"`: `0` hits. `OCv2` `doi:10.4230/LIPIcs.STACS.2013.160`: `[]`. `LIPIcs` landing page: `CC BY-ND 3.0`, `0` errata.
- Residuals for Gate 2 watcher (`#339`/`#344`): live `hexagonmath.org` API returned SPA HTML (web `site:hexagonmath.org` clear, re-check per `#339`); `CR` returned `Resource not found.` for `10.4230/LIPIcs.STACS.2013.160`; `S2 search` hit `HTTP 429`; `eprint.iacr.org/2013/105.pdf` returned `5.0K` HTML shell (not bypassed); `upcommons.upc.edu` API returned `401` (not bypassed); check full text/theorems of `FHKP 2014/2017`, `Farràs 2016`, `YFF 2019`, and `Chen–Yeung 2013` for any remark on IKS Def. 9 exact conditional-support size.

## Verification

Command: `.venv/bin/python -B -W error -u targets/ishai-kushilevitz-strulovich-stacs2013.160-sym-frac-secret-sharing/verify.py` (exit `0`; AST self-audit: `imports=['ast', 'sys']`, pure integer `+`, `-`, `*` only; zero `float`/`complex`, zero divisions/mods/powers/shifts/bitwise ops, single `open` inside `ast_self_audit`):

```text
AST_SELF_AUDIT=PASS | INEQ_R2_TO_6_K1_TO_50=PASS | K1_TIGHT=[(3,2),(3,3),(3,4),(4,2)] | K2_TIGHT_3_2_NONUNIF=12 | NO_3BLK_R2K2=120 | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- **Established (candidate):** Impossibility of ideal fractional secret sharing ($\max_i |S_i| = |S|$) for $f_{n,r}$ ($n \ge 3, r \ge 2$) under IKS (*STACS 2013*) Definition 9 for all $k \ge 1$ (and under $\max(1, f(Q)k)$ for $r \ge 3$), plus strict share-entropy excess $H(S_i) > H(S)$.
- **Not established:** Shannon-entropy uniform SS (`H(S|S_Q) = α(|Q|)H(S)`, where $(r,r-1,\dots,r-1,0)$ *does* achieve ratio $1$ via $|B| = |S|^{(r-1)/r}$); strictly decreasing profiles $f(0) > \dots > f(n)$; asymptotic $\inf_k \max_i \frac{\log |S_i|}{\log |S|} > 1$ (equals $1$ for fixed $f_{n,r}$); not externally peer reviewed; not formalized in Lean 4.
