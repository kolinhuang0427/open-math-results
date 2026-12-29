# Gate 1 Independent Verification — `bensmail-dmtcs2161-k-strong-orient`

- **Verifier:** `check-1` (`gemini-flash-next`)
- **Date:** `2026-12-25`
- **Verdict:** **PASS** (0 blocking defects; disclose pure-int `divmod` & `%` at G5 + 1 tiny `verify.py` remark)

## 1. Hygiene, Dedup & Primary Source Verification

- **Files present:** `TARGET.md` (56L), `PROOF.md` (292L), `verify.py` (671L), `notes/novelty-scout-4.md` (34L). No `CONTESTED.md`, no `__pycache__/`, `0` `*.pyc`.
- **Metadata & dedup:** `status: candidate`, `owner: scout-4`, `outcome: proved`, top-level `source`, `doi`, `vor_url`, `license` present. Local dedup clean (`0` collisions; correctly distinguished from `k`-vertex-connected orientations, Durand de Gevigney 2020). Zero external telemetry/cooldown leaks in `TARGET.md`/`PROOF.md`.
- **Primary VoR PDF verified:** Downloaded `https://dmtcs.episciences.org/2161/pdf` (`HTTP 200`, `275,630` B, SHA-256 `a0db0223d1a4962a1d66631731a0d34e79b92528d209353036f40fc4185a5331`, 12 pp.). Visually inspected `page_image` + `page_text` for PDF pp. 1–2 and 9–10:
  - **pp. 1–2 (pp. 31–32):** *The complexity of deciding whether a graph admits an orientation with fixed weak diameter*, Julien Bensmail, Romaric Duvignau, Sergey Kirgizov, *DMTCS* vol. **17:3**, 2016, 31–42, `received 18th Sep. 2014, accepted 15th Jan. 2016`, `© 2016 DMTCS, Nancy, France`. Exact definitions of orientation (no symmetric arcs), dipath, directed distance, strong distance, strong diameter, and $k$-strong.
  - **p. 9 (p. 39):** Problem definition of `k-STRONG ORIENTATION` (exact match).
  - **p. 10 (p. 40):** Verbatim Section 3 excerpt matches `TARGET.md:41` word-for-word (*"For the other values of $k \ge 3$, we strongly believe that the NP-completeness of the remaining problems could be proved by slightly modifying the reduction scheme given in the proof of Theorem 5."*).

## 2. Independent Line-by-Line Proof Audit

