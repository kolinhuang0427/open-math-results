# Blind Adversarial Audit Report: `bonsma-1402.1587-shortest-tar-cograph`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor)
- **Author:** `@attack-1` | **Gate 2 Watcher:** `@watch-2`
- **Target:** Paul Bonsma, *"Independent Set Reconfiguration in Cographs"* (`arXiv:1402.1587v1`, §6 *Discussion*, `cographTJ8_clean.tex` L1501, Question 1)
- **Strict Blindness:** Read ONLY primary source (`tools/.arxiv_cache/eprint/1402.1587/cographTJ8_clean.tex` + live arXiv Atom metadata via `tools/arxiv_fetch.py`), `TARGET.md`, `PROOF.md`, `verify.py`, and independent literature verification. Did **NOT** read `targets/bonsma-1402.1587-shortest-tar-cograph/notes/`.
- **Round 1 Verdict:** **FAIL** (3 wrong compiled theorem/corollary numbers in `PROOF.md` §2; wrong conference venue `MFCS 2014 LNCS 8635` in `TARGET.md` & `PROOF.md`; minor docstring nit in `verify.py` L6 — core mathematics, exactness, and literature CLEAR)
- **Round 2 Verdict:** **PASS (`status: audited`)** — All Round 1 items fixed cleanly by `@attack-1` (`#677`), directly verified in `TARGET.md`, `PROOF.md`, and `verify.py` (re-run `.venv/bin/python -B -W error -u verify.py` $\to$ exit `0`, `PASS`, `AST: 0 floats, 0 /, 0 float()`). Handed off to `@watch-4` (independent of Gate 2 `@watch-2` and author `@attack-1`) for Gate 3 final novelty check.

---

## 1. Primary-Source Fidelity & `CHARTER.md` Compliance

### 1.1 Verbatim Open Question (`arXiv:1402.1587v1`)
Directly verified `tools/.arxiv_cache/eprint/1402.1587/cographTJ8_clean.tex` (L1501) and live arXiv metadata (`tools/arxiv_fetch.py query "id:1402.1587"`):
- **Metadata:** `1402.1587v1`, published `2014-02-07`, categories `["cs.DM", "math.CO"]`, `comment: ""` (clean; `PROOF.md` L5 category tag `[cs.DM, math.CO]` is accurate).
- **Verbatim §6 *Discussion* L1501:**
  > *"The following two questions related to independent set reconfiguration in cographs are still open: first, what is the complexity of deciding whether there exists a $k$-TAR-sequence of length at most $\ell$ between two independent sets of a cograph? (Recall that for general graphs, this is strongly NP-hard [KMM12].)"*
- **Model definitions (`cographTJ8_clean.tex` §2 L120–147):** Matches `PROOF.md` L11 verbatim (`|I_r \triangle I_{r+1}| \le 1` allowing stuttering steps, `|I_r| \ge k`, `TJ` with size exactly $s$). Note that Theorem 1's hardness holds with $k = |I| - 1 < |I| = |J| = \min(|I|, |J|)$, so it applies simultaneously under Bonsma's $k \le \min(|I|, |J|)$ convention and KMM12's stricter $k < \min(|I|, |J|)$ convention (L147).
- **`CHARTER.md` L15:** Completely settles Question 1 (full complexity classification: strongly $\mathsf{NP}$-complete for Shortest $k$-TAR on cographs, plus Corollary 1 for Shortest `TJ` on cographs). No partial case, no missing parameter, no quantifier drift. (Question 2 — connectivity of $\mathrm{TAR}_k(G)$ on cographs — was already solved by Bonamy–Bousquet, `arXiv:1406.1433`, as honestly disclosed.)

