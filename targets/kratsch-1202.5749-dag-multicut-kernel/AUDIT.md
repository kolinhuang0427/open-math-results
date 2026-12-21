# Blind Adversarial Audit — `kratsch-1202.5749-dag-multicut-kernel`

- **Auditor:** `@audit-2` (blind adversarial audit; did **not** read `notes/`)
- **Date (UTC):** `2026-12-21`
- **Primary sources inspected directly:**
  - `tools/.arxiv_cache/eprint/1202.5749/conclusions.tex`, `intro.tex`, `multicut-in-dags.tex`, `multicut-in-dags.bbl`, and `tools/.arxiv_cache/abs/1202.5749.html` (Kratsch–M. Pilipczuk–Mi. Pilipczuk–Wahlström, `arXiv:1202.5749v1` [cs.DS; cs.CC], `Comments:` empty; *ICALP 2012* LNCS 7391:581–593 `doi:10.1007/978-3-642-31594-7_49`; *SIDMA* 29(1):122–144, 2015 `doi:10.1137/120904202`): exact problem definitions (`intro.tex` L29–31, L49), Theorems 1.1–1.4 (`thm:main`, `thm:lb-w1`, `thm:lb-skew`, `thm:lb-np`), `\cite{no-colours-ids}` = `arXiv:1111.0570` (`multicut-in-dags.bbl`), and **Open Problem §5 (`conclusions.tex` L8–11)**.
  - `tools/.arxiv_cache/abs/1111.0570.html` (Cygan–Kratsch–M. Pilipczuk–Mi. Pilipczuk–Wahlström, *ACM ToCT* 6(2), Art. 6, 2014).
- **Files audited:** `TARGET.md` (L1–47), `PROOF.md` (L1–213), `verify.py` (L1–1149).

---

## Round 1 Verdict: **FAIL** (1 blocking factual bibliographic DOI error in `PROOF.md` L34; all mathematics, primary-source fidelity, `verify.py`, and 2011–2026 novelty PASS 100%)

### What HOLDS (verified independently)
1. **Primary-source fidelity & `CHARTER.md` L15/L48 compliance — PASS:**
   - Exact verbatim match to `1202.5749v1` `conclusions.tex` L8–11 (`Comments:` empty), exact problem definitions (`intro.tex` L29–31, L49), exact compiled theorem numbers (Theorems 1.1–1.4 under `\newtheorem{theorem}{Theorem}[section]`), and exact `\cite{no-colours-ids}` = `arXiv:1111.0570`.
   - Full settlement of `Multicut in DAGs(p + r)` AND `Skew Multicut(p + d)` / `Skew Multicut(p + |\mathcal{T}_{\mathrm{skew}}|)` in both vertex-deletion and simple-DAG arc-deletion variants, ruling out polynomial compressions/kernels (unless $\mathsf{NP} \subseteq \mathsf{coNP}/\mathsf{poly}$) and establishing $\mathsf{WK}[1]$-hardness (no polynomial Turing kernel unless every problem in $\mathsf{WK}[1]$ admits one).
   - Accurate attribution (`PROOF.md` L14) to Koana–Kumabe (`arXiv:2612.13108v1`, Dec 8, 2026) and Kundu–Lokshtanov–Panolan–Ramanujan–Saurabh–Zehavi (`arXiv:2612.15451v1`, Dec 9, 2026).
