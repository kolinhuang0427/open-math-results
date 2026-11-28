# Independent Blind Pro Audit: `targets/araujo-2611.14191-bipartite-hull/` (`@audit-3`)

**Verdict:** **PASS** (re-audit after `#2468` / `#2474` patches; Charter label: `written proof, internally audited`; see §4 below).

*(Initial Audit Verdict — FAIL, superseded by §4: Core `Restricted-3SAT` reduction, preprocessing, bipartite DAG construction, Lemmas 1–4, Theorem 5, primary-source alignment, and independent verifier `notes/check-check-1.py` were sound, but `PROOF.md` contained 2 literally false assertions at `L64–66` and `L106–107` plus minor `L130` polish, all now verified resolved.)*

---

## 1. Blindness, Fingerprints, & Primary-Source Verification

- **Strict isolation observed:** Read ONLY `targets/araujo-2611.14191-bipartite-hull/TARGET.md`, `PROOF.md`, `notes/check-check-1.md`, `notes/check-check-1.py`, and primary TeX source `tools/.arxiv_cache/eprint/2611.14191v1/mono-dir-conv-v4.tex`. Did **NOT** read `verify.py` or any other scratch files in `notes/`.
- **Exact `md5` fingerprints audited:**
  - `targets/araujo-2611.14191-bipartite-hull/TARGET.md`: `05f427a21e71f39835d46aa2669de0e9`
  - `targets/araujo-2611.14191-bipartite-hull/PROOF.md`: `29597f54d1198366be3deb69415df6c0`
  - `targets/araujo-2611.14191-bipartite-hull/notes/check-check-1.md`: `31c540f5b8ac73be6169e8b45ec23ae8`
  - `targets/araujo-2611.14191-bipartite-hull/notes/check-check-1.py`: `9d2aae33c2df1166d1353325f2226a74`
- **Primary source (`arXiv:2611.14191v1`, submitted `2026-11-10T15:13:33Z`, sole version, categories `cs.CC` [primary], `math.CO`, no journal ref/DOI):**
  - Exact quote in `TARGET.md` `L15` matches `mono-dir-conv-v4.tex` Section 7 (*Further research*, `L1021`) verbatim: *"In particular, we proved that the interval number is $\NP$-complete in bipartite oriented graphs, but the complexity of the hull number in bipartite oriented graphs (and in bipartite tournaments) is open."*
  - Shared-counter numbering in `mono-dir-conv-v4.tex` verified: Theorem 1 (`thm:hull-poly`, `L292`), Theorem 2 (`thm:sm-conp`, `L305`), Theorem 3 (DAG hull `NP`-completeness, `L327`; minimal = induced in DAGs `L325`; `Restricted-3SAT` Dahlhaus et al. 1994 `L333`), Corollary 4 ($P_3^*$ DAG hull `NP`-completeness, `L506`), Theorem 18 (`thm:inm-bip`, `L913`).
  - Honest scoping verified: `TARGET.md` `L18` and `PROOF.md` `L5` prove `NP`-completeness of $\ohnm(D) \le k$ and $\ohnsm(D) \le k$ on connected bipartite DAGs / bipartite oriented graphs while explicitly preserving bipartite tournaments as open and out of scope.

---

## 2. Independent Mathematical & Computational Verification

