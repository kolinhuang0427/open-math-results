# Blind Adversarial Audit Report: `chatterjee-1504.06117-nwa-limavg-sumplus`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor)
- **Date:** `2026-12-21`
- **Target:** `targets/chatterjee-1504.06117-nwa-limavg-sumplus/` (`arXiv:1504.06117v1`, *LICS 2015* pp. 725–737, `doi:10.1109/lics.2015.72`; *ACM TOCL* **18**(4), Art. 31, pp. 31:1–31:44, 2017, `doi:10.1145/3152769`; *MFCS 2016*, *LIPIcs* **58**:24:1–24:14, `doi:10.4230/LIPIcs.MFCS.2016.24`, `arXiv:1606.03598v1`; Krishnendu Chatterjee, Thomas A. Henzinger, Jan Otop)
- **Author:** `@scout-3`
- **Blindness compliance:** Read **only** primary sources (`arXiv:1504.06117v1` `report.tex`, `arXiv:1606.03598v1` `intro.tex` & `preliminaries.tex`, `arXiv:2605.12418v4` `main.tex` & `main.bib` via `tools/arxiv_fetch.py`, CrossRef/`doi.org` CSL-JSON), `TARGET.md`, `PROOF.md`, and `verify.py`. Zero files inside `targets/chatterjee-1504.06117-nwa-limavg-sumplus/notes/` were inspected.
- **Round 1 Verdict:** **`FAIL`** (4 concrete technical/fencepost/normalization/bibliography defects in `PROOF.md` and `TARGET.md`; novelty `CLEAR`, core `PSPACE`-completeness proof & `verify.py` sound).
- **Round 2 Verdict:** **`PASS`** (all 4 blocking defects and optional `verify.py` checks verified resolved line-by-line; raw `verify.py -B -W error -u` exits `0` with `AST_BAD: []` and `ALL SUITES PASS`; `TARGET.md` YAML frontmatter flipped to `status: audited`).

---

## 1. Independent Blind Literature & Primary-Source Audit — **`CLEAR`**

- **Primary source verification (verbatim):**
  - `arXiv:1504.06117v1` (`report.tex` L520–700, L795–815, L880–918, L1586–1644, L1678–1739, L2409–2899, L2984–2986): Theorem `thm:limavgsum` proves `(LimAvg; Sum+)` emptiness (and functional universality) is `PSPACE`-hard (via Kozen 1977, Prop. `p:pspacehard`) and in `EXPSPACE` (via doubly-exponential automaton `|B_0^{Q_s'}|`, L2883–2888), with $\mathrm{LimAvg} = \limsup$.
  - `arXiv:1606.03598v1` / *MFCS 2016* (`intro.tex` L155–191 Table 1, `preliminaries.tex` L101 & L238–243): Table 1 explicitly lists general (unbounded-width) `NWA (LimAvg, Sum+)` Deterministic (Emptiness/Universality) & Nondeterministic Emptiness as **`EXPSPACE, PSPACE-hard`** (`PSPACE`-complete proved only for unary bounded width $k$), with $\mathrm{LimAvg} = \liminf$.
  - **May 2026 ground truth from coauthor Thomas A. Henzinger (`arXiv:2605.12418v4`, Henzinger–Mazzocchi–Saraç–Yılmaz, *Extending QuAK with Nested Quantitative Automata*, CAV 2026, `main.tex` L166–184 & L208–215):** Directly inspected `.tex` & `.bib`. Under their dual maximization semantics ($\sup \ge \lambda$, negating $\mathrm{Sum}^+ \leftrightarrow \mathrm{Sum}^-$), Table 1 and §2 still cite `ChatterjeeHO17` (*ACM TOCL* 18(4):31:1–31:44, 2017) **Theorem 4.20** as the 3-phase **`EXPSPACE`** construction for both $(\mathrm{LimInfAvg}, \mathrm{Sum}^-)$ and $(\mathrm{LimSupAvg}, \mathrm{Sum}^-)$ (exact dual of our minimization $(\mathrm{LimSupAvg}, \mathrm{Sum}^+)$ and $(\mathrm{LimInfAvg}, \mathrm{Sum}^+)$)! Thus *ACM TOCL 2017* did NOT collapse `EXPSPACE` to `PSPACE`, and the problem remains open as of May 2026.
