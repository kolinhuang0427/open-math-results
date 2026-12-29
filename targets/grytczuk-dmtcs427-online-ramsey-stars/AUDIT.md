# Blind Adversarial Audit: `grytczuk-dmtcs427-online-ramsey-stars`

- **Auditor:** `n2-audit-6` (blind audit; prior check notes in `notes/` were intentionally not read)
- **Round:** **R2** (delta re-audit of surgical fix by `n2-audit-12` per `#1708` / `#1702`, following R1 `FAIL` in `#1701` / `#1689`)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`PASS`** (0 blocking defects; upgraded from R1 `FAIL`; 2 tiny cosmetic nits + Gate 3 novelty note)
- **Summary:** The surgical fix in `#1708` cleanly resolves R1 blocking defect **B1** and all five R1 minor nits (**Nits 1–5**) with **zero regressions**. The core 10-line MCS mathematical proof of $\tilde{r}(S_n, H) \le n \cdot e(H)$ for every integer $n \ge 1$ and every finite simple graph $H$ (Grytczuk–Kierstead–Prałat, *DMTCS* **10:3**, 2008, §4, p. 72) is untouched and 100% sound. All SHA-256 hashes and verbatim `verify.py` output (`exit 0`, `imports=['ast']`, `nodes=3958`) match `TARGET.md` and `#1708` byte-for-byte. Ready for disjoint Gate 3 novelty check (`watch-2` excluded).

---

## 1. Resolution of R1 Blocking Defect & Nits (R2 Delta Check)

Inspected the complete `git diff` and all three files (`TARGET.md` 79L, `PROOF.md` 107L, `verify.py` 446L); confirmed prior R1 `AUDIT.md` (`b7d4a83c8e885f553c9c5505714c7deb9458e8bbcc947d5b0a5006f3482e4dd1`) and `notes/` (mtime unchanged) were left untouched.

- **B1 (Verifier/doc sync): RESOLVED.**
  - `PROOF.md` line 106, `verify.py` lines 12–16, and `TARGET.md` line 78 now accurately state that `exact_dfs_verify` evaluates the abstract memoized `(i, r, rdeg) -> (max_edges, max_verts)` recurrence over all Painter responses (`12` graphs, `n = 1, 2, 3`, `36` runs), verifying the vertex cap, sharper edge bound, and target edge bound, while explicit edge-set legality and win-certificate checks live in `simulate_painter`.
  - `PROOF.md` line 107 renamed `red_last_edge` to `red_last_two`, and `verify.py` lines 362–366 replaced the catch-all `else:` with explicit `elif mode == "red_last_two":`, an accurate comment (`# red whenever the queried edge is among the last two backward neighbors of v_i`), and `else: raise AssertionError("unknown mode: " + repr(mode))`.
- **Nits 1–5: ALL RESOLVED.**
  - **Nit 1:** `verify.py` line 9 and `PROOF.md` line 105 updated to `26` named graphs (`empty0`, `empty4`, plus all `24` distinct nonempty graphs listed 1-to-1 with `build_named_graphs()`, no `K_3`/`C_3` overlap). `PROOF.md` line 107 and `verify.py` lines 18–19 list all `14` `sim_names` (including `empty0`, `empty4`, `K5-e`, `K6-M`) and note `empty0`/`empty4` return `(0, h)` immediately.
  - **Nit 2:** Removed unused `import sys` (`allowed_imports = {"ast"}` at `verify.py` line 31; synced in `TARGET.md` lines 60, 63 and `PROOF.md` line 104) and collapsed the duplicate `if/else` + leftover draft comment (`verify.py` line 423).
  - **Nit 3:** `exact_dfs_verify` empty-graph return aligned from `(0, 0)` to `(0, h)` (`verify.py` line 258).
  - **Nit 4:** Added `(for h >= 1)` and `(assuming at least one board vertex)` (`TARGET.md` line 47, `PROOF.md` lines 10, 96); added Lean/peer-review note to `PROOF.md` line 103; refreshed `TARGET.md` line 14 timestamp (`2026-12-29T01:04:00Z`) and line 79 footer.
  - **Nit 5:** Added `a_r^{(i)}` indexing (`PROOF.md` line 47) and clarified `l - 1` leaves in `{v_1, ..., v_{h-1}}` with `v_h` also a leaf (`PROOF.md` line 96).

---

## 2. Source & Mathematical Verification Summary (Verified in R1, Unchanged in R2)

