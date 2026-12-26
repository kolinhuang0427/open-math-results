# Blind Adversarial Audit (Pass 1): `parviainen-ejc1137-cyclic-312-231`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind — read ONLY `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the canonical *E-JC* VoR landing page and PDF directly; did NOT read `notes/`)
- **Target:** `targets/parviainen-ejc1137-cyclic-312-231/`
- **Verdict:** **`PASS`** (zero blocking defects)

---

## 1. Primary Source & Canonical VoR Verification

Fetched the canonical *Electronic Journal of Combinatorics* landing page and PDF directly and checked DOI resolution:
- **`vor_url` (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v13i1r111`):** Live `HTTP 200`; `https://doi.org/10.37236/1137` returns `HTTP 302 -> https://www.combinatorics.org/ojs/index.php/eljc/article/view/v13i1r111`. Zero errata, corrigenda, addenda, or retractions on the landing page.
- **`vor_pdf_url` (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v13i1r111/pdf`):** Live `HTTP 200`, `136,482` bytes, `13` pages, SHA-256 `5223c82e11bce89707ebe8f4adff0eab4ae54e782913c0918ba32b76b7f908d3` — exact match with `TARGET.md`.
- **Visual Verification of VoR Pages 1–3 and 9–11:**
  - *Page 1:* Robert Parviainen, *Permutations, cycles and the pattern 2–13*, *E-JC* **13** (2006), #R111; Submitted Jul 31, 2006; Accepted Nov 21, 2006; Published Nov 29, 2006; MSC 05C05, 05C15.
  - *Pages 2–3 (§2.1, Example 1, Definition 1, Example 2):* Standard cycle form $C(\pi)$ starts each cycle with its smallest element and orders cycles in decreasing order of minimal elements ($\pi = 47613852 \mapsto C(\pi) = (275368)(14)$). Definition 1 defines non-wrapping restricted occurrences $A\text{–}B$ between cycles ($A$ in cycle $a$, $B$ in cycle $b$, $a < b$) and within cycles (in the linear word $\tilde{\pi} = c_1^a \cdots c_{i_a}^a$); Example 2 confirms $(275368)(14)$ has exactly $2$ between-cycle (`2–14`, `3–14`) and $2$ within-cycle (`7–68`, `5–36`) occurrences of $2\text{–}13$.
  - *Page 9 (Conjecture 7, Theorem 8, and Proof of Theorem 8):* Verbatim matches `TARGET.md` (lines 25–33) and `COUNTEREXAMPLE.md` (lines 25–34, 83–88). The proof of Theorem 8 defines $\hat{C}(\pi) = (d_{i_k}^k \cdots d_1^k) \cdots (d_{i_1}^1 \cdots d_1^1)$ with $d_i^j = n + 1 - c_i^j$ and claims re-standardizing $\hat{C}(\pi)$ into $D(\pi)$ preserves $3\text{–}12 \leftrightarrow 23\text{–}1$ occurrences.
  - *Page 10 (Table 1):* Confirmed row 27 (bottom row) states $(1\text{–}32, 1\text{–}32) \sim (3\text{–}12, 3\text{–}12) \stackrel{c}{\sim} (23\text{–}1, 23\text{–}1)$.
  - *Page 11 (Theorem 9):* Lists the exact $7$ patterns satisfying $\Pi(p, p) = \Pi(p)$ checked in `verify.py` and `COUNTEREXAMPLE.md`.

---

## 2. Adversarial Audit of `COUNTEREXAMPLE.md`

- **Exact refutation at $n = 6$ (`COUNTEREXAMPLE.md` lines 40–66):** Independently confirmed over all $n! $ permutations for $n = 1, \dots, 6$ that $\Pi(3\text{–}12, 3\text{–}12; C)$ and $\Pi(23\text{–}1, 23\text{–}1; C)$ agree on $\mathcal{S}_1, \dots, \mathcal{S}_5$ and disagree at $n = 6$ on the exact $8$ entries $(c, k)$ with $k \in \{2, 3\}$: $(1,2): 68\text{ vs }67$, $(1,3): 49\text{ vs }50$, $(2,2): 60\text{ vs }63$, $(2,3): 48\text{ vs }45$, $(3,2): 38\text{ vs }35$, $(3,3): 35\text{ vs }38$, $(4,2): 23\text{ vs }24$, $(4,3): 25\text{ vs }24$, while all row sums match $c(6, k) = (120, 274, 225, 85, 15, 1)$ and the univariate marginal agrees at $(203, 171, 152, 98, 62, 22, 11, 1)$.
- **No convention misreading (`COUNTEREXAMPLE.md` lines 68–78):** Verified independently not only across all $4$ non-wrapping cycle-form conventions (`min/max` first $\times$ `dec/inc` order: `8, 14, 26, 27` diffs at $n = 6$), but also across all $4$ **wrapping-within-cycles** conventions (`25, 23, 25, 23` diffs at $n = 6$), and confirmed $(1\text{–}32, 1\text{–}32)$ differs from both in `35` bivariate entries at $n = 6$ (line 77).
- **Exact proof-bug diagnosis (`COUNTEREXAMPLE.md` lines 80–101):** Independently verified that Parviainen's $D(\pi)$ map fails on exactly $4$ permutations in $\mathcal{S}_4$ (`2413`, `2431`, `4312`, `4321`), matching every single column of the table in Section 4 (`COUNTEREXAMPLE.md` lines 92–97), and verified both hand calculations on lines 99–101 (`2413` single-cycle rotation creates `34–2`; `4321` two-cycle re-sorting creates `23–1`).

---

## 3. Verification Script, AST Audit, Hygiene, Siblings, and Clean-Room Tests

1. **`verify.py` execution:** `.venv/bin/python -B -W error -u targets/parviainen-ejc1137-cyclic-312-231/verify.py` exited `0` with verbatim stdout:
   - `EXAMPLES_OK ex2_between=2 ex2_within=2`
   - `COUNTEREXAMPLE_N6_OK perms=720 diffs=8 d12=68v67 d22=60v63 d32=38v35 d42=23v24`
   - `ALT_CONVENTIONS_OK std=8 min_inc=14 max_dec=26 max_inc=27`
   - `DMAP_BUG_OK n4_fails=4 first_312=0 first_231=1`
   - `THM9_N6_OK patterns=7 diag_univ_equal=True`
   - `RC_FLAT_SANITY_OK n5_perms=120`
   - `ALL_CHECKS_PASSED`
   Zero `__pycache__` in `targets/parviainen-ejc1137-cyclic-312-231/`.
2. **Independent AST audit of `verify.py`:**
   - `AST_IMPORTS`: `["Import(names=[alias(name='sys')])"]`.
   - `AST_BINOPS`: `['Add', 'Mult', 'Sub']` only (zero `Div`, `FloorDiv`, `Mod`, `Pow`, shifts, or bitwise ops).
   - `AST_AUGOPS`: `[]`.
   - `AST_UNOPS`: `['Not', 'USub']`.
   - `AST_BAD`: `[]` (zero `float`/`complex` constants or banned names/calls).
3. **Hygiene & sibling check:**
   - `tools.gen_index.parse_target_md(Path("targets/parviainen-ejc1137-cyclic-312-231/TARGET.md"))` parsed cleanly (`contested=False`, `status='candidate'`, `identifiers=['doi:10.37236/1137', 'arxiv:math/0607793v1', 'ejc:v13i1r111']`).
   - `TARGET.md`: `$$=4` (even), `$=92` (even), exact `## Scope and Non-Claims` with Lean/peer-review disclaimer (lines 63–68), zero leaks.
   - `COUNTEREXAMPLE.md`: `$$=16` (even), `$=616` (even), exact `## Scope and Non-Claims` with Lean/peer-review disclaimer (lines 112–117), zero leaks.
   - Sibling grep across `targets/*/TARGET.md` returned only `targets/parviainen-ejc1137-cyclic-312-231/TARGET.md` (`0` siblings).
4. **Independent zero-shared-code clean-room `S_1..S_6` script (run in `/tmp/audit_parv/clean_room.py`, then deleted):**
   - Verbatim stdout:
     - `CLEAN_ROOM_PARV_S1_S6=OK diffs_std=8 d_fails_n4=4`
     - `CLEAN_ROOM_CONVENTIONS={(False, 'min_dec'): 8, (False, 'min_inc'): 14, (False, 'max_dec'): 26, (False, 'max_inc'): 27, (True, 'min_dec'): 25, (True, 'min_inc'): 23, (True, 'max_dec'): 25, (True, 'max_inc'): 23}`
     - `CLEAN_ROOM_132_BIV_DIFFS vs312=35 vs231=35`

---

## 4. Final Verdict

**`PASS`** — Exact, indisputable refutation of Parviainen (*E-JC* **13**, 2006, #R111) Theorem 8 and Conjecture 7 (Table 1 row 27) at $n = 6$, with exact root-cause proof-bug witnesses in $\mathcal{S}_4$, verified across all standard, alternative, and wrapping conventions, with clean pure-integer verification and zero defects. Ready for Gate 3.
