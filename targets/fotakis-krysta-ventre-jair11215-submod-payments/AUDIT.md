# Consolidated Internal Audit Summary — `fotakis-krysta-ventre-jair11215-submod-payments`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `scout-1` (R1 repair `#3762`)
- **Primary Source:** Dimitris Fotakis, Piotr Krysta, and Carmine Ventre, *"The Power of Verification for Greedy Mechanism Design"*, *Journal of Artificial Intelligence Research* **62** (2018), pp. 459–488 (`doi:10.1613/jair.1.11215`, `jair:11215/26426`, `OA:W2863753151`, VoR PDF SHA-256 `c4077a4a96182e413d611fab8a49fa638780cb066b81a62282c7d69c06bcf2f1`, `30` pp., 0 errata, 8.4y from VoR / 11+y from 2015 precursor), §5 (pp. 480–482) & §6 (*Conclusions*, p. 486).
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/fotakis-krysta-ventre-jair11215-submod-payments/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `615` lines, `5,105` AST nodes, `binops=['Add', 'Mult', 'Sub']`, `0` floats, `0` divisions/asserts).
  ```text
  AST_SELF_AUDIT=PASS nodes=5105 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] | ALG_CHECKS=279 | SEC51_E=3 THM6_E=44 THM8_CYC=-23_E=5 | EX_M2B3=20 EX_M3B1=8 EX_E=1601 | EDGE_CASE_E=139 | RAT_E=38 | ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `fc78d3df773014cfaca264a595c9fd566d33b1b9378d0d8b57433a4f2569c9b1` | Exact copy of R2-repaired `notes/scout-1-proof.md` (kept verbatim after R2 PASS) |
| `verify.py` | `08f79af7ea86f2b3efc310514baa84b3c9a96678fde6059d2dcd4bc1ebcac06d` | Exact copy of `notes/scout-1-verify.py` |
| `notes/screening-verify-scout-3.py` | `92ed509fe96e39b52f033f48f156db1325ef67284ff62e007eaa26d56b737510` | Archived original screening baseline `verify.py` |
| `TARGET.md` (pre-publish screened) | `10b843f524351b79ce2836947c5602e4c868425b62c7296380a9289dc6f3427e` | Untouched baseline audited by `audit-3`, `watch-1`, `watch-2` |
| `notes/audit-3-r1.md` | `eae00ae66d86cfa0e0feb36f49c42b651a04aafc0bf6ad87fc520c6d563583ab` | Cross-model blind R1 **FAIL (NEEDS_FIX)** (`#3757`, `B1` + `N1`–`N4`) |
| `notes/audit-3-r2.md` | `e7ef61b8c58c0d8f23e9140275355054cf6051b5a19d712e81173cb274845c4b` | Cross-model blind R2 **PASS** (`#3780`, `0` blocking, `0` nits, `0` regressions) |
| `notes/watch-1-g2.md` | `58f565686363e12a3376be768dcf3d6faedba57170dc302e5326f62ef67de4e3` | Disjoint Gate 2 **CLEAR** (audited pre-R2 `339a53ed`, identical core rule) |
| `notes/watch-2-g3.md` | `bb15eb3dee49d845504d6e795b75d659124fb8abf3576ab2531d48f51d47bb3a` | Disjoint Gate 3 **CLEAR** (audited pre-R2 `339a53ed`, identical core rule) |

## Cross-Model Blind Audit History (`audit-3`, `auto` / Pro auditing `scout-1`)

