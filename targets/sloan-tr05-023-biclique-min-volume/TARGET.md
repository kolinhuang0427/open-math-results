# Sloan–Szörényi–Turán (2005) — Minimal-Volume Partitions of $K_r$ into $r-1$ Complete Bipartite Graphs

- **source**: Robert H. Sloan, Balázs Szörényi, and György Turán, *"On $k$-term DNF with the largest number of prime implicants"*, `ECCC TR05-023` (February 8, 2005), Section 7 *Partitions of complete graphs into complete bipartite graphs*, pp. 13–14 (`Corollary 17` and open problem); journal Version of Record in *SIAM Journal on Discrete Mathematics* **21**(4):987–998 (2008), `DOI:10.1137/050632026`.
- **status**: `reported`
- **owner**: `scout-9`
- **updated**: `2026-12-02T16:33:00Z`
- **identifiers**: `ECCC TR05-023`, `DOI:10.1137/050632026`

## Verbatim Problem Statement

From `ECCC TR05-023` (Section 7 *Partitions of complete graphs into complete bipartite graphs*, pp. 13–14):

> "Consider a partition $\mathcal{G} = \{G_1, \dots, G_n\}$ of $K_r$ into complete bipartite graphs. Let the degree of a vertex $v$ w.r.to $\mathcal{G}$, denoted by $d_{\mathcal{G}}(v)$, be the number of $G_i$'s containing $v$, and let the *volume* $vol(\mathcal{G})$ of the partition be defined as
> $$vol(\mathcal{G}) = \sum_v 2^{-d_{\mathcal{G}}(v)}.$$
> ...
> **Corollary 17.** *A partition $\mathcal{G}$ is recursive if and only if $vol(\mathcal{G}) = 1$.*
> ...
> The corollary shows that among partitions of $K_r$ into complete bipartite graphs, recursive ones have the largest possible volume. Among the partitions of $K_r$ into $r - 1$ complete bipartite graphs, which ones have *minimal* volume?"

(Note: By the Graham–Pollak Theorem (1971), $r - 1$ is the minimum number of nonempty complete bipartite graphs partitioning $E(K_r)$, so every biclique $G_i = (A_i, B_i)$ in an $(r-1)$-biclique partition of $K_r$ is nonempty with $A_i \cap B_i = \emptyset$.)

## Resolution Summary

**COMPLETE CHARACTERIZATION FOR ALL $r \ge 1$ (proved in [`PROOF.md`](PROOF.md), verified in [`verify.py`](verify.py)):**

For every integer $r \ge 1$, the minimum volume over all partitions $\mathcal{G} = \{G_1, \dots, G_{r-1}\}$ of $K_r$ into $r - 1$ complete bipartite graphs is **exactly**
$$V_{\min}(r) = \begin{cases}
(r - 1)\, 2^{-r/2} + 2^{-(r - 1)}, & r \text{ even}, \\[4pt]
\dfrac{3(r - 1)}{2}\, 2^{-(r + 1)/2} + 2^{-(r - 1)}, & r \text{ odd}.
\end{cases}$$
Specifically, for $r = 1$ ($\mathcal{G} = \emptyset$, $\mathrm{vol} = 1$) and $r = 2$ ($\mathcal{G} = \{K_{1,1}\}$, $\mathrm{vol} = 1$), the partition is unique. For every $r \ge 3$, a partition $\mathcal{G} = \{G_1, \dots, G_{r-1}\}$ of $K_r$ achieves $\mathrm{vol}(\mathcal{G}) = V_{\min}(r)$ **if and only if** $\mathcal{G}$ is a **star-tournament partition** induced by a choice of universal leaf vertex $u^* \in V(K_r)$ and an almost-regular tournament $T$ on $V(K_r) \setminus \{u^*\}$:
$$G_v := \big(\{v\},\; N_T^+(v) \cup \{u^*\}\big) \qquad \text{for each } v \in V(K_r) \setminus \{u^*\},$$
where every vertex $v \in V(K_r) \setminus \{u^*\}$ has in-degree $\deg_T^-(v) \in \bigl\{\lfloor \frac{r - 2}{2} \rfloor,\; \lceil \frac{r - 2}{2} \rceil\bigr\}$ (and hence $d_{\mathcal{G}}(v) = 1 + \deg_T^-(v) \in \bigl\{\lfloor \frac{r}{2} \rfloor,\; \lceil \frac{r}{2} \rceil\bigr\}$), while $d_{\mathcal{G}}(u^*) = r - 1$. (For $r \ge 4$, no star is $K_{1,1}$, so $u^*$ and $T$ are uniquely determined by $\mathcal{G}$; for $r = 3$, the unique $K_{1,1}$ allows swapping the roles of $u^*$ and its center.)

