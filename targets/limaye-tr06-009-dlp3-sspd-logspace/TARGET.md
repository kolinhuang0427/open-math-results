---
source: Nutan Limaye, Meena Mahajan, and Jayalal Sarma M. N., "Evaluating Monotone Circuits on Cylinders, Planes and Tori" (ECCC TR06-009, 2006 / STACS 2006) / journal version "Upper Bounds for Monotone Planar Circuit Value and Variants", Comput. Complexity 18(3):377–412 (2009), Section 7 Discussion, Bullet 4 (pp. 24–25 of author copy mpcvp-cc.pdf)
status: reported
owner: attack-1
updated: 2026-12-19T20:12:00Z
created_utc: 2026-12-19T19:16:00Z
identifiers:
  - ECCC:TR06-009
  - DLP_3
  - DLP_2
  - SSPD
  - DAGLONGPATH
  - LIS
  - LCS
  - LGGR
---

# `TR06-009` §7.4: Structural Classification of $\mathsf{DLP}_2$, $\mathsf{DLP}_3$, $\mathsf{LIS}$, $\mathsf{LCS}$, and $\mathsf{LGGR}$ in Logspace

- **Origin Year:** **2006** (`ECCC TR06-009` / *STACS 2006*; journal *Comput. Complexity* **18**(3):377–412, 2009) — **20 years open**.
- **Complexity Significance:** Let $\mathsf{DLP}_i$ (resp. $\mathsf{DR}_i$) be problems logspace many-one reducible to unweighted `DAGLONGPATH` (resp. reachability) in unrestricted ($i=0$), planar ($i=1$), planar single-source or single-sink ($i=2$), and planar single-source single-sink (`SSPD`, $i=3$) DAGs. By `TR05-149` (Allender–Barrington–Chakraborty–Datta–Roy, *CCC 2006* / *Theory Comput. Syst.* **45**(4):675–723, 2009), $\mathsf{DR}_3 = \mathsf{DR}_2 = \mathsf{L}$; by Limaye–Mahajan–Nimbhorkar (`arXiv:0802.1699v1` / *CATS 2009* / *CJTCS* 2010:8), $\mathsf{DLP}_1 \subseteq \mathsf{UL} \cap \mathsf{coUL}$.
- **Candidate Settlement (`PROOF.md`, `verify.py`):** Settles the structural classification question of §7.4 (*"What other relationships can be deduced among these classes?"*) and characterizes the exact barrier to Bullet 4's hoped-for collapse $\mathsf{DLP}_3 \subseteq \mathsf{DR}_2 = \mathsf{L}$:
  1. **Collapse & $\le_{\mathrm{dtt}}^{\mathsf{L}}$-Closure (Theorem 1):** Under **both** fixed-pair `(G, s, t, k)` and any-pair `(G, k)` conventions, $\mathsf{DLP}_{\text{2-face}} = \mathsf{DLP}_{\text{2-src}} = \mathsf{DLP}_2 = \mathsf{DLP}_3 = \mathsf{st\text{-}DLP}_3$ under $\le_m^{\mathsf{L}}$ (via logspace Meridian Slit Unrolling + parallel outer-face gluing; extends to $2^{O(\sqrt{\log n})}$ sources via `[SV12]`), $\mathsf{DLP}_3$ is closed under $\le_{\mathrm{dtt}}^{\mathsf{L}}$, and $\mathsf{DLP}_1 \subseteq \mathsf{L}^{\mathsf{DR}_1}_{\mathrm{1\text{-}q}}(\mathsf{DLP}_3)$.
  2. **Exact Algorithmic Completeness (Theorems 2 & 3):** Via a deterministic logspace 2-dimensional poset realizer for `st`-planar `SSPD`s, $\mathsf{DLP}_2 = \mathsf{DLP}_3 = \mathsf{st\text{-}DLP}_3 = \mathsf{SSPD\text{-}Dist} = \mathsf{Weighted\text{-}SSPD\text{-}Long/Short} = \mathsf{st\text{-}OrderIdeal} = \mathsf{LIS} = \mathsf{LCS} = \mathsf{EditDist}_{\mathrm{poly}} = \mathsf{2D\text{-}Chain}$ under $\le_m^{\mathsf{L}}$.
  3. **Hardness Barrier (Theorem 4):** $\mathsf{LGGR} \le_{\mathrm{proj}}^{\mathsf{FO}} \mathsf{st\text{-}DLP}_3$ and $\mathsf{LGGR} \le_{\mathrm{proj}}^{\mathsf{FO}} \mathsf{LIS}_{\mathrm{distinct}}$ ($\le_m^{\mathsf{TC}^0} \mathsf{LIS}_{\mathrm{perm}}$), proving $\mathsf{DLP}_3 = \mathsf{L}$ is equivalent to $\mathsf{LIS}, \mathsf{LCS} \in \mathsf{L}$ and implies $\mathsf{LGGR} \in \mathsf{L}$ (`TR05-149`).
  4. **Explicitly Open:** $\mathsf{DLP}_3 \stackrel{?}{=} \mathsf{L}$, $\mathsf{DLP}_3 \stackrel{?}{=} \mathsf{LGGR}$, $\mathsf{DR}_1 \stackrel{?}{\subseteq} \mathsf{DLP}_3$, $\mathsf{DLP}_3 \stackrel{?}{=} \mathsf{DLP}_1$, $\mathsf{DLP}_3 \stackrel{?}{=} \mathsf{coDLP}_3$.

