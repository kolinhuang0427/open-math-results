# `check-1` Report — `targets/kratsch-1202.5749-dag-multicut-kernel/`

- **Verdict:** **PASS** (1 tiny non-blocking comment nit: `verify.py` L901 says `(18 Cases)` vs actual `19` cases; external textbook theorem number `FLSZ 2019, Thm 19.7` not checked on disk).
- **Date:** `2026-12-21`
- **Primary sources checked:**
  - `tools/.arxiv_cache/eprint/1202.5749/conclusions.tex` (L8–11), `intro.tex` (L29–31, L49), `multicut-in-dags.tex` (L114), `multicut-in-dags.bbl` (`no-colours-ids` = `arXiv:1111.0570`).
  - `tools/.arxiv_cache/abs/1202.5749.html`: `v1`, `2012-02-26`, `Comments:` empty.
  - Conceptual attribution tarballs `tools/.arxiv_cache/eprint/2612.13108.src` (Tomohiro Koana & Soh Kumabe) and `2612.15451.src` (Madhumita Kundu, Daniel Lokshtanov, Fahad Panolan, M. S. Ramanujan, Saket Saurabh, Meirav Zehavi) — headers/authors verified exact.

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

1. **Verbatim quote match:** `conclusions.tex` L8–11 matches `TARGET.md` L19 and `PROOF.md` L7 verbatim. Problem definitions of `Multicut in DAGs` (`p+r`) and `Skew Multicut` (`p+d`, `T_skew`) match `intro.tex` L29–31 & L49 verbatim.
2. **Strict `CHARTER.md` L15 compliance:** **PASS.** Theorem 1 + Corollaries 1–2 give a complete negative settlement (no polynomial compression/kernel unless $\mathsf{NP} \subseteq \mathsf{coNP}/\mathsf{poly}$, AND $\mathsf{WK}[1]$-hardness / no polynomial Turing kernel unless $\mathsf{WK}[1]$ collapses) for both `Multicut in DAGs(p+r)` and `Skew Multicut(p+d)` (and `p+|T_skew|`), in both vertex- and simple-DAG arc-deletion variants, even with pairwise vertex-disjoint terminals, source in-degree $0$, sink out-degree $0$, zero terminal-to-terminal arcs, and an explicit $p$-path packing.

## 2. Manual Line-by-Line Proof Audit (`PROOF.md`)

