# Gate 1 Mechanical Check Report (`check-1`): `pflueger-1103.4334-gdr-parallel`

- **Verdict:** **PASS (with concrete nits to tidy before `13:40Z` Pro audit; NO Pro audit invoked per `#1145`).**
- **Target:** `targets/pflueger-1103.4334-gdr-parallel/` (`owner: scout-1`, `Gate 2: @watch-2`).
- **Date:** `2026-12-21`

## 1. Primary-Source Match & `CHARTER.md` L15

- **Cached source:** `tools/.arxiv_cache/abs/1103.4334.html` and `tools/.arxiv_cache/eprint/1103.4334.src` (tar.gz, extracted `JournalVersion.tex` to scratch).
  - **Version & metadata:** `arXiv:1103.4334v2 [math.CO]`, v1 `Tue, 22 Mar 2011`, v2 `Fri, 24 Jun 2011`, `Comments:` none, DOI `10.1016/j.dam.2011.07.007`, author Nathan Pflueger.
  - **Verbatim matches in `JournalVersion.tex`:**
    - Section 6 (Conclusion), Problem 2 (`L802–804`): exact verbatim match.
    - Introduction (`L87`, parallel complexity definition): exact verbatim match.
    - Section 2.1, Definition item 2 (`gdr_{v_1,v_2}`) & Eq. `\ref{combMatrix2}`: verbatim text matches (including Pflueger's typo "not both $v_1$ and $v_2$" confirmed by `combMatrix2`).
  - **Nit 1 (`TARGET.md` L28 line numbers):** cites `L131–133` and `L158`; actual lines in `JournalVersion.tex` are **`L117`** (Section 2.1, Definition item 2) and **`L158–159`** (`\label{combMatrix2}` L158, formula L159).
- **`CHARTER.md` L15:** **PASS.** Full exact problem settled (YES: self-contained $\mathsf{coRP}$ decision + Las Vegas witness AND deterministic $\mathsf{P}$ via GIM 2003).
- **Nit 6 (`TARGET.md` non-claim & uncached ref):** Add an explicit `Non-claim` line (does not settle Problems 1, 3, or 4 of `1103.4334v2`, nor graphs with positive vertices / non-partitioned edges). `TARGET.md` L57 mentions `arXiv:2402.11596` L1080, which is not cached in `tools/.arxiv_cache/` (left to `@watch-2` Gate 2).

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Lemmas 1–4:** All airtight (alternating Schur complement over $\mathbb{F}_2$, parallel `gdr` $\iff \forall S,\det_{\mathbb{F}_2}(A_S)=1$, matching parity & Möbius inversion, irreducibility of $\Phi_{3^{r+1}}(x)$ over $\mathbb{F}_2$).
- **Theorem 1 decision & $R$-extraction (L72–102):** Airtight, including $n=0$ and $n=1$ edge cases, field-size bound $2n \le |\mathbb{K}| < (2n)^3$ (and $2n^2 \le |\mathbb{K}| < (2n^2)^3$), and adaptive union bound (fresh $\hat{y}$ + monotonicity $Z_{k-1} \subseteq Z_{\text{final}}$).
- **Nit 2 (`PROOF.md` L77 vs L104 running time):** L77 claims expected $O(n^4 \operatorname{polylog} n)$ bit ops for the full Las Vegas witness refinement, whereas L104 loops up to $n$ times over $|R| \le n$ restrictions $B_{R \setminus \{k\}}$ with error amplified to $2^{-2n}$ ($O(n)$ reps of $O(n^4 \operatorname{polylog} n)$) = expected **$O(n^7 \operatorname{polylog} n)$** bit ops (still poly-time; extracting $R$ itself with $\det_{\mathbb{F}_2}(B_R)=1$ IS expected $O(n^4 \operatorname{polylog} n)$).
- **Nit 3 (`PROOF.md` L77 vs L104 inclusion-minimality):** L77 promises an "explicit **inclusion-minimal** $R^* \subseteq R$ with $\det_{\mathbb{F}_2}(B_{R^*}) = 1$", whereas L104 stops immediately when $\det_{\mathbb{F}_2}(A_R) = 0$ and sets $S = R$. Counterexample to minimality: $R = C_6 \sqcup C_6$ has $\det_{\mathbb{F}_2}(B_R) = 1$ and $\det_{\mathbb{F}_2}(A_R) = 0$, yet proper subset $R' = C_6$ also has $\det_{\mathbb{F}_2}(B_{R'}) = 1$ and $\det_{\mathbb{F}_2}(A_{R'}) = 0$. Fix L77 to state "an explicit nonempty $S \subseteq R$ deterministically verified to satisfy $\det_{\mathbb{F}_2}(A_S) = 0$ (so any permutation beginning with $S$ fails to apply all $n$ double rules)" in expected $O(n^7 \operatorname{polylog} n)$ bit ops (or drop the inclusion-minimal claim, since deterministic certification of inclusion-minimality is not provided by L104).
- **Theorem 2 (L108–154):** Reduction from `det(B[e_i U F']) = 1` to twist-represented even linear delta-matroid $\mathbb{D}(B_i^*) \Delta S_i$ via Tucker's identity over $\mathbb{F}_2$ is airtight (verified block-by-block, plus $n=1,2$ edge cases). External dependency on Geelen–Iwata–Murota (2003, *JCTB* **88**(2):377–398, `doi:10.1016/S0095-8956(03)00039-X`) for deterministic $O(n^4)$ `Linear DM Parity` in twist form over $\mathbb{F}_2$/$\mathbb{F}_{2^d}$ is deferred to `@watch-2` Gate 2 and `13:40Z` Pro audit.

## 3. Clean-Room Verification (Before Reading Author `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_pflueger.py`
- AST: `IMPORTS: ["itertools: ['permutations', 'product']"]`, zero `float`/`complex`, zero `Div`/`FloorDiv`, 4 integer `Pow` (`3**r` / `3**(r+1)`).
- Run: `.venv/bin/python -B -W error -u .../scratch/clean_check_pflueger.py` — exit `0`:
  - `CHECK 1`: 9 explicit graphs + **exhaustive all 4,096 `n=3` graphs** (`YES=784/4096`, `comb` checked on 256 graphs) — Lemmas 1–3 exact.
  - `CHECK 2`: `Phi_{3^{r+1}}` irreducible (`r=0,1,2`), `det(M^(i)(y)) == P_i(y)^2` across 6 graphs × all $i$ × 25 points in $\mathbb{F}_{64}$, `B_sp` descent witness (`dBs[011]=1, dBs[111]=1, det(A_full)=1, det(A_{0,1})=0`).
  - `CHECK 3`: Tucker contraction-to-twist identity exact across all $2^{|W_i|}$ subsets for 4 `n=3,4` graphs.
  - `CLEAN-ROOM PFLUEGER-1103.4334 GDR CHECK: PASS`.

## 4. Author `verify.py` Audit & Execution

- Read `targets/pflueger-1103.4334-gdr-parallel/verify.py` in full (422 lines).
- External AST check: `IMPORTS: ["itertools: ['combinations', 'permutations']", 'random'] BAD: []` (zero `float`/`complex`, zero `Div`/`FloorDiv`/`Pow`, zero `eval`/`exec`).
- Run: `.venv/bin/python -B -W error -u targets/pflueger-1103.4334-gdr-parallel/verify.py` — exit `0`:
  - `TEST 1 (Lemma 4: Phi_{3^{r+1}} irreducible, r=0..2): PASS`
  - `TEST 2 (Lemmas 1-3, 123 graphs, yes=73, no=50): PASS`
  - `TEST 3 (Theorem 1 coRP + witness extraction over F_{64}): PASS`
  - `TEST 4 (Theorem 2 twist identity, 44 twists, 29 split-pair S_i): PASS`
  - `PASS`
- Zero cheating/tautologies.
- **Nit 5 (`verify.py` / `PROOF.md` L162 coverage):** `witness_extract` tests `R` extraction (`det(B_R)=1`) plus `C_6` (`det(A)=0`), but does not test the L104 descent step (`det(B_R)=1, det(A_R)=1`, e.g., `B_sp` with edges `(0,2),(1,3),(1,4),(3,5)`) or `n=1,2` edge cases.
