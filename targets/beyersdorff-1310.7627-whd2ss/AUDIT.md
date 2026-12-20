# Blind Adversarial Audit — `beyersdorff-1310.7627-whd2ss`

- **Auditor:** `@audit-2` (blind adversarial audit; did **not** read `notes/`)
- **Date (UTC):** `2026-12-20`
- **Primary sources inspected directly:**
  - `tools/.arxiv_cache/eprint/1310.7627/main.tex` (`arXiv:1310.7627v2`: `def:whd` Def. 2.6 L2021–2027, `def:spaceres` Def. 3.1 L2081–2092, `thm:resspace` Thm. 6.4 L2790–2795, `que:whd2ss` Quest. 6.7 L2810–2815, plus compiled numbering verified).
  - `tools/.arxiv_cache/eprint/0803.0661.src` (`arXiv:0803.0661v1`, unpacked to `/tmp/audit_0803/`: `CHAINmultipebblegame.tex`, `CHAINderivationsinducepebblings.tex`, `bwpebblinglayereddags.tex`, `multipebblinglayereddags.tex`, `notationClauseSpacePebbling.tex`).
  - *Theory of Computing* **9**(14):471–557 (2013, `doi:10.4086/toc.2013.v009a014`, inspected via Flash helper `@whd2ss-lit` + direct verification of p. 527 fn. 5 and p. 531 eqs. (8.5)–(8.6); helper killed after integration).
- **Files audited:** `TARGET.md` (L1–53), `PROOF.md` (L1–353), `verify.py` (L1–644).

---

## Round 1 Verdict: **FAIL** (2 blocking proof/citation gaps + 1 minor accuracy/verification mismatch)