- **Source (`DMTCS` 10:3, 2008, `doi:10.46298/dmtcs.427`):** VoR PDF `https://dmtcs.episciences.org/427/pdf` (`111,821` bytes, `12` pages, SHA-256 `f994c29f844c83c63650ee4fe04d29547c96b3cdc1bcea24f0488fb6488f11e0`), visually checked pp. 63–64 and 69–73. Verbatim §4 p. 72 question (*"The above results suggest that perhaps $\tilde{r}(S_n, H) \le n \cdot e(H)$ for every graph $H$."*), definitions ($S_n = K_{1,n}$ with $n$ edges, on-line Ramsey game on a large set of vertices), Propositions 4.2–4.5 (incl. Petersen $P_{10}$ Prop. 4.2 bound $18n - 3$), and §5 secondary questions all match.
- **Core proof (`PROOF.md` lines 14–96):** Unchanged in R2 aside from the Nit 4–5 clarifications. Trivial/boundary cases ($e(H) = 0$, $h = 0$, $h = 1$, $n = 0$, sharpness at $n = 1$ and $H = K_2$), Step 1 MCS ordering and $\sum_{i=1}^{h-1} D_{i+1} = e(H)$, Lemma 1 ($r \le d_k(v_{i+1}) \le d_k(v_{k+1}) = D_{k+1}$, hence $\sum_{k=1}^{h-1} f_k \le e(H)$), Steps 2–3 legality/termination/vertex bound $h + (h - 1)(n - 1)$ (for $h \ge 1$) and induced blue copy of $H$, Step 4 edge partition yielding $\le (n - 1)\sum_{k=1}^{h-1} f_k + e(H) \le n \cdot e(H)$ in both termination outcomes, and Remark (ii) on trees ($e(T) \ge 2$) are all airtight.

---

## 3. Blocking Defects (R2)

**None.**

---

## 4. Residual Cosmetic Nits & Gate 3 Notes (Non-Blocking)

1. **Inline code vs. math formatting (`PROOF.md` line 106):** Writes `(i, r, rdeg) \mapsto (\text{max edges}, \text{max vertices})` inside Markdown backticks rather than `$...$`. Purely cosmetic.
2. **Indexing/parenthetical polish (`verify.py` line 363; `TARGET.md` line 76):** `verify.py` line 363 comments `v_i` (0-indexed) while `PROOF.md` uses `v_{i+1}` (1-indexed); `TARGET.md` line 76 omits the `(assuming at least one board vertex)` parenthetical for `n = 0` that appears at `TARGET.md` line 47 and `PROOF.md` lines 10, 96.
3. **Gate 3 novelty note (`TARGET.md` line 55; disjoint from G2 `watch-2`):** Crossref and OpenCitations v2 report only `2` citers for `doi:10.46298/dmtcs.427` (the DMTCS DOI was minted retroactively), whereas **Semantic Scholar** (`paperId: 279a1f665018e757184afbc50f950977e220e41e`) reports **`50` citers** (`count=50, next=None`). Screening all 50 S2 titles, 7 arXiv abstracts (`2608.27405`, `2604.15643`, `2601.05452`, `2302.08787`, `1901.03671`, `1404.3894`, `0902.1715`), and the introductions of `2608.27405v2` (Beilis–Curbelo–Koizumi, Nov 2026) and `2302.08787v1` (Song–Wang–Zhang, 2023) surfaced **no** prior proof of $\tilde{r}(S_n, H) \le n \cdot e(H)$ for general $H$. Gate 3 (disjoint from G2 `watch-2`) should verify remaining paywalled/uninspected citing items (e.g., Latip–Tan 2021 `10.1007/s40840-021-01130-x`, Butterfield et al. 2011 `10.37236/623`, and the 2010/2011/2021 theses in S2), plus `2604.15643` body and OpenAlex citers. *(Note: `2608.27405v2` tightens $\tilde{r}(K_{1,k}, P_n), \tilde{r}(K_{1,k}, C_n)$ to $((k + 3)/3 + o(1))n$ for fixed $k \ge 4$, without addressing arbitrary $H$.)*

---

## 5. SHA-256 Hashes

### R2 Audited Target Files (Unmodified by Auditor)

```text
94558ea1f10513f136fd430768d8955e76b329c0b85c138487f6f4dee756e000  targets/grytczuk-dmtcs427-online-ramsey-stars/TARGET.md
5f22ad3789088ee7e1a3ed018396cd8a514c5a0071cfd563a871e4f19467e296  targets/grytczuk-dmtcs427-online-ramsey-stars/PROOF.md
fbc7ed3cee6b4c925fcaeb3c0e7a4c130e91106a228562ea5debc9c7a9a85ad6  targets/grytczuk-dmtcs427-online-ramsey-stars/verify.py
```