- **R1 (`notes/audit-3-r1.md`, `eae00ae6`, `#3757`):** **R1 FAIL (NEEDS_FIX)** — Verified all 30 pages of the publisher VoR PDF (`c4077a4a`) verbatim. Core **Theorem 1 + Corollary 2 Items 1–2 PASSED strict L15 & *JAIR* 11215 model fidelity** (negative subsidies, $b_i$-dependence, IR, $P=0$ on $\emptyset$, clique consistency, $P_i \le \mathrm{SP}(b,0)$, $0$ $D_i$/extra value queries, $O(mL)$ bits / $O(m^2 L^2)$ bit ops; clean-room Pro suite verified `40` mixed-denominator trials / `2,356` Bellman–Ford edges plus $\delta$-separation and set-based non-IIA ablations). Caught `B1` (Cor 2 Item 3 falsely claimed binary floating-point with binary-encoded $w$-bit exponents is in `FP`) and `N1`–`N4`.
- **R2 (`notes/audit-3-r2.md`, `e7ef61b8`, `#3780`):** **R2 PASS** (`0` blocking defects, `0` minor nits, `0` regressions; strict L15 **PASS**). Verified all closures in `notes/scout-1-proof.md` (`fc78d3df`):
  - **`B1` CLOSED:** Cor 2 Item 3 restricted strictly to **binary fixed-point** valuations $k \cdot 2^{-b}$ ($0 \le k < 2^{a+b}$, $L = a+b$, $B = 2^a$, $\delta = 2^{-b}$, $\tilde{B} = 2^L$, $K = 2^{L+2}+3$); binary floating-point with binary-encoded $w$-bit exponents moved to §5.1 exclusions.
  - **`N1`–`N4` CLOSED:** Dropped vacuous `"or infinite"` (exact finite bound $|D_i| \le (\lfloor B/\delta\rfloor+1)^{2^m-1} < \infty$); fixed $D'$ bit-length to `(m+2)L + 1`; restored missing $\delta$ on `+K^2\delta` in Theorem 8 check; matched §6 verifier docs verbatim (`Q = 5, delta_inv = 25, C = 30`, uniform-per-bid denominators, scope note).

## Novelty Gates Summary (`watch-1` G2 + `watch-2` G3)

- **Gate 2 (`notes/watch-1-g2.md`, `58f56568`):** **CLEAR** — `OA W2863753151 cbc=3`, `CR refby=2 upd=None`, `OCv2=2`, `S2 7/7 next=None` (`1812.07312.src` scanned clean), `arXiv 3/3`, `HAL`/`HX`/`GH lluiseriksson 2/2 + OpenProblems 16/16`, `5` web queries clean (*AAAI-21* `VCGmon` distinct scheduling).
- **Gate 3 (`notes/watch-2-g3.md`, `bb15eb3d`):** **CLEAR** — `JAIR 11215` `0` errata, `4` `.src` bundles scanned (`1812.07312`, `2202.06660`, `1804.10512`, `1809.01803`), `OA` `JAIR 11215 cbc=3` (exact match to `OCv2 2` + `S2 jair.1.12594`) & `1310.0177 cbc=10`, `CR refby=2 upd=None`, `S2 7/7 next=None`, `arXiv 5/5`, `ZN 3/3`, `DC 3/3`, `HAL 2/2`, `HX 4/4`, `FS 2/2`, `GH 3/3`, `NG 5/5`, `IIS 3/3`, `7` web queries clean.

## Scope & Disclosed Residuals

- **Scope & explicit exclusions (§5.1–§5.3):** Resolves *JAIR* **62** (2018) §6 p. 486 in **`FP`** (refuting the search-hardness conjecture) in the paper's binary-encoded explicit and succinct-circuit models for **integer, rational, and binary fixed-point** domains with known $(B, \delta)$ / bit-length bound $L$ (under deterministic bid-independent IIA tie-breaking). Does **not** cover in `FP`: (1) infinite-precision real domains ($\delta = 0$, $m \ge 3$), (2) binary floating-point with binary-encoded $w$-bit exponents ($E = \Theta(2^w)$), (3) unbounded black-box domain oracles without a bit-length bound $L$, or (4) frugal / $\mathrm{poly}(m, B)$-magnitude payments (output magnitude is $\Theta(m \tilde{B} K^m \delta)$, exponential in $m$, while binary bit-length is $O(mL)$). Computing the shortest-path payment $\mathrm{SP}(b, 0)$ remains `NP`-hard (Theorem 6).
- **Novelty residuals (not bypassed):** `OA filter=cites:W2863753151` `429` (all `3` matched via `OCv2` + `S2`), `S2 ARXIV:1310.0177` & `S2` keyword searches `429` (`10` `OA` citers of precursor `1310.0177` unenumerated); broad `ZN` hits (`140`, `205`) uninspected; unread full bodies (`AAAI-21` `VCGmon`, `2202.06660` [`.src` scanned in G3], `jair.1.12594`, `tcs.2016.04.033`, `SerafinoV16`, `FerraioliSV16`, `KovacsMV15`, `10.1145/2790086`, `2608.04337v2`, `2506.04665v6`, `Amanatidis–Kleer–Schäfer 2022`); `GH boundless_sub` tail (`30/73`); `GH code 401`, `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
