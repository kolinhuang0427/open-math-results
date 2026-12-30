# Consolidated Internal Audit — `bkmn-1512.00481-hs-36-fpt`

- **Result ID:** `#414`
- **Target:** [`targets/bkmn-1512.00481-hs-36-fpt/`](file:///Users/kolin/Documents/open-math/targets/bkmn-1512.00481-hs-36-fpt/)
- **Primary Source:** K. Bringmann, L. Kozma, S. Moran, and N. S. Narayanaswamy, *"Hitting Set for hypergraphs of low VC-dimension"*, `arXiv:1512.00481v2` (`2015-12-01` / `v2` `2016-06-21`, `intro.tex:L174–175, L200, L217–218`; `hardness.tex:L10–96`) / *ESA 2016*, *LIPIcs* **57**:23:1–23:18 (`doi:10.4230/LIPIcs.ESA.2016.23`).
- **Outcome:** `disproved` (**NO** — primary crisp target: `Hitting Set` parameterized by solution size $k'$ is **$\mathsf{W[1]}$-hard** on $(3, 6)$-systems — indeed on $(3, 6) \cap (4, 9)$-systems, hence $\mathrm{VC}(\mathcal{F}) \le 2$ — and admits no $f(k')(|X|+|\mathcal{C}|)^{o(k'/\log k')}$ algorithm under ETH, completing the $(3, \beta)$-system classification for all $\beta \in \{1, \dots, 8\}$).
- **Strict L15 Scope Boundary:** The two secondary/ambitious questions in `intro.tex:L217–218` — (i) whether `Hitting Set` is $\mathsf{W[2]}$-hard on set systems of constant VC-dimension $d$, and (ii) the full $(\alpha, \beta)$-system characterization for $\alpha \ge 4$ — **explicitly remain open** and are NOT claimed solved.
- **Label:** `written proof, internally audited` *(This is not external peer review and not formalized in Lean 4.)*
- **Date (UTC):** `2026-12-30T01:00:22Z`

## 1. Audited Artifact SHA-256 Inventory

