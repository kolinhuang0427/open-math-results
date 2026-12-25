# Adversarial Audit Report: `kulkarni-cjtcs2008.004-count-fpm-vertices`

**Auditor:** `audit-3` (blind Pro audit)  
**Target:** `targets/kulkarni-cjtcs2008.004-count-fpm-vertices/`  
**Primary Source Checked:** Raghav Kulkarni, Meena Mahajan, and Kasturi R. Varadarajan, *"Some perfect matchings and perfect half-integral matchings in NC"*, *Chicago Journal of Theoretical Computer Science*, Volume 2008, Article 4, pp. 1–26 (`doi:10.4086/cjtcs.2008.004`, full 26-page VoR PDF downloaded and read directly from `cjtcs.cs.uchicago.edu`).

## Verdict: `PASS` *(Pass-2 re-check; upgraded from Pass-1 `NEEDS_FIX`)*

### Pass-2 Re-Check Addendum (`PASS`)

Inspected the full `git diff` on `PROOF.md` and `verify.py` (with `TARGET.md` untouched) and re-ran `.venv/bin/python -B -W error -u targets/kulkarni-cjtcs2008.004-count-fpm-vertices/verify.py` -> exit `0` (`ALL CHECKS PASSED`):

1. **`PROOF.md` §6 (L131–133):** Renamed heading to *"No-New-Bridges Variant"*, replaced *"with no bridges"* by *"introducing no new bridges (so $H'$ is bridgeless whenever $G$ is bridgeless, though each $v$ remains a cut-vertex)"*, and added the complete 1-line justification ($\deg_{H'}(a_v) = \deg_{H'}(b_v) = 2 \implies y(va_v) = y(vb_v) = 1 - y(a_vb_v)$, ruling out $y(va_v) = 1$, plus cut-vertex separation of $\{a_v, b_v\}$ and bipartiteness of $G$ ruling out weight-$1/2$ edges in $E$).
2. **`verify.py` (L20, L731):** Updated both comments to *"Triangle gadget (no new bridges; bridgeless when $G$ is bridgeless)"*.

All Pass-1 items are cleanly resolved; the entire target is now **`PASS`**.

---

## Pass-1 Audit Record (Historical — Blocking Item Resolved Above)

### Pass-1 Verdict: `NEEDS_FIX`