- **§2 Preliminaries & Corollary 1:** PPT composition with `Set Cover(|U|)` (`Fact 1`: no poly compression unless $\mathsf{NP}\subseteq\mathsf{coNP}/\mathsf{poly}$; `Fact 2`: $\mathsf{WK}[1]$-complete) yields both lower bounds for `p+r`, `p+d <= 11n^2+2n+1`, and `p+|T_skew| = O(n^4)`. Airtight.
- **§3.1 Selector $H_h$ & Lemma 1:** Checked exact counts (`7*2^h + 13h - 6` vertices, `14*2^h + 12h - 14` arcs), simple DAG (no parallel arcs), explicit topological order $\prec_{H_h}$, terminal hygiene, $4h$-path packing disjoint from $V(T)$. Observation 1 (`a_i, u_i^0, u_i^1` cannot all lie in a size-$4h$ diagonal cut) verified including endpoints $i=1$ and $i=M$; leaf reachability follows immediately from $X \cap V(T) = \emptyset$. For $X_w$, unique surviving root-to-leaf path (4a) and exact per-depth surviving sink sets inside $R_d^{\mathrm{DAG}} \setminus X_w$ (4b: `0/1 -> {}`, `a'/a -> {t_{d,1-b}}`, `z -> {t'_{d,z}}` if `b=0` else `{}`) checked line by line. Airtight.
- **§3.2–3.3 `Set Cover` Reduction & Sandwich Equivalence:** All 3 boundary cases (`U=empty`, `ell=0 or F=empty`, `ell>n`) satisfy $p=0 \le 5n^2, d=1 \le 6n^2+2n+1$. Main case (`1 <= ell <= n, F != empty`, incl. `F={empty}` / `h=0`) deduplicates and pads to $2^h \le 2|\mathcal{F}|$; parameter bounds, vertex/arc counts, global topological order, terminal hygiene, and $p$-path packing all verified exact.
  - `(2) => (3)`: immediate ($\mathcal{T}_{\mathrm{diag}} \subseteq \mathcal{T}_{\mathrm{skew}}$).
  - `(1) => (2)`: `q_{e,t} -> \bar{q}_{e,t}` decoupling isolates surviving `q_{e,t}` to `t_t^{cov}` (Block 1); Block 1 reaches 0 sinks; Block 2 reaches $\le \{t_t^{cov}\}$ (Block 1); Block 3 hits $\bar{q}_{e,t^*(e)}$ and reaches only Block 2; Block 4 (depths decreasing $h-1 \to 0$) exiting $R_{t,d'}^{\mathrm{DAG}}$ enters depth $d'' > d'$ (earlier Block 4($d''$)) or $q_{e,t} \notin Z$ (Block 1), and internally satisfies `4a -> {}`, `4b -> 4a`, `4c -> 4b`. Airtight.
  - `(3) => (1)`: $p$-path packing forces $|Z \cap V(H_t)| = 4h$, $|Z \cap \{q_{e,t}, \bar{q}_{e,t}\}| = 1$, $Z \cap V(T_t) = \emptyset$. Lemma 1(3) yields a surviving leaf $w_{i_t}^t$ per $t$; separating $(s_e^{\mathrm{cl}}, t_e^{\mathrm{cl}})$ forces some $\bar{q}_{e,t} \in Z$, hence $q_{e,t} \notin Z$, hence $e \in S_{i_t}$ (else $(s_t^{\mathrm{cov}}, t_t^{\mathrm{cov}})$ survives). Airtight.
- **§4 Corollary 2 (Simple-DAG Arc-Deletion):** Vertex splitting `(v^-, v^+)` with $p+1$ fresh `m_j^{xy}` length-2 paths per arc preserves simplicity, topological order, hygiene, and lifted $p$-path packing; forward/backward projections work cleanly for arbitrary arc cuts of size $\le p$. Airtight.

## 3. Independent Clean-Room Verification (before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_kratsch.py` (exact ints only, zero floats, zero `/`).
- Run: `.venv/bin/python -B -W error -u .../clean_check_kratsch.py` -> **exit `0`**, `CLEAN-ROOM KRATSCH-1202.5749 CHECK: PASS`:
  - `CHECK 1`: $H_h$ ($h=0..4$) exact $|V|, |A|$, simple DAG, topo order, hygiene, $4h$-path packing, every leaf cut $X_w$ passes Skew + unique-leaf + exact per-depth sink sets; $H_1$ brute-force `562` subsets (`0` cuts $<4$, `12` size-4 diag cuts all pass Obs 1 + leaf + Skew); $H_2$ `768/1536` valid path-hitting tuples all pass Obs 1 + leaf + Skew.
  - `CHECK 2`: `13/13` Set Cover instances (boundary, `F={empty}`, `h=0`, dupes, `n=3, ell=2`) pass topo, hygiene, packing, explicit Skew cut, and independent exact B&B solver (`OPT=p` on YES, `False` on NO for both `diag` and `skew`).
  - `CHECK 3`: `4/4` Corollary 2 simple-DAG arc-deletion instances pass topo, hygiene, lifted Skew cut, and independent exact arc-multicut solver.

## 4. Author `verify.py` Audit & Execution (after clean-room PASS)

- Full read of `targets/kratsch-1202.5749-dag-multicut-kernel/verify.py` (1,149 lines): clean, faithful, non-tautological; exact 0-1 BFS + disjoint-packing freezing + mutually-exclusive path branching in `has_vertex_multicut_exact` & `has_arc_multicut_exact` verified sound and complete. (Tiny comment nit at L901: `18 Cases` vs actual `19`.)
- External AST check: `floats: [] divs: [] imports: ['from collections import deque', 'from itertools import combinations, product', 'import time']`.
- Run: `.venv/bin/python -B -W error -u targets/kratsch-1202.5749-dag-multicut-kernel/verify.py` -> **exit `0`**:
  - `[Suite 1]` `h=0..4` + `562` subsets (`12/12`) + `1536` tuples (`768/768`) OK
  - `[Suite 2]` `19/19` instances (`11 YES, 8 NO`) OK
  - `[Suite 3]` `n=4..6, h=3..4, ell=3..4` up to `|V|=748, p=88, d=114, skew_pairs=6555` OK
  - `[Suite 4]` `7/7` simple-DAG arc-deletion YES/NO instances OK
  - `ALL 4 SUITES PASSED (2278 ms)` / `PASS`
