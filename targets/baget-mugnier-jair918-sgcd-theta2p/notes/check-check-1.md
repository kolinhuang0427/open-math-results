# Gate 1 Independent Verification — `baget-mugnier-jair918-sgcd-theta2p`

- **Verifier:** `check-1` (Flash independent verifier, `gemini-flash-next`)
- **Timestamp (UTC):** `2026-12-26T03:13:36Z`
- **Verdict:** **`PASS`** (zero blocking defects; spotless proof and verifier)
- **G2 status:** `watch-1` already assigned Gate 2 novelty check (do not re-wake).

## 1. Layout, Dedup & Hygiene

- Present: `TARGET.md` (`47` L), `PROOF.md` (`206` L), `verify.py` (`672` L), `notes/novelty-scout-4.md` (`43` L).
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc`.
- Dedup clean: unrelated `theta2p` targets and an unrelated Rudolph–Thomazo–Baget–Mugnier (`arXiv:1412.4485`) `RESULTS.md` entry.
- `tools/gen_index.parse_target_md` passed: `status: candidate`, `owner: scout-4`, flat `source:` string with zero `\"`, flat `identifiers:` list (`doi:10.1613/jair.918`, `jair:10301`, `arxiv:1106.1800`), `## Scope and Non-Claims` present.
- Math delimiters balanced (`TARGET.md`: `dd=0`, `single_d=154`; `PROOF.md`: `dd=32`, `single_d=1352`); `leaks=[]`.

## 2. Primary Source & Verbatim Statement Check

- OA VoR PDF downloaded to `scratch/baget02/paper.pdf` (`HTTP 200`, `580,061` B, `41` pp., SHA-256 `c18739d82d00d2a610f18e046d3f20688e078ca3694cd801397a6186dedc2c0b`, exact match to `TARGET.md` and `notes/novelty-scout-4.md`).
- Because the PDF text layer uses a custom encoding on several pages, verified visually via `page_image` on pp. 1, 3–4, 17–18, 22–25, 28–29, and 33–35 (= journal pp. 425, 427–428, 441–442, 446–449, 452–453, 457–459):
  - Header & license (p. 1): `Submitted 06/01; published 06/02`, `©2002 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.`
  - Verbatim §7.3 p. 458 (= PDF p. 34) open statement confirmed word-for-word: *"We did not either manage to assign a complexity class for the $\mathcal{SGC}^d$-DEDUCTION and $\mathcal{SR}^{rr}\mathcal{C}^d$-DEDUCTION problems, though both problems trivially belong to $\Delta_2\mathrm{P}$."*
  - Theorem 15 (p. 457), its flawed `|C| = 1` proof (p. 458), Table 1 `?` and `co-DP-C` entries (p. 459), Definitions 1–3 (pp. 427–428, multiset `U`, `I = ∅` allowed), Definitions 10–11 (pp. 441–442), Definition 13 (p. 446), Definition 15 & Property 8 (p. 449), Properties 11–12 & Theorem 12 (pp. 452–453, standing bounded-arity assumption) all match `TARGET.md` and `PROOF.md` exactly.
  - `TARGET.md` `Scope and Non-Claims` accurately discloses bounded arity, single SG vs. finite set of SGs, unresolved sibling problems ($\mathcal{SGC}^{rr}$-DEDUCTION, $\mathcal{SR}^{rr}\mathcal{C}^{rr}$-DEDUCTION), and the standard Kadin (1988) citation.

## 3. `verify.py` Audit & Clean-Room Verification

- Strict external AST audit of `targets/baget-mugnier-jair918-sgcd-theta2p/verify.py`: `AST_IMPORTS: ['ast', 'sys']`, `AST_NAMES: []`, `AST_OPS: []` (zero floats, divisions, modulo, exponentiation, shifts, or bitwise operations).
- Ran `.venv/bin/python -B -W error -u targets/baget-mugnier-jair918-sgcd-theta2p/verify.py` -> exit `0`, verbatim stdout:
  - `AST_SELF_AUDIT=PASS nodes=4981`
  - `GADGET_ISOLATION_OK formulas=6 tag_len=3 support_ctypes=1 support_rtypes=7 muts_rejected=3`
  - `PNP_PARALLEL_REDUCTION_OK cases=144`
  - `RR_CLOSURE_OK steps=3 repair_and_trigger_verified=True`
  - `BH_ALTERNATION_OK cases=[(1, 4, 2, 3), (2, 16, 4, 5), (3, 64, 6, 7)]`
  - `ALL_CHECKS_PASSED`
