# Exact Value `D_R(Q_4) = 2` for the Rascal-First Distinguishing Game on the 4-Hypercube (Gravier et al. 2017, Theorem 1.1(3) & Section 6)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T02:10:34Z`
- **Outcome:** `proved`
- **Age:** `9.82y`
- **Source:** Sylvain Gravier, Kahina Meslem, Simon Schmidt, and Souad Slimani, *"A New Game Invariant of Graphs: the Game Distinguishing Number"*, *Discrete Mathematics & Theoretical Computer Science* (DMTCS) **vol. 19:1**, #2, 2017 (`Theorem 1.1(3)`, p. 2, and `§6 Conclusion and further works`, p. 14)
- **Owner:** `scout-2`
- **Updated:** `2026-12-27T19:30:38Z`
- **Identifiers:**
  - `doi:10.23638/DMTCS-19-1-2`
  - `dmtcs:1303`
  - `arXiv:1410.3359v7`
  - `hal-01158039v3`
  - `ISSN 1365-8050`

> **Disclaimer:** All proofs, certificates, and computational checks here are **not externally peer-reviewed and not formalized in Lean 4**.
>
> **Verification note:** This target gives a **complete, exhaustive, symmetry-reduced computer-assisted proof** of $D_R(Q_4) = 2$ (not merely a finite sanity check). Every mathematical obligation is proved analytically in `PROOF.md`, and the finite acyclic winning-strategy certificate `dr_q4_cert.txt` (`1,241` lines, `35,102` B, SHA-256 `6f387c4cee5630ee19de9122a35d0e7ca47e22ab1cda3b2c0e30ad9a48c2a577`) is exhaustively verified from scratch by the pure-integer script `verify.py`. No trust in the search program that discovered `dr_q4_cert.txt` is required.

## VoR Verification & Metadata

- **Canonical VoR PDF:** `https://dmtcs.episciences.org/1303/pdf` (redirects to `https://dmtcs.episciences.org/articles/1303/download`, `15` pp., `437,693` B, `%PDF-1.5`, SHA-256 `56fceca561430e29df6cc2630f56f1c13c89c0620bde2940088bc4a4d9a86654`).
- **Preprint & archive copies:** `https://export.arxiv.org/pdf/1410.3359v7` is bit-for-bit identical to the canonical DMTCS VoR PDF (`437,693` B, `15` pp., SHA-256 `56fceca561430e29df6cc2630f56f1c13c89c0620bde2940088bc4a4d9a86654`; `arXiv` lists `v1` `2014-10-13` through `v7` `2017-02-07` only, with no `v8`). HAL record `hal-01158039v3` indexes the same article and attaches the older `v4` preprint.
- **Landing page:** `https://dmtcs.episciences.org/1303` (regular issue `vol. 19:1`, *Graph Theory*, eid `2`, `2017`).
- **Dates:** PDF p. 1 prints `received 20th Oct. 2015`, `revised 22nd Oct. 2015, 1st Aug. 2016, 28th Nov. 2016`, `accepted 30th Jan. 2017`, and `arXiv:1410.3359v7 [math.CO] 7 Feb 2017`. Landing metadata prints `citation_publication_date: 2017/03/02` (`datePublished: 2017-03-02 15:48:34`); age `9.82y` (`3,587` days from `2017-03-02` to `2026-12-27`; `9.91y` from acceptance `2017-01-30`; `9.88y` from `arXiv:1410.3359v7`; `11.19y` from receipt `2015-10-20`).
- **License discrepancy:** PDF p. 1 footer prints `ISSN 1365-8050 (c) 2017 by the author(s) Distributed under a Creative Commons Attribution 4.0 International License` (`CC BY 4.0`); the Episciences landing JSON-LD field lists `https://arxiv.org/licenses/nonexclusive-distrib/1.0`.
- **Errata:** None listed on the DMTCS landing page; no erratum, corrigendum, or retraction located.

## Problem Statement