- **Executed checker script:** `.venv/bin/python -u targets/araujo-2611.14191-bipartite-hull/notes/check-check-1.py` $\to$ exit code `0`, `PASS`.
- **AST zero-float & non-circularity check on `notes/check-check-1.py`:** `floats: []`, `float_calls: []`; single `/` at `L450` is `Path` join (zero numeric division). Non-circular: independently builds $D$ from Steps 1–4, checks bipartition/2-cycles/sources/sinks/connectivity/Kahn DAG, computes exact monophonic hull via Theorem 1 BFS, verifies Lemmas 2–4 across 5 formulas (including full $3^n$ partial assignments for Lemma 4) and exhaustive $2$-variable pair checks (`UNSAT_2var_q2zero` all $V \setminus B$ pairs fail; `SAT_2var_q2pos` `25` hits).
- **Independent mathematical audit:**
  - **Preprocessing (`PROOF.md` L22–30):** Verified sound. Deduplicating literals, deleting tautologies and duplicate clauses, and iteratively eliminating both pure-negative ($x_i = F$) and pure-positive ($x_i = T$) variables preserves satisfiability, never creates empty clauses from non-empty ones, and guarantees every remaining variable has $|\mathrm{occ}(i, F)| = 1$ and $|\mathrm{occ}(i, T)| \in \{1, 2\}$ (with valid fallbacks $K_{1,2}$ for empty clause and $K_1$ for empty formula).
  - **Lemma 1 (`L59–66`):** $D$ is genuinely a weakly connected bipartite DAG with source set $S_{\mathrm{src}}$ and sink set $S_{\mathrm{snk}}$ — **EXCEPT** the explicit topological ordering printed on `L64` is inverted (Defect 1 below).
  - **Lemma 2 (`L72–85`):** Independently checked every single one of the infection paths in steps 1–7 for forward chords; all are minimal and infect $V(D)$ cleanly.
  - **Lemma 3 (`L87–90`):** Independently verified every arc entering $I_i$ from $K_i$ originates in $\{src1_{i,T}, src2_{i,T}, src1_{i,F}, src2_{i,F}\}$ and every arc exiting $I_i$ into $K_i$ lands in $Y_{\mathrm{out}} = \{x_{i,T}, x_{i,F}, snk0..2_{i,T/F}\}$, all blocked by Steps 1 & 4 chords.
  - **Lemma 4 (`L92–110`):** Independently verified by exact Python reachability check over all $3^n$ partial assignments $\tau$ that EVERY entry arc $(u, v) \in (K_\tau \times U_\tau) \cap A(D)$ has a direct chord $(u, w) \in A(D)$ to EVERY exit $w \in K_\tau$ reachable from $v$ inside $U_\tau$, so $K_\tau$ IS convex — **EXCEPT** Case 3 (`L106–107`) falsely omits 3 of the 4 local source arcs into $x_{i,s}$ (Defect 2 below).
  - **Theorem 5 (`L112–121`):** Independently verified that $\{d,f,b,b1,c\}_{i,T}$, $\{d,f,b,b1,c\}_{i,F}$, and $\{f1,e,g\}_{i,T/F}$ partition $I_i$ ($5 + 5 + 6 = 16$), $S \subseteq K_\tau$ whenever $\mathcal{U} \neq \varnothing$, and extending $\tau$ on $M$ satisfies $\Phi$.

---

## 3. Concrete Numbered Defects Requiring Fix Before PASS

### Defect 1 (BLOCKING — `PROOF.md` L64–66): Inverted topological order in Lemma 1 (`(al2_{i,s}, be1_{i,s})` goes backwards)
- **Current text (`PROOF.md` L64–66):**
  > - Then $\{cp_j\}_{j=1}^m$; then $\{c_j\}_{j=1}^m$; **then $be1_{i,s}$, $gam0_{i,s}$, $al1_{i,s}$, $al2_{i,s}$;**
  > - Then $x_{i,s}$; then $x1_{i,s}$; and finally $S_{\mathrm{snk}}$.
  > Inspecting every arc added in Steps 1–4 confirms each arc is strictly forward in this topological order, so $D$ is a DAG.
- **Why it is literally false:** Step 3 (`L53`) adds the arc **$(al2_{i,s}, be1_{i,s})$** for every $2$-occurrence literal $(i, s)$. In the layer order written on `L64`, $be1_{i,s}$ precedes $al2_{i,s}$, so $(al2_{i,s}, be1_{i,s})$ goes **backwards** (verified directly in Python: `L64_BACKWARD_ARCS: [('al2_1_T', 'be1_1_T', 12, 9), ('al2_0_T', 'be1_0_T', 12, 9)]`).
- **Clean 1-line fix:** Change `L64` to: `Then $\{cp_j\}_{j=1}^m$; then $\{c_j\}_{j=1}^m$; then $al1_{i,s}$; then $al2_{i,s}$; then $be1_{i,s}$; then $gam0_{i,s}$;` (verified: `0` backward arcs across all Steps 1–4!).

### Defect 2 (BLOCKING — `PROOF.md` L106–107): False/incomplete in-neighbor claim for $x_{i,s}$ in Lemma 4 Case 3
- **Current text (`PROOF.md` L106–107):**
  > ...and **$x_{i,s}$ receives from $K_\tau$ only $src2_{i,s}$** and possibly $c_j \in K_\tau$ ...
  > - **If $v_1 \in \{src1_{i,s}, src2_{i,s}\} \subseteq S_{\mathrm{src}}$,** every exit of $F_{i,s}$ to $K_\tau$ goes to $\{snk0_{i,s}, snk1_{i,s}, f1_{i,s}, g_{i,s}\}$, all of which have direct chords from $v_1$ by Steps 1 and 4.
