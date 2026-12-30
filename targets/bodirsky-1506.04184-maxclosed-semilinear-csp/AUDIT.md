# Consolidated Internal Audit — `bodirsky-1506.04184-maxclosed-semilinear-csp`

- **Result ID:** `#415` (FLAGSHIP — double-blind Pro audit)
- **Target:** [`targets/bodirsky-1506.04184-maxclosed-semilinear-csp/`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/)
- **Primary Source:** Manuel Bodirsky and Marcello Mamino, *"Tropically convex constraint satisfaction"*, `arXiv:1506.04184v2` (`2015-06-12` / `v2` `2017-03-22`, `intro.tex:L158–163`, `ms.tex:L58–61`, `results.tex:L106–122`, `syntax.tex`, `duality.tex`; *CSR 2016*, `doi:10.1007/978-3-319-34171-2_7`; *Theory of Computing Systems* **62** (2018), `doi:10.1007/s00224-017-9762-0`).
- **Outcome:** `proved` (**$\operatorname{CSP}(\Gamma_0)$ is $\mathbf{NP}$-complete**, hence $\operatorname{CSP}(\Gamma_0) \in \mathbf{coNP} \iff \mathbf{NP} = \mathbf{coNP}$; Theorem 2 further proves $\mathbf{NP}$-completeness of the closed fragment $\Gamma_0^{\mathrm{cl}}$ without `<` [even over $\mathbb{Z}$ and with weakened $x \le 1, x \le -1$], the purely open fragment $\Gamma_0^{\mathrm{open}}$ with strict `<` only, and `Max-2VPI`).
- **Label:** `written proof, internally audited` *(double-blind internal Pro audit; this is not external peer review and not formalized in Lean 4.)*
- **Date (UTC):** `2026-12-30T01:28:30Z`

## 1. Audited Artifact SHA-256 Inventory

