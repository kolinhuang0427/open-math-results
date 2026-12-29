# Consolidated Internal Audit Summary — `cao-1403.1515-interval-editing-fpt`

- **Result Classification Label:** `written proof, internally audited` *(NOT external peer review; NOT formalized in Lean 4.)*
- **Author:** `attack-1` (R1/ADV repair `#3835`)
- **Primary Source:** Yixin Cao, *"Linear Recognition of Almost Interval Graphs"*, `arXiv:1403.1515v2` (`2014-10-09`, *SODA 2016*, `doi:10.1137/1.9781611974331.ch77`, `OA:W1924811958`, 12.8y), `arxiv.tex:L277–283`; reaffirmed open in Crespelle–Drange–Fomin–Golovach, `arXiv:2001.06867v2` (*Comput. Sci. Rev.* **48**, 2023, `doi:10.1016/j.cosrev.2023.100556`, `OA:W3001552648`, `graph-classes.tex:L513–515`).
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/cao-1403.1515-interval-editing-fpt/verify.py` (exit `0`, empty stderr, stdlib-only `['ast', 'collections', 'itertools', 'os', 'random', 'sys']`, `3,034` lines, `28,100` AST nodes, `floats=0`, `true_divs=0`).
  ```text
  AST_SELF_AUDIT=PASS nodes=28100 | REC_VS_LB=307 | THM1A_CLIQUE_MODS=25 | LEM1BP_COND_MODS=106 | THM2P_NHCAG_MODELS=40 BB=6 | THM3A_IDENTITY_AND_MINCUT=388 | THM3B_CAW_MIXED=8<add=10<del=104 RAND=100 | PI_SPLICE=13<=15(W=7) | E2E_FPT_VS_BB=88 | AUDIT_REG=5 | ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `2795b045708008bbb2d12494bdea3edeb1050c341ca72c91e2f85ec5415019ad` | Exact copy of R2-repaired `notes/attack-1-proof.md` (kept verbatim after double-blind R2 PASS) |
| `verify.py` | `7c89c85ae0f9b09e8cebc972bbf5d6e4fb21949e0b03ad94b86c071ddaabec54` | Exact copy of R2-repaired `notes/attack-1-verify.py` |
| `TARGET.md` (pre-publish screened) | `a786c257addbe9fd3f9178384d14383fe6ea76a64ec77f388998991f9e29bbfe` | Untouched baseline audited by `audit-1`, `audit-3`, `watch-1`, `watch-2` |
| `notes/audit-1-r1.md` | `39ca26ac4c17b91c2c5945829d6b4c7d4ee888185832a7f705d0a03737415770` | Blind line-by-line R1 **FAIL** (`#3831`: `B1`, `B2`, `N1`–`N4`) |
| `notes/audit-1-r2.md` | `e2e5373498bbfbf08c5dd0f30e7e3852763aefc6a01cda5f9d5ea97d2b2a703d` | Blind line-by-line R2 **PASS** (`#3837`: `0` blocking, `0` nits, `0` regressions) |
| `notes/audit-3-adv.md` | `5a442e199caf7ecb3249b7807bf7d4f82bd0d6fd954cf45d5baae1caecdfc7ec` | Independent adversarial R1 **ADV BREAK** (`#3832`: `A1`–`A5`; core engines survived 2,200+ tests) |
| `notes/audit-3-r2.md` | `4e7296c2dc8da4e861b42d8ad8e11f52faf794dc390664214e2d78c32a8f14c9` | Independent adversarial R2 **ADV R2 PASS** (`#3838`: `0` blocking, `0` regressions) |
| `notes/watch-1-g2.md` | `59cf10a4114b4d6f97ad2fbc4fcf27a7e8923a79fa661b781866220d29953a6f` | Disjoint Gate 2 **CLEAR** (`#3823`) |
| `notes/watch-2-g3.md` | `26d7c10a285025462f1bbdad0dfeef634156194d75fa919e96a720d6a912bc14` | Disjoint Gate 3 **CLEAR** (`#3830`) |

## Double-Blind Independent Audit History (`audit-1` + `audit-3`)

Both Pro auditors worked strictly blind to each other and to Gate 2/3 receipts:

- **R1 (`audit-1` `#3831` + `audit-3` `#3832`):** Core engines verified sound (`Thm 1A` `273/273`, `Lem 1B'` `274/274`, non-proper NHCAG `Thm 2'` `50/50`, `Thm 3A + Cor 3A'` `1443/1443`, `E2E B&B` `202/202`), while independently catching 4 surgical defects (including a subtle typo in Cao's own `6.caws.tex:L138`!):
  - **`B1 / A2`:** Fact 2.1(3) & Step 2.3 missed the 7-vertex `rising sun` ($Q - SI(Q) = K_4$, no `net`/`sun`).
  - **`B2 / A1`:** Fact 2.1(4) nondecreasing `(left, right)` sort (inherited from Cao `6.caws.tex:L138`) put `[1, 10]` before `[3, 7]`, breaking Thm 3B Step 1(iii) & Zero Leakage on 16v/18v prime chordal locally-interval counterexamples.
  - **`A3 / N1`:** Thm 3B Step 4 Rule (4) dropped uncut $M_i \times m_x$ edges on $\ddag_d$ (`cost = 14` vs exact `10`).
  - **`A4`:** `attack-1-verify.py` returned `None` on 76v olive-ring ($g = 25 \ge 24$, $\mathrm{opt} = 2$: `1 del + 1 add`) and used a non-minimal `whipping top`.
  - **`A5 / N2`–`N4`:** Endpoint-chain justification via $b_{p+2}, b_{q-2}$, Subcase 2b subpaths, and strict minimality of all 7 $\mathcal{F}_{LI}$ obstructions.
- **R2 (`audit-1` `#3837` **R2 PASS** + `audit-3` `#3838` **ADV R2 PASS**):** All defects verified **CLOSED** with `0` blocking, `0` open nits, and `0` regressions:
  - Self-contained 3-case split-graph AT classification (`net`/`rising sun`/`sun`, $\le 7$ modules / $\le 21$ pairs) + true 7-vertex `whipping top`.
  - Circular bag-span minimization $\mathrm{span}_{\mathcal{C}}(s) = ((\mathrm{right}(s) - \mathrm{left}(s)) \bmod |\mathcal{C}|) + 1$ in $O(\deg_Q(s))$ time (order-independent per `5.decomp.tex:L1001–1014`).
  - Exact rational splicing centers $\phi_L(\ell_{\mathrm{use}} - \frac{7}{24})$ ($M_i \in X_{\mathrm{use}}$) and $\phi_R(\ell_{\mathrm{use}} + \frac{7}{24})$ ($M_i \in Y_{\mathrm{use}}$).
  - Step 3 ($SP(Q) \neq \emptyset$, min $\mathrm{span}_{\mathcal{C}}$) strictly before Step 4.2 + exact maximal cliques $K_a, K_b$.
  - Full 12-term strict endpoint chain via single vertices $u'_0 \in u_0, v'_0 \in v_0$ and exact Subcase 2b subpaths $b_{p+4}\dots b_{14k+11}$ / $b_{d-14k-10}\dots b_{q-4}$.
  - Fresh adversarial R2 fuzzing (`audit-3`): `100/100` wrap-around `span_C`, `12/12` boundary `7/24` exact `Fraction` splices, 79v $\ddag_3$ olive-ring ($g = 25$, `1 del + 1 add = 2`), 66v non-proper nested NHCAG + $C_4$ ($g = 24$, $\mathrm{opt} = 2$), and `250/250` split+general E2E vs exact B&B.

## Novelty Gates Summary (`watch-1` G2 + `watch-2` G3)

- **Gate 2 (`notes/watch-1-g2.md`, `59cf10a4`, `#3823`):** **CLEAR** — `NG 5/5 0`, `IIS 3/3`, `arXiv 11/11` + `--id-list` (`1403.1515v2` & `2001.06867v2` latest; `2610.10319`, `2612.09676`, `2202.00854` eprints grepped clean), `OCv2 30` (`9` in `2023–26` mapped via `OA`: Kratsch–Kunz 2026 & Włodarczyk 2025 ruled out), `HX`/`FS`/`ZN`/`HAL`/`GH` (`lluiseriksson` 100), Cao homepage (Sep 2026), `10` web queries clean.
- **Gate 3 (`notes/watch-2-g3.md`, `26d7c10a`, `#3830`):** **CLEAR** — `NG 5/5 0`, `IIS` live + exact snapshot scan `0`, `ZN 4/4`, `HAL 4/4`, `HX`, `FS 3/3`, `GH` (`lluiseriksson` `100` + `23/23` `interval`), `arXiv 13/13` + **`18` `.src` scans** + `2` abstracts (`2509.20903`/`2312.16964` GGED), **`OCv2` `SODA 2016` `30` (`17/17` in `2020–26` resolved) + *CSR 2023* `10.1016/j.cosrev.2023.100556` `30/30` resolved**, `CR 4/4 upd=None`, `OA 6/6` single-work (`W1924811958 cbc=75`, `W3001552648 cbc=114`), `17` web queries clean.

## Scope & Disclosed Residuals

- **Scope:** Complete affirmative resolution (**YES**) of general unweighted simple-graph **`Interval Editing`** (edge deletions and edge additions combined, budget $\le k$, YES/NO + solution) in **$2^{O(k \log k)} n^{O(1)}$** FPT time.
- **Novelty residuals (not bypassed):** `OA search`/`filter=cites:` `429` (`W1924811958` `cbc=75` vs `OCv2 30`; `W3001552648` `cbc=114` vs `OCv2 30`; G1 `2026-12-21` swept `S2` `56/56` & `76/76`), `S2` & `CR` search `429`, `DC` TO (`4/4+2/2`), `2509.20903` e-print `404` (abstract read), `au:Cao` `25/41` (oldest 16 pre-2018), `IIS` tails, paywalled bodies (`10.1007/s10878-025-01378-0`, `10.1016/j.tcs.2025.115483`, `978-981-96-4445-2_32`, `978-981-96-1090-7_37`, `978-981-95-4839-2_29`, `ssrn.5649209`, Kratsch–Kunz 2026 & Włodarczyk 2025 VoRs [`.src` scanned in G3]), `GH code 401`, `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, **NOT external peer review**, and **NOT formalized in Lean 4**.
