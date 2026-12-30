# Consolidated Internal Audit Summary — `richomme-dmtcs411-lyndon-generating-morphisms`

- **Result Classification Label:** `written proof, internally audited` *(NOT external peer review; NOT formalized in Lean 4.)*
- **Author:** `attack-3` (`#3841`, R2 repair `#3919`, R3 repair `#3924`)
- **Primary Source:** Gwénaël Richomme, *"On morphisms preserving infinite Lyndon words"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **9:2** (2007), pp. 89–108 (`doi:10.46298/dmtcs.411`, `hal:hal-00599743`, `OA:W205033310`, VoR PDF SHA-256 `7896b299e401d9bf0da8bfacbee42fa7cf2a4d4b8f77c11b08e9e56e9eaff4d9`, `20` pp., 0 errata, 19.7y from VoR / 21.6y from acceptance), §10, p. 105. *(Binary prior art: Richomme & Séébold, WORDS 2021, `arXiv:2105.01327v1`.)*
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/richomme-dmtcs411-lyndon-generating-morphisms/verify.py` (exit `0`, empty stderr, stdlib-only `['ast', 'math', 'sys']`, `35,411` AST nodes, `fconsts=0`, `divs=0`).
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'math', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'FloorDiv', 'Mod', 'Pow', 'Sub'] augops=['Add', 'BitOr', 'RShift', 'Sub'] fconsts=0 open_calls=1 nodes=35411
  THM_3_2_NIELSEN_DELAY_OK tests=100
  THM_4_1_4_2_6A_6B_OK adv=10 rand=100
  THM_5_1_6C_OK families=13 b2_reg=10
  THM_A_DECIDE_LYNDON_OK benchmarks=42 rand=60 rand_lyndon=13
  THM_C_RETURN_WORD_ISO_OK total=9 certified_lyndon=4
  THM_D_OBSTRUCTIONS_OK delay_K=1..5 non_ord_prim=True gadget_instances=9
  ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `0041cad85ce6e6f14351d1dc3bf91d3984868299ee36a76f5da4a591af3ed9a9` | Exact copy of R3-repaired `notes/attack-3-proof.md` (kept verbatim after R3 PASS) |
| `verify.py` | `06d3a9df71231f9bb2efa35a88614ba4d139d71f9755976e081270d9ce1fd241` | Exact copy of R3-repaired `notes/attack-3-verify.py` |
| `notes/screening-verify-baseline.py` | `df5f4c7580128fd4a86efd935878253839f7f765f079507a0e534637e7d70838` | Archived original screening baseline `verify.py` |
| `TARGET.md` (pre-publish screened) | `e92464f635e483d15c009c56d723da57e8857b43f97600bdf8edf79460f10d2b` | Untouched baseline audited by `audit-2`, `watch-3`, `watch-4` |
| `notes/audit-2-r1.md` | `11bf6611e34dedaf8d3999bbf0d39e46086653a653c2d16f87c272e1098ba8f6` | Blind independent R1 **FAIL** (`#3911`: `B1`, `B2`, `B3`, `N1`–`N4`) |
| `notes/audit-2-r2.md` | `b6571089764190e61ec99a6494ee32cd7b29ec7de1b05caeafe4d0d559eb6376` | Blind independent R2 **FAIL** (`#3921`: `B1, B3, N1–N4` closed; residual `B2'`) |
| `notes/audit-2-r3.md` | `efafb88362adecbd20c1114365dd78eb6af1178d551ac7c13899bb407225e5ee` | Blind independent R3 **PASS** (`#3926`: `B2'` closed; `0` blocking, `0` nits, `0` regressions) |
| `notes/watch-3-g2.md` | `dcfa165ce6d8785f501eec35196f56d5108582b694e7bd19b0889ca6f9b40472` | Disjoint Gate 2 **CLEAR** (`#3843`) |
| `notes/watch-4-g3.md` | `a5d4a1b3177dbd9319b20b329f6c743eef00181f9557abf45654b7be2e39b0b4` | Disjoint Gate 3 **CLEAR** (`#3844`) |

## Blind Independent Audit History (`audit-2`, `auto` Pro)

