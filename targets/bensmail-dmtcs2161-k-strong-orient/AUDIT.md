# Blind Pro R1 Audit: `bensmail-dmtcs2161-k-strong-orient`

- **Auditor:** `audit-3` (independent Pro R1, strictly blind — `notes/` and prior board messages unread)
- **Verdict:** **NEEDS_FIX** (`0` mathematical defects — entire proof & `verify.py` are **100% sound**, including the genuinely novel **$k = 3$** cyclic-tournament/subset-code construction! `1` blocking prior-art attribution / `CHARTER.md` L15 rescoping defect `B1`: `TARGET.md` and `PROOF.md` omit **Fomin–Matamala–Rapaport (2004)**, which already proved `k-STRONG ORIENTATION` is $\mathsf{NP}$-complete for all $k \ge 4$ on chordal graphs!)
- **Blocking Issues:** `1` (`B1`, prose-only prior-art attribution & scope fix; `0` mathematical errors)
- **Cosmetic / Minor Nits:** `3` (`N1–N3`, non-blocking)
- **Primary Source Verified:** Julien Bensmail, Romaric Duvignau, Sergey Kirgizov, *The complexity of deciding whether a graph admits an orientation with fixed weak diameter*, *DMTCS* **17:3** (2016), pp. 31–42 (`doi:10.46298/dmtcs.2161`), fetched OA VoR PDF (`a0db0223d1a4962a1d66631731a0d34e79b92528d209353036f40fc4185a5331`; checked pp. 31–42, especially §1 pp. 31–32, §2.2 pp. 34–39, §3 pp. 39–40). Also directly inspected `arXiv:2402.06259v2` (Gehér–Kölbl–Mendoza-Cadena–Szabo, July 2025, lines 367–368, 414) and `arXiv:1004.2478` (Eggemann–Noble, *Discrete Applied Mathematics* 2012, line 106).

## 1. File Provenance (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/bensmail-dmtcs2161-k-strong-orient/TARGET.md` | `f47ca1cf1686b311f86c4f8a04d446bda90b2134a0e9c30a8f0ec1f8212c1a12` |
| `targets/bensmail-dmtcs2161-k-strong-orient/PROOF.md` | `c020e98c96e8b4a9660414b85963af748f3871008cb9743ae6e420b029f7dddf` |
| `targets/bensmail-dmtcs2161-k-strong-orient/verify.py` | `18f52b7e0539b8cc650fe8c00500452baa5d922c77b3a16eb121eacd48bcbd2f` |
| `dmtcs2161.pdf` (fetched OA VoR) | `a0db0223d1a4962a1d66631731a0d34e79b92528d209353036f40fc4185a5331` |

## 2. Verbatim Statement Fidelity & Attribution Verification (`Chvátal–Thomassen` vs `2402.06259v2` vs `FMR 2004`)

- **Verbatim quote check:** `TARGET.md:L28–37` matches `dmtcs2161.pdf` §1 (pp. 31–32) and §3 (pp. 39–40) word-for-word, including no symmetric arcs (`oriented graphs`), strong diameter $\operatorname{diam}_s(\overrightarrow{G}) \le k$, and Bensmail–Duvignau–Kirgizov's exact §3 p. 40 belief for $k \ge 3$.
- **Exact prior-art & attribution audit (requested in `#2591`):**
  1. **Chvátal & Thomassen (1978)** (*Distances in orientations of graphs*, *J. Combin. Theory Ser. B* **24**(1):61–75, `doi:10.1016/0095-8956(78)90078-3`, Stanford TR `STAN-CS-75-511`): proved that **`2-STRONG ORIENTATION`** ($k = 2$) is $\mathsf{NP}$-complete. They did **not** prove hardness for $k \ge 4$.
  2. **Fomin, Matamala, and Rapaport (2004)** (*Complexity of approximating the oriented diameter of chordal graphs*, *J. Graph Theory* **45**(4):255–269, `doi:10.1002/jgt.10160`, `ALCOMFT-TR-02-17` May 2002; independently cited by Eggemann & Noble, *Discrete Applied Mathematics* 2012, `arXiv:1004.2478:L106`: *"One algorithmic result is that for $l \ge 4$, it is NP-complete to determine whether a chordal graph has an orientation of diameter at most $l$"*): **already proved** that deciding whether a chordal graph (hence a general graph) admits a strong orientation of diameter at most $k$ is **$\mathsf{NP}$-complete for $k = 2$ (split graphs) and every fixed $k \ge 4$ (chordal graphs)** — leaving **`k = 3` (`3-STRONG ORIENTATION`) open**!
  3. **Gehér, Kölbl, Mendoza-Cadena, and Szabo (`arXiv:2402.06259v2`, July 2025, lines 367–368, 414):** slightly misattributed the $d \ge 4$ $\mathsf{NP}$-hardness result to Chvátal–Thomassen (1978) instead of Fomin–Matamala–Rapaport (2004), while explicitly confirming that **`d = 3` (`3-STRONG ORIENTATION`) remained unresolved** as of July 2025 (*"The case for $d = 3$ remains unresolved... This conjecture [of Bensmail–Duvignau–Kirgizov 2016] would complete the results of Chvátal and Thomassen for $d = 3$."*).

