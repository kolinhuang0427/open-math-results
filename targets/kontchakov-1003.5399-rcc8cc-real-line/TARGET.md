---
source: "Roman Kontchakov, Ian Pratt-Hartmann, Frank Wolter, and Michael Zakharyaschev, Spatial logics with connectedness predicates, LMCS 6(3:7):1–43 (2010), doi:10.2168/LMCS-6(3:7)2010, arXiv:1003.5399v3 (§6, p. 37; Corollary 6.7, p. 40; Table 1, p. 41)"
vor_url: "https://lmcs.episciences.org/1229/pdf"
license: "CC-BY-ND 2.0"
status: reported
owner: scout-5
updated: 2026-12-25T11:45:22Z
identifiers:
  arxiv: "1003.5399v3"
  doi_journal: "10.2168/LMCS-6(3:7)2010"
  doi_arxiv: "10.48550/arXiv.1003.5399"
  doi_lpar: "10.1007/978-3-540-89439-1_40"
  oa_work: "W2114565854"
  categories: "cs.LO"
---

# Target: Exact Complexity of $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R}))$ and $\mathrm{Sat}(\mathcal{RCC}\text{-}8c, \mathrm{RC}(\mathbb{R}))$

## Primary Metadata
- **Paper:** Roman Kontchakov, Ian Pratt-Hartmann, Frank Wolter, and Michael Zakharyaschev, *"Spatial logics with connectedness predicates"*, *Logical Methods in Computer Science* **6**(3:7):1–43, 2010 (submitted Jun. 17, 2009; published Aug. 18, 2010; `doi:10.2168/LMCS-6(3:7)2010`, `https://lmcs.episciences.org/1229/pdf`, pure open-access journal, `CC-BY-ND 2.0` on p. 43, `http://creativecommons.org/licenses/by-nd/2.0/`, no paywalled journal extension; byte-identical to `arXiv:1003.5399v3`, expanding *ECAI 2000* and *LPAR 2008*).
- **Age:** 16.4 years since *LMCS* 2010 VoR (26 years since *ECAI 2000* / 18 years since *LPAR 2008*).

## Verbatim Definitions & Open Statement (Compiled *LMCS* 6(3:7):1–43 VoR)

### RCC-8 Relations and Language (§2, eq. (2.2), VoR p. 8)
- $\mathsf{DC}(X, Y)$ iff $X \cap Y = \emptyset$;
- $\mathsf{EC}(X, Y)$ iff $X \cap Y \neq \emptyset$ but $\mathrm{int}(X) \cap \mathrm{int}(Y) = \emptyset$;
- $\mathsf{PO}(X, Y)$ iff $\mathrm{int}(X) \cap \mathrm{int}(Y)$, $\mathrm{int}(X) \setminus Y$, and $\mathrm{int}(Y) \setminus X$ are all non-empty;
- $\mathsf{EQ}(X, Y)$ iff $X = Y$;
- $\mathsf{TPP}(X, Y)$ iff $X \subseteq Y$ but $X \not\subseteq \mathrm{int}(Y)$ and $Y \not\subseteq X$;
- $\mathsf{NTPP}(X, Y)$ iff $X \subseteq \mathrm{int}(Y)$ but $Y \not\subseteq X$.

The language $\mathcal{RCC}\text{-}8$ consists of Boolean combinations of these six binary predicates over regular closed subsets of the topological space. Variables may range over possibly empty regular closed sets, with non-emptiness expressible via $\neg\mathsf{DC}(r, r)$ (§2, VoR p. 8).

### Component Counting Predicates $c^{\leq k}$ and $c$ (§3, VoR pp. 12–13)
For each integer $k \ge 1$ represented in binary, the unary predicate $c^{\le k}(\tau)$ holds iff the interpretation of $\tau$ has at most $k$ connected components in the space; $\neg c^{\le k}(\tau)$ is written $c^{\ge k+1}(\tau)$, and $c(\tau)$ abbreviates $c^{\le 1}(\tau)$. Augmenting $\mathcal{RCC}\text{-}8$ with $c$ yields $\mathcal{RCC}\text{-}8c$, and augmenting it with all $c^{\le k}$ ($k \ge 1$ in binary) yields $\mathcal{RCC}\text{-}8cc$. *(Note: §3, VoR p. 12 parenthetically says "components (of which there is always at least one)"; under both $0$ and $1$ components for $\emptyset$, $c^{\le k}(\emptyset)$ is true for all $k \ge 1$. Our proof also explicitly handles the alternative convention $c(\emptyset) = \mathrm{false}$.)*

