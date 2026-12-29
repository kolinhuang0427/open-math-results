# Independent Blind Audit (R1) — `eppstein-jgaa395-d3red-rect-int`

- **Auditor:** `@audit-1` (blind audit; `targets/eppstein-jgaa395-d3red-rect-int/notes/` was NOT inspected)
- **Date:** `2026-12-28` (UTC `2026-12-29`)
- **Verdict:** **PASS** — *written proof, internally audited (with finite-instance sanity check)*
- **Blocking defects:** `0`
- **Non-blocking cosmetic nits:** `1` (`N1` `verify.py:242–245` inline scratch comment)

## Audited Artifacts & Primary Source SHA-256

| File | SHA-256 |
|---|---|
| `targets/eppstein-jgaa395-d3red-rect-int/TARGET.md` | `e3ca8962befeefd67370e3d60a6dd56122946219ba307287dba0259e1be45842` |
| `targets/eppstein-jgaa395-d3red-rect-int/PROOF.md` | `c47299e0ff8996b27d4d71cb64e775e69ba1093d87be394d2d8071bf026009da` |
| `targets/eppstein-jgaa395-d3red-rect-int/verify.py` | `6963932aef36a23af5c8b0571b6726de600ea7451d3d27786574eb07674474cc` |
| Primary VoR PDF (`paper395.pdf`, *JGAA* 20(2):323–346, 2016, 24 pp.) | `aeb337fa8e7bb1142bad312f96aa9216b2d709b52352e505054a37a45b8c5051` |
| Cited Prior Art PDF (`arXiv:1512.02381v2.pdf`, Esperet, 16 pp.) | `0aa52c6061b9c8daa884a4b6cc5e777e0ce643ddb033e2ebf36201bd25a40238` |

## 1. Primary Source, Cited Prior Art, & Statement Fidelity

Verified directly against freshly downloaded VoR `paper395.pdf` (David Eppstein, *"Simple Recognition of Halin Graphs and Their Generalizations"*, *JGAA* **20**(2):323–346, 2016, `doi:10.7155/jgaa.00395`) and `arXiv:1512.02381v2.pdf` (Louis Esperet, *"Box representations of embedded graphs"*, *DCG* **57**(3):590–606, 2017):

- **Verbatim §7 open problem (`paper395.pdf` p. 343 / PDF p. 21):** Matches `TARGET.md` and `PROOF.md` character-for-character.
- **D3 definitions & theorems (`paper395.pdf` §2 p. 326 Definition 1; §3 pp. 329–331 Theorems 2 & 3):**
  - **D3a** (triangle of degree-3 vertices with pairwise distinct outside neighbors) and **D3b** (three degree-3 vertices inducing a path $p - q - r$, hence $pr \notin E(G)$, with common apex $s$) match `PROOF.md` §1 verbatim.
  - **Theorem 2** (every $D3$-reducible graph is $3$-vertex-connected) and **Theorem 3** (every $D3$-reducible graph is planar and every triangle is facial in its unique planar embedding) match `PROOF.md` Cited Theorem A verbatim.
- **Cited Prior Art (`1512.02381v2.pdf` pp. 4–5):** Definition of strict $2$-box representation, Thomassen (1986) Theorem 2, and Esperet Corollary 3 (*"Let $G$ be a plane graph such that all the triangles of $G$ are facial. If $G$ is not a triangulation, then $G$ has a strict $2$-box representation."*) match `TARGET.md` and `PROOF.md` verbatim. Attribution separating prior art (Eppstein Thm 2 & 3, Thomassen Thm 2, Esperet Corollary 3, and expository §3 reproof) from the new Lemma 1 + Theorem 1 combination is completely transparent and accurate.

## 2. Line-by-Line Proof Audit (`PROOF.md`)

