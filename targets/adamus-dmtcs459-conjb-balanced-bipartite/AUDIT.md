# Adversarial Audit Report (Pass 2): `adamus-dmtcs459-conjb-balanced-bipartite`

- **Auditor:** `audit-3` (blind Pro `auto` audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts about this target were not consulted)
- **Pass-1 timestamp (UTC):** `2026-12-25T22:59:26Z` (`NEEDS_FIX` — blocking `TARGET.md` `vor_url` / `source:` fixes)
- **Pass-2 timestamp (UTC):** `2026-12-25T23:03:16Z` (`PASS`)
- **Target directory:** `targets/adamus-dmtcs459-conjb-balanced-bipartite/`
- **Files audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` (none edited by auditor)
- **Primary source verified:** Janusz Adamus and Lech Adamus, *Ore and Erdős type conditions for long cycles in balanced bipartite graphs*, *Discrete Mathematics & Theoretical Computer Science* **11:2** (2009), pp. 57–70; compiled VoR PDF (`157,797` bytes, `14` pages, SHA-256 `e0842aad4c9416ac8847521679fb82e533d9afd3331061721c4cf2d66051004a`), Episciences VoR page (`https://dmtcs.episciences.org/459`), DOI redirect (`https://doi.org/10.46298/dmtcs.459`), Crossref API (`https://api.crossref.org/works/10.46298/dmtcs.459`), and arXiv API check of `arXiv:0711.4394v2`.
- **Verdict:** **`PASS`**

---

## 1. Pass-2 Verification of Fixes

Every blocking and non-blocking item raised in Pass 1 (`#3344`) has been cleanly resolved and re-verified:

1. **Canonical `vor_url` (`TARGET.md` lines 7 and 20):** Updated from `https://hal.science/hal-00988209v1/document` to canonical **`https://dmtcs.episciences.org/459`** (verified via `https://doi.org/10.46298/dmtcs.459` `HTTP/2 302` → `http://dmtcs.episciences.org/459`; direct VoR PDF `https://dmtcs.episciences.org/459/pdf`).
2. **Clean `source:` and `identifiers:` under `tools/gen_index.parse_target_md` (`TARGET.md` lines 5 and 10–13):** Inner backslash-escaped `\"` removed; verbose venue sentence moved to body prose (`received February 12, 2009; revised June 15, 2009; accepted June 16, 2009`); `identifiers:` trimmed to `['doi:10.46298/dmtcs.459', 'hal:hal-00988209', 'dmtcs:459']`. Verified `parse_target_md` output:
   - `slug='adamus-dmtcs459-conjb-balanced-bipartite'`, `status='candidate'`, `owner='scout-3'`, `updated='2026-12-25T23:02:00Z'`, `source='Janusz Adamus and Lech Adamus, Ore and Erdős type conditions for long cycles in balanced bipartite graphs, Discrete Mathematics & Theoretical Computer Science (DMTCS), Vol. 11:2 (2009), pp. 57–70'`, `identifiers=['doi:10.46298/dmtcs.459', 'hal:hal-00988209', 'dmtcs:459']`, `contested=False`.
3. **`verify.py` docstring/comment polish (`297` lines):** Line 2 updated to `pp. 57-70`; line 111 docstring on `has_simple_cycle_of_length` accurately states raw un-decomposed backtracking search; line 254 comment accurately states `adding x_dom to X and y_dom to Y plus x_dom-y_dom`.
4. **Note for Gate 3 (`watch-4`):** `verify.py` lines 243–266 include `verify_dong_lu_meng_ning_2406_17371_s1_t1()`, referencing `arXiv:2406.17371v1` (Dong–Lu–Meng–Ning, June 2024), which is not discussed in `TARGET.md` or `COUNTEREXAMPLE.md`. Gate 3 should directly inspect `arXiv:2406.17371` along with all citers of `doi:10.46298/dmtcs.459`.

---

## 2. Primary-Source Metadata, Distinctness, and Verbatim Statement Verification

1. **Bibliographic metadata & license:**
   - Authors: `Janusz Adamus` (University of Western Ontario / Jagiellonian University) and `Lech Adamus` (AGH University of Science and Technology / LRI, Université Paris-Sud).
   - Title: *Ore and Erdős type conditions for long cycles in balanced bipartite graphs*.
   - Journal / Volume / Pages / Dates: *Discrete Mathematics & Theoretical Computer Science* (`DMTCS`) **11:2** (2009), pp. 57–70 (compiled PDF p. 1 header `DMTCS vol. 11:2, 2009, 57–70`; 14 pages, pp. 57–69 text + references, p. 70 blank running head; `received February 12, 2009, revised June 15, 2009, accepted June 16, 2009`).
   - DOI & HAL: `doi:10.46298/dmtcs.459` (`HTTP/2 302` → `http://dmtcs.episciences.org/459`), `vor_url: https://dmtcs.episciences.org/459`, HAL `hal-00988209` (`https://hal.science/hal-00988209v1`).
   - License & paywall check: Episciences HTML (`<link rel="license">`, JSON-LD, sidebar) and Crossref (`license` for `am`, `vor`, `tdm`) uniformly record `https://about.hal.science/hal-authorisation-v1`; PDF p. 1 colophon reads `1365–8050 © 2009 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`. Diamond-OA journal VoR with zero paywalled extension.