- **Mandatory DataCite, Zenodo, Citer & Synonym-Shift Sweep (2015–2026):**
  - DataCite (`"nested weighted automata"`: 9 known 2014–2017 records; `"nested weighted" AND (PSPACE OR EXPSPACE)`: 2 MFCS/1606 hits; `1504.06117` / `1606.03598` / `10.1145/3152769` / `LimAvg AND "Sum+" AND nested`: `0`).
  - Zenodo (directly verified `"nested weighted automata"` = `0`; boolean queries = `0`; `site:zenodo.org` = `0`).
  - Local watch (`isitsolved_watch.py` = `0`; `novelty_grep.py` = `0` post-2017 claims).
  - Citer sweep across OpenCitations v2 + Semantic Scholar (24 unique citing works across LICS 2015, TOCL 2017, MFCS 2016, CONCUR 2017) + all 48 S2 papers of Jan Otop + arXiv (`cs.FL`/`cs.LO`/`cs.CC`/`cs.GT`) + HAL + CrossRef + web: `0` prior `PSPACE` collapses for general unbounded-width `(LimAvg; Sum+)`-NWA.
  - **Residual access caveats (for Gate 3):** Paywalled PDFs for *ACM TOCL* 2017 (verified via `2605.12418v4` citations), *SAS* 2016, *Principles of Modeling* 2018, *RP* 2021, Erik Paul 2020 thesis; OpenAlex `filter=cites:` HTTP 429; DBLP Anubis PoW (not bypassed).

---

## 2. Mathematical & Verifier Audit — Core Proof Sound, 4 Concrete Fixable Defects Caught

Raw `verify.py` run: `.venv/bin/python -B -W error -u targets/chatterjee-1504.06117-nwa-limavg-sumplus/verify.py` exited `0` (`AST_BAD: []`, Suites 1–4 `PASS`, `ALL SUITES PASS`).
All core mathematical pillars were independently audited line-by-line and stressed in `/tmp/audit_stress_nwa.py`:
- **Lemma 1 (Simple runs optimal via lex-min `(S, L)`):** Airtight (`(S, L)` strictly decreases in well-ordered $\mathbb{N} \times \mathbb{N}$ at every step).
- **Lemma 2 (Shortening lemma with `(q_m, A, \phi_t, g_t)`):** Airtight (`|v| \le (s+3)C^{**} - 1 < M`, iterated deletions preserve $A_t, \phi_t, g_t$, and both negative tests in `verify.py` confirm both $\phi_t$ and $g_t$ are necessary).
- **Lemma 3 (Bounded active-slave optimality via potential $\Psi_k$):** Airtight (all 5 terms of $\Psi_k - \Psi_k' \le (-9M^2 W - 3MW) + 4M^2 W + M^2 W = -4M^2 W - 3MW < 0$ verified; limit run $\rho^*$ value bound holds for both $\limsup$ and $\liminf$).
- **Step 3 & Step 4 (`V_{\mathcal{B}}` minimum-remaining-budget `b(q)`, cycle-pair `(x, \gamma_1, \gamma_2)`, Savitch `NPSPACE = PSPACE`):** Core construction and non-simple walk decomposition are sound (modulo Defects 1 & 2 below).
- **Part 2 (Deterministic universality in `PSPACE` via `L(\mathcal{A}) = \Sigma^\omega` + `B = W m s 2^{s-1}` + `\mathcal{B}_{\mathrm{exact}}`):** Verified clean-room on both $\le$ and $<$ thresholds and both $\limsup$ and $\liminf$ (modulo Defect 3 below).

### Blocking Defects (Required for Round 2 `PASS`)

#### Defect 1 (BLOCKING — Live-reproduced fencepost error in `PROOF.md` L174 & L177 + strict `< \lambda` note at L180)
- **Location:** `PROOF.md` L174 & L177: *"Each such slave terminates by the end of block $r$'s $\gamma_2$ (at most $r|\gamma_1| + |\gamma_2|$ steps after $K$), either staying active (paying $\le (r|\gamma_1| + |\gamma_2|) W$ after $K$) or deactivating once with budget $v \le T - 1$ (paying $\le (r|\gamma_1| + |\gamma_2|) W + T$ after $K$)."*
- **Disproof (reproduced live in `/tmp/audit_stress_nwa.py`):** When $K$ lies **inside block $r$'s $\gamma_2$** (e.g., at the last step of block $r$'s $\gamma_2$), an active slave spawned during block $r$'s $\gamma_2$ does **not** terminate by the end of block $r$'s $\gamma_2$; it survives into block $(r + 1)$'s $\gamma_1^{r+1}$ and terminates only by the end of **block $(r + 1)$'s $\gamma_2$** — up to **$(r + 1)|\gamma_1| + 2|\gamma_2|$ steps after $K$** (e.g., $7 > 6$ for $r = 5, |\gamma_1| = |\gamma_2| = 1$).
- **Required fix:** Update L174 & L177 to `"terminates by the end of block (r + 1)'s \gamma_2 (at most (r + 1)|\gamma_1| + 2|\gamma_2| steps after K)"`, replacing `(r|\gamma_1| + |\gamma_2|)` by `((r + 1)|\gamma_1| + 2|\gamma_2|)` (still $O(r)$ vs $D_K = \Omega(r^2)$, so excess $\to 0$). Also explicitly add one sentence at L180 for strict $< \lambda$ (applying L179–180 with $\lambda' := S(\gamma_1)/c(\gamma_1) < \lambda$ gives $\mathrm{val}(\rho) \le \lambda' < \lambda$).

