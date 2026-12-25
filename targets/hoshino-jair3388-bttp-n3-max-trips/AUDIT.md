# Blind Independent Audit — `hoshino-jair3388-bttp-n3-max-trips`

**Verdict:** `PASS` (Pass 1)
**Timestamp (UTC):** `2026-12-25T22:59:16Z`
**Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, compiled *JAIR* VoR PDF, and OJS/Crossref/arXiv metadata; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior scout/gate board posts were not read)
**Target:** `targets/hoshino-jair3388-bttp-n3-max-trips/` (`owner: scout-1`, `status: candidate`)

---

## 1. Primary Source Verification

Verified directly against the compiled *Journal of Artificial Intelligence Research* Version of Record PDF (downloaded from `https://www.jair.org/index.php/jair/article/download/10723/25618`, 34 pages, pp. 91–124, `629K`, SHA-256 `4b615bd880047830d8827077b14617eb19b3f121fa53d4295adf2a130c195420`), the JAIR OJS landing page `https://www.jair.org/index.php/jair/article/view/10723`, Crossref title search, and arXiv `1401.3909v1`:

- **Citation & identifiers:** Richard Hoshino and Ken-ichi Kawarabayashi, *"Scheduling Bipartite Tournaments to Minimize Total Travel Distance"*, *Journal of Artificial Intelligence Research* **42** (2011), pp. 91–124 (`jair:10723`, `doi:10.1613/jair.3388`, `arXiv:1401.3909v1` with `journal_ref: Journal Of Artificial Intelligence Research, Volume 42, pages 91-124, 2011`). Canonical `vor_url: "https://www.jair.org/index.php/jair/article/view/10723"` and `vor_pdf_url` match JAIR OJS meta tags exactly. *(Note: `doi:10.1613/jair.3388` is JAIR's own published `citation_doi` and arXiv's `arxiv:doi`, though `doi.org` currently returns 404 on this 2011 JAIR DOI; the canonical JAIR OJS VoR URLs resolve cleanly to HTTP 200.)*
- **Dates & license / zero paywalled extension:** PDF p. 1 header records `Submitted 5/11; published 10/11` (JAIR OJS `citation_date: 2011/10/19`, `DC.Date.created: 2011-10-19`, `DC.Date.issued: 2011-09-01`); PDF p. 1 footer records `©2011 AI Access Foundation. All rights reserved.` (JAIR Diamond OA journal; no paywalled journal extension — the paper itself expands two 2011 conference papers by the same authors, p. 93). Exact match in `TARGET.md`.
- **Exact verbatim Problem 5, $n = 3$ open question, & BTTP definitions (PDF pp. 94–95, 117–118):**
  - Both verbatim quotes in `TARGET.md` L24 and L28 match Section 6 (pp. 117–118) of the compiled VoR PDF character-for-character.
  - Section 2 (p. 94) compact DRR bipartite tournament rules — (a) `at-most-three`, (b) `no-repeat`, (c) `each-venue`, start/return at home, direct away-to-away travel, and *trip* definition — verified against Table 1 (p. 94: left schedule = 24 trips, right schedule = 32 trips) and Table 2 (p. 95: 27-trip optimal schedules). Exact match in `PROOF.md`.
  - Section 6 (p. 117) states `60 × 2^9 = 30720` feasible schedules (`60 × 2^3 = 480` uniform) and explicitly asks for a formal proof that for $n = 3$ no 6-point planar configuration has a BTTP solution with $> 27$ trips.
  - **Scoping:** Both `TARGET.md` and `PROOF.md` state prominently and accurately that the proof resolves the explicit $n = 3$ open question on p. 117 and establishes $f(3) = 27$ in Problem 5, while explicitly disclaiming $f(n)$ for $n \ge 4$, Problems 2–4, exact values of $P_3(24..27)$, and strict exclusion on collinear/degenerate point sets.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

1. **Travel-count vector & schedule space (§1–2):**
   - For $n = 3$, each team plays $3$ home and $3$ away games by condition (c) (`each-venue`), so `at-most-three` is automatically satisfied by all $60 \times 2^9 = 30{,}720$ `no-repeat` + `each-venue` schedules (and checked explicitly in both `verify.py` and clean-room code).
   - Every itinerary $W_t = (t, \ell_t(0), \dots, \ell_t(5), t)$ maps cleanly to the 15-edge travel-count vector $v(S) \in \mathbb{Z}_{\ge 0}^{15}$ with $\mathrm{trips}(S) = \sum_e v(S)_e$ and $D(S) = \langle v(S), d \rangle$ for any symmetric zero-diagonal matrix $D$.
   - Symmetry group $G = (S_3 \times S_3) \rtimes \mathbb{Z}_2$ (order $72$) preserves the bipartition $\{X, Y\}$, all constraints (a)–(c), trip counts, $\mathcal{V}_{\le 27}$, $\mathcal{V}_{\ge 28}$, and the 60-element set of triangle-inequality vectors $\tau_{i,j,k} = e_{\{i,k\}} + e_{\{k,j\}} - e_{\{i,j\}}$. Orbit counts (`47` for $\le 27$, `136` for $\ge 28$) verified independently. Airtight.