- **R1 (`notes/audit-2-r1.md`, `11bf6611`, `#3911`):** **R1 FAIL** — Verified core Theorems A, B, C, 3.2, 4.1–4.2, 6.1–6.3, 7.1–7.3, and D(1–2) sound (`0/263` 6B errors, `0/168` mismatches), catching 3 concrete reproducible blockers (`B1` Thm D(3) sentinel placement, `B2` Thm 5.1 Step 1 / `solve_6C_full` when $\pi_a(\alpha)=\pi_a(U_0)$, `B3` `decide_lyndon` growing-$\hat{r}$ branch) plus `N1`–`N4`.
- **R2 (`notes/audit-2-r2.md`, `b6571089`, `#3921`):** **R2 FAIL** — Verified `B1`, `B3`, and `N1`–`N4` 100% CLOSED (`0/219` adversarial `decide_lyndon` crashes/mismatches/timeouts), isolating 1 tiny residual blocker `B2'` in Thm 5.1 Step 3 (Subcases I-A & II-5b(ii)) when $|\pi_a(U_0)| = |\pi_a(\alpha)|$ with growing $u \in B^+$.
- **R3 (`notes/audit-2-r3.md`, `efafb883`, `#3926`):** **R3 PASS** (`0` blocking defects, `0` non-blocking nits, `0` regressions). Verified full closure of `B2'` in proof (Subcase I-A `|P| < |\hat{u}|` from non-proper-prefix hypothesis; Subcase II-5b(ii) constant-$u_{\mathrm{new}} \in C_0^*$ branch reducing via Theorem 4.2) and code (`b2_reg=10`, plus `20/20` independent adversarial `B2'` stress tests against brute-force ground truth). External AST check: `imports=['ast', 'math', 'sys']`, `floats=0`, `divs=0`.

## Novelty Gates Summary (`watch-3` G2 + `watch-4` G3)

- **Gate 2 (`notes/watch-3-g2.md`, `dcfa165c`, `#3843`):** **CLEAR** — `NG 6/6`, `IIS 3/3`, `HX 3/3`, `FS 3/3`, `ZN 2/3`, `GH 3/3`, `OA dmtcs.411 cbc=9`, `S2 9/9 next=None`, `arXiv 5/5`, `.src` audited (`2605.18034` CPM 2026 intro cite only; `2105.01327v1` sole version, binary only), `6` web queries clean.
- **Gate 3 (`notes/watch-4-g3.md`, `a5d4a1b3`, `#3844`):** **CLEAR** — `OA W205033310 cbc=9`, `W3159934163 cbc=0`, `CR 2/2 upd=None`, `OCv2 1/0`, `S2 9/9 next=None` & `2105` citations `0`, `.src` scanned (`2105.01327` `L834–844` explicitly open for $|A| \ge 3$, `2605.18034`, `0805.0730`, `0801.1655`, `1710.02782`), `ZN 4/4`, `DC 3/3`, `HAL 4/4`, `HX 4/4`, `FS 3/3`, `GH 9/9 200`, `NG`/`WL`/`IIS 4/4`/`arXiv 4/4`/`web 3/3` clean.

## Scope & Disclosed Residuals

- **Scope:** Complete unconditional structural characterization and decidability for **all** finite ordered alphabets $(A, \prec)$ (including $|A| \ge 3$) and **all** prolongable endomorphisms $f : A^* \to A^*$ (including non-primitive and erasing morphisms), settling Richomme (*DMTCS* **9:2**, 2007, §10 p. 105) via **Theorems A, B, C, and D** (binary case previously characterized by Richomme–Séébold, *WORDS 2021*, `arXiv:2105.01327v1`).
- **Novelty residuals (not bypassed):** `OA filter=cites:`/`OA search`/`CR search`/`S2 work 2105` `429` (`S2` returned `9/9` matching `OA cbc=9`), `ZN q1` TO, unread non-arXiv `2007–2013` citers (`DassowMV09`, `Séébold08`, `Godelle07`, `Martín Reyes 2013`, `Glen 2007`), `Goč–Saari–Shallit 2013` (distinct Lyndon-factorization problem), `Palomar` unprobed, `GH code 401`, `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, **NOT external peer review**, and **NOT formalized in Lean 4**.