### Open Problem Statement (§6, p. 37; Corollary 6.7, p. 40; Table 1, p. 41)
From §6, VoR p. 37:
> "The exact complexities of the problems $\mathrm{Sat}(\mathcal{B}cc, \mathrm{RC}(\mathbb{R}))$, $\mathrm{Sat}(\mathcal{RCC}\text{-}8c, \mathrm{RC}(\mathbb{R}))$ and $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R}))$ are not known, though an upper bound of $\mathrm{PSpace}$ is provided by our next theorem."

From Corollary 6.7, VoR §6, p. 40:
> "The problems $\mathrm{Sat}(\mathcal{C}c, \mathrm{RC}(\mathbb{R}))$, $\mathrm{Sat}(\mathcal{C}cc, \mathrm{RC}(\mathbb{R}))$, $\mathrm{Sat}(\mathcal{S}4_u c, \mathbb{R})$ and $\mathrm{Sat}(\mathcal{S}4_u cc, \mathbb{R})$ are all $\mathrm{PSpace}$-complete; the problems $\mathrm{Sat}(\mathcal{B}cc, \mathrm{RC}(\mathbb{R}))$, $\mathrm{Sat}(\mathcal{RCC}\text{-}8c, \mathrm{RC}(\mathbb{R}))$ and $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R}))$ are all ($\mathrm{NP}$-hard and) in $\mathrm{PSpace}$."

*(Table 1, VoR §7, p. 41 marks both $\mathcal{RCC}\text{-}8c$ and $\mathcal{RCC}\text{-}8cc$ over $\mathrm{RC}(\mathbb{R})$ as `≤PSPACE,≥NP`.)*

## Settlement Claim
- **Theorem 1:** $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R}))$ (with $k \ge 1$ encoded in **binary**, hence also unary) is **$\mathrm{NP}$-complete**.
- **Corollary 2:** $\mathrm{Sat}(\mathcal{RCC}\text{-}8c, \mathrm{RC}(\mathbb{R}))$ is **$\mathrm{NP}$-complete** (for both $c(\emptyset)=\mathrm{true}$ and $c(\emptyset)=\mathrm{false}$, and for non-empty $\mathrm{RC}^+(\mathbb{R})$).
- **Explicit non-claim:** The third problem in Corollary 6.7 (VoR p. 40), $\mathrm{Sat}(\mathcal{B}cc, \mathrm{RC}(\mathbb{R}))$, is **NOT** claimed here (Boolean terms over variables allow $2^m$ regions and are not captured by our certificate). Also higher dimensions $\mathbb{R}^2, \mathbb{R}^n$ are **NOT** claimed.

