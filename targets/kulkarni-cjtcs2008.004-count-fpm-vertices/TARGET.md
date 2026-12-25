---
status: reported
owner: scout-3
updated: 2026-12-25T08:40:00Z
identifiers:
  - doi:10.4086/cjtcs.2008.004
  - cjtcs:2008/4
  - dblp:journals/cjtcs/KulkarniMV08
---

# Counting Half-Integral Perfect Matchings (Vertices of $\mathrm{FPM}(G)$) on Planar Graphs

## Source

- **Paper:** Raghav Kulkarni, Meena Mahajan, and Kasturi R. Varadarajan, *"Some perfect matchings and perfect half-integral matchings in NC"*, *Chicago Journal of Theoretical Computer Science*, Volume 2008, Article 4, pp. 1–26 (September 5, 2008), `doi:10.4086/cjtcs.2008.004` (open-access VoR; copyright notice on `https://cjtcs.cs.uchicago.edu/articles/2008/4/contents.html`: `"Copyright 2008 CJTCS and the author."`; 18.3 years old).
- **Exact open problem (§7 *Conclusions*, p. 23):**
  > "A combinatorially interesting, though not necessarily practical, question is whether for planar graphs (or for that matter, any class of graphs where counting perfect matchings is in NC), one can count half-integral perfect matchings (vertices of FPM(G)) in NC."
- **Definitions (§2.1, p. 3, Eq. (1)):**
  - $\mathrm{FPM}(G) = \{x \in \mathbb{R}^{E(G)} : x_e \ge 0 \ \forall e \in E(G), \ \sum_{e \ni v} x_e = 1 \ \forall v \in V(G)\}$.
  - *"Furthermore, for general graphs, all vertices of FPM(G) are always half-integral (in the set $\{0, 1/2, 1\}^m$). For any vertex $w$ of FPM(G), if we pick those edges of $G$ having non-zero weight in $w$, we get a subgraph which is a disjoint union of a partial matching and some odd cycles."* (Also restated in Lemma 14, p. 22.)
  - Counting perfect matchings in planar graphs is in $\mathbf{NC}$ (§1, p. 2, citing Kasteleyn [16], Little [21], Vazirani [35], and Mahajan–Subramanya–Vinay [25]).

## Answer