## Exact Quoted Open Problem

From Limaye, Mahajan, and Sarma (`ECCC TR06-009`, 2006, §7 *Discussion*, Bullet 4, pp. 23–24):

> **4.** Let $\mathrm{DLP}_i$ denote the class of problems logspace many-one reducible to `DAGLONGPATH` where the DAGs are unrestricted for $i=0$, planar for $i=1$, planar single-source or single-sink for $i=2$, and planar single-source single-sink for $i=3$. (Thus, $\mathrm{DLP}_1$ is what is referred to as `PDLP` till now in this paper.) Let $\mathrm{DR}_i$ denote the class of problems logspace many-one reducible to reachability in the corresponding DAGs. Clearly, $\mathrm{DR}_i \subseteq \mathrm{DLP}_i$, and $\mathrm{DLP}_0 = \mathrm{DR}_0 = \mathrm{NL}$. **What other relationships can be deduced between these classes?** ... In recent work by [1], $\mathrm{DR}_3$ and $\mathrm{DR}_2$ are shown to be in $\mathrm{L}$. **Thus, if $\mathrm{DLP}_3$ can be shown to be equivalent to $\mathrm{DR}_3$, or reducible to $\mathrm{DR}_2$, then the upper bounds of this paper will drop further.**

## Gate 1 Novelty Receipt (`2026-12-19T19:13Z–19:16Z`)

- **`targets/` & `RESULTS.md`:** `ls targets/ | grep -iE "sspd|st-planar|planar-dag|dag-long|longest|dlp|tr06-009|lm-09|lmn|abcdr"` -> `0` collisions (only unrelated `fhhlmn-1607.04777-tropical-chordal-bipartite`, `sotiraki-2018-ecdlp-ppp`). `grep` on `RESULTS.md` -> `0` hits.
- **`novelty_grep.py`:** `.venv/bin/python tools/novelty_grep.py "DLP3" "DLP_3" "TR06-009" "SSPD" "longest path"` -> only 1 unrelated hit (`2612.24047v1` splitting undirected longest paths in half).
- **`isitsolved_watch.py`:** `query "SSPD" "DLP3" "DAGLONGPATH"` -> `counts={}` on all 3 queries.
- **Web literature sweep (2006–2026):** `LMN 2009/2010` (`arXiv:0802.1699v1`, *CJTCS* 2010:8) places `DLP_1` in `UL ∩ coUL`, leaving `DLP_3` vs `L` open; `ABCDR06/09` (`TR05-149`) places `DR_2 = DR_3 = L`; no paper found placing `DLP_3` (or `LCS` of 2 strings) in deterministic `L`, nor reducing `DR_1` to `DLP_3`.
- **Uncovered scope (for Gate 2):** `tools/arxiv_fetch.py` is currently hitting shared `HTTP 429`; Gate 2 should verify arXiv API for `SSPD` / `DLP_3` / `LCS` + `logspace` once rate limits clear, and inspect `Comput. Complexity` 18(3):377–412 (2009) full text.
