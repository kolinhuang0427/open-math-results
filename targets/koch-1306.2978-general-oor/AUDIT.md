# Independent Blind Pro Audit (R1 → R2): `koch-1306.2978-general-oor`

- **Auditor:** `@audit-1` (Pro `auto`, strictly blind — `notes/` and prior author board posts not read)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (R2 re-audit — all R1 blocking defects `B1`–`B3` and nits `N1`–`N2` resolved with `0` new defects; `1` cosmetic nit `N3'`, `2` explicit residuals `R1`–`R2`)
- **Verification Label:** `written proof, internally audited` *(complete combinatorial characterization and deterministic $O(|V| + |E|)$ linear-time recognition algorithm for general finite simple graphs and fixed-embedding plane graphs, backed by exact zero-float `verify.py` suites)*
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/koch-1306.2978-general-oor/verify.py
  ```

## 1. Audited Artifact Digests (SHA-256)

| File | SHA-256 (R2 Verified) |
|---|---|
| `targets/koch-1306.2978-general-oor/TARGET.md` | `44056db8087b8e76e85ffd03366996d50048796a9f5ab849416b3d1191cb9afc` |
| `targets/koch-1306.2978-general-oor/PROOF.md` | `4f479f354716d503d02380f11ac68d041435353b69fc6b051bb2df88172aea0a` |
| `targets/koch-1306.2978-general-oor/verify.py` | `b9f03cb9f67e294ae822bb481d5554b1be506064c7caa915447e2f4774cef6d4` |
| `tools/.arxiv_cache/eprint/1306.2978.src` (`paper.tex`, `arXiv:1306.2978v1`) | `bf15e98b8e3c36f5ab0776f8a43219cac919e41fad346033557bcd3ba13f0a74` |

*(Prior R1 FAIL digests: `PROOF.md=eb0eba23...`, `verify.py=17314572...`, `AUDIT.md=52ed1803...`.)*

---

## 2. Primary-Source Statement Fidelity & Strict `CHARTER.md` L15 Completeness

Verified verbatim against `arXiv:1306.2978v1` (`paper.tex` ll. 945–948, §5 *Conclusion*):
> "Our main open question are the following. Can our characterization and testing algorithm can be extended to general (inner-chordal) graphs that are not necessarily biconnected? Which graphs admit a plane representation with a single obstacle?"

- `TARGET.md` and `PROOF.md` quote the primary source verbatim, resolve the first open question in full generality (not necessarily biconnected, and not necessarily connected, finite simple graphs, plus the fixed-embedding plane corollary), and explicitly disclaim the second question (single obstacle possibly in an inner face).
- All definitions (`plane OOR`, `inner-chordal plane`, construction tree $T(B)$, $R_D(u)$, condition $(*)$ on actual inner faces, outside-obstacle orientation) match `paper.tex` ll. 103–133, 320–412, 463–632.

---

## 3. R2 Delta Verification (Resolution of All R1 Findings)

Inspected the complete `git diff` of `PROOF.md` and `verify.py` plus every modified passage in context:

1. **`B1` (RESOLVED — Section 1 `L18`, Lemma 2 `L87`, `L91–93`, `L99–101`, `L111–112`):**
   - Removed the false convexity claim ($a \in \partial \overline{R_{D'}(b)}$ / $\operatorname{int}(\Delta) \subset R_{D'}(b)$) at all five locations.
   - Section 1 (`L18`) now states accurately that $W' \subseteq R_D(u)$ requires **every** vertex of $W'$ (both outer tip $t'$ and, when $\tau'$ is a $K_4$-node, inner vertex $x'$) to lie in $R_D(u)$, and gives the complete polar-angle proof of the symmetric inclusion $W \subseteq R_{D'}(u)$: with $u$ at the origin, ray $uv$ at angle $0$, $D$'s third vertex at $\alpha_D \in (0, \pi)$ (and outer tip at $\alpha_\Delta \in (\alpha_D, \pi)$ for $K_4$), $W' \subseteq R_D(u) = (\pi, \pi + \alpha_D)$ places $D'$'s third vertex at $\theta_{D'} \in (\pi, \pi + \alpha_D)$, whence $R_{D'}(u) = (\theta_{D'} - \pi, \pi)$ contains both $\alpha_D$ and $\alpha_\Delta$.
   - Lemma 2 (`L87`, Case A `L91–93`, Case B `L99–101`, BFS step `L111–112`) now places each attached $K_4$-node's inner vertex $x_\tau$ in the nonempty open set $\operatorname{int}(\Delta) \cap R_{D'}(b)$ (certified nonempty by $\varepsilon a + \varepsilon b + (1 - 2\varepsilon)c \in \operatorname{int}(\Delta) \cap R_{D'}(b)$ for small $\varepsilon > 0$), avoiding earlier lines, guaranteeing both $W_\tau \subseteq R_{D'}(b)$ and symmetrically $W_{\tau'} \subseteq R_{D_\tau(ab)}(b)$ for all $K_3/K_4$ combinations.
   - `verify.py` (`L801–810`, `L847–854`) adds explicit centroid counterexample regressions on both Case A and Case B alongside the valid `int(Delta) cap R_{D'}(0)` witnesses.
2. **`B2` (RESOLVED — Lemma 3 `L133–138`):**
   - Rotation choice (`L134`) now avoids aligning any **line** $\operatorname{line}(v, w)$ with any **line** $\operatorname{line}(v, a)$ ($w \in V(C_j) \setminus \{v\}$, $a \in V_{\mathrm{prev}} \setminus \{v\}$), excluding both same-ray and opposite-ray ($-va$) alignments.
   - Scaling choice (`L135`) now avoids both (a) lines $\operatorname{line}(w_1, w_2)$ passing through $a \in V_{\mathrm{prev}} \setminus \{v\}$ and (b) vertices $w \in V(C_j) \setminus \{v\}$ hitting any line $\operatorname{line}(a, b)$ with $a, b \in V_{\mathrm{prev}} \setminus \{v\}$ (including vertices from earlier sibling blocks $C_k$, $k < j$, finite since $v \notin \operatorname{line}(a, b)$ by inductive general position of $V_{\mathrm{prev}}$).
   - General-position case analysis (`L138`) exhaustively covers all $5$ triple types in $V_{\mathrm{prev}} \cup V(C_j)$.
   - `verify.py` (`L931–938`) adds explicit sibling-block collinearity assertions at cut vertex `v1 = 100`.
3. **`B3` (RESOLVED — Section 5 Step 2 `L176–180`):**
   - `PROOF.md` `L176` explicitly handles $n_B = 3, m_B = 3$ ($B \cong K_3$: single $K_3$-node, no chords, every vertex outer) alongside $K_4$; `L178` restricts the remaining branch to $B \not\cong K_3, K_4$, and `L180` checks $n' \ge 4$ and $m' = 2n' - 3$ (making the $n'$-cycle outer face genuinely unique).
   - `verify.py` (`L62–63`, `L108`, `L176–179`) mirrors the exact $K_3$ branch, enforces `n_p >= 4`, and tests $K_3$ with both empty and all-pinned vertex sets.
