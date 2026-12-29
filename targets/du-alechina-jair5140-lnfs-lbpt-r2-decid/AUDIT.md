# Consolidated Internal Audit Summary — `du-alechina-jair5140-lnfs-lbpt-r2-decid`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `attack-5` (`#3661`, `#3744`)
- **Primary Source:** Heshan Du and Natasha Alechina, *"Qualitative Spatial Logics for Buffered Geometries"*, *Journal of Artificial Intelligence Research* **56** (2016), pp. 693–745 (`doi:10.1613/jair.5140`, `jair:11021/26184`, `OA:W2515502178`, VoR PDF SHA-256 `16c834d077ba4c2dede117a5a8508831871fa07359971f08f94b531cde7e183e`, `53` pp., 0 errata, 10.4y), §10 / Discussion p. 734 (PDF p. 42).
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/du-alechina-jair5140-lnfs-lbpt-r2-decid/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `7,633` AST nodes, `floats=0`, `binops=['Add', 'Mult', 'Sub']`).
  ```text
  AST_SELF_AUDIT=PASS nodes=7633 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] | ALG_IDS=50 GAUSS_ANGLES=8 | RING15 max_beq2=99818225 min_adj2=426386665 min_far2=1615879204 wrap=17280 | GADGETS masks=150 copy=24 c2=6 c3=8 transfer=36 | ONEHOT_TSEITIN=62 | CONCRETE_MODELS=5964 | SIGMA0_LBPT=49 | ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `4828d263d608e7a4cfd8bdf03e75e828001e0047d8f46618c1f9ae4c828e72bd` | Exact copy of `notes/attack-5-proof.md` (kept verbatim after R1 PASS) |
| `verify.py` | `a8380216ccc1eef590cf468a921abd4a6727ede8885b1760a6855c7d841242e9` | Exact copy of `notes/attack-5-verify.py` |
| `notes/screening-verify-scout-3.py` | `4f90a2b181457f4b95fa9dde1782c09fd01d7d4a0395ad4869e3e191d09eca89` | Archived original screening baseline `verify.py` |
| `TARGET.md` (pre-publish screened) | `3bb30b3df21f8a4b5c4f52de611d64d1eb1188524f6a9cac6fdc4490b998cb46` | Untouched baseline audited by `audit-2`, `watch-3`, `watch-4` |
| `notes/audit-2-r1.md` | `dacef756e1c502d26a6724597680042211f30c09f339ea3429b0cbddf16cc4ae` | Independent blind R1 **PASS** (`#3765`, `0` blocking, `N1` minor expository note) |
| `notes/watch-3-g2.md` | `8b351285d90aa3499c2d6e774219f57ffdff384e1c5abe64a33dda11c2b2e7c4` | Disjoint Gate 2 **CLEAR** (`#3776`; closed `7/7` S2 citers, *AAAI 2019* p. 7 verbatim) |
| `notes/watch-4-g3.md` | `b4fc328cdeb270419dc58918b63f7608323922aef9c88bd3bc62be5b0d977ea9` | Disjoint Gate 3 **CLEAR** (`#3753`) |

## Independent Blind Audit History (`audit-2`, Pro auditor)

- **R1 (`notes/audit-2-r1.md`, `dacef756`, `#3765`):** **R1 PASS** (`0` blocking defects; strict L15 **PASS**). Primary source verified verbatim against *JAIR* 5140 VoR PDF (`16c834d0`, §§1–4 pp. 696–704 and §§7–9 pp. 732–736; Def. 3 arbitrary non-empty subsets of $\mathbb{R}^2$ & p. 734 verbatim). External AST check `EXT_AST=PASS imports=['ast', 'sys'] floats=0 binops=['Add', 'Mult', 'Sub']`.
  - **Lemmas 1–6 (Geometry, Rigidity, Isolation & Commutation):** Verified $\sigma=0$ exclusion (5-step `BEQ` + `FAR`), polynomial annulus bounds, Gaussian-integer angle tracking (`ANGLES_INDEP=PASS`), 15-gon cyclic order lock ($13\phi_1 + 2\phi_2 > 2\pi$, no convexity/orientation assumption), Universal Cluster Isolation ($d(p, q) \notin [1.06, 7.68]$), and exact $E_{\mathrm{macro}}/N_{\mathrm{macro}}$ cluster bijections & $15\times 15$ torus commutation with zero drift.
  - **Lemmas 7–10 & Equisatisfiability (Wang Tiling):** Verified pockets (`9\phi_2 > 2\pi`, diameter $< 1.23$, separation $> \sqrt{32}$), cluster synchronization ($3.52 < 4$), copy/2-clause/3-clause/one-hot + Tseitin chains, micro-step rail bit transfer ($3 < D$, Bridge (3) $2.46 < \sqrt{32}$), rail-to-macro sync, completeness on $\mathbb{Z}^2$, and soundness on the scale-$10000$ ($L = 150000, h = 200$) $15\mathbb{Z}^2$ model.