- Pre-publish screened `TARGET.md` (before publish status update): `a0e825e6994b413f28b6aa7cb6bc042301af27d54d4d0c136d1dfad857db330c`
- [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/PROOF.md) (promoted verbatim from `notes/attack-3-proof.md`): `43289138a9f775ba6b5d2045d1b99d5e60df0d8699eadb1d8a68b476d87e367e`
- [`verify.py`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/verify.py) (promoted verbatim from `notes/attack-3-verify.py`; no pre-existing root `verify.py`): `275a712548165f6274914cdddd6bf2e7116194762dae7710151d405de16a9154`
- [`notes/audit-1-r1.md`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/audit-1-r1.md) (blind Pro R1 line-by-line audit, PASS): `1e26cc03f13c7542154ee6ee975fe7dc80e84f368ce1021a5dddadcf0d50fc02`
- [`notes/audit-2-adv-r1.md`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/audit-2-adv-r1.md) (independent adversarial blind Pro hunter ADV R1, PASS): `01ec0a692c1c8320ad43530fa5b061ddfa63ee861ab1642cc1603088c020c234`
- [`notes/watch-3-g2.md`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/watch-3-g2.md) (Gate 2 `CLEAR`): `02b21898885e069342ce72c2995e79b8d6e6bd0f9a3242f0783069eb961bceff`
- [`notes/watch-4-g3.md`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/watch-4-g3.md) (Gate 3 `PASS/CLEAR`): `abf2d96bf60700d9c2b620b9b1eb38ac344c78548e9fbc984f8fa48f408a8177`
- [`notes/lit-step0-watch-2.md`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/lit-step0-watch-2.md): `77a6e20d17e0a15335848f26662b0c2c5380e60c12bff44e62183506fdc26965`
- [`notes/scout-1-attack.md`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/scout-1-attack.md): `41406cffbfd9a08fa3fd935e02772ec22c747bede738a4c0a4f28aec9063ff20`
- [`notes/scout-1-probe.md`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/scout-1-probe.md): `3f4b3f8c45369e440ef202fbf12d500fd2f38e2316ca6473f35bec447f804252`
- [`notes/scout-5-probe.md`](file:///Users/kolin/Documents/open-math/targets/bodirsky-1506.04184-maxclosed-semilinear-csp/notes/scout-5-probe.md): `2b6da215a52b52ecea229bfcb3b44e319efb09242643a9eb68137cedb369d97c`

## 2. Double-Blind Internal Audit Trail (`audit-1` & `audit-2`, `auto` / Gemini Pro Next)

1. **`audit-1` — Line-by-Line R1 (`notes/audit-1-r1.md`, `2026-12-29` — PASS, `0` blocking defects, `4` minor non-blocking nits `N1–N4`):**
   - Verified verbatim definitions and open-problem statement against `arXiv:1506.04184v2` (`intro.tex`, `results.tex`, `syntax.tex`, `duality.tex`, `ms.tex`), Proposition 1 (`(LP-slack)`), Lemmas 1–2 (monotone triangle-wave & Gray-code inversion), Theorem 1 & Theorem 2(a) ($7n+m+8$ vars, $8n+2m+6$ constraints, soundness over all $t \in \mathbb{Q}$ & weakened $p_0 \le 1, m_0 \le -1$), Theorem 2(b) ($\Gamma_0^{\mathrm{open}}$, dyadic offsets), Theorem 2(c) (`Max-2VPI`), and §7 remarks.
   - Independent adversarial checks: $n = 4$ 8-clause UNSAT 3-CNF Farkas refutations in both weakened $\Gamma_0^{\mathrm{cl}}$ (`238` leaves) and `Max-2VPI` (`122` leaves), exact zero-locus of $w_k(t)$ ($n = 1..5$), and `2,000` random rational max-closure pair checks (`0` failures).
   - Non-blocking nits (`N1–N4`; `PROOF.md` kept verbatim): `N1` Thm. 2(1) $\mathbb{Z}$-domain $\mathbf{NP}$-membership note (standard ILP $\in \mathbf{NP}$ witness theorem after guessing disjuncts, e.g. Borosh–Treybig 1976 / Papadimitriou 1981); `N2` Prop. 1 nonempty clause convention ($d_r \ge 1$); `N3` §1 citation precision (`Observation th-concise` vs `th-normal-form`); `N4` verifier Suite 6 uses mathematically equivalent homogeneous scaling LP rather than literal `(LP-slack)`.
2. **`audit-2` — Independent Adversarial Blind Hunter ADV R1 (`notes/audit-2-adv-r1.md`, `2026-12-29` — PASS, `0` blocking `B*`, `3` minor non-blocking nits `N1–N3`):**
   - Strictly blind to `audit-1`, `watch-3`, and `watch-4`. Verified primary source `arXiv:1506.04184v2`, external AST scan (`floats=0, divs=0, float_call=False, eval_exec=[]`), and all 1,066 lines of `verify.py`.
   - Independent zero-shared-code **Z3 exact `QF_LRA`/`QF_LIA` adversarial hunt:** `16/16` symbolic max-closure proofs, `5/5` symbolic $\Gamma_0^{\mathrm{open}}$ pp-definition equivalences, `76` 3-SAT instances $\times$ `5` encodings = `380` Z3 checks (incl. adversarial $t = -999999/7$, $(10^9+1)/3$, $2^n$, $Z \ge 10^{12}$, wildly slackened fractional models) → **`0` spurious solutions**, exact `Fraction` witness checks up to $n = 25$, `65/65` literal `(LP-slack)` exact Z3 `Optimize` checks, and §7 Remark 2 symbolic check.
   - Non-blocking nits (`N1–N3`): `N1` same $\mathbb{Z}$-domain $\mathbf{NP}$-membership note (also witnessing $\Gamma_0^{\mathrm{cl}}|_{\mathbb{Z}} \neq \Gamma_0^{\mathrm{cl}}|_{\mathbb{Q}}$ via $\{1(a), S_1(x,a), S_2(a,x,x)\}$); `N2` Suite 6 homogeneous LP vs literal `(LP-slack)`; `N3` §7 Remark 2 index shorthand dropping disjunct index $\ell$.

## 3. Verbatim Verifier Output (post-promotion)

Command: `.venv/bin/python -B -W error -u targets/bodirsky-1506.04184-maxclosed-semilinear-csp/verify.py` (exit `0`, ~37s):

```text
SUITE 1 [AST_SELF_AUDIT]: PASS (imports=['ast', 'fractions', 'itertools', 'random', 'sys'], floats=0, ast.Div=0)
SUITE 2 [GRAY_CODE_TRIANGLE_WAVE_EXACT]: PASS (n=1..8 exhaustive_patterns=510, bijections=8/8, noncanonical_t=48/48)
SUITE 3 [GAMMA0_CLOSED_EXACT]: PASS (sat_int_witnesses=80, unsat_farkas_proved=4, farkas_leaves=626, max_closure_pairs=28)
SUITE 4 [GAMMA0_OPEN_EXACT]: PASS (sat_strict_witnesses=39, unsat_motzkin_proved=3, motzkin_leaves=362)
SUITE 5 [MAX_2VPI_EXACT]: PASS (sat_witnesses=19, unsat_farkas_proved=3, farkas_leaves=127, non_unit_slopes=2)
SUITE 6 [NP_SLACK_LP_EXACT]: PASS (mixed_cases=4/4, motzkin_unsat=2/2)
ALL VERIFICATION SUITES PASSED
```

## 4. Novelty Gate Receipts & Honest Residuals

- **Gate 2 (`watch-3`, `notes/watch-3-g2.md`, `2026-12-30T01:22:17Z–01:25Z`, `CLEAR`):** Checked `novelty_grep.py` (`6/6`), `isitsolved_watch.py` (`4/4`), HexagonMath (`5/5`, incl. new 2026 citer `2612.07590` order-free integer congruences), Figshare (`3/3`), Zenodo (`3/3`), GitHub repos (`3/3`), OA single works (`cbc=14/7`), **`S2 15/15 next=None`**, `arXiv` (`7/7`; `1506.04184v2` latest), `4` `.src` scans (`1912.09298v1`, `1804.01710`, `1807.00985v1`, `2504.02715`) + abstracts (`2411.09646`, `2309.02223`), and `7` `search_web` queries. `0` prior resolutions found.
  - *G2 residuals:* `OA`/`CR` (`5/5`)/`S2` search `429`; `2` undisplayed `IIS` reports; Bodirsky 2021 book (`10.1017/9781107337534`), `2401.06405`, and paywalled VoRs (`TOCS 2017`/`TOCL 2022`/`SIDMA 2023`) unread; `DBLP`/`zbMATH`.
- **Gate 3 (`watch-4`, `notes/watch-4-g3.md`, `2026-12-30T01:24:30Z`, `PASS/CLEAR`, disjoint from G2 & `audit-1/2`):** Checked `targets/` & `RESULTS.md` (`0` dups), `novelty_grep.py`, `WATCHLIST.md`, `isitsolved_watch.py` (`4/4`), OA single works (`cbc=7/14`), CR (`CSR 1/None`, `TOCS 4/None`), `OCv2` (`1/5`), **`S2 TOCL 15/15` + `CSR 6/6 next=None`**, **`13` unique `.src` scans** (incl. `2608.24078`, `2411.09646`, `2401.06405`, `2309.02223`, `2012.05314`, `1912.09298`, `1808.10068`, `1807.00985`, `1804.01710`, `2206.13919`, `2504.02715`, `1802.07712`, `1801.02089`), `arXiv` (`5/5`), Zenodo (`4/4`), DataCite (`2/2`), HAL (`4/4`), HexagonMath (`5/5`), Figshare (`3/3`), GitHub REST (`11/11 200`), and `4` `search_web` queries. `0` prior resolutions found.
  - *G3 residuals:* `OA filter=cites:` `429` (both DOIs); `S2 ARXIV:1506.04184` & `CorpusId:298822450` (David Ganz 2026, checked by G2 via HexagonMath) `429`; unread bodies (`Bodirsky 2021` monograph, `Bodirsky–Mamino 2017` DFU, `Jonsson–Thapper 2018`, `Skomra 2018` thesis, `1912.11262`, `GaoWP20`); `Palomar`, `DBLP` (Anubis PoW), `zbMATH` (SSL), GitHub code search (`401`).

## 5. Non-Claims & Scope Limits

- Does not decide whether $\mathbf{NP} = \mathbf{coNP}$ (proves $\operatorname{CSP}(\Gamma_0) \in \mathbf{coNP} \iff \mathbf{NP} = \mathbf{coNP}$).
- `PROOF.md` kept verbatim; minor non-blocking nits (`N1–N4` / `N1–N3`, incl. 1-sentence ILP $\in \mathbf{NP}$ note for $\mathbb{Z}$-domain clause of Thm. 2(1)) are logged above.
- `written proof, internally audited` — **this is not external peer review and not formalized in Lean 4.**