- Independent zero-float clean-room verifier `scratch/check_baget02.py` (tests $N = 5$ constant-support gadget including empty formula, empty clause, 1-literal padded clause, repeated variable in clause, UNSAT subset, and absent tag `(1,1,1)`; tests the $\mathrm{P}^{\mathrm{NP}}_\parallel \to \bigwedge_{s=0}^q (U_s \Rightarrow W_s)$ reduction and `EVEN-MAX-SAT` monotonicity for $q \in \{0, 1, 2, 3\}$ incl. empty query batch $q = 0$; tests the fixed-$k$ $\mathrm{coBH}_{2k}$ / $\mathrm{BH}_{2k+1}$ alternating-chain DP and hardness identities for $k = 1, 2, 3$) -> exit `0`, verbatim stdout:
  - `GADGET_CLEANROOM_OK cases=5 absent_tag=True`
  - `THETA2P_REDUCTION_OK q=0..3 checked=138`
  - `BH_CLEANROOM_OK k=1..3`
  - `BAGET02_CLEANROOM_OK`

## 4. Hand-Audit of `PROOF.md`

- **Lemma 1:** Exact (`X -> irr(G) <=> X -> G`, empty trigger/obligation handled; even if `C_{(0)}` and `C_{(1)}` shared an individual marker outside normal form, both map to the unique matching marker node in normal-form `irr(G)`).
- **Lemma 2:** Exact under constant $k_{\max}$ via Properties 11–12 (`L <= N + M`, normal form maintained at each step, `G^R ⊆ G_L`, fullness gives `G_L -> G^R`, `R = ∅` gives `L = 0`).
- **Theorem A ($\Theta_2^P$-completeness):**
  - Membership: `2m` (resp. `2m+1`) parallel `Reach_{R^{rr}}` queries, handles both single SG and finite set of separate SGs cleanly.
  - Hardness: Fixed constant support $\mathcal{S}_0$ (`|T_C|=1`, `|T_R|=7`, max arity `3`, `I = ∅`); Lemma 3 component isolation (`root`, unique `bit_0`/`bit_1` path, `tval`, irreflexive `neg`, 7 non-FFF `sat_3` triples, `unsat` for empty clause); $U_s$/$W_s$ boundary cases $c^*(x) = 0, q$ and $q = 0$ all exact; $Q = [\top]$ maps into nonempty $\mathcal{G}$.
- **Corollary C (Theorem 15 correction):** Exact — Theorem 15's proof on p. 458 handles only `|C| = 1`, whereas unbounded `|C|` is $\Theta_2^P$-complete, contradicting `coDP` membership unless `DP = coDP` $\implies \mathrm{PH} \subseteq \Sigma_3^P$ (Kadin 1988).
- **Theorem B (fixed-$k$ $\mathrm{coBH}_{2k}$ / $\mathrm{BH}_{2k+1}$ completeness):** Padding with `([unsat], [unsat])` works cleanly (note membership allows arbitrary bounded-arity supports, adding a fresh unary type keeps `k_max >= 1`). `A_t in NP`, nesting, `A_{2k+1} = ∅` via `|B(v_{2s})| >= s`, parity characterization `f(v(x)) = 1 <=> r(x) even`, deduction shift `A'_1 = {q=1}, A'_{t+1} = {q=1} ∩ A_t`, and hardness formulas for `coBH_{2k}` / `BH_{2k+1}` (and `k = 0`) are all completely sound.

## 5. Residuals for Gate 2 / Gate 3

- `OpenAlex` skipped (cooldown until `~2026-12-26T04:40Z`); `DBLP` and `ECCC` skipped; `S2` `ARXIV:1106.1800` hit `429` at offset `50`.
- Per `notes/novelty-scout-4.md`, Gate 2 should check `arXiv:2310.12884`, `10.1007/978-3-642-29449-5_2` (`SGBF`), Chein & Mugnier (2009) Thm. 11.12 errata/citers, quoted Zenodo/DataCite/GH/`zbMATH` queries, and remaining `ARXIV:1106.1800` citers.