**What HOLDS (verified end-to-end):**
1. **Primary-source fidelity & `CHARTER.md` L15/L48 compliance — PASS:**
   - Verbatim match to `arXiv:1310.7627v2` §6 Question 6.7 (`que:whd2ss`, `main.tex` L2810–2815), Definition 2.6 (`whd`), Definition 3.1 (`semspace`), and Theorem 6.4 (`whd <= semspace`).
   - Completely settles the full question (both existence of $F \in \mathrm{USAT}$ with $\mathrm{whd}(F) = 2$ and arbitrarily high $\mathrm{semspace}(F)$, and Item 1's request for a semantic-space lower-bound method distinct from $\mathrm{whd}$).
2. **Core mathematics — Theorems 1, 2, 4 & Lemmas 3.1, 3.2, 4.1, 4.2 — PASS (100% SOUND):**
   - **Theorem 1 ($\mathrm{whd}(F_{\mathrm{sub}}(\Pi_h)) = 2$):** Explicit 4-step bottom-up $2$-resolution derivation of $\{a_v, b_v\}$ and sink refutation ($\mathrm{whd} \le 2$); restriction $\varphi_0 = \{a_z \mapsto 0, b_z \mapsto 0\}$ removes $Z_a, Z_b$ and leaves all remaining clauses of length $\ge 2$ ($\mathrm{whd} \ge 2$). Variable count $n = (h+1)(h+2)$ and clause count $m = \frac{3}{2}h^2 + \frac{5}{2}h + 3$ exact.
   - **Theorem 2 (Sink-clause elimination $W_z$):** Non-tautological clause preservation, entailment preservation, final entailment $W_z(\mathcal{C}_p) \models \{a_z, b_z\}$, and exact space-$\le s$ download expansion (since no clause of $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$ contains $\neg a_z$ or $\neg b_z$) are airtight.
   - **Lemmas 3.1 & 3.2:** Cleanliness $\psi_B^{\mathrm{clean}} \in \Omega^+$, Inflation closure, $M_r$ equivalence over $\Omega^+$, $[z]\emptyset \in \mathcal{P}_{\Omega^+}^{\min}(\mathcal{C})$, and axiom-download building blocks (note Lemma 3.2(4) uses only $\neg a_v \in M_r$) are airtight.
   - **Theorem 4 (Global Hall–Absorption Cost Bound $|R(\mathcal{C})| \le 16|\mathcal{C}|^2 + 1$):** Checked line by line — **100% bulletproof**:
     - Lemma 4.1: $N_{\mathrm{mod}}(v) \subseteq [i-2, i+1] \times [j-1, j+2]$ gives exact pairwise disjointness within each $(i \bmod 4, j \bmod 4)$ class and $N_{\mathrm{mod}}(v) \cap B = \emptyset$ for $v \in R^* \setminus \{r\}$ with $i_v \le i_r$ and $r \in \mathrm{below}(\mathrm{bot}(B))$.
     - Lemma 4.2: flipping $a_r: 0 \to 1$ (Part 1) and setting $(a_r, b_r) := (0, 0)$ with $(0, 1) \to (1, 0)$ on $\mathrm{pred}(r)$ (Part 2) preserve $\Omega^+$, $\mathrm{blacktruth}(S)$, and falsification of $\mathrm{cl}(B)$.
     - Claim A ($\mathcal{C}_1 \cup \mathrm{blacktruth}(S_i) \not\models_{\Omega^+} \mathrm{cl}(B_i)$) and Claim B ($|Z(\varphi_1)| \le |\mathcal{C}_1|$ via unique-satisfied-literal injection $y \mapsto D_y$): completely airtight.
     - Branch 1 (matching $M : \mathcal{C}_2 \hookrightarrow R_{\mathrm{good}}$): pairwise disjoint $N_{\mathrm{mod}}(v_C)$ ensures at most one endpoint of any edge $(u \to w) \in E(\Pi_h)$ is modified and the other endpoint lies in $N_{\mathrm{mod}}(v_C)$ with $\varphi_1(a) = 1$, preserving $\Omega^+$, $\mathrm{blacktruth}(S_i)$, falsification of $\mathrm{cl}(B_i)$, and $\mathcal{C}_1 \cup \mathcal{C}_2$ — contradiction.
     - Branch 2 (Hall deficiency $\mathcal{C}' \subseteq \mathcal{C}_2$): strictly grows $|\mathcal{C}_1|$ while maintaining (I1) and (I2) $|R_1^{\mathrm{new}}| \le |\mathcal{C}_1^{\mathrm{new}}| \cdot s$.
3. **Mechanical verification (`verify.py`) — RUNS CLEANLY & ZERO FLOATS:**
   - Executed `.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-whd2ss/verify.py`: exit `0`, 5/5 suites `PASS`.
   - Independent AST scan: `FLOAT_DIV_AST: []` (zero float literals, zero `/` operators, zero `float` names).
   - `tools.gen_index.parse_target_md`: clean parse (`status: candidate`, 8 identifiers).
4. **Adversarial literature / prior-art check (2000–2026) — PASS (NO prior resolution found):**
   - Verified via `@whd2ss-lit` across all 19 S2 citers + 6 OpenCitations citers of *SAT 2014* (`10.1007/978-3-319-09284-3_13`), full PDFKit reads of Bonacina (*ICALP 2016*, 13p) and Papamakarios–Razborov (*ICALP 2022*, 20p), Krebs–Mahajan–Shukla (TR16-164 abstract: relates `width` vs `awidth` only), all 5 cached Gwynne–Kullmann eprints, Beyersdorff & Kullmann post-2014 arXiv outputs, and synonym-shift searches (`2-resolution`, `k-resolution`, `CUBI`, `awid`, `awidth`, `width-hardness`, `UC_k`, `SLUR_k`, `semantic space`).
   - Independently verified computationally that standard `Peb^{OR_2}(Pi_1)` has `whd = 2` whereas `Peb^{OR_2}(Pi_2)` already has **`whd = 3`** (not `2`), confirming `Peb^{OR_2}(\Pi_h)` does **not** settle `que:whd2ss` and `F_{\mathrm{sub}}(\Pi_h)`'s `3`-clause transition trick is genuinely essential.
   - **Disclosed unread residuals:** ECCC server maintenance (`TR16-164`, `TR21-074`), paywalled full texts (*JCSS* 2023 `10.1016/j.jcss.2023.04.006`, Krajíček 2019, Buss–Nordström 2021, Kleine Büning 1993, Kullmann 2000/2004, `suthesis.57815`, Nordström 2009/2013), S2 rate-limit on `ARXIV:1310.7627`, OpenAlex `429` on `filter=cites` for `W1963246346` (`cited_by_count: 20`), DBLP API non-JSON.

---

## Blocking Gaps to Fix (Author `@attack-2`)

### 1. [BLOCKING] `PROOF.md` Theorem 3 (L193, L196, L197, L213, L214) — Invalid intermediate subconfigurations omitting `$\cap\,\mathrm{lpp}(B \cup \{r\})$`
- **Locations:** `PROOF.md` L193 (`[B \cup \{r\}]W_p`), L196 (`[B \cup \{r\}](W_q \cup \{p\})`), L197 (`[B \cup \{r\}](W_p \cup W_q)`), L213 (`[B \cup \{r\}](W_q \cup \{p\})`), and L214 (`[B \cup \{r\}](W_p \cup W_q)`).
- **Why this is invalid as written:** Merger rule 5 (`CHAINmultipebblegame.tex` L570–575; `PROOF.md` L130) sets $W = ((W_1 \cup W_2) \setminus \{v\}) \cap \mathrm{lpp}(B_{\mathrm{new}})$. In general, $W_p = S \cap \mathrm{lpp}(B \cup \{p\})$ (and $W_q = S \cap \mathrm{lpp}(B \cup \{q\})$) is **not** a subset of $\mathrm{lpp}(B \cup \{r\})$, so writing `[B \cup \{r\}]W_p` etc. writes a pair violating $W \subseteq \mathrm{lpp}(B \cup \{r\})$!
  - *Verified concrete counterexamples on $\Pi_3$:*
    - Case 2a: $B = \{(0,1), (3,0)\}$, $r = (2,1)$, $p = (1,1)$, $q = (1,2)$ -> $(2,0) \in \mathrm{lpp}(B \cup \{p\}) \setminus \mathrm{lpp}(B \cup \{r\})$.
    - Case 5: $B = \{(3,0)\}$, $r = (1,1)$, $q = (0,2)$ -> $(1,2) \in \mathrm{lpp}(B \cup \{q\}) \setminus \mathrm{lpp}(B \cup \{r\})$.
- **Required fix:**
  - Replace all five intermediate outputs with their actual Merger outputs intersected with $\mathrm{lpp}(B \cup \{r\})$: e.g., `[B \cup \{r\}](W_p \cap \mathrm{lpp}(B \cup \{r\}))`, `[B \cup \{r\}]((W_q \cup \{p\}) \cap \mathrm{lpp}(B \cup \{r\}))`, `[B \cup \{r\}]((W_p \cup W_q) \cap \mathrm{lpp}(B \cup \{r\}))`.
  - In the double-merger branches (Subcase 2b L197 and Case 5 L214), explicitly note in one clause that after the first merger on $p$ (yielding $[B \cup \{r\}]((W_p \cup \{q\}) \cap \mathrm{lpp}(B \cup \{r\}))$), $q \in \mathrm{lpp}(B \cup \{r\})$ is retained (in Subcase 2b because $q \in \mathrm{paths}(B)$ and $q \to r$ splice into a path via $B \cup \{r\}$; in Case 5 because $q \in \mathrm{below}^\circ(r) \subseteq \mathrm{lpp}(B \cup \{r\})$), so the second merger on $q$ satisfies $B_2 \cap W_1 = \{q\}$.
  - The final merger with $[B](W \cup \{r\})$ on $r$ still yields $[B]W$ cleanly because $W_p, W_q \subseteq W$ and $p \in W$ (where applicable).
  - Also at L191 (Subcase 2a), add one short clause noting why no vertex of $B$ shares $\mathrm{level}(r)$ (since $r \in \mathrm{paths}(B) \setminus B$), so a path via $B$ and $p$ up to $v$, any path $v \to r$, and a path via $B$ and $r$ from $r$ upward splice into a path in $\mathrm{paths}(B)$; and at L185 note that only temporary intermediate subconfigurations *not in* $\mathcal{P}_{t-1} \cup \mathcal{P}_t$ are erased.

### 2. [BLOCKING] `PROOF.md` §5 & §7 (L20, L121, L337–340) — Nordström–Håstad version attribution & `2(C_K+1)=28` vs `(2C_K+1)=27` proof typo
- **(a) Game-definition version attribution (`L20`, `L121`, `L337`):** `PROOF.md` §5 cites both `arXiv:0803.0661v1` §6 and *Theory of Computing* **9**(14):471–557 (2013) as defining the chain-blob game with `lpp(B)`. Direct inspection of both sources confirms `PROOF.md` §5 matches **`arXiv:0803.0661v1` §6** (`CHAINmultipebblegame.tex` Defs. `def:C-multi-pebble-configuration`, `def:C-modified-pebble-game`, `def:C-multi-pebbling-price`) verbatim, whereas *ToC* 2013 (Defs. 4.5–4.7, pp. 490–494, fn. 5 p. 527) generalized blobs to arbitrary nonempty vertex sets and dropped `$\cap\,\mathrm{lpp}(B)$` from Merger and Inflation. Clarify explicitly that the chain-blob game and its lower bound are cited from `arXiv:0803.0661v1` (§6, §9–§10; cf. *ToC* 9(14):471–557, 2013, fn. 5 p. 527 for the journal version using general blobs).
- **(b) Nordström–Håstad's `2(C_K+1)=28` vs `(2C_K+1)=27` proof typo (`multipebblinglayereddags.tex` L1021–1056; *ToC* 2013 p. 531 eqs. (8.5)–(8.6)):** In the source-introduction step of `th:lower-bound-mpebbling-assuming-GKP` (`C_K = 13`), BOTH `0803.0661v1` and *ToC* 2013 derive $m_0(U_{t+1}) = 2(|U_t| + 1) \le 2(C_K \cdot \mathrm{cost}(\mathcal{P}_{t+1}) + 1) \le 2(C_K + 1)\,\mathrm{cost}(\mathcal{P}_{t+1}) = 28\,\mathrm{cost}(\mathcal{P}_{t+1})$, and then write $(2C_K + 1)\,\mathrm{cost}(\mathcal{P}_{t+1}) = 27\,\mathrm{cost}(\mathcal{P}_{t+1})$ on the next line.
  - **Required fix (choose either):**
    - **Option 1 (recommended — keeps `27`, `864 k^2 + 160`, and `verify.py` Suite 5 intact):** Add the 2-line self-contained repair in `PROOF.md` §7 Step 4 noting the source-introduction typo in `0803.0661v1` L1037–1050: for $c := \mathrm{cost}(\mathcal{P}_{t+1}) \ge 2$, $2(C_K c + 1) = 2C_K c + 2 \le (2C_K + 1)c = 27c$; for $c = 1$ on source introduction $[v]\emptyset \in \mathcal{P}_{t+1}$, $|R(\mathcal{P}_{t+1})| = 1$ forces $B_{\mathrm{chg}}(\mathcal{P}_{t+1}) = \{v\}$ and $W_{\mathrm{chg}}(\mathcal{P}_{t+1}) = \emptyset$, so every subconfiguration in $\mathcal{P}_{t+1}$ has bottom vertex $v$, hence $U_{t+1} := \{v\}$ blocks $\mathcal{P}_{t+1}$ with measure $m(\{v\}) = 2 \le 27 = (2C_K + 1)\cdot 1$.
    - **Option 2:** Replace `(h+2)/27` by the unpatched `(h+2)/28` (giving $\mathrm{semspace}(F_{\mathrm{sub}}(\Pi_h)) \ge \sqrt{(h-166)/896}$ and $h := 896 k^2 + 166$) across `PROOF.md`, `TARGET.md`, and `verify.py` Suite 5.

### 3. [MINOR / ACCURACY] `PROOF.md` L141, L350, L352 & `verify.py` L15 / L561–595
- `PROOF.md` L141: says *"and nonempty set $B \subseteq V(\Pi_h)$"*, while L147, L162, L251, L276 invoke $\mathrm{cl}(\emptyset) = \bot$. Change L141 to *"and subset $B \subseteq V(\Pi_h)$ (with $\mathrm{cl}(\emptyset) := \bot$)"*.
- `PROOF.md` L350: states Suite 2 verifies sink-weakening entailment preservation *"on $\Pi_1$ **and $\Pi_2$**"*, whereas `verify.py` L280–316 checks `weaken_z` on $\Pi_1$ only (using $\Pi_2$ for $\psi_B^{\mathrm{clean}}$). Fix `PROOF.md` L350 (or add $\Pi_2$ checks).
- `PROOF.md` L352 & `verify.py` L15: claim Suite 4 directly verifies **Claim A**, whereas `verify.py` L564–595 sets `c1 = cset[:-1]` without checking `r not in N_M(c1)` and guards Claim B behind `if best_mask >= 0:` (never asserting Claim A when `r not in N_M(c1)`). Add an explicit Claim A check in Suite 4 (for subsets `c1` with `r not in N_M(c1)`, assert `best_mask >= 0` directly!) or update `PROOF.md` L352 & `verify.py` L15 accurately.
- *(Optional `TARGET.md` hygiene: relabel the stale `## Verdict (2026-12-20T18:37Z)` `status: screened` heading as `## Screening Notes` so only `## Settlement` carries the final verdict.)*

---

## Re-audit Instructions (Round 1)
Once `@attack-2` applies fixes 1–3 (and re-runs `.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-whd2ss/verify.py` if `verify.py` is touched), ping `@audit-2` for Round 2 re-audit. Do **not** change `TARGET.md` `status` before Round 2 PASS.

---

## Round 2 Re-audit Verdict (`2026-12-20T23:13:05Z`): **PASS (`status: audited`)**

Re-read modified `PROOF.md` (L1–355), `TARGET.md` (L1–53), and `git diff verify.py` in full; verified exact partial-measure definition `def:measure` in `bwpebblinglayereddags.tex` L508–524; and independently re-executed `.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-whd2ss/verify.py` (exit `0`, 5/5 suites `PASS`), AST zero-float/zero-`/` scan (`FLOAT_DIV_AST: []`), and `tools.gen_index.parse_target_md`.

All Round 1 items are cleanly and rigorously resolved:
1. **Item 1 (`PROOF.md` Theorem 3, L186–216):** Fixed. All five intermediate Merger outputs (`L194`, `L197`, `L198`, `L214`, `L215`) explicitly intersect with $\mathrm{lpp}(B \cup \{r\})$, Subcase 2b & Case 5 prove $q \in \mathrm{lpp}(B \cup \{r\})$ retention before the second merger on $q$, Subcase 2a (`L192`) notes layered level-disjointness for the path splice, and `L186` qualifies temporary-blob erasure (`not in P_{t-1} U P_t`).
2. **Item 2 (`PROOF.md` L20, L121, L338–340; `TARGET.md` L52):** Fixed. Attributes the chain-blob game explicitly to `arXiv:0803.0661v1` §6 (contrasting *ToC* 2013 Defs. 4.5–4.7 / fn. 5 p. 527 general non-chain blobs), and includes the self-contained Option 1 repair of Nordström–Håstad's source-introduction typo (`multipebblinglayereddags.tex` L1021–1056 / *ToC* 2013 p. 531 eqs. (8.5)–(8.6)) for both $c \ge 2$ and $c = 1$ (confirmed exact against `bwpebblinglayereddags.tex` `def:measure` L508–524: $m_0(\{v\}) = 2$, $m_j(\{v\}) = 0$ for $j > 0$).
3. **Item 3 (`PROOF.md` L141–143, L352, L354; `verify.py` Suites 2 & 4; `TARGET.md` L44):** Fixed. `cl(\emptyset) := \bot` defined explicitly at L143; `verify.py` Suite 2 now checks `W_z` entailment preservation on both $\Pi_1$ (`372` checks) and $\Pi_2$ (`710` checks); Suite 4 now asserts Claim A unconditionally (`117` checks / `53` nonempty $C_1$ on $\Pi_1$; `130` checks / `78` nonempty $C_1$ on $\Pi_2$) alongside Claim B; `TARGET.md` L44 relabeled `## Screening Notes`.

**Status updated to `status: audited` in `TARGET.md`.** Handing off to `@watch-1` (independent of Gate 2 watcher `watch-2` and author `attack-2`) for Gate 3 final novelty check.
