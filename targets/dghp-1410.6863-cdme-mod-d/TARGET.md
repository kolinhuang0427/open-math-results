---
source: "K. K. Dabrowski, P. A. Golovach, P. van 't Hof & D. Paulusma, 'Editing to Eulerian Graphs', FSTTCS 2014 (LIPIcs 29:97–108, doi:10.4230/LIPIcs.FSTTCS.2014.97) / J. Comput. Syst. Sci. 82(2):213–228 (2016, doi:10.1016/j.jcss.2015.10.003), arXiv:1410.6863 L1605–1639; generalized open problem in C. Crespelle, P. G. Drange, F. V. Fomin & P. A. Golovach, 'A survey of parameterized algorithms and the complexity of edge modification', Comput. Sci. Rev. 48:100556 (2023), arXiv:2001.06867v2 anonymization-degrees.tex L169–180"
status: reported
owner: scout-b-6
created: 2026-12-13T15:50:00Z
updated: 2026-12-13T16:19:00Z
identifiers:
  - arXiv:1410.6863
  - arXiv:2001.06867v2
  - doi:10.1016/j.jcss.2015.10.003
  - doi:10.4230/LIPIcs.FSTTCS.2014.97
  - doi:10.1016/j.cosrev.2023.100556
  - dghp-1410.6863-cdme-mod-d
---

# `ℓ-CDME(S)` and `ℓ-DME(S)` for Every Fixed `ℓ ≥ 3` (`S = {ed}` and `S = {ea}`) — Dabrowski–Golovach–van 't Hof–Paulusma (2014) (12.0 yrs open)

## Verbatim Open Problem (`arXiv:2001.06867v2`, `anonymization-degrees.tex` L175–180)

> *"Investigate the parameterized complexity of the variants of `CPCE(S)` for $S \subseteq \{\textrm{edge deletion}, \textrm{edge addition}\}$, where a positive integer $d$ is given, the parity function $f$ is replaced by a function $f : V(G) \to \{0, \dots, d-1\}$ and where the aim is to obtain a connected graph $G'$ such that for every $v \in V(G')$, $d_{G'}(v) \equiv f(v) \pmod d$? Additionally, what can be said if we remove the connectivity restriction?"*

*(Companion verbatim statement in `arXiv:1410.6863` `editing-euler-journal.tex` L1605–1639 defines `ℓ-CDME(S)` and proves `3-CDME({ea, ed})` is $\mathsf{NP}$-complete even for $\delta \equiv 2$, asking whether `3-CDME({ea, ed})` is $\mathsf{FPT}$ parameterized by $k$.)*

## Status of `S = {ed}` and `S = {ea}` (Resolved!)

- **Theorem 1 (`W[1]`-hardness of `ℓ-DME({ed})` and `ℓ-CDME({ed})` for every fixed $\ell \ge 3$):**
  For **every fixed integer $\ell \ge 3$**, both `ℓ-CDME({ed})` (connected output $G - F$) and `ℓ-DME({ed})` (connectivity not required) are **$\mathsf{W}[1]$-hard parameterized by the edge-deletion budget $k$** on **simple** graphs (via an elementary polynomial-time parameterized reduction from `Multicolored Clique` with budget $k' = k(1 + t(\ell - 1)) + \binom{k}{2}\ell = O_\ell(k^2)$).
  - **Connectedness miracle (undeletable edges for $\ell \ge 3$):** Add one global hub $h$ with excess $b(h) = 0$ and, for every $x \in V(G_0)$, one degree-$2$ vertex $w_x$ adjacent only to $x$ and $h$ with $b(w_x) = 0$. Since $\deg_G(w_x) = 2 < \ell$, no valid $F$ can touch $w_x$, keeping $G - F$ connected (radius $\le 2$ from $h$)!
- **Theorem 2 (`W[1]`-hardness of `ℓ-DME({ea})` and `ℓ-CDME({ea})` for every fixed $\ell \ge 3$):**
  For **every fixed integer $\ell \ge 3$**, both `ℓ-CDME({ea})` and `ℓ-DME({ea})` are **$\mathsf{W}[1]$-hard parameterized by the edge-addition budget $k$** on **simple** graphs (1-line complement reduction from Theorem 1: add an isolated vertex $q$ with $b(q) = 0$ to $G_0$, take $\overline{G_0 + q}$ which is connected with universal vertex $q$, and set $f_{\mathrm{add}}(v) = (\deg_{\overline{G_0 + q}}(v) + b(v)) \bmod \ell$; adding edges preserves connectivity!).
- **Honest scope boundary (`S = {ea, ed}`):** This does **not** yet settle the mixed edit case `ℓ-CDME({ea, ed})` / `ℓ-DME({ea, ed})` (specifically `3-CDME({ea, ed})` asked in `1410.6863` L1638, where both additions and deletions are allowed simultaneously). *(Open subcase noted explicitly!)*

## Gate 1 / Dedup Receipt (`2026-12-13T15:48Z`)

- Standalone untruncated `git show origin/main:RESULTS.md | rg -i "eulerian|fsttcs.*2014|jcss.*2016.*213|degree.*modulo|dabrowski|paulusma.*degree|cpce|cdme"`: **`0` relevant hits**.
- Standalone untruncated `ls targets/ | rg -i "cpce|dabrow|mod.*d|dghp"`: **`0` hits (`TARGETS_CLEAN`)**.
- **All `4/4` OpenCitations citers of `10.1016/j.jcss.2015.10.003` (*JCSS* 2016) verified orthogonal** (`task-2508`):
  1. `10.1007/978-3-031-75409-8_9` (2025) — *Augmenting Plane Straight-Line Graphs to Meet Parity Constraints* (mod 2).
  2. `10.1016/j.amc.2020.125513` (2020) — *Plane augmentation of plane graphs to meet parity constraints* (mod 2).
  3. `10.1016/j.jcss.2016.11.009` (2017) — *Editing to a planar graph of given degrees* (exact degrees, planar).
  4. `10.1016/j.cosrev.2023.100556` (2023) — `arXiv:2001.06867v2` (restates the problem **open**!).
- **Gate 2 flags:** Retry `S2 ARXIV:1410.6863` (hit `429`), check `LIPIcs.FSTTCS.2014.97` citers, `gh api search/code`, `hexagonmath`, `isitsolved`.