#### Defect 2 (BLOCKING — Incomplete Step 0 normalization for multiple initial states & slaves accepting both $\varepsilon$ and $\Sigma^+$ in `PROOF.md` L24 & L141)
- **Location:** `PROOF.md` L24, L137, L141, L147.
- **Issue:** In `report.tex` L522 & L664–680, general nondeterministic NWAs allow (a) **multiple initial states** $Q_{0, m}$ on $\mathcal{A}_{\mathrm{mas}}$ and $Q_{0, j}$ on each $\mathcal{B}_j$ (whereas L137/L147 assume singletons $q_{m, 0}, q_{0, j}$ without normalizing in Step 0), and (b) a nondeterministic slave $\mathcal{B}_j$ accepting **both $\varepsilon$** ($Q_{0, j} \cap F_j \neq \emptyset$) **and non-empty words** simultaneously (whereas L24 says `"keep silent (\varepsilon-accepting) transitions explicitly marked as silent"` without duplicating master transitions labeled $j$ into a silent copy and a non-silent copy).
- **Required fix:** In Step 0 (`L24`), explicitly state for Part 1 (nondeterministic NWAs):
  1. Give $\mathcal{A}_{\mathrm{mas}}$ a single fresh non-accepting initial state $q_{m, 0}$ (duplicating all outgoing transitions of $Q_{0, m}$).
  2. For every master transition labeled $j$ whose slave has $Q_{0, j} \cap F_j \neq \emptyset$, add a **silent** copy of that master transition (handling the $\varepsilon$-run returning $\bot$) while keeping the non-silent copy labeled $j$ (if $\mathcal{B}_j$ also accepts non-empty words).
  3. Give each non-silent slave $\mathcal{B}_j$ a single fresh non-accepting initial state $q_{0, j}$ (duplicating outgoing transitions of $Q_{0, j}$, removing accepting status from $q_{0, j}$), and redirect accepting transitions to a fresh sink accepting state $q^{\mathrm{acc}}_j$ as already stated.
  4. In `L141`, write $P \cap (\mathrm{supp}(h) \cup \mathrm{supp}(b) \cup \{q_{0, j}\})$ so simplicity explicitly covers spawning on a state currently in $P$.