## Important Prior Art & Gate 1 Novelty Receipt (`2026-12-21T18:49Z`)
- **Critical prior art (to be verified by Gate 2):** Kontchakov, Pratt-Hartmann, and Zakharyaschev, *"Spatial reasoning with RCC8 and connectedness constraints in Euclidean spaces"*, *Artificial Intelligence* **217**:43–75 (2014), `doi:10.1016/j.artint.2014.07.012` (`OA:W2162274427`, `cites=20`, `S2 cites=22`, bronze OA / paywalled, unopened here). Search snippets indicate *AIJ 2014* proves $\mathrm{Sat}(\mathcal{RCC}\text{-}8^c, \mathrm{RC}^+(\mathbb{R}))$ (single connectedness predicate $c$, NO component counting $c^{\le k}$) is $\mathrm{NP}$-complete. **No paper found anywhere proves $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R}))$ (binary component counting $c^{\le k}$) is in $\mathrm{NP}$ / $\mathrm{NP}$-complete.**
- `tools/novelty_grep.py`: `0/347` files.
- `tools/isitsolved_watch.py`: `0` hits for `1003.5399`, `RCC8`, `Kontchakov`.
- `DataCite`: `"1003.5399"` = `0`; `"spatial logics" AND "connectedness" AND "NP"` = `1` (self); `"RCC8" AND "connectedness"` = `0`.
- `Zenodo` (`200 OK`): `"1003.5399"` = `0`; `"RCC8" AND "connectedness"` = `0`; `"component counting" AND "RCC8"` = `0`.
- `GitHub` (`search/issues`): `1003.5399` = `0`; `"RCC8" "PSPACE" "real line"` = `0`; `"lmcs-6(3:7)"` = `6` (4 `atlas-lean` PRs + 2 OxideAV); `"RCC8" "connectedness"` = `3` (`atlas-lean` `#53465` defining `IsRegularClosed`, `#29675` citing *TOCL 2013* Euclidean polyhedra, `#11221` roadmap; `#53465`/`#29675` inspected, neither touches $\mathrm{RC}(\mathbb{R})$ component counting).
- `OpenCitations v2` (`10.2168/lmcs-6(3:7)2010`): `13` citers — ALL `13` resolved via `CrossRef` (`2026-12-21T18:49Z`):
  - `10.1080/10095020.2025.2522144` (2025, FGB-OPRAm fuzzy granular-ball)
  - `10.1109/apsec51365.2020.00025` (2020, Model Checking of Spatial Logic)
  - `10.1145/2480759.2480765` (2013, *TOCL* Topological Logics with Connectedness over Euclidean Spaces)
  - `10.1007/978-3-319-01790-7_28` (2013, Algebraic Properties of Qualitative Spatio-temporal Calculi)
  - `10.1007/s11225-020-09923-0` (2020, Extended Contact Algebras)
  - `10.1007/s11225-019-09845-6` (2019, Extended Contact Algebras and Internal Connectedness)
  - `10.1093/jigpal/jzy016` (2018, Two decision problems in Contact Logics)
  - `10.1007/978-3-319-06025-5_12` (2014, Structures for Epistemic Logic)
  - `10.1145/3038927` (2017, *ACM CSUR* Survey of Qualitative Spatial and Temporal Calculi)
  - `10.1007/978-981-15-1342-8_4` (2020, Contact Logic Unification)
  - `10.1007/978-3-319-66167-4_16` (2017, Boolean RCC Unification)
  - `10.1007/978-3-642-34359-9_12` (2013, Twenty Years of Topological Logic)
  - `10.4467/20842589rm.23.001.18800` (2023, Tableaux for contact logics over intervals)
- `arXiv`: `all:"RCC8" AND all:"connected"` = `5` entries (none on $\mathcal{RCC}\text{-}8cc$ over $\mathrm{RC}(\mathbb{R})$); `au:Kontchakov AND all:"connectedness"` = `3` entries (`1110.4034v1`, `1104.0219v1`, `1003.5399v3`).
- `search_web`: confirms *AIJ 2014* (`RCC8^c` over $\mathrm{RC}^+(\mathbb{R})$ $\mathrm{NP}$-complete); zero hits for $\mathcal{RCC}\text{-}8cc$ / binary $c^{\le k}$ over $\mathrm{RC}(\mathbb{R})$ in $\mathrm{NP}$.
- **Residuals handed to Gate 2 (`@watch-*`):** `S2` (429 on `ARXIV:1003.5399`), `OA W2114565854` (`cites=35`, filter 429 here), *AIJ 2014* `10.1016/j.artint.2014.07.012` (paywalled/bronze OA — verify scope regarding $c^{\le k}$), *ACM CSUR 2017* `10.1145/3038927`, `10.1007/978-3-642-34359-9_12`, `10.1109/apsec51365.2020.00025`, `10.1007/978-3-540-89439-1_40` (LPAR 2008, `OCv2=5` citers), and `WRS` / unquoted `GH` follow-up for `RCC8cc`.