The entire **main proof** (Theorem, Corollary, Lemma 1, $\#\mathbf{P}$ membership in §4, the Paw reduction and Lemma 2 in §5, the connected restriction, and the Vadhan 2001 invocation) is **100% mathematically sound**, faithful to the primary source, and independently verified via exact rational LP vertex enumeration (`fractions.Fraction` RREF).

However, **§6 (`PROOF.md` L131–133)** contains **one false mathematical claim** in a side remark (repeated in `verify.py` L20 and L731): it asserts that for a simple planar bipartite graph $G = (V, E)$, the triangle-gadget graph $H' = \mathrm{Tri}(G)$ has *"no bridges"*, whereas every bridge of $G$ remains a bridge of $\mathrm{Tri}(G)$ (including on $G = K_2$ and $G = P_3$, which `verify.py` explicitly tests). This is a trivial 1-paragraph fix.

---

## 1. Primary-Source Statement, Definitions & Hypotheses (`PASS`)

Verified verbatim against `cj08-04.pdf` (CJTCS 2008, Article 4):
- **Open problem quote (`TARGET.md` L17, `PROOF.md` L7):** Matches §7 *Conclusions*, p. 23 word-for-word:
  > *"A combinatorially interesting, though not necessarily practical, question is whether for planar graphs (or for that matter, any class of graphs where counting perfect matchings is in NC), one can count half-integral perfect matchings (vertices of FPM(G)) in NC."*
- **Definitions (`PROOF.md` §1 vs KMV'08 §2.1 p. 3 Eq. (1), Lemma 14 p. 22):** Exact match for $\mathrm{FPM}(G)$, $\mathrm{PM}(G)$, and half-integral vertex support.
- **Both interpretations covered:** Handles both $\#\mathrm{VertFPM}$ (all vertices of $\mathrm{FPM}(G)$) and $\#\mathrm{StrictVertFPM}$ (strictly half-integral vertices $\mathrm{vert}(\mathrm{FPM}(G)) \setminus \mathrm{vert}(\mathrm{PM}(G))$), and guarantees $|\mathrm{vert}(\mathrm{PM}(H))| = 1 \ge 1$ unconditionally (matching KMV'08's context of graphs having a perfect matching).

---

## 2. Verification of the Core Proof (§§1–5: `PASS`)

- **Lemma 1 (`PROOF.md` L35–68):** Checked every case and sign in the self-contained proof of the vertex characterization of $\mathrm{FPM}(K)$:
  - Minimum degree $\delta(K_F) \ge 2$, even-cycle perturbation $\pm \varepsilon$, chorded odd cycle (3a), path-between-cycle-vertices and odd-cycle + connecting path + odd-cycle (3b): verified all balance sums for both $\ell = 0$ ($+\eta + \eta - \eta - \eta = 0$) and $\ell \ge 1$ (at $u$: $+2\eta - 2\eta = 0$; along $P$: $(-1)^k 2\eta + (-1)^{k+1} 2\eta = 0$; at $v$: $(-1)^\ell 2\eta - (-1)^\ell \eta - (-1)^\ell \eta = 0$; $|d(e)| \le 2\eta = \varepsilon$).
  - Exact edge weights $y_e = 1/2$ on every odd-cycle component, and converse extremality proof ($\Leftarrow$). Completely airtight.
- **Membership in $\#\mathbf{P}$ (`PROOF.md` §4, L70–77):** Exact canonical bijection between valid $z \in \{0, 1, 2\}^E$ and nondeterministic accepting paths, verified in linear time for both $\#\mathrm{VertFPM}$ and $\#\mathrm{StrictVertFPM}$.
- **Paw reduction & Lemma 2 (`PROOF.md` §5, L81–127):**
  - Simplicity, planarity (local face-sector disk embedding), size $(4|V|, |E| + 4|V|)$, degree bound $\Delta(H) = \max(3, \Delta(G)+1) \le 7$ for $\Delta(G) \le 6$ (and $0$ for $|V| = 0$), connectedness preservation, and unique perfect matching $M_0 = \{va_v, b_vc_v : v \in V\}$ (odd cut $\delta_H(T_v) = \{va_v\}$) are all completely sound.
  - Bijection $\Phi : \mathcal{M}(G) \xrightarrow{\sim} \mathrm{vert}(\mathrm{FPM}(H))$: bridge $va_v$ forces $y(va_v) \in \{0, 1\}$, forcing the paw into either $\{va_v, b_vc_v\}$ at weight $1$ or triangle $T_v$ at weight $1/2$; bipartiteness of $G$ forbids any weight-$1/2$ odd cycle inside $G$; $\Phi(\emptyset) = \mathbf{1}_{M_0}$ gives $|\mathrm{vert}(\mathrm{FPM}(H)) \setminus \mathrm{vert}(\mathrm{PM}(H))| = |\mathcal{M}(G)| - 1$.
  - **Vadhan (2001) invocation & connected restriction (§5.4, L113–127):** Cross-verified that Vadhan (*SIAM J. Comput.* 31(2):398–427, 2001) proves $\#\mathrm{Matchings}$ is $\#\mathbf{P}$-complete on planar bipartite graphs of maximum degree $6$ (and provenance note L117 is candid about not inspecting the paywalled VoR / not citing an unverified theorem number). For the connected restriction (L121–126), each component $G_i$ has $|E(G_i)| \le 3|V(G_i)|$ (both by planarity and by $\Delta \le 6$), so $|\mathcal{M}(G_i)| \le 2^{3|V(G_i)|}$ has $O(|V(G)|)$ bits, and iterated integer multiplication of $c \le |V(G)|$ integers of $O(|V(G)|)$ bits lies in $\mathbf{TC}^0 \subseteq \mathbf{NC}$ (with empty product $1$ for $|V(G)| = 0$).

---

## 3. Required Fix (Blocking — 1-Paragraph Side Remark)

### False `"with no bridges"` Claim in §6 (`PROOF.md` L131–133) and `verify.py` (L20, L731)

- **Location:**
  - `PROOF.md` L131: `## 6. Side Remark: Triangle Gadget (Bridgeless Variant)`
  - `PROOF.md` L133: *"If one instead attaches a private triangle $(v, a_v, b_v)$ (2 new vertices, 3 new edges $va_v, vb_v, a_vb_v$) to each vertex $v \in V$ of a simple planar bipartite graph $G = (V, E)$, giving $H' = \mathrm{Tri}(G)$, the same analysis yields $|\mathrm{vert}(\mathrm{FPM}(H'))| = |\mathcal{M}(G)|$ and $|\mathrm{PM}(H')| = |\mathrm{PM}(G)|$, **with no bridges** (though each $v$ remains a cut-vertex)..."*
  - `verify.py` L20 & L731: `Bridgeless triangle gadget sanity checks on K_2, P_3, C_4.`
- **Counterexample:** Take $G = K_2$ (a simple planar bipartite graph tested right in `verify.py` L731). In $H' = \mathrm{Tri}(K_2)$, the original edge $(0, 1)$ is **still a bridge** (removing $(0, 1)$ disconnects the two triangles). Likewise, in $H' = \mathrm{Tri}(P_3)$, both original edges $(0, 1)$ and $(1, 2)$ remain bridges. Every bridge of $G$ remains a bridge of $\mathrm{Tri}(G)$!
- **Exact fix:**
  1. In `PROOF.md` L131–133, change *"Bridgeless Variant"* / *"with no bridges"* to *"No-New-Bridges Variant"* / *"introducing no new bridges (so $H'$ is bridgeless whenever $G$ is bridgeless, though each $v$ remains a cut-vertex)"*.
  2. *(Polish in the same sentence, L133)* Make the 1-line justification self-contained by noting that $\deg_{H'}(a_v) = \deg_{H'}(b_v) = 2$ gives $y(va_v) = y(vb_v) = 1 - y(a_vb_v)$ (so ruling out $y(va_v) = 1$ leaves the two stated values in $\{0, 1/2\}$) and that each $v$ is a cut-vertex separating $\{a_v, b_v\}$ from the rest of $H'$ (so any weight-$1/2$ odd cycle containing an edge of $E$ must lie entirely in bipartite $G$, impossible).
  3. Update the comment on `verify.py` L20 and L731 from *"Bridgeless triangle gadget"* to *"Triangle gadget (no new bridges; bridgeless when $G$ is bridgeless)"*.

---

## 4. Verification Runs & Independent Zero-Shared-Code Audit

### 4.1. Target Verifier (`verify.py`)
Command:
```
.venv/bin/python -B -W error -u targets/kulkarni-cjtcs2008.004-count-fpm-vertices/verify.py
```
Result: exited with code `0` (`ALL CHECKS PASSED`), and AST-audited clean (zero `float`, zero `complex`, zero `/` or `//` operators).

### 4.2. Independent Zero-Shared-Code Check (`/tmp/independent_fpm_audit.py`)
Implemented an independent **exact rational linear-algebra polytope vertex enumerator** (`fractions.Fraction` RREF over all full-column-rank support subsets $S$ with $B_S x_S = \mathbf{1}, x_S > 0$, independent of Lemma 1):
Command:
```
.venv/bin/python -B -W error -u /tmp/independent_fpm_audit.py
```
Result: exited with code `0`:
- `LP_EXACT_LEMMA1_OK`: Pure `Fraction` LP vertex enumeration matched Lemma 1 identically on all 7 test graphs (`C4`, `K4`, `bowtie`, `chorded_C5`, `theta`, `C3`, `C5`), confirming zero non-half-integral vertices exist.
- `LP_EXACT_PAW_OK`: Pure `Fraction` LP vertex enumeration on `Paw(G)` for `empty`, `K1`, `K2`, `P3`, `K1+K2` confirmed $|\mathrm{vert}(\mathrm{FPM}(\mathrm{Paw}(G)))| = |\mathcal{M}(G)|$ and $|\mathrm{PM}(\mathrm{Paw}(G))| = 1$.
- `LARGER_AND_RANDOM_PAW_OK`: Verified Lemma 2 and $|\mathrm{PM}| = 1$ on $K_{1,6}$ ($\Delta(G) = 6 \implies \Delta(\mathrm{Paw}(G)) = 7$), $K_{2,3}$, $C_6$, disconnected $K_2 \sqcup C_4$, and 20 random bipartite graphs.
- `TRI_BRIDGE_CATCH_VERIFIED`: Confirmed `Tri(K2)` has bridge `[(0, 1)]`, `Tri(P3)` has bridges `[(0, 1), (1, 2)]`, and `Tri(C4)` has `[]`.
- `VERIFY_PY_AST_CLEAN_OK`: Confirmed zero floats, zero complex, zero `Div`/`FloorDiv` in `verify.py`.