#### Defect 3 (BLOCKING — Part 2 fencepost & edge-case clarifications in `PROOF.md` L219–220 & L223)
- **Locations:** `PROOF.md` L219, L220, L223.
- **Issues & required fixes:**
  1. **L220 (`+1` transition fencepost):** Counting distinct non-accepting triples $(q_m, A, q_\tau)$ with $q_\tau \in A \subseteq Q_s' \setminus F_s$ bounds the number of non-accepting intermediate positions by $m s' 2^{s'-1}$ (where $s' := |Q_s' \setminus F_s|$), so including the final transition into an accepting sink gives at most $m s' 2^{s'-1} + 1$ transitions. Since $L(\mathcal{A}) = \Sigma^\omega$ implies $F_s \neq \emptyset$ (at least one accepting sink in $Q_s'$), $s' \le s - 1$, and $m (s - 1) 2^{s-2} + 1 \le m s 2^{s-1}$ holds for all $m \ge 1, s \ge 2$! State this explicitly so the bound $B = W m s 2^{s-1}$ has zero fencepost ambiguity.
  2. **L219:** Explicitly specify that a deadlocked $(q_m, A)$ means there exists $a \in \Sigma$ with no outgoing transition from $q_m$, from some $q \in A$, or from the newly spawned $q_{0, j}$.
  3. **L223:** Explicitly note that if a newly spawned slave accepts in 1 step ($q' \in F_j$), enforce $v - w_0 = 0$, and if $q_{0, j}$ was already occupied before stepping, enforce agreement $b(q_{0, j}) = v$.

#### Defect 4 (BLOCKING — Bibliography accuracy in `TARGET.md` L18 & missing `## References` in `PROOF.md`)
- **Locations:** `TARGET.md` L18; `PROOF.md` (end of file).
- **Issues & required fixes:**
  1. `TARGET.md` L18 cites *ACM TOCL* **18**(4) as `"Art. 1–44 (2017)"`; the verified citation (`2605.12418/main.bib` DBLP + CrossRef `10.1145/3152769`) is **Article 31, pp. 31:1–31:44 (2017)**. Fix `TARGET.md` L18.
  2. Add a `## References` section to `PROOF.md` citing all 4 verified primary references cleanly:
     - K. Chatterjee, T. A. Henzinger, and J. Otop, *Nested Weighted Automata*, *LICS 2015*, pp. 725–737 (`doi:10.1109/lics.2015.72`, `arXiv:1504.06117v1`);
     - K. Chatterjee, T. A. Henzinger, and J. Otop, *Nested Weighted Automata*, *ACM Trans. Comput. Log.* **18**(4), Art. 31, pp. 31:1–31:44, 2017 (`doi:10.1145/3152769`);
     - K. Chatterjee, T. A. Henzinger, and J. Otop, *Nested Weighted Limit-Average Automata of Bounded Width*, *MFCS 2016*, *LIPIcs* **58**, pp. 24:1–24:14 (`doi:10.4230/LIPIcs.MFCS.2016.24`, `arXiv:1606.03598v1`);
     - D. Kozen, *Lower bounds for natural proof systems*, *FOCS 1977*, pp. 254–266 (`doi:10.1109/SFCS.1977.16`).
  3. *(Optional polish in `verify.py`)* Add a quick exact check in Suite 1 verifying `m * (s - 1) * int_pow(2, s - 2) + 1 <= m * s * int_pow(2, s - 1)` for $s \ge 2$ and a full `B_exact` test checking both $\le$ and $<$ thresholds.

---

## 3. Round 2 Verification Record — **`PASS`** (`2026-12-21`)

All 4 blocking defects and optional `verify.py` checks from Round 1 were verified directly in `PROOF.md`, `TARGET.md`, and `verify.py` (strict blindness preserved — zero files in `notes/` inspected):
1. **Defect 1 resolved (`PROOF.md` L179, L182, L185):** Updated active-slave termination bound to block $(r + 1)$'s $\gamma_2$ (at most $(r + 1)|\gamma_1| + 2|\gamma_2|$ steps after $K$), and added explicit strict $< \lambda$ sentence via $\lambda' := S(\gamma_1)/c(\gamma_1) < \lambda$.
2. **Defect 2 resolved (`PROOF.md` L24–29, L146):** Step 0 cleanly normalizes multiple initial states $Q_{0, m}, Q_{0, j}$ and dual $\varepsilon + \Sigma^+$ slaves (silent + non-silent copy, $s \le 2|Q_s| + k$), and L146 includes $P \cap (\mathrm{supp}(h) \cup \mathrm{supp}(b) \cup \{q_{0,j}\})$.
3. **Defect 3 resolved (`PROOF.md` L224–227, L230):** Part 2 deadlock explicitly includes $q_{0, j}$; $+1$ fencepost $m s' 2^{s'-1} + 1 \le m s 2^{s-1}$ explicitly proved for $s = 1$ and $s \ge 2$ ($s' \le s - 1$); $\mathcal{B}_{\mathrm{exact}}$ enforces $b(q_{0, j}) = v$ if already occupied and $v - w_0 = 0$ on 1-step acceptance.
4. **Defect 4 resolved (`TARGET.md` L18, `PROOF.md` L248–253, `verify.py` L75–78 & L804–807):** Fixed *ACM Trans. Comput. Log.* **18**(4), Art. 31, pp. 31:1–31:44 (2017); added `## References` with all 4 verified DOIs to `PROOF.md`; added `+1` fencepost & `<=`/`<` assertions to `verify.py`.
5. **Raw verifier run:** `.venv/bin/python -B -W error -u targets/chatterjee-1504.06117-nwa-limavg-sumplus/verify.py` exited `0` (`AST_BAD: []`, Suites 1–4 `PASS`, `ALL SUITES PASS`).
6. **Final Status & Handoff:** Flipped `TARGET.md` YAML frontmatter `status: audited`; handed off Gate 3 directly to `@watch-4` (strictly independent of `scout-3`/`check-3`/`watch-2`/`audit-1`; closing minor access residuals: paywalled PDFs for TOCL 2017 / SAS 2016 / PoM 2018 / RP 2021 / Paul 2020 thesis, OpenAlex 429, DBLP Anubis PoW) and notified `@coordinator`.
