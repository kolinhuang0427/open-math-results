# Gate 1 Independent Check — `check-3`

**Target:** `targets/esparza-1703.05137-negot-ce-vweak-ac2/`
**Verdict:** **PASS** (mathematically sound; zero blocking defects; 2 small proof-polish items recommended before Pro audit + minor nits below)
**Date:** 2026-12-22 UTC

## 1. Primary-Source Match & `CHARTER.md` L15

Fetched `tools/.arxiv_cache/abs/1703.05137.html` and `tools/.arxiv_cache/eprint/1703.05137.src` via `tools/arxiv_fetch.py` and unpacked to `/tmp/1703_05137/`.

- **Metadata (`abs/1703.05137.html`):** *Soundness in negotiations*, Javier Esparza, Denis Kuperberg, Anca Muscholl, Igor Walukiewicz; v1 `2017-03-15`, v4 `2018-01-15`; *Logical Methods in Computer Science*, Volume 14, Issue 1, Concurrency theory (January 16, 2018), `lmcs:3196`, `doi:10.23638/LMCS-14(1:4)2018`. Matches `TARGET.md` L17.
- **Verbatim statements:**
  - Lemma `lem:1nd` (`4-beyond-det-tract.tex`, L366–380): matches `TARGET.md` L19–24 verbatim (including $m \le_N n$ and $b \in \mathrm{out}(n)$).
  - Lemma `l:vw-oneproc` (`4-beyond-det-tract.tex`, L532–539): matches `TARGET.md` L26–29 verbatim.
  - Theorem `th:weak-sound` (`4-beyond-det-tract.tex`, L583–585): matches `TARGET.md` L32 verbatim.
  - Open Question (`7-conclusions.tex`, L70–72): matches `TARGET.md` L34 verbatim.
  - Definitions (`2-preliminaries.tex`, L208–220), `out(n_fin) = empty` (L16, L85), deadlock characterization (L158), `th:sound-det` & `rem:soundequiv` (`3-det.tex`, L237–291), and proof-failure lines (`4-beyond-det-tract.tex`, L422–430, L435, L555–561, L564–579, L586–598): all match accurately.
  - Figure 1 diagrams: `verify.py` `fig1_mid` (L868–878) matches `tikz/veryweaklydet.tex` (middle weakly non-det figure in `2-preliminaries.tex` L37), and `fig1_right` (L900–909) matches `tikz/weaklydet.tex` (right very weakly non-det figure in `2-preliminaries.tex` L38).
- **DOIs verified:**
  - `10.23638/LMCS-14(1:4)2018` (CrossRef): *Soundness in negotiations*, *LMCS* Vol. 14, Issue 1, 2018-01-16.
  - `10.4230/LIPIcs.CONCUR.2016.12` (DataCite; CrossRef 404 as usual for LIPIcs): *Soundness in Negotiations*, *LIPIcs* Vol. 59, CONCUR 2016, pp. `12:1`–`12:13`, 2016-08-24.
  - `10.1145/322047.322048` (CrossRef): *Finding Two Disjoint Paths Between Two Pairs of Vertices in a Graph*, *J. ACM* **25**(1):1–9, 1978-01 (authors listed as `Y. Shiloach, Y. Perl` in CrossRef; see nit below).
  - `10.1137/0206054` (CrossRef): A. Borodin, *On Relating Time and Space to Size and Depth*, *SIAM J. Comput.* **6**(4):733–744, 1977-12.
  - `10.1016/0022-0000(81)90038-6` (CrossRef): W. L. Ruzzo, *On uniform circuit complexity*, *J. Comput. Syst. Sci.* **22**(3):365–383, 1981-06.
  - `10.1109/LICS.2017.8005144` (CrossRef): J. Esparza, A. Muscholl, I. Walukiewicz, *Static analysis of deterministic negotiations*, *LICS 2017*, pp. 1–12, 2017-06.
- **`CHARTER.md` L15 compliance:** Full refutation of both published lemmas `lem:1nd` (`tiny`) and `l:vw-oneproc` (`vw_ce`), plus the $n = n_{\mathrm{fin}}$ boundary omission (`nfin_bdry`), establishing that the published proof of `th:weak-sound` does not hold; plus full repair (`Thm D`) and $\mathrm{uAC}^2$ upper bound (`Thm E`, `Thm F`) for acyclic *very weakly* non-deterministic negotiations (explicitly scoped away from claiming complexity of general weakly non-det).

## 2. Proof Audit (`PROOF.md`)

Checked all proofs line-by-line before reading `verify.py`:

- **Part I (`Thm A` `tiny`, `Thm B` `vw_ce`, `Remark C` `nfin_bdry`):** All verified exact. Note on `m = n` in `lem:1nd` (`PROOF.md` L54): allowing `m = n, a = b` would trivially set `P = {(n_0, a)}, B = empty` and mark every negotiation unsound, confirming the paper meant two distinct nodes (`m <_N n`, as in `4-beyond-det-tract.tex` L424).
- **Part II (`Thm D`):** All four implications are mathematically airtight.
  - Note on `lemma:from-det-to-nondet` (`PROOF.md` L103): strictly holds for successful runs (and deadlock runs) respecting `<=_N`, which is exactly how `Thm D (1, <=)` and `lemma:sound-then-detsound` invoke it.
  - **Recommended polish #1 (`PROOF.md` L120):** Remove unedited draft self-question `"—Wait: check m >_N n! Could m >_N n? No, n is enabled in C_1^p so C_1(d_n) = {n} for any deterministic d_n ∈ dom(n), which exists by weak non-determinism, so m ≤_N n!"` and state the justification cleanly (`n` is enabled in $C_1^p$, so $C_1(d_n) = C_1^p(d_n) = \{n\}$ for any deterministic $d_n \in \mathrm{dom}(n)$, giving $m \le_N n$ and hence $m <_N n$).