On a finite graph $G = (V, E)$, two players—**Rascal** (moving first) and **Gentle**—alternately pick an uncolored vertex and assign it any color from $\{1, \dots, d\}$ ($d \in \mathbb{N}^*$; no passing, and non-surjective colorings are permitted) until all vertices are colored. Gentle wins if the resulting coloring $c : V \to \{1, \dots, d\}$ is *distinguishing* ($c \circ \varphi = c \implies \varphi = \mathrm{id}$ for every $\varphi \in \operatorname{Aut}(G)$); otherwise Rascal wins. The *R-game distinguishing number* $D_R(G)$ (written $D_{\mathcal{R}}(G)$ in the paper) is the least $d$ for which Gentle has a winning strategy.

- **Theorem 1.1(3) (p. 2):** *"We have $2 \le D_{\mathcal{R}}(Q_4) \le 3$."*
- **Proposition 4.3 (p. 8):** *"We have $D_{\mathcal{R}}(Q_4) \le 3$."*
- **Section 6 (p. 14):** *"For the hypercube of dimension $4$, determining if $D_{\mathcal{R}}(Q_4)$ is equal to $2$ or $3$ remains open."*

## Resolution Summary

We prove **$D_R(Q_4) = 2$**, closing the only remaining open hypercube dimension in Theorem 1.1 of Gravier et al. (2017) (yielding $D_R(Q_2) = D_R(Q_3) = 3$ and $D_R(Q_n) = 2$ for all $n \ge 4$, alongside $D_G(Q_n) = \infty$ for all $n \ge 2$):

1. **Lower bound:** $D_R(Q_4) \ge D(Q_4) = 2$, since the monochromatic $1$-coloring is preserved by every non-identity automorphism of $Q_4$.
2. **Exact symmetry group & invariance:** `PROOF.md` §2 proves $|\operatorname{Aut}(Q_4)| = 384$ (via Hamming-distance signatures from $\{0, e_0, e_1, e_2, e_3\}$), and §3 proves that $\Gamma = \operatorname{Aut}(Q_4) \times S_2$ (order $768$, swapping colors $1 \leftrightarrow 2$) preserves winning states for both players.
3. **Acyclic winning-strategy certificate (`dr_q4_cert.txt`):** `1,241` lines, `35,102` B, SHA-256 `6f387c4cee5630ee19de9122a35d0e7ca47e22ab1cda3b2c0e30ad9a48c2a577`. Contains Gentle winning moves for `929` distinct states across `rem in {15, 13, 11, 9, 7, 5}` (`[1, 4, 14, 62, 219, 629]`), `100` distinct internal Rascal states across `rem in {14, 12, 10, 8, 6}` (`[1, 2, 6, 23, 68]`) covering all `1,380` legal Rascal moves via explicit $\Gamma$-witnesses, and `199` leaf Rascal states at `rem = 4`.
4. **Endgame closure (`rem = 4..0`):** All `199` leaf states at `rem = 4` pass an unpruned exact minimax search over the remaining $4$ plies (`29,446` minimax nodes, `14,267` complete $2$-coloring leaves checked against all `383` non-identity automorphisms of $Q_4$).
5. **Structural insight:** In all `19` opening Gentle states (`rem = 15, 13, 11`), Gentle replies on the $\mathrm{Bar}$-antipode $u \oplus 15$ of Rascal's just-played vertex (`1` monochromatic pair at `rem = 14`, then `2` antipodal pairs—one `(1,1)` and one `(1,2)`—at `rem = 12`, then `3` antipodal pairs at `rem = 10`). Gentle then breaks $\mathrm{Bar}$-pairing in later rounds, avoiding the pure-$\mathrm{Bar}$ trap where Rascal forces a monochromatic $Q_3$ subcube and wins since $D(Q_3) = 3$.

## Prior-Art & Novelty Search Summary