2. **Confirmed distinct from Janusz Adamus's solo paper `arXiv:0711.4394`:**
   - Verified via arXiv API (`http://arxiv.org/abs/0711.4394v2`): solo author `Janusz Adamus`, title *"A note on a degree sum condition for long cycles in graphs"*, 5 pages (2007-11-28 / 2007-11-30), studying general (non-bipartite) $2$-connected graphs with Ore-type condition $d(x)+d(y) \ge n-k$. Explicitly cited as reference `[1]` in *DMTCS* 11:2 (2009) p. 69.
3. **Verbatim Conjecture B and definitions (PDF p. 2 = journal p. 58, Section 2 p. 59, Section 3 pp. 61–62):**
   - Verified directly from high-resolution PDF page images: `TARGET.md` (lines 22–24) and `COUNTEREXAMPLE.md` (line 5) reproduce Conjecture B on p. 58 verbatim:
     > **Conjecture B.** Let $G$ be a balanced bipartite graph of order $2n$ and minimal degree $\delta(G) \ge r \ge 1$, where $n \ge 2k + 2r$ and $k \in \mathbb{Z}$. If $\|G\| > n(n - k - r) + r(k + r)$ then $G$ contains a cycle of length $2n - 2k$.
   - The preceding paragraph on p. 58 specifies $0 \le k < n/2$.
   - **Connectivity hypothesis check:** There is zero hidden $2$-connectedness assumption in Conjecture B. Conjecture A (p. 58) explicitly assumes `$2$-connected balanced bipartite graph`, while Conjecture B immediately below omits `$2$-connected` (and permits $\delta(G) \ge r \ge 1$); Remark 1.5 (p. 58) specifically notes $2$-connectedness is necessary for Conjecture A; Theorem B (p. 61, the $k=1$ case of Conjecture B) omits $2$-connectedness; Theorem 3.6(2) (p. 62) explicitly proves that its bound forces $2$-connectedness; and Example 3.4 (p. 61) / Remark 3.7 (p. 62) use a $1$-connected cut-vertex graph $G_3$. Moreover, `TARGET.md` and `COUNTEREXAMPLE.md` explicitly disclaim refuting any $2$-connected variant of Conjecture B.

---

## 3. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

Every step of the construction and proof in `COUNTEREXAMPLE.md` is **mathematically airtight**:

1. **Construction $G(n, k, r)$ ($r \ge 2$, $k \ge r$, $n \ge 2k + 2r$):**
   - $X = A \cup B$, $Y = C \cup D$ with $|A| = k + 1 \ge 3$, $|B| = n - k - 1 \ge k + 2r - 1 \ge 5$, $|C| = r \ge 2$, $|D| = n - r \ge 2k + r \ge 6$; fix $y_0 \in C$; $E(G) = (A \times C) \cup (B \times D) \cup (B \times \{y_0\})$.
   - Pairwise disjointness of the three edge sets is immediate from $A \cap B = \emptyset$ and $C \cap D = \emptyset$ with $y_0 \in C$. Thus $G(n, k, r)$ is simple, undirected, balanced bipartite ($|X| = |Y| = n$), and connected ($y_0$ dominates $X$; $C \setminus \{y_0\}$ attaches to $A \neq \emptyset$; $D$ attaches to $B \neq \emptyset$).
   - Parameter range: $r \ge 2 \ge 1$, $2 \le k < n/2$ (as $n \ge 2k + 2r \ge 2k + 4 > 2k$), $n \ge 2k + 2r$.
2. **Exact degree sequence and $\delta(G) = r$:**
   - $x \in A$: $d(x) = r$; $x \in B$: $d(x) = n - r + 1 \ge 2k + r + 1 > r$; $y \in C \setminus \{y_0\}$: $d(y) = k + 1 \ge r + 1 > r$; $y_0$: $d(y_0) = n > r$; $y \in D$: $d(y) = n - k - 1 \ge k + 2r - 1 > r$. Since $A \neq \emptyset$, $\delta(G) = r$.
3. **Exact edge excess:**
   - $\|G\| = (k+1)r + (n-k-1)(n-r+1) = n^2 - nk - nr + 2kr + 2r - k - 1$.
   - Threshold $T(n, k, r) = n(n - k - r) + r(k + r) = n^2 - nk - nr + kr + r^2$.
   - Difference $\|G\| - T(n, k, r) = kr - k - r^2 + 2r - 1 = (r - 1)(k - r + 1) \ge 1 > 0$ for all $r \ge 2$, $k \ge r$.
   - Consistent with Theorem 1.4 ($k = 0$) and Theorem B ($k = 1$), since $(r - 1)(k - r + 1) \le 0$ for $k \in \{0, 1\}$ and $r \ge 1$.