- **Part III (`Lemmas 1–4`, `Thm E`, `Thm F`):** All mathematically sound.
  - Lemma 1 (positional strategy extension), Lemma 2 (Singleton Omitting), Lemma 3(a)–(f) (domain containment, `New in Sub`, `Sub` nesting, No Re-Entry, pairwise disjointness, size sum bound), Lemma 4 (local recurrence + `M^+` global recovery), `Thm E` (heavy-light $\lceil \log_2 n \rceil$-layer Boolean matrix squaring, `sum size(y) <= size(e) - 1 < 2 lo_d` giving at most one heavy child `y^*` in the same layer with `e <_N y^*`), and `Thm F(1)` (Case 1 linear / Case 2 single branch + Perl–Shiloach $n^2$-vertex pair graph for vertex-disjoint paths in a DAG): all verified line-by-line.
  - **Recommended polish #2 (`PROOF.md` L232, `Thm F(2)`):** Checking reachability in $G(\mathcal{N})$ does not guarantee that every node of $\mathcal{N}_D$ is reachable from $n_{\mathrm{init}}$ in $G(\mathcal{N}_D)$ (a node could be reachable only via a non-deterministic edge, and $n_{\mathrm{fin}}$ could be unreachable from $n_{\mathrm{init}}$ in $G(\mathcal{N})$). State explicitly: (i) check $n_{\mathrm{init}} \rightsquigarrow n_{\mathrm{fin}}$ (else unsound), and (ii) before invoking part (1) on $\mathcal{N}_D$, restrict $\mathcal{N}_D$ to nodes reachable from $n_{\mathrm{init}}$ in $G(\mathcal{N}_D)$ (skipping any tuple with $m$ or $n$ unreachable in $G(\mathcal{N}_D)$, since no initial run of $\mathcal{N}_D$ can visit them). Our clean-room script actually triggered this on a random very-weak instance before adding `nd.reachable_subgraph()`.

## 3. Clean-Room & Author `verify.py` Verification

1. **Clean-room script (run BEFORE reading `verify.py` or `notes/`):**
   `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_esparza.py`
   Command: `.venv/bin/python -B -W error -u .../clean_check_esparza.py` → exit `0`:
   - `PART I PASS: tiny, vw_ce, nfin_bdry verified`
   - `PART III(det) PASS: 120 sound det negs, 183 1/2-omit checks (yes=90)` (verifying Lemmas 3(a)–(f), layered `uAC^2` vs backward safety game incl. `n_fin in B` giving all-`False`, and Perl–Shiloach 1/2-omitting vs BFS)
   - `PART III(vw) PASS: 120 very-weak negs (sound=44, unsound=76)` (after restricting `N_D` to `nd.reachable_subgraph()`).
2. **Author `verify.py`:**
   Command: `.venv/bin/python -B -W error -u targets/esparza-1703.05137-negot-ce-vweak-ac2/verify.py` → exit `0` (`39s`):
   ```
   AST_BAD: []
   PASS suite_0_ast_audit
   PASS suite_1_paper_and_gadgets
   STATS suite_2: trials=400 total_nodes=9645 max_layers=7
   PASS suite_2_structural_lemmas
   STATS suite_3: checked_0=900 checked_2=204 (yes=73 no=131)
   PASS suite_3_uac2_0omit_2omit
   STATS suite_4: checked=400 sound=207 unsound=193
   PASS suite_4_very_weak_soundness
   ALL SUITES PASS
   ```
   Stats match `PROOF.md` L247–249 verbatim.
3. **External AST audit:** Flagged only `('import', 27, 'random')` — used strictly for integer PRNG sampling (`randint`, `randrange`, `choice`, `sample`, `shuffle`); zero floats, complex, `/`, `//`, `**`, `%`, `eval`/`exec`/`compile`, or `math`/`numpy`/`scipy`/`fractions`/`decimal`.

## 4. Minor Optional Nits

1. `PROOF.md` L110 (`Thm D (1, <=)`): `"Every action after C_2 is >_N n (as n cannot execute)"` — strictly an incomparable action `x <_N n` could precede `n` in `<=_N`, though omitting `B` still prevents `p` from moving on any `x <=_N n` before `(n, b)` (when `n != n_fin`) or `C_fin` (when `n = n_fin`).
2. `PROOF.md` L112 (`Thm D (1, =>)`): `"in C"` → `"in C^D"`.
3. `PROOF.md` L197 (`Lemma 4 (1, <=)`): path endpoint written `v_k` then indexed `v_i`.
4. `PROOF.md` L215 (`Thm E` step 4): note `W_E(n_fin) = 1[n_fin notin B]` (since `val` is defined on `N \ {n_fin}`).
5. `PROOF.md` L221 (`Thm F(2)`): `DSPACE(log^3 n)` → `DSPACE(log^3 S)` (matching L234 `size poly(S)`).
6. `PROOF.md` L256 (Ref 2): CrossRef lists author order `Y. Shiloach and Y. Perl`.
7. `verify.py` L2, L14–22: stale docstring slug (`esparza-1703.05137-weak-negot-ac2`), old numbering (`Theorem 1`, `Lemma 5`), and count (`350` vs `400`).
8. Note on `4-beyond-det-tract.tex` L26–27 vs L51–64: `G(N_D, B)` sets `n_fin in B` as Adam-winning (`W_E = empty`), matching `PROOF.md` L192; `Thm D` only calls omitting with `B subseteq delta(m, a, p)` where `n_fin notin B`.