1. **Lemma 1 (Non-triangulation and induced long face):**
   - For any $D3$-reducible $G \not\cong K_4$, the first reduction $G \to H$ produces a smaller $D3$-reducible ($3$-connected, planar, every $3$-cycle facial) graph $H$.
   - *D3a:* expanding degree-$3$ vertex $t$ into triangle $pqr$ adds one vertex to each of the three distinct simple-cycle faces of $H$ incident to $t$, yielding three faces of length $\ge 4$ in $G$.
   - *D3b:* $pr \notin E(G)$ so $H$ is simple, $(s, p, r)$ bounds a triangular face of $H$, and because $H$ is $3$-connected (bridgeless), edge $pr$ also lies on a distinct simple-cycle face $f_2$ of length $d_2 \ge 3$, which becomes a face of length $d_2 + 1 \ge 4$ upon replacing $pr$ with $p - q - r$.
   - *Self-contained confirmation of Cited Theorem A:* Checked all $2$-cut cases for D3a and D3b (including the subtle $S = \{q, s\}$ case where $pr$ cannot be a bridge of $H - \{s\}$ because $\{s, p\}$ would separate $p$'s third neighbor $u \notin \{s, r\}$ from $r$ in $H$) and all $3$-cycle cases.
   - *Induced cycle:* In a $3$-connected plane graph, a chord $u_i u_j$ of a face $F$ of length $d \ge 4$ would form with an interior arc of $F$ a Jordan curve separating $F \setminus \{u_i, u_j\}$ at $\{u_i, u_j\}$, contradicting $3$-connectivity. Sound.
2. **Theorem 1 (Answer to Eppstein §7):**
   - $G \cong K_4$: four coinciding unit squares $[0,1]^2$ (or $(0,1)^2$) yield $\mathrm{box}(K_4) = 1 \le 2$ (and parenthetical explaining why $K_4$ admits no *strict* $2$-box representation via Thomassen 1986 Thm 2 is accurate).
   - $G \not\cong K_4$: Lemma 1 + Esperet Corollary 3 immediately give a strict $2$-box representation, so $\mathrm{box}(G) \le 2$; the induced cycle of length $d \ge 4$ proves $G$ is neither complete nor chordal (hence not an interval graph), so $\mathrm{box}(G) = 2$.
   - Open positive-area-overlapping representation: $\delta := \min_{uv \notin E(G)} \mathrm{dist}_\infty(R_u, R_v) > 0$ exists since $G$ is finite and non-complete; expanding each closed rectangle by $\delta/3$ on all four sides keeps non-adjacent pairs at $L_\infty$-distance $\ge \delta/3 > 0$ (disjoint) and turns every positive-length segment contact into an open overlap of positive area. Sound.
3. **Section 3 (Optional Self-Contained Reproof of Esperet Corollary 3 for Simple $2$-Connected Plane Graphs):**
   - Checked all Euler/face counts for interior faces ($\Delta V = k+1, \Delta E = 4k, \Delta F = 3k-1$) and outer faces ($d = 4$: $\Delta V = 4, \Delta E = 12, \Delta F = 8$; $d \ge 5$, including $d = 5$ edge case: $\Delta V = d+4, \Delta E = 4d+8, \Delta F = 3d+4$).
   - Checked all 4 triangle-localization bullets in Step 3 ($z_f \in C$; $O \in C \cap \{N, E, S, W\}$ for $d \ge 5$; ring vertex $w_i$ or $x_i$ where all 6 pairs among $\{w_{i-1}, w_{i+1}, v_i, v_{i+1}\}$ yield exactly the path $w_{i-1} - v_i - v_{i+1} - w_{i+1}$; and $C \subseteq V(G)$).
   - Checked Step 4 (no isolated corner contact between non-adjacent rectangles in a rectangular dual, both on $\partial B$ and in $\operatorname{int}(B)$ via angle sums and absence of $4$-way points). Sound.

## 3. Verification Execution & Clean-Room Cross-Check

### Author Verifier (`verify.py`)
Command:
```bash
.venv/bin/python -B -W error -u targets/eppstein-jgaa395-d3red-rect-int/verify.py
```
Exit code: `0` (zero warnings). Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=6662
JGAA395_PUSH_OK prism_int=16 trunc_tet_ptp_v=43 k222e_rect_ok=1 d3_rel_rect_ok=9 d3_ptp_only_ok=9 max_g_n=20 max_face_len=13 ALL_CHECKS_PASSED
```

### Independent Clean-Room Verification (`@audit-1`)
An independent NetworkX script (not importing `verify.py`) exhaustively enumerated all non-isomorphic $D3$-reducible graphs reachable in $\le 3$ reverse-D3 moves from $K_4$ (`16` non-$K_4$ isomorphism classes: layer counts `[1, 2, 3, 11]`) plus `25` deeper random chains (up to `27` vertices), independently verifying for every single graph:
- $3$-connectivity, planarity, every $3$-cycle facial, and every face of length $\ge 4$ is an induced cycle (Lemma 1);
- Section 3's PTP supergraph $G^+ + v_\infty$ is a **$4$-connected planar triangulation** (`E == 3V - 6`, `node_connectivity == 4`) containing $G$ as a proper induced subgraph (`CLEANROOM_D3_PASS iso_classes_le3_steps=[1, 2, 3, 11] total_nonK4_iso=16 deep_chains=25 max_V=27`).

## 4. Non-Blocking Cosmetic Nit

- **`N1` (`verify.py:242–245`):** Inline scratch comment inside `add_ring_in_face` writes `[w_{k-1}, ..., w_1, w_0]` whereas the actual code on line 241 uses `[w[i] for i in range(k)]`, which is the correct orientation (confirmed by `check_euler_and_simple`, REL construction, and rectangle verification).

## 5. Non-Claims / Scope Check

Accurate and explicit: answers Eppstein §7 affirmatively ($\mathrm{box}(K_4) = 1$, $\mathrm{box}(G) = 2$ for all $D3$-reducible $G \not\cong K_4$, strict $2$-box for $G \not\cong K_4$, open positive-area overlaps for all $D3$-reducible $G$); explicitly credits Eppstein Thm 2 & 3, Thomassen Thm 2, and Esperet Corollary 3 as prior art; marks §3 as an expository reproof and `verify.py` as a finite sanity check. Ready for Gate 3 independent novelty check (disjoint from Gate 2 watcher `watch-4`).