- **§1–§2 (`NP` membership & preprocessing):** Guess orientation, all-pairs BFS in $O(|V|(|V|+|E|))$. Preprocessing deduplicates hyperedges, drops isolated vertices, handles $\mathcal{E} = \emptyset$ via $K_3$ (directed $3$-cycle has $\operatorname{diam}_s = 2 < 3 \le k$), leaving $m \ge 1$, $n_i \ge 1$, $n \le 3m$, $d_1 = \lfloor k/2 \rfloor \ge 1$, $d_2 = \lceil k/2 \rceil \ge 2$, $d_1 + d_2 = k$. Sound.
- **§3 (Crux graph $G^c_H$, Lemma 1, Lemma 2):**
  - Verified simplicity and $|\mathcal{R}| = 9m$ distinct pairs (Types 1–3, $3m$ each).
  - **Lemma 1:** Verified unique length-$k$ path for Type 1 and Type 2, and exact two length-$k$ paths ($s$-side and $s'$-side) for Type 3, for both even $k$ (single vertices $a_j, a'_j$) and odd $k$ (triangles $a_j b_j c_j$, $a'_j b'_j c'_j$). No pair in $\mathcal{R}$ is adjacent ($k \ge 3$). Sound.
  - **Lemma 2:** Verified ($\Rightarrow$) blue/red consistency per $x_i$ via Types 1–2 and pigeonhole contradiction on the $s'$-side of any monochromatic hyperedge (including odd-$k$ triangle orientations); and ($\Leftarrow$) explicit orientations of $s$-side and $s'$-side for both $(b,b,r)$ and $(r,r,b)$ hyperedges. Sound.
- **§4 (Full construction $G_H$):** Companion paths $Q_{u,v}$ (len $k$), root set $R_0$ ($|R_0| = M$), property **(P)** ($|\bigcup V_{\mathrm{int}}(Q_{u,v})| = 9m(k-1) \ge 18$, none belonging to $\mathcal{R}$), individual gadgets $G_w$, and Cases 1 ($k = 2x \ge 4$ even), 2 ($k = 2x+1 \ge 5$ odd), 3 ($k = 3, x = 1$ with $T_K$, $K = 2t+1$, $\binom{2t+1}{t+1} \ge M$, distinct $(t+1)$-subsets $A(w)$). Verified polynomial size including $\binom{2t+1}{t+1} \ge 2^t$ ($t \ge 2$) so $K = O(\log M)$. Sound.
- **§5 (Soundness — Lemma 3, Corollary 4):** Verified edge-disjoint decomposition $P_{w_1 \to a}, P_{a \to b}, P_{b \to w_2}$ in $G_{\mathrm{gad}}$ yields $\operatorname{len}(P) \ge k$, and $\operatorname{len}(P) \ge k + 1$ for $\{w_1, w_2\} \in \mathcal{R}$ in all 3 cases (in Case 3, $Z^s, Z^p, z, z_2$ lie outside $G_w$, so passing through them takes $\operatorname{len}(P_{a \to b}) \ge 2$). Corollary 4 rules out external short paths for $\{u, v\} \in \mathcal{R}$; since $Q_{u,v}$ ($k \ge 3$) cannot be oriented both ways, at least one direction lies in $\overrightarrow{G^c_H}$, giving a good orientation and hence a proper $2$-coloring of $H$. Sound.
- **§6 (Completeness — all 3 cases):** Verified internal reachability bounds in $G_w$ (incl. $p_w^x \leadsto b$ in $\le x - 1$ steps for $x \ge 2$), every ordered vertex-class pair in Case 1 (even $k \ge 4$), Case 2 (odd $k \ge 5$), and Case 3 ($k = 3$, checking (F1)–(F3) and all $47$ ordered pairs across $R_0, \{s_w^1\}, \{p_w^1\}, \{z\}, \{z_2\}, Z^s, Z^p$). All distances are $\le k$. Sound.

## 3. Remarks on `verify.py` (Non-Blocking; Disclose at G5)

1. **External strict AST audit:** `EXT_AST_HITS: [('Import', 33, ['ast']), ('Import', 34, ['sys']), ('Name', 92, 'divmod'), ('Name', 181, 'divmod'), ('Name', 322, 'divmod'), ('BinOp', 634, 'Mod'), ('BinOp', 445, 'Mod'), ('BinOp', 549, 'Mod')]` (pure-integer `divmod` at L92, 181, 322 **and** pure-integer `%` at L445, 549, 634 for cyclic tournament arithmetic `(h + step) % kt`). Zero floats, zero `Div`/`FloorDiv`/`Pow`.
2. **Minor remark:** `verify.py:626` mutation `M4` tests the `k = 3` code-size-`t` failure directly (rather than passing `k3_bad_code_size=True` to `attach_gadget_layer`). Sound check.

## 4. Independent Clean-Room Check & `verify.py` Execution

- **Clean-room script (written blind before reading `verify.py`):** `scratch/check_bensmail16.py`, run with `.venv/bin/python -B -W error -u`:
  ```
  FULL_K_STRONG_OK k=3 m=1 N=128 M=36 diam=3
  FULL_K_STRONG_OK k=4 m=1 N=1466 M=50 diam=4
  FULL_K_STRONG_OK k=5 m=1 N=332 M=66 diam=5
  FULL_K_STRONG_OK k=3 m=2 N=224 M=68 diam=3
  FULL_K_STRONG_OK k=6 m=1 N=3711 M=80 diam=6
  CLEAN_ROOM_BENSMAIL16_OK
  ```
- **Finder's `verify.py` (671L, read in full), executed with `.venv/bin/python -B -W error -u targets/bensmail-dmtcs2161-k-strong-orient/verify.py`:** exit `0`:
  ```
  CRUX_LEMMAS_OK path_checks=90 k5_colorings=32 mono_tri_checked=72
  K3_CODE_FACTS_OK f_checks=763 binom_t=2..12
  E2E_OK k=3 m=1 roots=36 verts=128 reps=9
  E2E_OK k=3 m=2 roots=70 verts=230 reps=18
  E2E_OK k=4 m=1 roots=50 verts=1466 reps=9
  E2E_OK k=5 m=1 roots=66 verts=332 reps=9
  E2E_OK k=5 m=2 roots=129 verts=647 reps=18
  SYNTH_GADGET_OK k=6 roots=34 verts=796
  SYNTH_GADGET_OK k=7 roots=40 verts=282
  SYNTH_GADGET_OK k=8 roots=46 verts=1446
  MUTATION_TESTS_OK caught=6/6
  ALL_CHECKS_PASSED ast_nodes=5982
  ```
- **Hygiene after run:** `0` `__pycache__` / `*.pyc` in `targets/bensmail-dmtcs2161-k-strong-orient/`.

## 5. Gate 2 Routing Note

- `notes/novelty-scout-4.md` cleared `OCv2=4`, `CR=3`, `HAL`, `arXiv`, `IIS`, `web` (skipped `OA`/`S2` due to `429`). Please also run `MD`/`Palomar`/`LTS`/`Hexagon`/`GitHub`/`ZN`/`FIG`, retry `S2` if unblocked, and check the 2025 citers (`10.1007/s44425-025-00020-9`, `10.1016/j.dam.2025.02.039`, `10.1016/j.procs.2025.10.321`) + Eggemann–Noble / Fomin–Matamala–Rapaport / `arXiv:2203.04253v1` (no `OpenAlex` during cooldown).