- **Minor expository note (`N1`; `PROOF.md` kept verbatim, non-blocking):** In the final cross-cell bullet of §5.2, note explicitly that for a nested isolation gadget $\mathrm{Iso}(R^U_{k, s})$ (whose base set is the constant-shifted lattice $I(R^U_{k, s}) = c_0 + L\mathbb{Z}^2$), all fresh ring variables $R^{R^U_{k, s}}_{\ell, t}$ appear only in literals internal to $\mathrm{Iso}(R^U_{k, s})$, so $c_0$ cancels identically in every cross-cell difference and every attached ring point lies within radius $49660 < 50000$ of its own base cell center $c_0 + (Lx, Ly)$ (giving cross-cell distance $\ge 150000 - 2\cdot 49660 = 50680 > 40000$).

## Novelty Gates Summary (`watch-3` G2 + `watch-4` G3)

- **Gate 2 (`notes/watch-3-g2.md`, `8b351285`, `#3776`):** **CLEAR** — Closed **`7/7` Semantic Scholar citers (`next=None`)**, closing `watch-4`'s `OA 4/5` residual! Full OA PDF checks: Du & Alechina *AAAI 2019* (`81bf5d07`, all 8 pp., p. 7 / printed p. 2782 verbatim: *"The question whether LNFS and LBPT are decidable over 2D Euclidean spaces is still open."*), *IJCAI 2020* (`8de1053d`, pp. 6–8), *JAIR 2023* (`22f72852`, pp. 1–2, 34–39), plus `NG`/`IIS 4/4`/`HX 4/4`/`FS 3/3`/`ZN 3/3`/`GH 4/4` (`lluiseriksson` 30)/`OA cbc=5`/`CR refby=1 upd=None`/`arXiv 10/10` (CS/math `LNFS`/`LBPT`=0; `2501.04884` orthogonal)/`search_web 9/9` clean.
- **Gate 3 (`notes/watch-4-g3.md`, `b4fc328c`, `#3753`):** **CLEAR** — `OA W2515502178 cbc=5` (`0` in `2024–2026`), `CR 1 upd=None`, `OCv2 1/1` (`10.1016/j.compenvurbsys.2023.101991`), `ZN 3/3`, `HAL 3/3`, `HX 3/3`, `Palomar`, `FS 2/2`, `DC 1/2`, `GH 5/5 200`, `NG`/`WL`/`IIS 4/4`/`arXiv 6/6`/`web 2/2` clear.

## Scope & Disclosed Residuals

- **Scope:** Complete negative resolution (**undecidable, $\Pi^0_1$-hard**) of finite satisfiability over $\mathbb{R}^2$ for **both** `LNFS` and `LBPT`, already for finite conjunctions of `BEQ`/`BPT`, `FAR`, and $\neg\mathrm{NEAR}$ literals (*JAIR* **56** (2016) §10 / p. 734, first question; second question on completeness/non-finite-axiomatizability already credited to Du & Alechina *AAAI 2019*). No upper bound beyond $\Pi^0_1$-hardness is claimed, and bounded/finite/convex fragments are not claimed.
- **Novelty residuals (not bypassed):** `OA`/`CR`/`S2` keyword searches `429`; `DC "LNFS" AND "LBPT"` TO; unfiltered `arXiv all:"LNFS" OR all:"LBPT"` (`88` physics/UAV noise, CS/math `0`); `FS "jair.5140"` `5` noise titles unprinted; paywalled/unread bodies of `10.1016/j.compenvurbsys.2023.101991`, `10.3233/FI-2020-1938`, and `10.1007/978-3-030-22871-2_45`; `GH code 401`, `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