- **Follow-up paper scanned:** Gravier, Meslem, Schmidt, and Slimani, *"Game Distinguishing Numbers of Cartesian Products of Graphs"*, *Ars Mathematica Contemporanea* **14**(1):39–54, 2018 (`doi:10.26493/1855-3974.1015.84f`, `hal-01992765v1`, preprint `arXiv:1512.01463v1`, `17` pp., `188,382` B, SHA-256 `df0719935bd5960af3450d6d1aa327d6e23d696a9ddc1fc8259ea6d8f6aa2c32`). Full-text scan finds `0` hits for `Q_4`/`Q4`, `2 or 3`, or `remains open`; `Corollary 5.3` excludes $C_4 \square C_4 = Q_4$, `Proposition 5.4` requires relatively prime factors, and `Corollary 5.7` requires distinct factors (excluding $P_2^{\square 4}$).
- **Local dedup & keyword hits (`KW_HITS`):**
  - 5-way local dedup across `3,674` targets and `RESULTS.md`: `0` same-paper siblings.
  - Local novelty corpus (`11` query terms across `968` files): `0` matches.
  - `isitsolved`: matches only `IIS-C-3647` (Conjecture 6.2 of the same paper, $D_G(C_p) = 2$ for primes $p \ge 11$; does not mention `Q_4` or `D_R(Q_4)`).
  - `lefttosolve` and `hexagonmath`: `0` relevant hits.
  - `OpenCitations v2`: `0` citing records returned for `doi:10.23638/DMTCS-19-1-2` and `doi:10.26493/1855-3974.1015.84f` (low citation-index coverage noted).
  - `HAL`: `hal-01158039v3` (this article, attaching older `v4`), `hal-01992765v1` (the *AMC* 2018 follow-up, no attached PDF), and `4` unrelated entries.
  - `DataCite`: `1410.3359` (`0`), `DMTCS-19-1-2` (`3` unrelated), `1512.01463` (`0`).
  - `Zenodo`: `0` hits. `Figshare`: `10` unrelated hits.
  - Web searches (`22/22` completed, including cross-terminology queries for `"R-game distinguishing"`, `"symmetry breaking game"`, `"distinguishing game" "Q_4"`, `"Edge-Distinguishing Game"`, and author follow-ups `2016–2026`): `0` prior proofs or disproofs of $D_R(Q_4) = 2$ or $3$. Near-miss `arXiv:2508.21185` (*"The Edge-Distinguishing Game (EDGe)"*, 2025) is a distinct normal-play edge-multiset game.
- **Disclosed residuals:** Certain citation/bibliographic APIs were skipped or unavailable during this audit; the *AMC* 2018 journal VoR PDF was not retrieved (only `arXiv:1512.01463v1` was scanned); `OpenCitations v2` returned empty lists for both DOIs; older `v4` attached to `hal-01158039v3` was not re-downloaded (superseded by `v7` == VoR); and non-OA or unindexed post-2017 literature remains a residual blind spot.

## Verifier Output

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/gravier-dmtcs1303-dr-q4-eq-2/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS (zero floats, zero div/mod/pow, pure integers)
CERT_SHA256=6f387c4cee5630ee19de9122a35d0e7ca47e22ab1cda3b2c0e30ad9a48c2a577
AUT_Q3=48 DIST_2COL_Q3=0/256 (D(Q_3)>=3, so D_R(Q_3)>=3)
AUT_Q4=384 DIST_2COL_Q4=22656/65536 (D(Q_4)=2, lower bound D_R(Q_4)>=2)
BAR_OPENING_REM_15_13_11={15: (1, 1), 13: (4, 4), 11: (14, 14)}
LEVEL_COUNTS G=[1, 4, 14, 62, 219, 629] R=[1, 2, 6, 23, 68, 199]
VERIFIED_ALL_MOVES root_r=32 g_nodes=929 r_internal_nodes=100 r_internal_moves=1380 rem4_leaves=199
ENDGAME_MINIMAX nodes_visited=29446 complete_leaves_checked=14267
RESULT=D_R(Q_4)=2_VERIFIED
real 1.43
user 1.42
sys 0.00
```

## Top-Level Files

- `TARGET.md` — target metadata, VoR verification, novelty summary, and verbatim verifier output.
- `PROOF.md` — complete analytical proof of the lower bound, $|\operatorname{Aut}(Q_4)| = 384$, $\Gamma$-symmetry invariance, and backward-induction soundness of `dr_q4_cert.txt`.
- `verify.py` — complete, exhaustive, pure-integer computer-assisted certificate verifier.
- `dr_q4_cert.txt` — acyclic Gentle winning-strategy certificate (`1,241` L, `35,102` B, SHA-256 `6f387c4cee5630ee19de9122a35d0e7ca47e22ab1cda3b2c0e30ad9a48c2a577`).