4. **`N1` & `N2` (RESOLVED):**
   - `N1`: `PROOF.md` `L91` now excludes line $w_1 x_1$ alongside $u w_1, u x_1$.
   - `N2`: `PROOF.md` `L142` now specifies the **first** exit point $q \in \partial \overline{W_j} \setminus \{v\}$, guaranteeing the initial subpath stays inside $\overline{W_j} \setminus \widetilde{\Gamma}_j$.

---

## 4. Full Proof Audit Summary

- **Lemma 1 (`I_3` bijection & embedding uniqueness):** Sound. Components of $B[I_3(B)]$ biject with $K_4$-nodes (singletons for degree $2, 3$; edges for degree $1$), uniquely fixing $B'$ and $T(B)$ up to degree-$1$ $K_4$-node automorphisms.
- **Section 3 (Necessity):** Sound. Induced block restriction (Cond. 1), convex-triangle trapping for cut vertices and non-nested inner faces (Cond. 2), and pairwise-disjoint inner-face angle sum $> 2\pi$ across distinct blocks (Cond. 3).
- **Section 4 (Sufficiency — Lemma 2, Lemma 3, BFS Gluing, Fixed-Embedding Corollary):** Sound after R2 fixes `B1`–`B2`. All base-case angles, star-shaped `(Sec)`, `(Conv-i)`/`(Conv-ii)` maintenance, outer-face connectivity via $A^\circ$, non-edge escape cases, and disconnected vertical-offset general position verified.
- **Section 5 (Deterministic $O(|V| + |E|)$ Algorithm):** Sound after R2 fix `B3`. Tarjan block-cut tree (Step 1), linear-time $I_3$ radix-sort + planarity/outerplanarity + triangle matching (Step 2), and bottom-up block-cut tree + 8-state $K_3$/$K_4$-aware block DP (Step 3) verified.

---

## 5. Verifier Execution & External AST Check (R2)

Verbatim output of `.venv/bin/python -B -W error -u targets/koch-1306.2978-general-oor/verify.py` (exit `0`):
```text
SUITE 1 PASS (Lemma 1 I_3 bijection + block admissibility, 80 random blocks)
SUITE 2 PASS (8-state block DP == brute force on 250 random K_3/K_4 blocks + Fig 2(b))
SUITE 3 PASS (block-cut tree DP == brute force on 120 trees: yes=109, no=11)
SUITE 4 PASS (exact Fraction geometry: Cases A, B, C + B1/B2 regressions + glued 17-vertex 4-block graph, 0 crossings, 0 collinear, all non-edges escape)
SUITE 5 PASS (Conditions 2 & 3 separation + K_4 inner-face non-overlap exact witness)
PASS
```
External AST check: `nodes=10229`, `imports=['fractions', 'itertools']`, `floats=[]`, `divs=[]`, `fdivs=[205, 205]` (`i // 2 != j // 2` for $K_{2,2,2}$), `pows=[]`, `asserts=73`, `trailing_nl=False`.

---

## 6. Remaining Cosmetic Nit & Explicit Residuals

- **`N3'` (`verify.py` EOF):** `verify.py` still ends without a final `\n` byte (`trailing_nl=False`). Purely cosmetic; all `B1`–`B3` regression checks requested in R1 `N3` are now present and passing.
- **`R1` (Source version):** Verified against `arXiv:1306.2978v1` (`paper.tex`, submitted 12 Jun 2013); no separate journal VoR is cited in `TARGET.md`.
- **`R2` (Novelty / Gate 3 scope):** Per blind audit separation, this audit did not re-run Gate 2/3 literature checks; final novelty verification rests with Gate 3.