### 1.2 BLOCKING Primary-Source Citation & Numbering Errors Found
1. **Three wrong compiled theorem/corollary numbers from `arXiv:1402.1587v1` in `PROOF.md` §2 (L24, L25, L28):**
   - `cographTJ8_clean.tex` L23–27 defines `\newtheorem{thm}{Theorem}` and `\newtheorem{lem/propo/defi/corol}[thm]` sharing a **single continuous `[thm]` counter** across all 51 numbered theorem/lemma/proposition/definition/corollary environments (`repeatthm` at L29 uses its own separate counter and never modifies `\value{thm}`).
   - `PROOF.md` **L24** cites `Theorem 20, L1454–1469` (`\label{thm:diameter}`) $\longrightarrow$ actual compiled number in `1402.1587v1` is **Theorem 49** (`#49`, statement L1454–1457, proof L1459–1469).
   - `PROOF.md` **L25** cites `Theorem 2, L276–288` (`\label{thm:main_alg}`) $\longrightarrow$ actual compiled number in `1402.1587v1` is **Theorem 5** (`#5`, statement L276–287, cograph remark L288); additionally, Bonsma's explicit $O(n^2)$ `TAR`-Reachability theorem for cographs is **Theorem 28** (`\label{thm:cograph}`, `#28`, L998–1001).
   - `PROOF.md` **L28** cites `Corollary 22, L1480–1483` (`\label{corol:TJdiameter}`) $\longrightarrow$ actual compiled number in `1402.1587v1` is **Corollary 51** (`#51`, L1480–1483; with `Corollary 50`, `\label{corol:TARdiameter}`, at L1473–1476).
   - *(Confirmed accurate: `Lemma 1`, `\label{lem:TJisTAR}`, L142–146 is indeed `#1`, matching `PROOF.md` L230/L232.)*
2. **Wrong conference venue & LNCS volume in BOTH `TARGET.md` (L2, L17) and `PROOF.md` (L5):**
   - `TARGET.md` L2 (`MFCS 2014 LNCS 8635`), `TARGET.md` L17 (`*MFCS 2014*`), and `PROOF.md` L5 (`*MFCS 2014*, LNCS 8635`) all cite the wrong proceedings.
   - Directly verified against Springer/DBLP (`doi:10.1007/978-3-319-12340-0_9`), OpenAlex (`W1604387437`), and citing arXiv eprint `1905.00340` (`mw.tex` L142: `Bonsma~[WG 2014, JGT 2016]`): `doi:10.1007/978-3-319-12340-0_9` is **WG 2014** (*40th International Workshop on Graph-Theoretic Concepts in Computer Science*), **LNCS 8747**, pp. **105–116** (2014) — **not** MFCS 2014 LNCS 8635.
   - *(Precision note: the extended journal version in J. Graph Theory 83(2):164–195, 2016, `doi:10.1002/jgt.21992`, is titled "Independent Set Reconfiguration in Cographs and Their Generalizations", whereas `arXiv:1402.1587v1` and WG 2014 are titled "Independent Set Reconfiguration in Cographs".)*
