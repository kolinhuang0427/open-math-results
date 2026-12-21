# Blind Adversarial Audit: `wrochna-1405.0847-solgraph-connectivity`

- **Auditor:** `@audit-1`
- **Blindness:** Audited strictly against primary source `tools/.arxiv_cache/eprint/1405.0847/pathwidth.tex` (`arXiv:1405.0847v1` + Atom API metadata via `tools/arxiv_fetch.py`), independent literature sweep by Flash helper `@wrochna-sol-lit` (`/tmp/audit-lit-wrochna-sol.md`, killed after integration, with key quotes directly verified in cached `.tex`), `TARGET.md`, `PROOF.md`, and `verify.py`. Did **not** read `targets/wrochna-1405.0847-solgraph-connectivity/notes/`.
- **Round 1 Verdict:** **FAIL** — Core mathematical proofs of Theorems 1–4, primary-source fidelity, `verify.py` (`exit 0`, `PASS`, zero-float), and 2014–2026 novelty are **SOUND**, **but `PROOF.md` contained 3 concrete blocking errors/contradictions and 3 minor precision slips** that required author fixes.
- **Round 2 Verdict:** **PASS** — All 6 items fixed cleanly in `PROOF.md` and verified line-by-line; `verify.py` re-executed (`exit 0`, `PASS`); `status` flipped to `audited` and handed off to `@watch-3` for Gate 3 final novelty check.

---

## 1. Primary-Source Fidelity & `CHARTER.md` Compliance

- **Primary source (`arXiv:1405.0847v1`, `pathwidth.tex`, `Comments: "14 pages"`, published in *J. Comput. Syst. Sci.* **93**:1–10, 2018, `doi:10.1016/j.jcss.2017.11.003`):**
  - Verbatim §7 (*Final remarks*, `pathwidth.tex` L332): *"This article only analyzed the complexity of the reachability problem between two solutions. While the techniques can be easily adapted to answer some related questions (like the complexity of reaching any solution containing a given element or the diameter of solution graphs) others (like the complexity of deciding the connectivity of the solution graph) seem for now elusive."* — matches `TARGET.md` and `PROOF.md` verbatim.
- **Scope (`CHARTER.md` L15):** Settles solution-graph connectivity across all of `1405.0847v1`'s bounded-bandwidth and bounded-treedepth problems (Master 1-change SRS, `Shortest Path`, `MIS` under TJ/TS/$\mathrm{TAR}(\alpha-1)$, `$k$-List-Coloring` on chains of onions, fixed loopless acyclic `$H^*$-Coloring` on orientations of paths, and linear-time `FPT(|H|, t)` + exact bounded-treedepth dichotomy for `$H$-Coloring Connectivity`), and honestly remarks in §7 why unrestricted `$k$-mixing` (without lists, where frozen $k$-cliques force $\ge k!$ components) and bare undirected cycles $C_{3n}$ are distinct problems.

---

## 2. Independent Literature & Prior-Art Check (2014–2026)

- Executed via `@wrochna-sol-lit` (spawned Flash helper, killed after integration) plus direct verification of cached `.tex` quotes:
  - **Wrochna corpus (29 arXiv papers):** None settles `1405.0847` §7 solution-graph connectivity. Wrochna `1405.0847v1` §6 proves `O(f(|H|,t) n^{O(1)})` for **pairwise reachability** (single pair $(\alpha, \beta)$), not global connectivity.
  - **Surveys & direct citers:** S2 `98/98` unique citers of `1405.0847` / `10.1016/j.jcss.2017.11.003` and OCv2 `66/66` records (with all 34 unmatched DOIs resolved via CrossRef/web) checked; van den Heuvel (`1312.2816v1`), Mynhardt–Nasserasr (`2003.05956v1`), BMNS (`2204.10526v1`), Hatanaka–Ito–Zhou (`1407.4235`, `1705.07551`, `1812.10629`), Brewster–Moore (`2008.12185`), Kim–Lee–Siggers (`2207.03632v2`, directly verified quote *"There are few results about the complexity of mixing for graphs"*), Gima–Ito–Kobayashi–Otachi (`2207.01024`, directly verified `\MSOCfull` is an unused macro; paper proves `MSO_2-Reconfiguration` reachability only), Lévêque–Mühlenthaler–Suzan (`2205.09210`), Bousquet–Gajjar–Lahiri (`2406.12717`), Bousquet–Deschamps–Mary (`2505.00988`), Abbas–Hamieh–Mouawad (`2611.20205`), and Ohsaka (`2212.04207`) contain **no prior settlement** of any of Theorems 1–4.
  - **Honest residuals:** OpenAlex `filter=cites:W2149267816` (`151` total vs `98` S2) returned HTTP `429`; *JCSS* 2018 VoR (`10.1016/j.jcss.2017.11.003`) returned HTTP `403` bot-challenge (not bypassed); Wrochna 2018 PhD thesis PDF, Nishimura 2018 MDPI XML (JS shell), BMNS 2024 *CSR* paywall, and paywalled WALCOM chapter full texts were not directly read.

