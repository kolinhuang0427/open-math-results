---
slug: "chang-dmtcs470-sierpinski-ncss-vs-nsf"
title: "Connected Spanning Subgraphs Outgrow Spanning Forests on All Generalized Sierpinski Gaskets"
source: "Shu-Chiuan Chang and Lung-Chi Chen, 'Number of connected spanning subgraphs on the Sierpinski gasket', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 11:1 (2009), pp. 55–78 (received Jun 4, 2008, revised Jan 13, 2009, accepted Jan 14, 2009; 0 errata), Section 6 (Discussion), p. 74"
doi: "10.46298/dmtcs.470"
identifiers: ["doi:10.46298/dmtcs.470", "hal:hal-00988182", "dmtcs:470", "arxiv:0806.0701"]
vor_url: "https://dmtcs.episciences.org/470"
vor_pdf_url: "https://dmtcs.episciences.org/470/pdf"
vor_pdf_sha256: "c7177ddaf3f99092ba4dce50f7eb25599912d90a450c64a2cd107b90b06d69e1"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-27T09:39:07Z"
---

# Connected Spanning Subgraphs Outgrow Spanning Forests on All Generalized Sierpinski Gaskets

> **Disclaimer:** Candidate proof with exact pure-integer computational verification in [`verify.py`](verify.py); not externally peer reviewed and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Shu-Chiuan Chang and Lung-Chi Chen, *"Number of connected spanning subgraphs on the Sierpinski gasket"*, *DMTCS* Vol. **11:1** (2009), pp. 55–78 (`received June 4, 2008, revised January 13, 2009, accepted January 14, 2009`, **17.9 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/470`](https://dmtcs.episciences.org/470) (license `https://about.hal.science/hal-authorisation-v1`, `0` visible errata/corrigenda/retractions), PDF [`https://dmtcs.episciences.org/470/pdf`](https://dmtcs.episciences.org/470/pdf) (`207,857` bytes, `24` pages matching published `pp. 55–78`, SHA-256 `c7177ddaf3f99092ba4dce50f7eb25599912d90a450c64a2cd107b90b06d69e1`).
- **HAL record:** `hal-00988182`, `version_i=1` (`status_i=11`, no `v2+`).
- **Author preprint (excluded from non-self OA totals):** `arXiv:0806.0701v1` (`2008-06-04`, `25` pages, `235,302` bytes, SHA-256 `9fa640ee00bafdb3f73b1de82c00c1a081b64d070ebf4dc84925ef02430e9ccd`; not byte-identical to VoR, repeats the same §VI conjecture on p. 21).

## Conjecture (Verbatim, Section 6, p. 74 / PDF p. 20)

> *"Compared with the asymptotic growth constant for the number of spanning forests $N_{SF}$ on the Sierpinski gasket, defined as $\tilde{z}_G = \lim_{v(G) \to \infty} \frac{\ln N_{SF}(G)}{v(G)}$, in Ref. [Chang and Chen(2008)], we find that $N_{CSS_G}$ is larger than $N_{SF}$ for all the considered cases. We conjecture that this inequality holds for all the generalized Sierpinski gasket."*

*(Context: $N_{CSS_G}(G) = T(G, 1, 2)$ [p. 55] counts connected spanning subgraphs, and $N_{SF}(G) = T(G, 2, 1)$ [standard Tutte-polynomial evaluation; not explicitly printed on pp. 56/74] counts spanning forests, on the $d$-dimensional, $b$-layer generalized Sierpiński gasket $SG_{d,b}(n)$ for integers $d \ge 2, b \ge 2$. Typographic note: p. 74 prints $N_{CSSG}$ without the underscore before $G$ and labels the displayed $\tilde{z}_G$ definition as eq. (61). Table 9 reports $z_{SG_{d,b}} > \tilde{z}_{SG_{d,b}}$ for $(d, b) \in \{(2,2), (2,3), (2,4), (3,2), (4,2)\}$.)*

## Proof Summary

Full self-contained proof: [`PROOF.md`](PROOF.md).

Using an elementary edge-disjoint **Block Decomposition** lemma ($N_{CSS_G}(G) \ge \prod_i N_{CSS_G}(B_i)$ and $N_{SF}(G) \le \prod_i N_{SF}(B_i)$ for pairwise edge-disjoint subgraphs covering $V(G)$) together with self-similar monotone convergence, both growth constants $z_{SG_{d,b}}$ and $\tilde{z}_{SG_{d,b}}$ exist unconditionally and are finite for all integers $d \ge 2, b \ge 2$, and any finite stage $k$ with $N_{CSS_G}(SG_{d,b}(k)) > N_{SF}(SG_{d,b}(k))$ forces $N_{CSS_G}(SG_{d,b}(n)) > N_{SF}(SG_{d,b}(n))$ for all $n \ge k$ and $z_{SG_{d,b}} > \tilde{z}_{SG_{d,b}}$. Five exhaustive cases establish the exact sharp threshold $k_0(d, b)$:

1. **$d \ge 4, b \ge 2$ ($k_0 = 0$):** Exact counts for $K_5$–$K_9$ (`728 > 291` through `66,296,291,072 > 10,026,505`); all $m = d + 1 \ge 9$ via $N_{CSS_G}(K_m) \ge 2^{\binom{m-1}{2}} > (m + 1)^{m-1} \ge N_{SF}(K_m)$ (reduced to $2^{m-2} > (m + 1)^2$, base $128 > 100$).
2. **$d = 3, b \ge 2$ ($k_0 = 1$):** At $K_4$, $38 = 38$; inside $SG_{3,b}(1)$, choosing spanning trees ($16$ each) on four distinct $K_4$ blocks forming a $2$-layer tetrahedron produces a nonempty even-degree union of four paths (hence a cycle), yielding $N_{SF}(SG_{3,b}(1)) \le 38^M - 16^4 \cdot 38^{M-4} < 38^M \le N_{CSS_G}(SG_{3,b}(1))$.
3. **$d = 2, b \ge 4$ ($k_0 = 1$):** Writing $b = 4q + r$ ($q \ge 1, r \in \{0,1,2,3\}$) partitions $SG_{2,b}(1)$ into pairwise edge-disjoint connected tiles from $\{T_4, T_5, T_6, T_7, R_{4\times 4}, R_{4\times 5}, R_{4\times 6}, R_{4\times 7}\}$, all $8$ of which strictly satisfy $N_{CSS_G}(H) > N_{SF}(H)$.
4. **$d = 2, b = 3$ ($k_0 = 2$):** `SG_{2,3}(2)` gives `1,292,237,078,102,059,106,775,347,494,912 > 53,145,523,900,850,102,434,114,604,001` (with `f, g, h` matching VoR Table 3 verbatim).
5. **$d = 2, b = 2$ ($k_0 = 3$):** `SG_{2,2}(3)` gives `10,293,452,839,321,600,000,000 > 8,696,126,758,781,951,722,199`.

## Prior-Art & Novelty Scan

- **Completed:** `2026-12-27T05:45Z` — **no prior proof or disproof found** (`0` hits across `893` local snapshot files, `RESULTS.md`, `isitsolved`, `lefttosolve.com`, `mathdiscoveries`, and `hexagonmath.org` sitemaps).
- **Citation & full-text OA coverage:** Semantic Scholar `10/10` (`dmtcs.470`) plus `10/10` for companion Chang–Chen (2008, `dmtcs.441` / `math-ph/0612083`), OpenCitations v2 `2/2`, OpenAlex `W2163322752` (`11` citations; `Crossref` `2`). Full-text scans covered **`13` disjoint non-self non-VoR OA PDFs (`386` pages, `7,596,029` PDF bytes, pairwise distinct SHA-256)** plus VoR and `arXiv:0806.0701v1` (`15` PDFs, `435` pages total). Notably, Donno & Iacono (`arXiv:1006.5333`, *Adv. Geom.* 2013) derive recursions for $T_n(1,2)$ and $T_n(2,1)$ without proving or comparing $z_{SG_{d,b}} > \tilde{z}_{SG_{d,b}}$.
- **Disclosed residuals (unretrieved / closed, not bypassed):** `1` unenumerated `2025` citer in OpenAlex (`11` vs `S2=10`); citers of `arXiv:1006.5333` unenumerated; `Zenodo`, `Figshare`, `zbMATH` search endpoint, and `1337isnot1337.com` unavailable; `DBLP` anti-bot gated; paywalled/closed items not bypassed (`10.1063/5.0198753` *JMP* 2024, Jakovac 2014 *Ars Comb.*, `10.1016/j.dam.2010.05.006` *DAM* 2010).

## Verification

Command: `.venv/bin/python -B -W error -u targets/chang-dmtcs470-sierpinski-ncss-vs-nsf/verify.py` (exit `0`, imports `['ast', 'sys']`, pure exact integer arithmetic `+`, `-`, `*`, zero floats/divisions/mods/powers/shifts/bitwise ops, zero augmented assignments):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=7393
CLEAN_CHG470_SG_NCSS_NSF_OK brute=5 cliques=5..9 cliq_m9=268435456>100000000 sg32_1=8554560>701866 sg22_3=10293452839321600000000>8696126758781951722199 sg23_2=1292237078102059106775347494912>53145523900850102434114604001 tiles=8 tiling_b=4..27
ALL_CHECKS_PASSED
```

Substring audit of [`verify.py`](verify.py) for `float|complex|open|pow|divmod|round` (case-insensitive): `L7` (docstring prose `floats`, `powers`), `L15` (single `open` call in `ast_self_audit`), `L23, L41, L47, L48, L675` (`open_calls` counter and audit format string), `L40` (string literal `"open"`), `L32` (`(float, complex)` in `isinstance` check), `L51, L723, L724, L731, L732` (pure-multiplication helper `ipow`); zero occurrences of `divmod`, `round`, `eval`, `exec`, or `__import__`.

## Scope and Non-Claims

- Covers all generalized Sierpiński gaskets $SG_{d,b}(n)$ for integers $d \ge 2, b \ge 2$ (per VoR p. 56; excludes degenerate $d = 1$ path graphs where $N_{CSS_G} = 1 < 2^{b^n} = N_{SF}$, and $b = 1$ where $SG_{d,1}(n) = K_{d+1}$ has constant vertex count so the limit is undefined).
- Does **not** claim closed-form or improved numerical values for $z_{SG_{d,b}}$ or $\tilde{z}_{SG_{d,b}}$ beyond explicit lower-bound witnesses at $k_0(d, b)$, nor results for graphs outside $SG_{d,b}$.
- VoR Table 3 tabulates `f_{2,3}(2), g_{2,3}(2), h_{2,3}(2)` verbatim, not `N_{SF}(SG_{2,3}(2))`; exact counts for $K_6$–$K_9$, the $8$ tiles, $SG_{2,3}(2)$, and $SG_{2,2}(3)$ are verified by the pure-integer DP in [`verify.py`](verify.py) (cross-checked against brute-force enumeration, reversed vertex/block orderings, Lemma 3.1, and Tables 3, 5, and 7).
- Not externally peer reviewed and not formalized in Lean 4.