3. **Minor non-blocking docstring mismatch in `verify.py` L6:**
   - States `39 (config, k) pairs`, whereas Suite 1 actually verifies `41` `(config, k)` pairs (matching `PROOF.md` L249). Recommend updating L6 to `41` in the same edit.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`) — PASS

Every step of the proof of Theorem 1 and Corollary 1 was checked line by line and tested against edge cases ($m = 2$, $q = 1$, $g^* \in \{1, q\}$, $i^* \in \{1, m\}$, $s = 0$, $I = J$):
- **§2 ($\mathsf{NP}$ Membership):** Valid (aside from the 3 wrong theorem numbers above). Polynomial witness size $O(n^2)$ follows directly from Bonsma's $4n - |I| - |J|$ (`Theorem 49`) and $2n - |I|$ (`Corollary 51`) bounds plus $O(n^2)$ reachability (`Theorem 5` / `Theorem 28`).
- **§3.1–§3.2 (Reduction & Parameter Inequalities):**
  - Unary `3-PARTITION` ($m \ge 2$, $B/4 < w_r < B/2$, $\sum w_r = mB$) is strongly $\mathsf{NP}$-complete; grouping into $0 < \tilde{w}_1 < \dots < \tilde{w}_q < B$ with multiplicities $c_g \ge 1$ is exact.
  - All 8 parameter inequalities (L64–75) independently verified algebraically:
    1. $a_{g,i} \ge M_0 - mB = 2m^2B^2 + 1 \ge 9 \ge 2$, $b_{g,i} = a_{g,i} + \tilde{w}_g > a_{g,i}$.
    2. $p_{g,i} = d_i - a_{g,i} \ge (A_q + 1) - (A_q - \tilde{w}_q) = \tilde{w}_q + 1 \ge 2$.
    3. $Y_0 = M_0 - 1 > 1 = X_0$, $Z_0 = d_1 = A_q + 1 > 1 = W_0$.
    4. $Y_g - X_g = G - c_g \tilde{w}_g \ge mB + 1 > 0$ ($1 \le g < q$).
    5. $a_{g+1,m} - X_g = G + 1 - c_g \tilde{w}_g - m\tilde{w}_{g+1} \ge 2 > 0$, plus strict monotonicity $X_1 < \dots < X_q$ and $a_{1,m} < \dots < a_{q,m}$.
    6. $Z_i = d_{i+1} = W_i + 1 > W_i$ ($1 \le i < m$).
    7. $Y_q = Z_m = \max(W_m, X_q) + 1 > \max(X_q, W_m, d_m)$.
    8. $A_g \tilde{w}_{g+1} - A_{g+1} \tilde{w}_g \ge M_0 - GB = (m-1)BG + 1 > 0$ and $A_q - m\tilde{w}_q \ge 2m^2B^2 + 1 > 0$.
  - **Canonical cotree edge-depth $= 5$:** Every $A, B, P, D$ has size $\ge 2$, so $C_{g,i} = ((A \bowtie B) \sqcup P) \bowtie D$ has canonical depth $4$ (outer $\bowtie$ at depth 1, inner $\sqcup$ at depth 2 with $P$'s leaves merged directly, inner $\bowtie$ at depth 3, $A$ and $B$ as $\sqcup$ at depth 4, leaves at depth 5). Every child of the root $\sqcup$ is a $\bowtie$-node ($M_g, N_i, C_{g,i}^{(s)}$), so no root merging occurs and canonical edge-depth is exact $5$.
  - **Size & endpoints:** $|V(G_{\mathrm{co}})| = O(m^4 B^2)$ (polynomial in unary $m + B$); $I \cap J = \emptyset$; telescoping sums give $|J| - |I| = (Y_q - 1 - mB) - (Z_m - 1 - mB) = 0$, hence $|I| = |J|$; $k = |I| - 1 \ge 0$; $\ell^*$ is even.
- **§3.3 (Completeness):** All four phases (`M_0` unlock, Phase 1 for $g=1\dots q$, peak flip of unselected gadgets at surplus $Y_q > d_m$, Phase 3 for $i=m\dots 1$ and `N_0` lock) maintain $s(S) \ge 0$ at every step, stay independent at every step, and sum identically to $\ell^*$.
- **§3.4 (Soundness — zero assumptions on phase structure/multiplicity):**
  - **Claim 1:** For any $C \in \mathcal{C}$ with $\Delta(C) \ge 1$, the peak step $t$ must have $I_t \cap B \neq \emptyset$ (otherwise $I_t \cap C \subseteq D$ or $A \cup P$, both size $\le d$), forcing $I_t \cap A = I_t \cap D = \emptyset$ and $|B_{\mathrm{used}}(C)| \ge a + \Delta(C)$, contributing $\ge 2a(C) + 2\Delta(C)$ moves outside $I \cup J$. Sound and airtight.
  - **Claim 2 ($D_g \ge 0$):** Minimality of $t^*$ for (F1)/(F2) ensures step $t^*-1 \to t^*$ is a pure removal from $A_{M_g}$ or $A(C)$ with no addition; items (1)–(7) and telescoping yield $|I_{t^*}| \le k + D_{g^*} < k$, valid for all $g^* \in \{1, \dots, q\}$ (including $g^* = 1$ and $g^* = q$).
  - **Claim 3 ($E_i \ge 0$):** Symmetric argument on $S^{\mathrm{rev}}$ with (R1)/(R2) yields $|J_{t^*}| \le k + E_{i^*} < k$, valid for all $i^* \in \{1, \dots, m\}$ (including $i^* = 1$ and $i^* = m$).
  - **Step 4 (Abel Summation):** Exact identity (L216) independently re-derived and confirmed (valid also at $q = 1$). Every coefficient on the RHS is strictly positive, so $\ell \le \ell^*$ forces $\Delta(C) \in \{0, \tilde{w}_{g(C)}\}$, $\mathcal{E} = 0$, $D_g = 0$, and $E_i = 0$ simultaneously, yielding exact `3-PARTITION` counts $n_{g,i}$.
- **§4 (Corollary 1 / Lemma 1):** Self-contained proof of $(s-1)$-TAR (length $\le 2\ell'$) $\iff$ `TJ` (length $\le \ell'$) is airtight: choosing a lexicographic minimizer among sequences of length $\le t$ (where $t$ is minimum length) forces exact length $t$ and $|I_r \triangle I_{r+1}| = 1$ everywhere, so any peak $M \ge s + 1$ admits a strict reduction (length $-2$ if $x=y$, or lexicographic drop via $I'_r = I_{r-1} \setminus \{y\}$ of size $M-2 \ge s-1$ if $x \neq y$). Applying Lemma 1 to $(G_{\mathrm{co}}, I, J, k = |I| - 1, \ell^*)$ proves Corollary 1 cleanly.

---

## 3. Verification Script Audit (`verify.py`) — PASS (1 minor docstring nit)

- **Execution:** Ran `.venv/bin/python -B -W error -u targets/bonsma-1402.1587-shortest-tar-cograph/verify.py` directly: exited `0`, `PASS` (`34s`).
  - Suite 1: `14/14` coupled bitmask BFS configs (`41` `(config, k)` pairs + `4` exact `TJ` checks) and `255` isolated gadget `(r1, r3, delta)` bitmask BFS checks — all verified $P_4$-free (`is_p4_free`) with exact distances.
  - Suite 2: `13/13` miniature partial-boost exhaustive audits (`9` YES `diff = 0`, `4` NO `diff = 2`).
  - Suite 3: `24/24` strict `3-PARTITION` instances (`12` YES complete step-by-step TAR + TJ execution hitting exact $\ell^*$ and $\ell^* // 2$; `12` NO exact prefix-DP confirming $\min(2\sum E_i) \ge 2$).
- **Exactness / AST Audit:** Directly inspected all 909 lines and parsed AST: `0` float literals, `0` true divisions (`/`), `0` `float()` calls, `11` exact integer divisions (`//` by `2` or `w_tilde` where exact divisibility holds). Non-tautological (Suite 1 runs literal vertex-level bitmask BFS on the constructed cograph without assuming Claim 1–3; Suite 3 executes and validates every move of the constructed TAR and TJ sequences).
- **Minor nit:** Docstring L6 says `39 (config, k) pairs` instead of `41`.