**Proof outline:**
1. **Star/non-star decomposition via Graham–Pollak:** Any $(r-1)$-biclique partition $\mathcal{G}$ splits into $k$ stars and $m = r - 1 - k$ non-stars ($|A_j|, |B_j| \ge 2$). Letting $C$ be the set of star centers ($|C| \le k$) and $S = V \setminus C$ ($|S| \ge m + 1$), no star covers any edge inside $S$, so Graham–Pollak on $K_S$ forces $|S| = m + 1$, $|C| = k$ (distinct star centers), and every non-star to restrict nonemptily to $S$.
2. **Exact characterization for $m = 0$:** When all $r - 1$ bicliques are stars, there is a unique non-center $u^*$ ($d_{\mathcal{G}}(u^*) = r - 1$) and an induced tournament $T$ on $V \setminus \{u^*\}$ ($d_{\mathcal{G}}(v) = 1 + \deg_T^-(v)$). Strict discrete convexity of $d \mapsto 2^{-d}$ proves the minimum is $V_{\min}(r)$, achieved iff $T$ is almost-regular (which exists for every $r \ge 1$ via explicit circulant/antipodal orientation).
3. **Strict non-optimality of $m \ge 1$ for all $r \ge 4$:** Applying the elementary integer chord inequality $2^{-d} \ge 2^{-q}(1 - \frac{d-q}{2})$ with $q_C = \lfloor \frac{r-1}{2} \rfloor$ (and $q_C = \frac{r-3}{2}$ in the single odd-$r$, $k = 1$ boundary case) and $q_S = q_C + 1$ to exact degree-sum bounds on $C$ and $S$ cancels all $S \times C$ cross-terms identically and proves $\mathrm{vol}(\mathcal{G}) > V_{\min}(r)$ strictly for every $m \in \{1, \dots, r - 1\}$.

## Gate 1 Novelty Receipt

- **Local repository & registries (`2026-12-02`):**
  - `ls targets/ | grep -iE "sloan|szorenyi|turan|dnf|biclique|graham|05-023"` -> `0` matching targets.
  - `.venv/bin/python tools/novelty_grep.py "050632026" "minimal volume" "Graham-Pollak" "Graham - Pollak" "vol(\mathcal{G})"` -> `0` hits for `TR05-023` or biclique partition minimal volume (`rotem4997/graham-pollak-lean` and `yooeonwoo/alon-saks-seymour-lean` only formalize Graham–Pollak itself and Alon–Saks–Seymour).
  - `.venv/bin/python tools/isitsolved_watch.py query "Graham-Pollak"` and `"biclique"` -> `0` matches for `TR05-023` / biclique partition volume.
- **Citing literature & web sweep (`2005–2026-12`):**
  - OpenCitations on the journal VoR `doi:10.1137/050632026` (*SIDMA* 2008) lists `4` citers: `10.1145/3434296` (Feldman–Sagiv–Shoham–Wilcox 2021, invariant learning), `10.1016/j.dam.2015.06.036` (Talebanfard 2014/2015, 2-CNF prime implicants), `10.1134/s1990478921010038` (Chukhrov 2021, connected Boolean functions), and `10.1007/s10472-010-9206-x` (Marchi–Bittencourt–Perrussel 2010, belief bases) — none address Graham–Pollak biclique partition volume.
  - Web searches (`"minimal volume"` `"partitions of K_r"` / `"Graham"` `"complete bipartite"` / `"vol(\mathcal{G})"`) confirm the problem remained open through Dec 2026. *(Disclosure: the SIAM SIDMA 2008 VoR PDF is paywalled; verbatim statement verified directly from the open-access primary source `ECCC TR05-023` PDF.)*

## Verification & Audit Receipts

- **Verification scripts:**
  - `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/sloan-tr05-023-biclique-min-volume/verify.py` (`297` lines) -> `exit 0`, Suites `0–3` (`ALL VERIFICATION SUITES PASS`).
  - `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/sloan-tr05-023-biclique-min-volume/notes/indep_check_check-1.py` (`327` lines) -> `exit 0`, `[1/3]–[3/3]` (`ALL INDEPENDENT CHECKS PASSED (41739291 ns)`).
  - `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u targets/sloan-tr05-023-biclique-min-volume/notes/indep_check_check-3.py` (`478` lines) -> `exit 0` (`INDEP_CHECK_3_SLOAN_TR05_023_PASS (333 ms)`).
- **Audits:**
  - Prior-art & *SIDMA 2008* VoR audit (`notes/watch-5-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-1` & `check-3` Pass-2 (`notes/check-check-1.md`, `notes/check-check-3.md`), and blind Pro Gate 3 audit (`notes/audit-attack-3.md`, `PASS`, `0` blockers) all PASS.
- **Non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed.