4. **Absence of $C_{2n - 2k}$ (and all cycles $\ge 2n - 2k$):**
   - $G - y_0$ has no edges between $V_1 = A \cup (C \setminus \{y_0\})$ and $V_2 = B \cup D$, so $y_0$ is a cut-vertex. Every simple cycle $L$ lies inside either $G[A \cup C] \cong K_{k+1, r}$ (max cycle length $2r < 2(n - k - 1) < 2n - 2k$, since $n - k - 1 \ge k + 2r - 1 > r$) or $G[B \cup D \cup \{y_0\}] \cong K_{n-k-1,\, n-r+1}$ (max cycle length $2(n - k - 1) = 2n - 2k - 2 < 2n - 2k$, since $n - r + 1 > n - k - 1$). Thus circumference is exactly $2n - 2k - 2 < 2n - 2k$.
5. **Minimal instance $G(8, 2, 2)$:**
   - Order $16$, $n = 8 = 2(2)+2(2)$, $\delta = 2$, $\|G\| = 3\cdot 2 + 5\cdot 7 = 41 > 40 = 8(4)+2(4)$, circumference $10 < 12 = 2n - 2k$, explicit $C_{10}$ valid.

---

## 4. Verification Script, AST, Hygiene, and Clean-Room Checks (Pass 2 Re-Run)

1. **Author `verify.py` execution (`297` lines):**
   Command: `.venv/bin/python -B -W error -u targets/adamus-dmtcs459-conjb-balanced-bipartite/verify.py` (exit `0`):
   ```text
   AST_SELF_AUDIT=PASS
   G_8_2_2_EXACT_OK |E|=41>40 delta=2 conn=True max_cyc=10<12
   G_10_3_2_EXACT_OK |E|=62>60 delta=2 conn=True max_cyc=12<14
   FAMILY_GRID_OK instances=420
   G0_C14_CHECK_OK
   ALL_CHECKS_PASSED
   ```
2. **External AST audit of `verify.py`:**
   - Imports: `['ast', 'sys']` only (`import_froms: []`).
   - Arithmetic operators: exact-integer `ast.Mod` (`%`) on 2 lines only — line 240 (`(i + 1) % 10`) and line 265 (`(i + 1) % 14`) for cyclic cycle-verification indexing. Zero `Div`, `FloorDiv`, `Pow`, `divmod`, `pow`, `round`, float/complex literals, or float/rational libraries.
3. **Markdown hygiene & `__pycache__`:**
   - `TARGET.md`: `$$` count `8` (even), inline `$` count `168` (even), zero `## Literature Check` or telemetry leaks.
   - `COUNTEREXAMPLE.md`: `$$` count `14` (even), inline `$` count `342` (even), zero `## Literature Check` or telemetry leaks.
   - `__pycache__` count: `0`.
4. **Independent zero-shared-code clean-room verification (`/tmp/audit3_adamus_cleanroom.py`):**
   Executed `.venv/bin/python -B -W error -u /tmp/audit3_adamus_cleanroom.py` (exit `0`), independently running an un-decomposed Held–Karp bitmask DP over all simple cycles of $G(8, 2, 2)$ (zero reliance on cut-vertex theory), Tarjan biconnected-component decomposition across `810` grid instances ($2 \le r \le 10$, $r \le k \le 14$, $2k+2r \le n \le 2k+2r+9$), explicit $C_{12}$ witness on $G(10, 3, 2)$, and Example 1.6 / Theorem B consistency checks:
   ```text
   CR_G822_BITMASK_DP=PASS |E|=41>40 delta=2 cycle_spectrum=[4, 6, 8, 10]
   CR_G1032_TARJAN_AND_C12=PASS |E|=62>60 delta=2 max_cyc=12<14
   CR_TARJAN_GRID=PASS instances=810
   CR_EX16_THMB_CONSISTENCY=PASS checked=224
   CR_ADAMUS_ALL=PASS
   ```

---

## 5. Verdict

**`PASS`** — All Pass-1 blocking and polish issues are resolved; primary source metadata, canonical Episciences `vor_url`, diamond-OA license, distinctness from `arXiv:0711.4394v2`, and verbatim Conjecture B are verified; the counterexample family $G(n, k, r)$ and proof in `COUNTEREXAMPLE.md` are airtight; `verify.py` and the independent clean-room bitmask-DP/Tarjan verifier both pass; and `TARGET.md` parses cleanly under `tools/gen_index.parse_target_md`. Ready for independent Gate 3 novelty audit (`watch-4`; `watch-1` excluded).