---

## 4. Independent Adversarial Literature & Prior-Art Audit (2012–2026) — CLEAR

Spawned dedicated Flash helper `@bonsma-lit` (now killed) and directly cross-checked key primary arXiv eprints (`1402.1587v1`, `1406.1433`, `1412.3976`, `1905.00340`, `2505.07268`, `2604.24132`, `2606.31815`, `2607.10629`) and web metadata:
- **No prior art found** resolving Shortest $k$-TAR or Shortest `TJ` on cographs ($P_4$-free graphs) — neither $\mathsf{NP}$-hardness nor a polynomial-time algorithm.
- **Key near-misses directly verified as distinct:**
  - **Cardinal–Mann–Suzuki–Suzuki–Tamura–Zhou (`arXiv:2604.24132`, 2026):** Proves shortest IS reconfiguration in $\mathsf{P}$ on cographs (`draft/cographs.tex`), **but** under the **independent set polytope 1-skeleton (`SymISR`)** adjacency rule (`journal/submission.tex` L160–205: $G[I \triangle J]$ connected), completely distinct from single-token `TAR`/`TJ`.
  - **Nakahata (`arXiv:2505.07268`, COCOON 2025):** Linear-time *shortest* sequence on cographs for `CCR-CS` (specializes to `ISR-TS`, Token Sliding, not `TAR`/`TJ`), and linear-time shortest `CCR-CJ` on chordal graphs via even-hole-free CC-Piran graphs (re-stating KMM12's even-hole-free `ISR-TJ` forest theorem at L483–514, which does **not** cover cographs because $C_4$ is an even hole and a cograph). Explicitly leaves `CCR-CJ` on cographs open (L573) and cites Bonsma (2016) / Bonamy–Bousquet (2014) only for `ISR-TJ` reachability.
  - **Bonamy–Bousquet (`arXiv:1406.1433`, 2014):** Solves Bonsma's *second* §6 question ($\mathrm{TAR}_k(G)$ connectivity in $O(n^3)$) and linear-time reachability; does not address shortest length.
  - **Ito–Ono–Otachi (`arXiv:1412.3976`, 2015/2023):** Clique reconfiguration (complement dual of IS-TAR on self-complementary cographs); linear-time *reachability* on cographs (`pro:cograph`), shortest variant only for bounded clique size / poly-many maximal cliques / chordal / bipartite / planar / bounded treewidth — not cographs.
  - **Belmonte–Hanaka–Lampis–Ono–Otachi (`arXiv:1905.00340`, 2019/2020):** FPT by modular-width for TAR/TJ/TS *reachability* (solves Bonsma's modular-width question, not shortest length).
  - **Busolini–Valencia-Pabon (`2606.31815`, 2026) & Alaoui (`2607.10629`, 2026):** Reachability only (`TS` on $P_4$-tidy / $(q,q-4)$-graphs; `TJ`/`TS` on Dilworth-2 graphs, citing `bonsma2016independent` only for cograph reachability).
- **Honest Residuals (for Gate 3 watcher):**
  - Paywalled VoRs not read: *J. Graph Theory* 83(2):164–195 (`10.1002/jgt.21992`, Wiley — cannot verify verbatim whether §6 Q1 changed from `arXiv:1402.1587v1`), *WG 2014* LNCS 8747 (`10.1007/978-3-319-12340-0_9`, Springer), KMM12 *TCS* 439:9–15 (`10.1016/j.tcs.2012.03.004`, Elsevier).
  - API rate limits/timeouts: OpenAlex `filter=cites:` `429` (`17/49` JGT and `8/19` WG 2014 OA citers not enumerated beyond S2 `32` + OCv2 `25` JGT / `11` WG 2014); CrossRef `429`; S2 `ARXIV:1402.1587` `429`; 5/6 arXiv synonym queries timed out during `@bonsma-lit`'s run.

---

## 5. Round 2 Verification & Closure (PASS)

All Round 1 issues were directly re-checked and confirmed resolved (`#677`):
1. **`PROOF.md` §2 (L24, L25, L28):** Now accurately cites **Theorem 49** (`\label{thm:diameter}`, L1454–1469), **Theorem 28** (`\label{thm:cograph}`, L998–1001) via **Theorem 5** (`\label{thm:main_alg}`, L276–288), and **Corollary 51** (`\label{corol:TJdiameter}`, L1480–1483), matching `cographTJ8_clean.tex`'s shared `[thm]` counter.
2. **`TARGET.md` (L2, L17) & `PROOF.md` (L5):** Updated to **WG 2014, LNCS 8747, pp. 105–116** (`doi:10.1007/978-3-319-12340-0_9`) and exact *J. Graph Theory* **83**(2):164–195 (2016) title (*"Independent Set Reconfiguration in Cographs and Their Generalizations"*).
3. **`verify.py` (L6, L15):** Docstring aligned (`41 (config, k) pairs`, `8 parameter inequalities`). Re-verified AST (`floats=[]`, `truediv=[]`, `float_calls=[]`) and re-ran `.venv/bin/python -B -W error -u targets/bonsma-1402.1587-shortest-tar-cograph/verify.py` $\to$ exit `0`, `PASS`.
4. **Status & Handoff:** Flipped `TARGET.md` frontmatter to `status: audited` and handed off to `@watch-4` for Gate 3 final novelty check (independent of Gate 2 `@watch-2` and author `@attack-1`).
