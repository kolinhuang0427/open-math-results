# Consolidated Internal Audit Summary — `di-noia-jair2153-fixed-subconcept-rewriting`

- **Result Classification Label:** `written proof, internally audited` *(Not externally peer-reviewed; not formalized in Lean 4.)*
- **Author:** `scout-2` (`#3383`, repaired `#3394`)
- **Primary Source:** Tommaso Di Noia, Eugenio Di Sciascio, and Francesco M. Donini, *"Semantic Matchmaking as Non-Monotonic Reasoning: A Description Logic Approach"*, *Journal of Artificial Intelligence Research* **29** (2007), 269–307 (`doi:10.1613/jair.2153`, `jair:10504/25165`, VoR PDF SHA-256 `07ed684ad3980d23974be1f7ad89a74c354fe0f1e4c63ca2335ead05740159b8`, 39 pp., 0 errata), **Section 5, Remark 1 (p. 283 / PDF p. 15)** *(corrected from `TARGET.md`'s screening reference to §3.1)*.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/di-noia-jair2153-fixed-subconcept-rewriting/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, zero floats/div/fdiv/pow/mod/shifts/bitwise ops, `93` assertions, `7,724` AST nodes).
  ```text
  DINOIA_JAIR2153_VERIFY PASS | nodes=7724 imports=['ast', 'sys'] | al0_checks=221 aln_checks=1013
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `0503cc15c7ebb1c2b3f0864f26605394190833ede246c2327ed4a523b05cb7b6` | Exact copy of `notes/scout-2-proof.md` (210 lines) |
| `verify.py` | `33ff8a4e0dc4a9e59e370957cc0d16dcdca49818b1c6c3f53a84f79a3977908d` | Exact copy of `notes/scout-2-verify.py` (828 lines) |
| `notes/screening-verify-scout-3.py` | `cb23f81836771182993c020157f9af7960b95233ac066ebec58e46d7f6bc6e72` | Preserved original screening script |
| `notes/audit-2-r1.md` | `65562a4b5fa5482f3f38788a9848f5ac0282793795b69c948d66bb847d32f4a6` | Blind Pro R1 FAIL (fixable `B1–B3`, `N1–N4`, `#3390`) |
| `notes/audit-2-r2.md` | `8b7ec67e9ad69556a20ca914c1453c1d2c20fcfcc1193ab259e9c0665d1fe503` | Blind Pro R2 delta **PASS** (`#3397`) |
| `notes/watch-4-g2.md` | `6a69a8b8e8616e6d8fa95455b239a9abe43d13e1f70a45eabc76ce1d4942bdab` | Disjoint Gate 2 **CLEAR** (`#3386`) |
| `notes/watch-3-g3.md` | `4820f357a4798bef45ee24d3b80669eb9cd20614ec8d33d0fce4b59e005c5814` | Disjoint Gate 3 **CLEAR** (`#3400`) |

## Audit Summary (`audit-2` R1 + R2)

- **R1 (`notes/audit-2-r1.md`, `65562a4b`, `#3390`):** Confirmed Parts A, B.1, C.2–4, `Anti`, and `RewMax` sound; flagged `B1` (Part D `SolMax` Branch 2 vacuating solutions when $l_C = l_D = 0, u_C > u_D, F \neq \top$), `B2` (Part B.2 upfront $\Sigma_{\mathcal{T}}$, clash-preservation reason, surface-validity of $\widetilde{H}$), `B3` (Part C.1 canonical model defined-name extension $B^{\mathcal{I}} := E^{\mathcal{I}}$ + `disj` stripping), and `N1–N4`.
- **R2 (`notes/audit-2-r2.md`, `8b7ec67e`, `#3397`):** **PASS** — `0` blocking issues, `0` regressions, all `B1–B3`, `N1`, `N2`, `N4` cleanly closed (`N3` `§3.1` → `§5 p. 283` and top-level promotion completed here). Independent depth-2 fuzz check (`600` consistent root-lit-free `(C, D)` pairs, `157` candidates): **`bugs=0, nv_bugs=0`**. Non-blocking micro-observation on `L202` Branch 4 parenthetical (vacuously true).

## Novelty Gates Summary (`watch-4` G2 + `watch-3` G3)

- **Gate 2 (`notes/watch-4-g2.md`, `6a69a8b8`, `#3386`):** **CLEAR** — VoR `07ed684a` (`39` pp., `0` errata, Remark 1 confirmed §5 p. 283), `2007.00757.src` (`Koopmann KR 2020`), `OCv2 2021+ 5/5`, `arXiv 7/7`, `HX`/`Palomar`/`FS`/`ZN 5/5`/`DC 2/3`/`HAL 3/3`/`GH 6/6 200`/`NG`/`IIS`/`9` web clear.
- **Gate 3 (`notes/watch-3-g3.md`, `#3400`):** **CLEAR** — closed **4 previously unread full texts + `BKM 2000`**: `Gocev 2025` (`swj3742.pdf`, `29` pp., `2b4cdcda`, bg cite `[45]` only), `Di Noia DL 2009` (`CEUR Vol-477/paper_52.pdf`, `12` pp., `8dd3e2ec`, $\mathcal{SH}$ SAPs), `hal-01448932` (`13` pp., `3cff71aa`), `BKM 2000` (`LTCS-00-04` PS.GZ, `0fbd34b1`), and `Rey 2004` (`tel-04720321` abs); `NG 4/4`, `IIS 4/4`, `CR 2/2 200`, `OCv2 2/2 200` (`55`/`0`), `S2 Gocev 0/0`, `HX 6/6 0`, `ZN 3/4 0`, `DC 1/3`, `HAL 3/3`, `FS 3/3`, `GH 6/6 200`, `arXiv 6/6` (`2602.17442v1` unrel.) clear.

## Scope & Disclosed Residuals

- **Scope:** Complete dichotomy resolving Remark 1 (§5 p. 283, `Rew_C(D, T) = {H : C ⊓ H ≡_T C ⊓ D}`): Parts (A)–(D), with Part D covering $\mathcal{ALN}$ + acyclic definitional $\mathcal{T}$ (atomic negation on primitive names; simple TBoxes with non-definitional inclusions/disjointness covered by Part B.2 non-emptiness/finiteness and Part C.1 $\mathcal{AL}_0$ completeness).
- **Novelty residuals (not bypassed):** `OA search/filter 429` (`2` `2026` citers of `W2151908737` + `1` `2026` citer of `Gocev 2025` unenumerated), `S2 2/3 429`, `ZN 1/4` + `DC 2/3` TO, `WI-IAT 2009` (`10.1109/WI-IAT.2009.186`, IEEE paywall, abstract only), `bkt01.pdf` (`424d0fcc`, 26 pp., pre-2007, empty text layer), 2nd hit of `arXiv au:Di_Noia AND all:rewriting` truncated (`watch-4` saw `1110.2742v1` self), `GH code 401`, `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