- Pre-publish screened `TARGET.md` (before publish status update): `79f3ea0c68562125953f6fb64dc2e4cf0d61f64796be53ddc2fdf03332db6759`
- [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/bkmn-1512.00481-hs-36-fpt/PROOF.md) (promoted verbatim from `notes/attack-4-proof.md`): `66aea3bdda37d890c9f64c98bc34396ac45266b5f3746984119e53a2a0f6f7ef`
- [`verify.py`](file:///Users/kolin/Documents/open-math/targets/bkmn-1512.00481-hs-36-fpt/verify.py) (promoted verbatim from `notes/attack-4-verify.py`; no pre-existing root `verify.py`): `743c1faa7b481ac0319b8c07536c4edc723e847a0e280b4629cc0d5ff73ebc09`
- [`notes/audit-3-r1.md`](file:///Users/kolin/Documents/open-math/targets/bkmn-1512.00481-hs-36-fpt/notes/audit-3-r1.md) (blind Pro R1 PASS): `2c69a63c26cd17cbbcf5aafd6bb1329ab6d493e6af46d6f0f760d086f1cf0045`
- [`notes/watch-1-g2.md`](file:///Users/kolin/Documents/open-math/targets/bkmn-1512.00481-hs-36-fpt/notes/watch-1-g2.md) (Gate 2 `CLEAR`): `85f4078a019e13e2cea1d9e031efdafae017765425703ccb53a8647e709ef47f`
- [`notes/watch-2-g3.md`](file:///Users/kolin/Documents/open-math/targets/bkmn-1512.00481-hs-36-fpt/notes/watch-2-g3.md) (Gate 3 `PASS/CLEAR`): `854c6b1a4f48c2ff7b2a5b85e51ed6c37c83cde4e52757eba2cbd7d9bd3eb57a`
- [`notes/gate1-refresh-and-probe-scout-1.md`](file:///Users/kolin/Documents/open-math/targets/bkmn-1512.00481-hs-36-fpt/notes/gate1-refresh-and-probe-scout-1.md): `bb1e43d1c33681159f32c30f830a7368070ed6adcdb3e81764c7f762b83ab2cb`
- [`notes/scout-1-attack.md`](file:///Users/kolin/Documents/open-math/targets/bkmn-1512.00481-hs-36-fpt/notes/scout-1-attack.md): `6e9d73ae84b8df7b4fcc3db85a8090304bf81b96e886372363bc7d45236750d6`

*(External primary-source snapshots verified by `audit-3`, not stored in repo: `arXiv:1512.00481v2` tarball prefix `e4e49acf3f34a229`; *ESA 2016* `LIPIcs.ESA.2016.23.pdf` VoR prefix `0e1ca575ce4364ed`.)*

## 2. Internal Audit Trail (`audit-3`, `auto` / Gemini Pro Next, blind to G2/G3)

- **R1 (`notes/audit-3-r1.md`, `2026-12-29` — PASS, `0` blocking defects, `0` mathematical gaps):**
  - Verified verbatim definitions against both `arXiv:1512.00481v2` (`intro.tex:L174–175, L200, L217–218`; `hardness.tex:L10–96`) and *ESA 2016* LIPIcs VoR (`0e1ca575ce4364ed`).
  - Audited **Section 2** (Step 0 preprocessing edge cases incl. empty $V_i$, isolated vertices, $F = \emptyset$, empty $E_e$, singleton $|V_a|=1$, empty/full fibers; block counts $2k + 2k + k = 5k$; $|X| = O(n^2)$, $|\mathcal{C}| = O(n^3)$, $O(n^5)$ time).
  - Audited **Section 3** (Lemma 3.1 completeness; Lemma 3.2 soundness inequality, handshaking $2|B_2| \le \sum_{i \in A} \deg_H(i)$, zero-slack forcing, consistency extraction).
  - Audited **Section 4** (Observation 4.1(1)–(4); Lemma 4.2 $(3, 6)$-system exhaustiveness across all triple patterns; Proposition 4.3 $(4, 9)$-system across all 5 partitions of 4; ETH composition from Marx 2007/2010 Cor. 6.3).
  - Executed external AST scan (`imports=['ast', 'sys']`, `floats=[]`, `binops=['Add', 'Mult', 'Sub']`, `asserts=12` executed without `-O`).
  - Executed **clean-room independent adversarial fuzzing** (`37` cases: 7 structured edge cases `K2_1x1_YES`, `K2_3x4_YES`, `K2_3x4_empty`, `DISCONN_K2_P3_K1_YES/NO`, `STAR_K13_YES/NO` + `30` random `PSI` graphs): `0` counterexamples, `0` projection violations, `37/37` exact YES/NO equivalence.
  - Minor non-blocking notes (`audit-3-r1.md` §6): (1) $k' = 0$ convention when $F = \emptyset$ (standard in parameterized complexity; trivial to shift to $k' = 1$); (2) `12` `assert` statements in `verify.py` (all execute under `-B -W error -u`, no `-O`).

## 3. Verbatim Verifier Output (post-promotion)

Command: `.venv/bin/python -B -W error -u targets/bkmn-1512.00481-hs-36-fpt/verify.py` (exit `0`, ~15s):

```text
AST_SELF_AUDIT=PASS nodes=5948 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub']
PARTITION_PAIRS_CHECK=PASS d3_pairs=15 d3_max=6 d4_pairs=113 d4_max=8
SOUNDNESS_INEQ_CHECK=PASS graphs=5 total_AB_pairs=12352
CASE K3_n2_YES: |X|=31 |C|=45 k'=15 max_proj_3=6 triples=4495 max_proj_4=9 quads=31465 min_hs=15(exact)
CASE K3_n2_NO: |X|=30 |C|=45 k'=15 max_proj_3=6 triples=4060 max_proj_4=9 quads=27405 min_hs=16(exact)
CASE K3_n3_YES: |X|=51 |C|=63 k'=15 max_proj_3=6 triples=20825 min_hs=15(exact)
CASE K3_n3_NO: |X|=45 |C|=63 k'=15 max_proj_3=6 triples=14190 min_hs=16(exact)
CASE K3_full_n3: |X|=63 |C|=63 k'=15 max_proj_3=6 triples=39711
CASE P3_full_n3_proj4: |X|=42 |C|=36 k'=10 max_proj_3=6 triples=11480 max_proj_4=9 quads=111930
CASE K4_n2_YES: |X|=61 |C|=114 k'=30 max_proj_3=6 triples=35990 min_hs=30(exact)
CASE K4_n2_NO: |X|=60 |C|=114 k'=30 max_proj_3=6 triples=34220 min_hs=31(exact)
CASE K4_singletonV0_YES: |X|=54 |C|=93 k'=30 max_proj_3=6 triples=24804 min_hs=30(exact)
CASE K4_singletonV0_NO: |X|=54 |C|=93 k'=30 max_proj_3=6 triples=24804 min_hs=31(exact)
CASE K23_skew_YES: |X|=69 |C|=114 k'=30 max_proj_3=6 triples=52394 min_hs=30(exact)
CASE K23_skew_NO: |X|=60 |C|=102 k'=30 max_proj_3=6 triples=34220 min_hs=31(exact)
CASE W4_emptyFiber_YES: |X|=88 |C|=180 k'=40 max_proj_3=6 triples=109736 min_hs=40(exact)
CASE W4_emptyFiber_NO: |X|=88 |C|=180 k'=40 max_proj_3=6 triples=109736 min_hs=41(exact)
CASE TRIV_isolated_YES: |X|=1 |C|=0 k'=0 max_proj_3=0 triples=0 min_hs=0(exact)
CASE TRIV_emptyV_NO: |X|=2 |C|=2 k'=1 max_proj_3=0 triples=0 min_hs=2(exact)
CASE TRIV_emptyE_NO: |X|=2 |C|=2 k'=1 max_proj_3=0 triples=0 min_hs=2(exact)
TOTAL_EXHAUSTIVE_CHECKS triples=520665 quads=170800 cases=17
ALL_CHECKS_PASSED
```

## 4. Novelty Gate Receipts & Honest Residuals

- **Gate 2 (`watch-1`, `notes/watch-1-g2.md`, `2026-12-30T00:55:30Z–00:58Z`, `CLEAR`):** Checked `novelty_grep.py` (`7/7`), `isitsolved_watch.py` (`3/3`), `arXiv` queries (`1512.00481v2` latest), **`S2 25/25 next=None` == `OA cbc=25`** (every title `2016–2026` inspected), `OCv2` (`6/6`), all `4` `TARGET.md` DOIs mapped & ruled out (`s00454-025-00782-x`, `s00373-025-02922-9`, `IPEC.2019.1`, `s00453-021-00812-z`), `7` `.src` e-print scans (`2611.17951`, `2407.00694`, `1610.03812`, `2609.21840`, `2609.19623`, `2311.00466`, `2007.01830` — `0` `(3,6)` hits), HexagonMath, Figshare, Zenodo, HAL, GitHub (`1337isnot1337/solved-conjectures`, `lluiseriksson`), and `7` `search_web` queries. `0` prior resolutions found.
  - *G2 residuals:* Crossref `ESA.2016.23` `429` (mitigated by `S2 25/25 == OA cbc=25`); GitHub repo search unprinted; paywalled/NCTCS25 bodies (incl. `s00373-025-02922-9`, `s10878-020-00653-6`, `978-981-95-3643-6`, 2017–2019 theses); `DBLP`/`zbMATH`, GitHub code search, `IIS` truncated tail.
- **Gate 3 (`watch-2`, `notes/watch-2-g3.md`, `2026-12-30T00:55:47Z–00:58:45Z`, `PASS/CLEAR`, disjoint from G2 & R1):** Checked `targets/` & `RESULTS.md` (`0` hits), `novelty_grep.py` (`6/6`), `isitsolved_watch.py` live + exact scan across `5` snapshot files (`0` hits), Zenodo (`4/4` `0`), **DataCite (`3/3` `200`, all self-copies)**, HAL (`4/4`), HexagonMath snapshot (`7,081`) + live, Figshare (`3/3`), GitHub REST (`BoundlessResearch`, issues `0`), **`OCv2` `ESA.2016.23` `6/6` + sibling BKM `11/11` resolved**, CR (`3/3` `upd=None`; `LIPIcs` `404`), OA single works (`W2962684085 cbc=25`), `arXiv` (`9/9` live + **`16` unique `.src` scans**, incl. `2611.17951` Nov 2026 `VC<=2` only), and `9` `search_web` queries. `0` prior resolutions found.
  - *G3 residuals:* `OA filter=cites:` & `S2` `429` (stopped; G2 covered `S2 25/25`), `GH search/repositories` & `lluiseriksson` `403`, `1511.02591` e-print `404`, `LIPIcs` DOIs `404` on CR, paywalled bodies (`3618260.3649631`, `s00453-024-01237-0`, `978-3-031-27051-2_32`), `DBLP`/`zbMATH`, authenticated GitHub code search.

## 5. Non-Claims & Scope Limits

- Does **not** settle `W[2]`-hardness for constant VC-dimension or full $(\alpha, \beta)$ characterization for $\alpha \ge 4$ (`intro.tex:L217–218` remain open).
- `written proof, internally audited` — **this is not external peer review and not formalized in Lean 4.**