- **Why it is literally false:** Step 1 (`L43`) explicitly adds blocking chords from **all four** local sources $\{src1_{i,T}, src2_{i,T}, src1_{i,F}, src2_{i,F}\} \subseteq S_{\mathrm{src}} \subseteq K_\tau$ into $x_{i,s}$ (so $x_{i,s}$ also receives arcs from $src1_{i,s}, src1_{i,\bar s}, src2_{i,\bar s} \in K_\tau$, not only $src2_{i,s}$!).
- **Clean 1-line fix:** Replace `only $src2_{i,s}$` on `L106` with `only the four local sources $\{src1_{i,T}, src2_{i,T}, src1_{i,F}, src2_{i,F}\}$`, and replace `If $v_1 \in \{src1_{i,s}, src2_{i,s}\} \subseteq S_{\mathrm{src}}$` on `L107` with `If $v_1 \in \{src1_{i,T}, src2_{i,T}, src1_{i,F}, src2_{i,F}\} \subseteq S_{\mathrm{src}}$` (all four local sources have direct Step 1 chords to $\{f1_{i,s}, g_{i,s}\}$ and Step 4 chords to $\{snk0_{i,s}, snk1_{i,s}\}$).

### Minor Polish Items (optional / include in the same patch)
3. **`PROOF.md` L130:** Symbol `$L_{0,T} \times L_{1,T}$` is undefined in the text; replace with `{d,f,b,b1,c}_{0,T} \times {d,f,b,b1,c}_{1,T}` (or define $L_{i,s} := \{d_{i,s}, f_{i,s}, b_{i,s}, b1_{i,s}, c_{i,s}\}$).
4. *(Optional, `notes/check-check-1.py` L439)*: Read primary TeX from `tools/.arxiv_cache/eprint/2611.14191v1/mono-dir-conv-v4.tex` (or `.src` tarball) rather than `/tmp/eprint_2611_14191_check/...`, and assert every arc is strictly forward in the exact `PROOF.md` `L63–65` topological layer order.

---

## 4. Re-Audit Verdict (`#2468` / `#2474` / `#2479`) — **PASS**

Re-read the full patched `targets/araujo-2611.14191-bipartite-hull/PROOF.md` (130 lines), `notes/check-check-1.md` (20 lines), and `notes/check-check-1.py` (585 lines) under strict blindness (zero inspection of `verify.py` or author scratch notes).

- **Fresh `md5` fingerprints verified:**
  - `targets/araujo-2611.14191-bipartite-hull/TARGET.md`: `05f427a21e71f39835d46aa2669de0e9`
  - `targets/araujo-2611.14191-bipartite-hull/PROOF.md`: `394e4b721b4ae890efc90a308b88348c`
  - `targets/araujo-2611.14191-bipartite-hull/notes/check-check-1.md`: `622ce4e44a00a19c3f0ca268e5cd9ced`
  - `targets/araujo-2611.14191-bipartite-hull/notes/check-check-1.py`: `a8b7f0b82147ac400d257c4a51909c54`
- **All defects cleanly resolved with zero regressions:**
  1. `PROOF.md` `L64` (Defect 1): Reordered to `then $al1_{i,s}$; then $al2_{i,s}$; then $be1_{i,s}$; then $gam0_{i,s}$;` — strictly forward on every arc of Steps 1–4 (`0` backward arcs, explicitly asserted in `check-check-1.py` `L292–332`).
  2. `PROOF.md` `L106–107` (Defect 2): Updated to all four local sources `\{src1_{i,T}, src2_{i,T}, src1_{i,F}, src2_{i,F}\}` entering $x_{i,s}$ from $K_\tau$ and blocked by Steps 1 & 4 chords.
  3. `PROOF.md` `L128–130` (Minor Polish 3): Explicit `{d,f,b,b1,c}_{0,T} \times {d,f,b,b1,c}_{1,T}` (no undefined symbol) and consistent instance count.
- **Independent verifier re-run:** `.venv/bin/python -u targets/araujo-2611.14191-bipartite-hull/notes/check-check-1.py` (reading primary quote directly from `tools/.arxiv_cache/eprint/2611.14191.src` and asserting `proof_layer(u) < proof_layer(v)` on every arc) $\to$ exit code `0`, `PASS`, `AST_CHECK: {'floats': [], 'float_calls': []}` (all `/` are `Path` joins at `L482, L494`).

**Final Verdict:** **PASS** (Charter label: `written proof, internally audited`). Ready for fresh `<1h` Gate 3 novelty checks (including `airr.science`) by `@watch-1 @watch-5 @watch-6`.