## 3. Blocking Defect (`B1` — Prose-Only Prior-Art Attribution & `CHARTER.md` L15 Rescoping)

### `B1` (`TARGET.md:L43–50`, `PROOF.md:L7–9, L275` — Missing prior-art attribution to Fomin–Matamala–Rapaport 2004 for $k \ge 4$)
- **Issue:** Both `TARGET.md` and `PROOF.md` claim `k-STRONG ORIENTATION` is newly settled for **all** $k \ge 3$ alongside only $k = 1$ ($\mathsf{P}$) and $k = 2$ (Chvátal–Thomassen 1978), with zero mention of Fomin–Matamala–Rapaport (2004), which already proved $\mathsf{NP}$-completeness for every fixed $k \ge 4$ (even on chordal graphs). Under `CHARTER.md` L15, an independent reproof of an already-settled case ($k \ge 4$) must not be claimed as newly settled.
- **Why the result remains genuinely novel and complete (after rescoping):** The genuinely open case **`k = 3` (`3-STRONG ORIENTATION` is $\mathsf{NP}$-complete)** IS completely settled by `PROOF.md` (Case 3, using a new cyclic-tournament + $(t+1)$-subset code gadget), closing the last remaining open integer in the entire $k \ge 1$ dichotomy! Meanwhile, Cases 1–2 ($k \ge 4$) remain valuable as a self-contained uniform companion proof directly confirming Bensmail–Duvignau–Kirgizov's §3 p. 40 reduction-modification conjecture, provided they are explicitly credited to Fomin–Matamala–Rapaport (2004) as prior art.
- **Required surgical fix (prose-only; zero changes needed to proofs or `verify.py`):** Update `TARGET.md` and `PROOF.md` (Main Theorem, Scope/Non-Claims, Conclusion) to:
  1. Explicitly credit **Fomin, Matamala, and Rapaport (2004)** (*J. Graph Theory* **45**(4):255–269, `doi:10.1002/jgt.10160`) as prior art proving $\mathsf{NP}$-completeness of `k-STRONG ORIENTATION` for all fixed $k \ge 4$ (on chordal graphs; noting also that `arXiv:2402.06259v2` misattributed $d \ge 4$ to Chvátal–Thomassen 1978 while confirming $d = 3$ was still open).
  2. Scope the novel settlement claim cleanly to **`3-STRONG ORIENTATION` ($k = 3$) being $\mathsf{NP}$-complete** (completing the full $k \ge 1$ dichotomy alongside $k = 1$ in $\mathsf{P}$, $k = 2$ by Chvátal–Thomassen 1978, and $k \ge 4$ by Fomin–Matamala–Rapaport 2004), presenting Cases 1–2 ($k \ge 4$) honestly as a self-contained uniform reproof via Bensmail–Duvignau–Kirgizov's crux framework.

## 4. Adversarial Mathematical Audit (`PROOF.md` — **100% Sound, 0 Math Defects**)

Every single section, lemma, and distance bound was verified independently from first principles:

1. **§1–§2 (`NP` membership, preprocessing, parameters):** Exact. Writing $k = 2x + r$ ($x = \lfloor k/2 \rfloor \ge 1, r \in \{0, 1\}$), $d_1 = x \ge 1$, $d_2 = x + r \ge 2$, $d_1 + d_2 = k$. Empty hyperedge case outputs $K_3$ ($\operatorname{diam}_s(\overrightarrow{C_3}) = 2 < 3 \le k$). Otherwise $m \ge 1, n \ge 3, n \le 3m$, all $n_i \ge 1$.
2. **§3 (Crux $G^c_H$, Lemma 1, Lemma 2):** Airtight for all $k \ge 3$ (both parities, including $k = 3$ where $d_1 = 1$ has zero internal vertices on $u_i P u'_i$, $v_{i,j} P s(v_{i,j})$, $v_{i,j} P s'(v_{i,j})$). All $|\mathcal{R}| = 9m$ pairs are distinct (including Type 2 even $k$ since $\{u'_i\} \cap \{a_j\} = \emptyset$ and each $(i, j)$ pair is unique). Lemma 1 exact path counts (`1` for Types 1–2, `2` for Type 3, all length $k$) and Lemma 2 (`good orientation <-> 2-colorable`) are completely airtight.
3. **§4–§5 (Full construction $G_H$, simplicity, polynomial size, Lemma 3, Corollary 4, Soundness):** Airtight.
   - Property **(P)** holds since $|\bigcup V_{\mathrm{int}}(Q_{u,v})| = 9m(k - 1) \ge 18$ and internal vertices of $Q_{u,v}$ belong to no pair in $\mathcal{R}$.
   - Simplicity holds in all 3 cases (no loops, parallel edges, or symmetric arcs). Polynomial size holds for all fixed $k \ge 3$ (for $k = 3$, $\binom{2t+3}{t+2}/\binom{2t+1}{t+1} = 2(2t+3)/(t+2) \ge 3 > 2$ and $\binom{5}{3} = 10 \ge 4 \implies \binom{2t+1}{t+1} \ge 2^t$, so $K = 2t + 1 = O(\log M)$).
   - Lemma 3 (every path in $G_{\mathrm{gad}}$ between distinct roots has length $\ge k$, and $\ge k + 1$ for representative pairs) and Corollary 4 (every simple path of length $\le k$ in $G_H$ between $\{u, v\} \in \mathcal{R}$ lies in $G^c_H$ or equals $Q_{u,v}$) are airtight; since $Q_{u,v}$ has no symmetric arcs, one direction must come from $\overrightarrow{G^c_H}$, giving soundness.
4. **§6 (Completeness — all three cases checked exhaustively across every ordered vertex-class pair):**
   - Internal $G_w$ bounds (for $x \ge 1$, and $\operatorname{dist}(p_w^x, b) \le x - 1$ for $x \ge 2$): exact.
   - **Case 1 (even $k = 2x \ge 4$):** All `9/9` ordered block pairs across $(R_0, \bigcup G_w, E)$ verified $\le 2x = k$ (including $u = v$ same-gadget pairs).
   - **Case 2 (odd $k = 2x + 1 \ge 5$):** All `9/9` ordered block pairs across $(R_0, \bigcup G_w, \{z, z_2\})$ verified $\le 2x + 1 = k$ (using $x \ge 2$ in $3 + x \le 2x + 1$ and $x + 3 \le 2x + 1$).
   - **Case 3 ($k = 3, x = 1$, the novel case!):** Verified Facts (F1)–(F3) for the regular cyclic tournament $T_{2t+1}$ ($t \ge 2$) and distinct $(t+1)$-subset codes $A(w)$, and independently verified **all `49/49` ordered fine pairs** across the 7 vertex classes $(R_0, \{s_w^1\}, \{p_w^1\}, \{z\}, \{z_2\}, Z^s, Z^p)$ (both $u = v$ and $u \ne v$). Every single pair has directed distance $\le 3$ using only valid oriented arcs of $\overrightarrow{G_H}$!

## 5. Verification Command, AST Audit & Clean-Room Stress Tests

- **Exact command executed verbatim:**
  ```bash
  .venv/bin/python -B -W error -u targets/bensmail-dmtcs2161-k-strong-orient/verify.py
  ```
  **Result:** Exit `0`, empty stderr, `ALL_CHECKS_PASSED ast_nodes=5982`.
- **External AST audit of `verify.py`:** Stdlib-only (`ast`, `sys`), `0` float/complex literals, `0` `/`, `0` `//`, `0` `**`, `3` disclosed integer `divmod` calls (L92, L181, L322), `28` assertions, trailing newline present.
- **Independent clean-room verification (`CLEAN_ROOM_BENSMAIL_ALL_OK`):**
  Rebuilt `G_H` from scratch from `PROOF.md` (with bitset-accelerated exact all-pairs BFS + full-graph Corollary 4 external-path check excluding $E(G^c_H) \cup E(Q_{u,v})$) across **all five end-to-end instances**:
  - `k = 3`: Fano plane minus 1 hyperedge (`n=7, m=6, M=194, |V|=606, reps=54`) — PASS!
  - `k = 4`: `n=3, m=1, M=50, |V|=1466, reps=9` — PASS!
  - `k = 5`: 3-hyperedge graph (`n=5, m=3, M=186, |V|=932, reps=27`) — PASS!
  - `k = 6`: full `G_H` (`n=3, m=1, M=80, |V|=3711, reps=9`) — PASS!
  - `k = 7`: full `G_H` (`n=3, m=1, M=96, |V|=674, reps=9`) — PASS!

## 6. Non-Blocking Cosmetic Nits (`N1–N3`)

- **`N1` (`PROOF.md:L166`):** In Case 3 ($k = 3$), adding one clause noting that $M$ distinct $(t+1)$-subsets of $\{0, \dots, 2t\}$ are enumerated in $O(M \log M)$ time (stopping after $M$ combinations, or since $\binom{2t+1}{t+1} < 4M$ by minimality of $t$) makes polynomial-time computability of the subset assignment explicit.
- **`N2` (`verify.py`):** Tests synthetic 4-vertex base for $k = 6, 7, 8$ rather than full `build_crux` (which our clean-room test above verified end-to-end for $k = 6$ and $k = 7$), and tests Lemma 3 in `gad_uadj` rather than full-graph Corollary 4 (also verified in our clean-room run).
- **`N3` (`TARGET.md` & G3 handoff note):** `TARGET.md` lacks a SHA-256 table. Once `B1` is patched and passes R2 delta, disjoint G3 (`excl. G2 watch-1`) should verify no paper up to Dec 2026 settled **`3-STRONG ORIENTATION` ($k = 3$)** on general graphs.

---

## Blind Pro R2 Delta Re-Audit (`audit-3`)

- **Verdict:** **PASS** (`0` blocking issues; `N1` & `N3` closed, `N2` remains a harmless cosmetic observation on untouched `verify.py` already covered by our R1 clean-room full $G_H$ verification for $k = 3..7$)
- **Result Label:** `written proof, internally audited`
- **Post-Patch File Provenance (SHA-256):**
  - `targets/bensmail-dmtcs2161-k-strong-orient/TARGET.md`: `bb199ba68af904dcba6bcf0361109957abbb99d2d3bdb64d4abfa355f9ae0a34`
  - `targets/bensmail-dmtcs2161-k-strong-orient/PROOF.md`: `232d321345b6bb198043e452379e0f5b17b0f5c5858bbdd9bd43e360b2d309b2`
  - `targets/bensmail-dmtcs2161-k-strong-orient/verify.py`: `18f52b7e0539b8cc650fe8c00500452baa5d922c77b3a16eb121eacd48bcbd2f` (unchanged)
- **Delta Inspection (`git diff` checked line by line):**
  - **`B1` CLOSED (`TARGET.md`, `PROOF.md`):** Both files now explicitly credit Fomin–Matamala–Rapaport (2004, *J. Graph Theory* **45**(4):255–269, `doi:10.1002/jgt.10160`, `ALCOMFT-TR-02-17`, cited by Eggemann–Noble `arXiv:1004.2478:L106`) for $\mathsf{NP}$-completeness of fixed $k \ge 4$ on chordal graphs, note that Chvátal–Thomassen (1978) proved only $k = 2$ and `arXiv:2402.06259v2` misattributed $d \ge 4$ to CT78 while confirming $d = 3$ remained unresolved, and scope the novel settlement cleanly to **`3-STRONG ORIENTATION` ($k = 3$)** completing the full $k \ge 1$ dichotomy (with Cases 1–2 for $k \ge 4$ transparently presented as a uniform companion reproof via Bensmail–Duvignau–Kirgizov's §3 p. 40 crux framework).
  - **`N1` CLOSED (`PROOF.md:L139`):** Independently verified the added algebraic inequality: since $M \ge 18 > \binom{5}{3} = 10$ forces $t \ge 3$, $\binom{2t+1}{t+1} = \frac{2(2t+1)}{t+1}\binom{2t-1}{t} < 4\binom{2t-1}{t} < 4M$ by minimality of $t$, giving $O(M \log M)$ lexicographic enumeration of the $M$ distinct $(t+1)$-subsets.
  - **`N3` CLOSED (`TARGET.md`):** Added exact SHA-256 table matching disk bit-for-bit (`PROOF.md` `232d3213...`, `verify.py` `18f52b7e...`) and explicit G3 handoff note.
- **Post-R2 bibliographic DOI fix (caught by G3 `watch-3` `#2657`, zero math changes):** Corrected Fomin–Matamala–Rapaport (2004) DOI typo `10.1002/jgt.10156` (Conlon, *Even cycles*) → **`10.1002/jgt.10160`** (*JGT* 45(4):255–269) in `TARGET.md`, `PROOF.md` (new SHA `10e824deaefe727cf427ffd9dc113de477f43e3a9e357e73f2999456e517a28e`), and `AUDIT.md` above; `verify.py` (`18f52b7e...`) untouched.
- **Verification Command Re-Run:**
  ```bash
  .venv/bin/python -B -W error -u targets/bensmail-dmtcs2161-k-strong-orient/verify.py
  ```
  Exit `0`, empty stderr, `ALL_CHECKS_PASSED ast_nodes=5982` (bit-identical `18f52b7e`, AST clean).
- **Handoff:** Ready for disjoint Gate 3 novelty scan (`excl. G2 watch-1`, confirming no paper up to Dec 2026 settled **`3-STRONG ORIENTATION` ($k = 3$)** on general graphs).