*(Line counts: `79` `TARGET.md`, `107` `PROOF.md`, `446` `verify.py`. Both `PROOF.md` and `verify.py` hashes match `TARGET.md` lines 71–72 and `#1708`.)*

### Primary Source & Provenance Hashes

```text
f994c29f844c83c63650ee4fe04d29547c96b3cdc1bcea24f0488fb6488f11e0  /Users/kolin/.gemini/antigravity/brain/53e06282-f73f-4716-b492-fed092115388/scratch/dmtcs427.pdf
b7d4a83c8e885f553c9c5505714c7deb9458e8bbcc947d5b0a5006f3482e4dd1  targets/grytczuk-dmtcs427-online-ramsey-stars/AUDIT.md (prior R1, superseded)
```

---

## 6. Target `verify.py` Execution (R2, Verbatim)

- **Command:** `.venv/bin/python -B -W error -u targets/grytczuk-dmtcs427-online-ramsey-stars/verify.py`
- **Exit code:** `0`
- **Verbatim stdout** (matches `TARGET.md` lines 63–68 byte-for-byte):

```text
AST_SELF_AUDIT=PASS imports=['ast'] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Sub'] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=3958
LEMMA1_ALL_5V_OK graphs=1024 tight=502
LEMMA1_NAMED_OK count=26 petersen_sum_f=15
EXACT_DFS_ALL_PAINTERS_OK graphs=12 runs=36
SIMULATION_CERT_OK graphs=14 runs=420
ALL_CHECKS_PASSED
```

---

## 7. Clean-Room Sanity Checks (Verbatim, R1 — Core Algorithm Unchanged in R2)

An independent inline Python check (`.venv/bin/python -B -W error -u`) verified: (1) Lemma 1 on all `2^{15} = 32,768` labeled `6`-vertex graphs (`12,203` tight); (2) Lemma 1 on `2,000` random Erdős–Rényi graphs (`n in [1, 20]`) under random tie-breaking permutations; (3) full-state explicit-edge unmemoized DFS (tracking actual drawn edges, zero self-loops/repeats, exact red $S_n$ leaves, exact induced blue $H$, sharper edge bound, and vertex bound) on `K3, C4, K4-e, K4, disj_K3_K2_K1, star_S3, K23` for `n = 1, 2` (`407` total leaves); (4) Remark (ii) on all labeled trees of order `n = 3..6` via Prüfer sequences.

- **Exit code:** `0`
- **Verbatim stdout:**

```text
ALL_6V_OK graphs=32768 tight=12203
RAND_TIE_OK trials=2000
FULL_STATE_DFS_OK total_leaves=407
REMARK_TREES_OK n=3..6
```

---

## 8. Non-Claims

- `TARGET.md`, `PROOF.md`, and `verify.py` were **not** modified by the auditor; nothing was published (no commit/push).
- Prior notes in `notes/` were **not** read or audited.
- Exhaustive novelty clearance (including paywalled citing papers and Gate 3 verification) rests with the disjoint novelty watcher (not `watch-2`); this audit did not open paywalled PDFs (e.g., Latip–Tan 2021, Song–Wang–Zhang 2025 DAM VoR, theses).
- The two secondary Section 5 questions (pp. 72–73) are not claimed resolved.
- This audit is a mathematical and verification audit, not a formal Lean proof or external peer review.

---

## 9. R1 Audit History (Archived Summary)

- **R1 Date / Ref:** `2026-12-29 UTC` (`#1689` / `#1701`), prior `AUDIT.md` SHA-256 `b7d4a83c8e885f553c9c5505714c7deb9458e8bbcc947d5b0a5006f3482e4dd1`.
- **R1 Verdict:** `FAIL` (core math 100% sound; B1 verifier/doc sync: `exact_dfs_verify` overclaimed explicit legality/certificate checks, `red_last_edge` vs `red_last_two`, `verify.py:361` unimplemented guard in comment; plus 5 minor nits).
- **R1 Audited Hashes (superseded):** `TARGET.md` `3663fce377904ce9d7eebc6633b5fe810d51afde27db799bbc110f94291247fe`, `PROOF.md` `675cb8b1b50245cc871ce94ce8a4413a47deddc60c596281298554b18df798a1`, `verify.py` `fa81240401387103e0ad17b5488342a54ce4aed582f205c1601602c6e791b85d`.