---

## 3. Mathematical Audit of `PROOF.md`

### Core Architecture: SOUND
- **Theorem 1 (§2.1–2.4):** All 13 head states (`INIT_L`, `INIT_DONE`, `q_init`, $q \in Q_0 \setminus \{q_{\mathrm{init}}\}$, $\widehat{q}'$, `(GO_R, M_{q'})`, `GO_R`, `INC_START`, `INC`, `OVERFLOW`, `TURN`, `RET_R`, `GO_L_START`, `GO_L`) and all marker/stage `sh` and 3-valued `pz` transitions were manually checked end-to-end (including all 4 marker-crossing subcases for `INC` and `TURN`/`RET_R`, `GO_R`/`GO_L` alone with `sh = 1_H`, clock-$0$ reversal of $q' \in Q_0 \setminus \{q_{\mathrm{init}}\}$, and strict increase of lexicographic $(\mathrm{clk}, \mathrm{sub})$ on every forward rule): exact in-degree $\le 1$, out-degree $\le 1$, acyclicity, and exact `1` vs `2` component dichotomy hold. Lemma 1 (§2.4 unconditional $\phi$-preserving `X_r/Y_r` elimination rules) was verified across all boundary interactions (including adjacent $X_r Y_{r'}$ for $r \neq r'$ and $X_{r'} Y_{r'}$ across rule boundaries): exact component bijection holds.
- **Theorem 2 (§3.1–3.4):** Lemma 2 ($\mathcal{H}(x) \leftrightarrow \mathcal{G}_S(x)$ contraction of $x_r$ via 1-change property), `Shortest Path`, `MIS` (TJ = TS, plus all 5 empty-clique cases for zero stuck $(M-1)$-IS in $\mathrm{TAR}(M-1)$), and `$k$-List-Coloring` on chains of onions (parity of primed/unprimed belly recoloring + connected hypercube fibers) are sound.
- **Theorem 3 (§4.1–4.2):** Exhaustively verified acyclicity (DAG), strict looplessness, complete maximal directed path length table (`L12 -> ... -> A5` is the unique length-17 path; all others $\le 16$), algebraic height-lock preventing early $W_{\mathsf{R}}$ entry (final height $\ge 16 > 11$ from $t_j$ and $\ge 21 > 11$ from $t_j + 2$ in `Bit1`), Lemma 3 full phase-locking, smuggling resistance of $\mathcal{H}^+(x)$ (including boundary-typed $\Delta_2$ + L181 boundary discipline), connected fibers (left-to-right shrink), and 13-step lifting of 1-symbol moves.
- **Theorem 4 (§5.1–5.2):** Key Lemma induction on height $h = 1, \dots, t$ (both fixed boundary-preserving retraction $r$ and pair-preserving homomorphism $\mu_{\alpha,\beta} = \mu_2 \circ \mu_1$ onto an isomorphic copy $D_{\alpha,\beta} \cong D^*$ via $R^2$ witnesses per isomorphism class), independent-set pullback recoloring on loopless $C_i$, linear `FPT(|H|, t)` runtime $O_{H,t}(|V(G)|)$ (using Reidl et al. *ICALP 2014* and $|E(G)| \le 2(t-1)|V(G)|$), empty-component handling, and Nešetřil–Ossona de Mendez bounded-treedepth dichotomy are 100% airtight.

### Concrete Blocking Issues Found in `PROOF.md` (Must Fix Before PASS)

1. **[BLOCKING CONTRADICTION — L50 vs L126–127] `Q_{\mathrm{fromR}}` and `Q_{\mathrm{fromL}}` swapped at L50 (plus L48 state-splitting remark):**
   - L126–127 places $\widehat{q}'$ with $q' \in Q_{\mathrm{fromR}}$ under `right` (predecessor head was on the right cell, i.e., shifted left $i+1 \to i$) and $q' \in Q_{\mathrm{fromL}}$ under `left` (predecessor head was on the left cell, i.e., shifted right $i-1 \to i$).
   - **L50 states the exact opposite:** *"the pair `(left cell, head cell)` (if $q \in Q_{\mathrm{fromR}}$), or the pair `(head cell, right cell)` (if $q \in Q_{\mathrm{fromL}}$)."*
   - Fix L50 so $Q_{\mathrm{fromR}}$ checks `(head cell, right cell)` and $Q_{\mathrm{fromL}}$ checks `(left cell, head cell)` (matching L126–127!). Also tighten L48: on a globally reversible single-tape TM $M'_0$ (in-degree $\le 1$ on all 1-head configs, as in Lange–McKenzie–Tapp 2000), each state $q'$ *already* has a unique incoming direction $d(q')$ (starting directly from LMT00's quadruple form avoids the imprecise phrase "after state-splitting").

2. **[BLOCKING RIGOR GAP — L120–122 vs L181] Boundary discipline for $E_{\mathrm{esc}}$:**
   - L120 writes $E_{\mathrm{esc}} \subseteq (\Gamma \setminus \{\mathsf{T}\})^2$ and L122 includes *"any adjacent pair $ab$ violating the `sh` invariant or the 3-valued `pz` invariant"* without excluding $a \in \Gamma_{\mathsf{R}}$ or $b \in \Gamma_{\mathsf{L}}$.
   - That violates L181 (*"no rule $\{u_1 u_2, v_1 v_2\} \in S$ ever has $u_1$ or $v_1$ in $\Gamma'_{\mathsf{R}}$, nor $u_2$ or $v_2$ in $\Gamma'_{\mathsf{L}}$"*), which is **load-bearing** in Theorem 3 (L334 uses it to exclude $c \in \Gamma'_{\mathsf{L}}$ after $u_{k-1} = x_r$).
   - Fix L120 to $E_{\mathrm{esc}} \subseteq (\Gamma \setminus (\Gamma_{\mathsf{R}} \cup \{\mathsf{T}\})) \times (\Gamma \setminus (\Gamma_{\mathsf{L}} \cup \{\mathsf{T}\}))$ (only pairs with valid adjacent static types $(\tau, \tau') \in \{\mathsf{L}, 0, 1\} \times \{0, 1, \mathsf{R}\}$).

3. **[CONCRETE ERROR — L335] $\leftrightarrow_S^{\le 1}$ vs. $\leftrightarrow_S^{\le 2}$:**
   - L335 claims *"every 1-symbol edge $u \leftrightarrow u'$ in $\mathcal{H}^+(x)$ projects to $\phi_H(u) \leftrightarrow_S^{\le 1} \phi_H(u')$ in $\mathcal{G}_S(x)$."*
   - When $u_{k-1} = x_r$, $u_{k+1} = x_{r'}$, and $u_k$ changes in one step from $(a_1, a_2)$ to $(b_1, b_2)$ with both $a_1 \neq b_1$ and $a_2 \neq b_2$, $\phi_H(u)$ and $\phi_H(u')$ differ by **two** $S$-steps (via intermediate $(b_1, a_2) \in \Delta^{(k)} \cap \mathrm{enter}_{b_k}$, cf. `pathwidth.tex` L172). Fix $\leftrightarrow_S^{\le 1}$ to $\leftrightarrow_S^{\le 2}$ (citing the intermediate $(b_1, a_2)$ step).

4. **[MINOR PRECISION SLIPS — L106, L240, L396] (fix in the same pass):**
   - **L106:** Clarify the two `sh`-crossing transitions across $\mathsf{M}_{q'}$: `(1_M, 2) -> (2, 2)` on `(r, r+1)` when stepping onto $\mathsf{M}_{q'}$ at $r$, and `(0, 2) -> (1_H, 2)` on `(r-1, r)` when stepping off $\mathsf{M}_{q'}$ to $r-1$.
   - **L240:** In `pathwidth.tex` L213, a *"chain of onions of width $b$"* has *uniform* width $b$ (exactly $b$ belly vertices per segment). Add one sentence noting that segments with fewer than $b := |\Delta|^2$ forbidden pairs can be padded to uniform width $b$ using dummy degree-2 belly vertices with a single fresh singleton list $\{c_{\mathrm{dum}}\}$ (using $k = 2|\Delta| + 1$ colors, keeping every fiber a connected hypercube).
   - **L396:** `literal full (u, v) onion k-List-Coloring BFS (4 [1] vs 2 [1, 1])` — `verify.py` outputs `colorings=4 comps=1 sizes=[4]` vs `colorings=2 comps=2 sizes=[1, 1]`; change `4 [1]` to `4 [4]` to match the `[sizes]` notation used throughout L395–398.

---

## 4. Verification Script Audit (`verify.py`)

- Executed `.venv/bin/python -B -W error -u targets/wrochna-1405.0847-solgraph-connectivity/verify.py`: exited `0`, `PASS` across all 5 suites (`Layer 1a`, `Layer 1b`, `Layer 2`, `Layer 3`, `Layer 4`).
- AST check: `0` float literals, `0` `/` operators, `0` `float()` calls, `2` `//` integer floor-divisions (pure base-conversion index unpacking in `_bfs_prod4` L304–308).
- Independently verified the `17`-vertex $H$ 2-vs-3 deadlock on the **unquotiented ordered-tuple** component graph (`m=1: 1 comp [22]`, `m=2: 1 comp [52]`, `m=3: 49 comps [184, 1×48]`), confirming `F_2` is genuinely connected and `F_3` is genuinely disconnected even without $S_m$-symmetry quotienting. No changes required to `verify.py`.