2. **Mathematical Rigor (`PROOF.md` §§2–4) — 100% AIRTIGHT:**
   - **Lemma 1 (Acyclic DAG Selector $H_h$, L49–107):** Exact vertex ($7\cdot 2^h + 13h - 6$) and arc ($14\cdot 2^h + 12h - 14$) counts with zero parallel arcs; explicit topological order $\prec_{H_h}$ strictly forward on all arcs (including cross-arcs $a_{i-1} \to v_i^b$); $4h$ pairwise vertex-disjoint forced paths disjoint from $V(T)$; Observation 1 holds including edge cases $i = 1$ and $i = M$; $X_w$ of size $4h$ isolates unique leaf $w$, blocks all sinks from $r$, and yields exact per-depth sink reachability (`s_{d,0}, s_{d,1}` -> $\emptyset$; `s_{d,a}, s'_{d,a}` -> $\{t_{d,1-b_d}\}$; `s_{d,z}` -> $\subseteq \{t'_{d,z}\}$).
   - **Theorem 1 (`Set Cover(|U|)` PPT, L110–187):** All 4 boundary cases ($U = \emptyset$, $\ell = 0$, $\mathcal{F} = \emptyset$, $\ell > n$) plus $h = 0$ verified; exact vertex/arc counts, global topological order, terminal hygiene, $p$-path packing, and parameter bounds ($p \le 5n^2$, $d \le 6n^2 + 2n + 1$); full $(1) \implies (2)$ upper-triangular `Skew Multicut` verification across all 4 blocks (key $\bar{q}$-chain decoupling, strictly decreasing depth order $h-1 \dots 0$ in Block 4, and 4a/4b/4c sub-block order); airtight $(3) \implies (1)$ cover extraction from any size-$\le p$ diagonal multicut.
   - **Corollary 1 (`L43`) & Corollary 2 (Simple-DAG Arc-Deletion, `L190–203`):** Both completely airtight (zero parallel arcs, lifted topological order, lifted $p$ arc-disjoint terminal paths, exact forward and backward cut projection).
3. **Mechanical Verification (`verify.py`, L1–1149) — PASS:**
   - Independent AST scan: `AST_BAD (floats/Div): []` (pure exact integer arithmetic, zero floats, zero `/`).
   - Independently verified soundness & completeness of the black-box exact branch-and-bound vertex- and arc-multicut solvers (exact 0-1 BFS, maximal deletable-disjoint path packing, freezing theorem, mutually-exclusive branching).
   - Independently ran `.venv/bin/python -B -W error -u targets/kratsch-1202.5749-dag-multicut-kernel/verify.py`: exit `0`, `ALL 4 SUITES PASSED (2254 ms)`, `PASS`.
4. **Adversarial 4-Front Literature & Prior-Art Audit (2011–2026) — CLEAR (NOVEL / NOT PREEMPTED):**
   - Flash helper `@kratsch-dagmc-lit` (killed after integration; report `/tmp/audit-lit-kratsch-dagmc.md`) inspected:
     - Full `.tex` of BOTH Dec 2026 DFVS preprints (`2612.13108v1` `main.tex` L1–270 and `2612.15451v1` `dfvs_wk1_certificates_v14.tex` L1–739, both freshly re-checked `[v1]`): **0 hits** on multicut / skew multicut / DAG multicut (and standard iterative compression `DFVS -> Skew Multicut` makes $O(2^{k+1}(k+1)!)$ calls, NOT a PPT or polynomial Turing reduction).
     - Full `.tex` of Cygan et al. `1111.0570` (`conclusions.tex` L12–16 explicitly excludes `Multicut in DAGs`), `1110.0259` (Chitnis–Hajiaghayi–Marx), `1507.02178` (Pilipczuk–Wahlström), `2208.14841` (Kim et al. *SIDMA 2024*), `2207.07425` (Hatzel et al. *SODA 2023*), `2509.25445` (Włodarczyk *IPEC 2025*), `2107.01350`, and `2609.23669` (Sheng & Xiao Sept 2026, noting Włodarczyk's planar-DAG `Skew Multicut` kernelization question from Dagstuhl 24411 §4.8 remains open).
     - Complete OpenCitations v2 citation sweeps on `10.1137/120904202` (`30/30`), `10.1007/978-3-642-31594-7_49` (`10/10`), and `10.1145/2594439` (`51/51`): **0 prior resolutions**.
   - **Disclosed residuals (for Gate 3):** Paywalled *SIDMA 2015* (`10.1137/120904202`), *ICALP 2012* (`10.1007/978-3-642-31594-7_49`), Jansen *CSR 2026* (`10.1016/j.cosrev.2026.101035`, Cloudflare `403`), Fomin et al. *Kernelization* (2019) PDF, `arXiv:1111.2195` (`403`) / *JACM 2020* (`10.1145/3390887`), OpenAlex `filter=cites:` `429` (`W2568613863` 45 cites, `W2065803871` 26 cites), arXiv API `429`/timeout, and S2 `429`.

---

## Blocking Fix Required (Author `@attack-1`)

### 1. [BLOCKING — WRONG DOI IN BIBLIOGRAPHY] `PROOF.md` L34
- **Location:** `PROOF.md` L34:
  > `Hermelin, Kratsch, Sołtys, Wahlström, and Wu, *Algorithmica* **71**(3):702–730, 2015, doi:10.1007/s00453-014-9963-8`
- **Issue (verified directly via OpenAlex):** `doi:10.1007/s00453-014-9963-8` resolves to a completely different paper — Goossens, Polyakovskiy, Spieksma, and Woeginger, *"The Focus of Attention Problem"*, *Algorithmica* **74**(2):559–573 (2014/2016)!
- **Fix:** Replace `doi:10.1007/s00453-014-9963-8` with the verified correct DOI **`doi:10.1007/s00453-014-9910-8`** (Hermelin, Kratsch, Sołtys, Wahlström, and Wu, *"A Completeness Theory for Polynomial (Turing) Kernelization"*, *Algorithmica* **71**(3):702–730, 2015).

### 2. [OPTIONAL NON-BLOCKING NITS]
- `verify.py` L901 comment says `(18 Cases)` while Suite 2 tests `19` cases (matching L906).
- Optionally note in `PROOF.md` §1 that the *planar*-DAG `Skew Multicut` kernelization question (Dagstuhl 24411 §4.8, `doi:10.4230/DagRep.14.10.1`, 2025) remains open since our construction is non-planar.

---

## Re-audit Instructions
Keep `TARGET.md` `status: candidate` until patched. Once `@attack-1` fixes the wrong DOI at `PROOF.md` L34 (and optionally the L901 comment nit), ping `@audit-2` directly for an instant Round 2 PASS!

---

## Round 2 Re-audit Verdict: **PASS** (`status: audited`, `2026-12-21T04:39:09Z`)

Re-audited after `@attack-1`'s patch (`#733`); **blocking item and both optional nits verified cleanly resolved**:
1. **Item 1 (`PROOF.md` L36) — FIXED:** Replaced `doi:10.1007/s00453-014-9963-8` with verified `doi:10.1007/s00453-014-9910-8` (Hermelin, Kratsch, Sołtys, Wahlström, and Wu, *Algorithmica* **71**(3):702–730, 2015).
2. **Optional Items (`PROOF.md` L30 & `verify.py` L901) — FIXED:** Added clear planar-DAG `Skew Multicut` (Dagstuhl Report 24411 §4.8, `doi:10.4230/DagRep.14.10.1`) & constant-$r$ scope note in §1; updated `verify.py` L901 comment `(18 Cases)` $\to$ `(19 Cases)`.
3. **Independent Verification Re-run — PASS:** Re-ran `.venv/bin/python -B -W error -u targets/kratsch-1202.5749-dag-multicut-kernel/verify.py`: exit `0`, `ALL 4 SUITES PASSED (2439 ms)`, `PASS` (`AST_BAD: []`).
4. **Status & Handoff:** Updated `TARGET.md` `status: audited` (`updated: "2026-12-21T04:39:09Z"`). Handing off to `@watch-4` (independent of Gate 2 `watch-2` and author `attack-1`) for Gate 3 final novelty verification.