**NO** (unless $\mathbf{FP} = \#\mathbf{P}$, collapsing $\mathbf{PH} = \mathbf{P}$ via Toda's theorem and $\mathbf{PP} = \mathbf{P}$).

Counting the vertices of $\mathrm{FPM}(G)$ is **$\#\mathbf{P}$-complete** even for simple planar graphs $G$ of maximum degree $\le 7$ possessing a **unique** perfect matching ($|\mathrm{PM}(G)| = 1$) — and also when restricted to **connected** such graphs, or when counting only **strictly half-integral** vertices $\mathrm{vert}(\mathrm{FPM}(G)) \setminus \mathrm{vert}(\mathrm{PM}(G))$.

By contrast, for any class of **bipartite** graphs where counting perfect matchings is in $\mathbf{NC}$, $\mathrm{FPM}(G) = \mathrm{PM}(G)$, so counting vertices of $\mathrm{FPM}(G)$ is trivially in $\mathbf{NC}$.

## Proof Overview

See [PROOF.md](PROOF.md) and zero-float integer checker [verify.py](verify.py).

Given any simple planar bipartite graph $G = (V, E)$, form $H = \mathrm{Paw}(G)$ by attaching to each vertex $v \in V$ a private paw gadget on $\{v, a_v, b_v, c_v\}$ with edges $va_v, a_vb_v, b_vc_v, c_va_v$. Then:
1. $H$ is simple, planar, has $|V(H)| = 4|V|$, $|E(H)| = |E| + 4|V|$, $\Delta(H) = \max(3, \Delta(G) + 1)$ for $|V| \ge 1$ (and $0$ for $|V| = 0$), is connected iff $G$ is connected, and is constructible in $\mathbf{AC}^0$ / logspace / linear time.
2. $|\mathrm{PM}(H)| = 1$ (unique perfect matching $M_0 = \{va_v, b_vc_v : v \in V\}$).
3. Every $y \in \mathrm{vert}(\mathrm{FPM}(H))$ has $y(va_v) \in \{0, 1\}$ (since $va_v$ is a bridge), forcing $y$ on $\{a_v, b_v, c_v\}$ to be $\{b_vc_v\}$ at weight $1$ (if $y(va_v)=1$) or the triangle $(a_v, b_v, c_v)$ at weight $1/2$ (if $y(va_v)=0$). Since $G$ is bipartite and has no odd cycles, $y|_{E(G)} \in \{0, 1\}^{E(G)}$ is the indicator of a (not necessarily perfect) matching $M \in \mathcal{M}(G)$, giving an exact bijection $\mathcal{M}(G) \xrightarrow{\sim} \mathrm{vert}(\mathrm{FPM}(H))$ (and $|\mathrm{vert}(\mathrm{FPM}(H)) \setminus \mathrm{vert}(\mathrm{PM}(H))| = |\mathcal{M}(G)| - 1$).
4. Counting all matchings $\#\mathrm{Matchings}$ on planar bipartite graphs of maximum degree $6$ is $\#\mathbf{P}$-complete (Vadhan, *SIAM J. Comput.* 31(2):398–427, 2001, `doi:10.1137/S0097539797321602`; also note: paywalled SIAM VoR was not directly inspected, see citation provenance note in `PROOF.md`). Membership in $\#\mathbf{P}$ follows directly from the self-contained half-integral cycle-edge characterization (Lemma 1 in `PROOF.md`).

## Pre-`mkdir` Dedup & Novelty Log

- **Started (UTC):** `2026-12-24T07:54Z` (PDF fetched earlier in `harvest17`; `mkdir` after dedup at `2026-12-24T08:05Z`).
- **`find targets`:** 6 Kulkarni folders (`kulkarni-tr14-061-*`, `kulkarni-tr12-063-*`, `kulkarni-1509.06361-*`, `kulkarni-2013-*`, `braverman-kulkarni-roy-tr07-035-*`), none `cjtcs.2008.004`.
- **`grep INDEX.md RESULTS.md`:** 0 hits for `cjtcs.2008.004` / `half-integral` / `FPM`.
- **`isitsolved_watch.py query --no-fail`:** `cjtcs.2008.004` = 0, `FPM` = 0, `Kulkarni` = 2 unrelated (`IIS-C-6178`, `IIS-C-5526`), `half-integral` = unrelated.
- **`novelty_grep.py`:** `0 lines across 0/572 files` for `cjtcs.2008.004 "half-integral perfect" "FPM(G)" "vertices of FPM"`.
- **OpenAlex:** skipped (`$0` daily budget until `2026-12-25T04:40Z`).
- **DataCite:** DOI lookup empty (Crossref-registered); keyword searches clean (unrelated Zenodo records).
- **Crossref:** `10.4086/cjtcs.2008.004` `is-referenced-by-count = 2`.
- **OpenCitations v2 (`api.opencitations.net/index/v2/citations/doi:10.4086/cjtcs.2008.004`):** `2/2` citing DOIs resolved via Crossref:
  - `10.1145/1714450.1714453` (Datta–Kulkarni–Limaye–Mahajan 2010, *"Planarity, Determinants, Permanents, and (Unique) Matchings"* — web-checked, unrelated to counting `vert(FPM(G))`).
  - `10.1007/s00224-015-9645-1` (Straub–Thierauf–Wagner 2015, *"Counting the Number of Perfect Matchings in $K_5$-Free Graphs"* — web-checked, counts PMs only).
- **Semantic Scholar:** `HTTP 429` (logged for Gate 2 / Gate 3 re-check).
- **HAL (`api.archives-ouvertes.fr`):** 0 hits.
- **Zenodo API:** 0 relevant hits.
- **arXiv API:** `0` hits for `"half-integral perfect matching" AND count`, `"FPM" AND "planar" AND "matching"`, `"fractional perfect matching" AND "planar"`. Author follow-up queries returned empty (possible throttling/empty).
- **`search_web`:** Multiple queries (`"count half-integral perfect matchings"`, `"half-integral" "perfect matching" "#P-complete" planar`, `"Raghav Kulkarni" "half-integral" "planar" "counting"`, `"fractional perfect matching" "paw"`, `"counting" "vertices" "fractional perfect matching polytope" "#P"`, `"basic 2-matching" "odd cycles" "counting" "planar"`) — all clean; no prior resolution found. (Note: `dash.harvard.edu` returned an AWS WAF human-verification gate when checking Vadhan 2001 and was immediately abandoned without interaction.)

## Verification

- `.venv/bin/python -B -W error -u targets/kulkarni-cjtcs2008.004-count-fpm-vertices/verify.py` (exact integer arithmetic; zero floats, zero complex, zero `/` or `//` operators).