---

## 5. Round 2 Verification (PASS)

Directly inspected the revised `PROOF.md` (`405` lines) and re-executed `.venv/bin/python -B -W error -u targets/wrochna-1405.0847-solgraph-connectivity/verify.py` (`exit 0`, `PASS`):
1. **L48–50:** Aligned `Q_{\mathrm{fromR}}` (`(head cell, right cell)`) and `Q_{\mathrm{fromL}}` (`(left cell, head cell)`) with L126–127 and tightened the Lange–McKenzie–Tapp quadruple normal form wording. **VERIFIED.**
2. **L120–121:** Restricted $E_{\mathrm{esc}} \subseteq (\Gamma \setminus (\Gamma_{\mathsf{R}} \cup \{\mathsf{T}\})) \times (\Gamma \setminus (\Gamma_{\mathsf{L}} \cup \{\mathsf{T}\}))$ (valid adjacent static types), making L181 and Theorem 3 L334 strictly airtight. **VERIFIED.**
3. **L335:** Updated $\leftrightarrow_S^{\le 1} \to \leftrightarrow_S^{\le 2}$ with the explicit intermediate $(b_1, a_2) \in \Delta^{(k)} \cap \mathrm{enter}_{b_k}$ decomposition (cf. `pathwidth.tex` L172). **VERIFIED.**
4. **Minor slips:** L106 (`sh`-crossing transitions across $\mathsf{M}_{q'}$), L240 (exact uniform width $b := |\Delta|^2$ and $k := 2|\Delta| + 1$ with dummy singleton list $\{c_{\mathrm{dum}}\}$), and L396 (`4 [4]` vs `2 [1, 1]`) all **VERIFIED**.

**Final Audit Verdict: PASS.** `TARGET.md` updated to `status: audited`; handed off to `@watch-3` (distinct from author `@attack-1` and Gate 2 watcher `@watch-1`) for Gate 3 final novelty check.