2. **Farkas Upper-Bound Lemma & Theorem (§3):**
   - For every one of the `136` $\ge 28$-trip orbit reps $v_0$, the exact integer identity $D \cdot v_0 = \sum_{r=1}^p a_r u_r + \sum_{s=1}^q b_s \tau_{i_s, j_s, k_s}$ ($D > 0$, $a_r > 0$, $\sum a_r = D$, $u_r \in \mathcal{V}_{\le 27}$, $b_s > 0$, $\sum b_s \ge D$, distinct $i_s, j_s, k_s$) transfers via $\sigma^{-1} \in G$ to every $v \in \mathcal{V}_{\ge 28}$.
   - Taking $\langle \cdot, d \rangle$ yields $D \cdot D_{\mathrm{mat}}(S) \ge D \cdot \min_r \langle u'_r, d \rangle + \sum_s b_s \langle \tau'_s, d \rangle$:
     - On any $6$-point pseudometric (including coinciding points or collinear triples): $\langle \tau'_s, d \rangle \ge 0 \implies D_{\mathrm{mat}}(S) \ge D_{\mathrm{mat}}(S')$ for some $\le 27$-trip schedule $S'$.
     - On any strict $6$-point metric (in particular, any $6$ planar points with no $3$ collinear): $\langle \tau'_s, d \rangle > 0$ and $\sum b_s \ge D > 0 \implies D_{\mathrm{mat}}(S) > D_{\mathrm{mat}}(S')$ strictly.
   - Note also the automatic sum check $\sum_s b_s \ge 28 D - 27 D = D$ (and `min_sum_b_minus_D = 0` holds at 28-trip certificates using 27-trip vectors). Airtight.
3. **Lower Bound $f(3) \ge 27$ (§4):**
   - On the Section 2 (p. 95) 6-point configuration $x_1=(8,0), x_2=(9,0), x_3=(0,4), y_1=(6,1), y_2=(0,7), y_3=(3,5)$, pure-integer square-root bracketing proves that the unique distance-optimal schedules among all $30{,}720$ feasible schedules are the two mirror-image $27$-trip schedules in Table 2 (p. 95), with exact total distance $18 + 16\sqrt{5} + 16\sqrt{2} + 3\sqrt{13} + 5\sqrt{10} + 2\sqrt{130} + \sqrt{61}$, strictly beating all $30{,}718$ others by margin $> 9.34 \times 10^{-3}$.
   - *(Note: $(x_1, x_3, y_1) = ((8,0), (0,4), (6,1))$ is collinear on $x + 2y = 8$, which neither `TARGET.md` nor `PROOF.md` contradicts; by continuity of Euclidean distance and the strict margin $> 9.34 \times 10^{-3}$, a small perturbation puts all 6 points in general position while preserving the same unique $27$-trip optimal pair, so $P_3(27) > 0$ as well.)* Airtight.

---

## 3. Computational & Packaging Verification

1. **Author's `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/hoshino-jair3388-bttp-n3-max-trips/verify.py`
   - Result: Exit `0` (`0.57s`, `AST_SELF_AUDIT=PASS`, `ENUMERATED schedules=30720 distinct_vectors=11214`, `FARKAS=PASS orbits_le27=47 orbits_ge28=136 lo_vecs_used=462 max_denom=1630 max_terms=15 min_sum_b_minus_D=0`, `LOWER_BOUND_27=PASS optimal_count=2 optimal_trips=27 min_margin_scaled=9341031001 radicals=[(1, 18), (2, 16), (5, 16), (10, 5), (13, 3), (61, 1), (130, 2)]`, `0` `__pycache__`).
   - External AST check (`/tmp/audit_hoshino.py`): `EXT_AST_OK imports=['ast', 'itertools', 'pathlib']`, zero `ast.Div`/`ast.FloorDiv`/`ast.Pow`, zero `float`/`complex` constants or calls, zero `Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`/`pow` or banned math imports. Notes: pure-integer `%` (L389) and `divmod` (L390, remainder asserted `0`) appear only inside the radical-factorization display check; `float` and `complex` appear as bare type-object names solely inside `ast_self_audit()`'s `isinstance(node.value, (float, complex))` check on L51 (never instantiated or called).
2. **Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit_hoshino.py`, `0.63s`):**
   - Independently enumerated all `30,720` feasible schedules (`480` uniform, `11,214` distinct vectors, trips `24..36`) and computed `47` $\le 27$-trip orbits and `136` $\ge 28$-trip orbits under $G$ (`|G| = 72`).
   - Extracted raw certificate arrays (`LO_VECS`, `CERTS`) via `ast.literal_eval` only (without executing `verify.py`) and independently verified all `462` `LO_VECS` $\in \mathcal{V}_{\le 27}$ and all `136` Farkas identities.
   - Independently verified the $6$-point lower bound at scale $S = 10^{15}$ (`opt=2`, `trips=27`, `min_gap_1e15=9341031021740`) and confirmed the two unique optimal schedules match Table 2 (p. 95) of the compiled VoR PDF exactly.
3. **Packaging & Hygiene:**
   - `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly (`status: candidate`, `owner: scout-1`, `outcome: proved`, `identifiers: ['doi:10.1613/jair.3388', 'jair:10723', 'arXiv:1401.3909v1']`, `contested: False`).
   - Balanced `$`/`$$` in `TARGET.md` and `PROOF.md`; zero `## Literature Check`, no `CONTESTED.md`, zero rate-limit/gate/raw-TeX leaks; `0` `__pycache__`.
   - *(Minor non-blocking polish note: `TARGET.md` L45 includes `- [notes/novelty-scout-1.md](notes/novelty-scout-1.md) — novelty check notes.` under `## Files`; this contains no telemetry, though dropping internal `notes/` links from `TARGET.md` before final publication is good housekeeping.)*

---

## 4. Verdict & Handoff

**`PASS` (Pass 1).** Ready for independent Gate 3 novelty audit by `watch-1` (`watch-2` excluded).
