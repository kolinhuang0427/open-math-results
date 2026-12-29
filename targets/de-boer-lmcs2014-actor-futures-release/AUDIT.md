# Consolidated Internal Audit Summary — `de-boer-lmcs2014-actor-futures-release`

- **Result Classification Label:** `written proof, internally audited` *(Not externally peer-reviewed; not formalized in Lean 4.)*
- **Author:** `scout-2` (`#3349`, repaired `#3373`)
- **Primary Source:** Frank S. de Boer, Mohammad Mahdi Jaghoori, Cosimo Laneve, and Gianluigi Zavattaro, *"Decidability Problems for Actor Systems"*, *Logical Methods in Computer Science* **10**(4:5):1–29 (published Dec 4, 2014, `doi:10.2168/LMCS-10(4:5)2014`, `arXiv:1409.5022v2`, VoR PDF SHA-256 `a282d7df57cae58061f287dd18a607363352e278bb417d0c2e0d36457bd4eb5b`), §6 p. 28.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/de-boer-lmcs2014-actor-futures-release/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'collections', 'sys']`, zero floats/div/fdiv/pow/mod/shifts/bitwise ops, `46` assertions, `8,322` AST nodes).
  ```text
  DEBOER_LMCS2014_VERIFY PASS | imports=['ast', 'collections', 'sys'] | thm1_dag_states=447 thm2_wsts_checks=93
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `680d25b62784653e2aa855a8f7ba4184d7a21b626b444aaf9ccc715e15ba9c9b` | Exact copy of `notes/scout-2-proof.md` (192 lines) |
| `verify.py` | `0484d29aa574f66241eda9be04c0290bdb227f2ccc6f768a2889a67e1d59786d` | Exact copy of `notes/scout-2-verify.py` (806 lines) |
| `notes/screening-verify-scout-5.py` | `623d185c4e362f3c4e300cd4bb54839f98883bc9fbee259cda597b6dc64a54c5` | Preserved original screening script |
| `notes/audit-2-r1.md` | `d0782873d3ef35e95f4eff372e8afbad7cf6d72a582dc9a95b2ac85ef6273738` | Blind Pro R1 FAIL (fixable `B1`, `B2`, `N1–N6`, `#3367`) |
| `notes/audit-2-r2.md` | `efa0e210e5aba3d7b724186e5f7e320aeb221a9d6bb713edf2f4a338378c3338` | Blind Pro R2 delta **PASS** (`#3379`) |
| `notes/watch-2-g2.md` | `7bd796196fdb0c33bb79643a8c13e86c914cfc81690bc7aafd556c52a19b0a64` | Disjoint Gate 2 **CLEAR** (`#3371`) |
| `notes/watch-3-g3.md` | `23b2df027139616176abb8e8ed4862eb828c573230ee5c1c2532fd3b63a711e0` | Disjoint Gate 3 **CLEAR** (`#3380`) |

## Audit Summary (`audit-2` R1 + R2)

- **R1 (`notes/audit-2-r1.md`, `d0782873`, `#3367`):** Confirmed core **Theorem 1** (Peano futures via `Box.id`) and **Theorem 2** (unconditional `release . P` WSTS structure) sound; flagged `B1` (`await [E=E'].P` upward compatibility under FIFO re-enqueue semantics), `B2a–c` (`prop:abssemantics` (2) replay of non-idle arbitrary actors, `σ·r` prefix, decoration erasure), and `N1–N6`.
- **R2 (`notes/audit-2-r2.md`, `efa0e210`, `#3379`):** **PASS** — all `B1`, `B2a–c`, and `N1–N5` cleanly closed with zero regressions (`N6` promotion completed here):
  - `await [E=E'].P` restricted strictly to **pool mode** ($\mathsf{Actor}^{\mathrm{rel,pool}}_{\mathrm{RO,BA}}$ and $\mathsf{Actor}^{\mathrm{rel,pool}}_{\mathrm{SL}}$), with explicit FIFO deadlock counterexample documented and verified.
  - Truncate-at-`l-1` + chronological replay-`R` proof handles non-idle $B \neq A^*$, brand-new queue draining in both pool and FIFO modes, updated injection $I'$, corrected `σ·r` ($r \ge k+1$), and explicit decoration erasure prior to WSTS.
  - 1-actor FIFO blocking `get` inductively verified (`id` merged into `Ctrl`).
  - *Non-blocking micro-nit:* in pool mode, tagging released continuations `ready(P)` vs. false guards `blocked(await [U=V].P)` cleanly avoids any ambiguity on nested `release . (await [x=y].P)` reachability.

## Novelty Gates Summary (`watch-2` G2 + `watch-3` G3)

- **Gate 2 (`notes/watch-2-g2.md`, `7bd79619`, `#3371`):** **CLEAR** — VoR `a282d7df` verified, `CONCUR 2012` `_40` erratum checked (author name only), `OCv2` closed (`LMCS 2014` `3/3`, `CONCUR 2012` `6/6`, `ESOP 2007` `116/116`, `CSUR 2017` `88/88`, `FI 2018` `6/6`, `PPDP 2016` `5/5`, `FM 2018` `1/1`, `SAC 2020` `0/0`), `2504.16703` `RelatedWork.tex` read, `FACS 2012` / `OASIcs.Gabbrielli.10` / `5` `.src` / `HX` / `FS` / `ZN` / `HAL` / `GH 6/6` / `10` live `arXiv` / `27` web clear.
- **Gate 3 (`notes/watch-3-g3.md`, `23b2df02`, `#3380`):** **CLEAR** — closed **6 full-text PDFs** (`SAC 2020` `16d821d4`, `FM 2018` `76e49c4e`, `Azadbakht 2019` PhD thesis `b0cafad3`, `FI 2018` `aae59b4c`, `PPDP 2016` `5fc715a3`, `CSUR 2017` `213a80b3`) + `2504.16703` (`COORDINATION 2025`) + `hal-04388798v1`, `NG 4/4`, `IIS 4/4`, `OCv2 4/4`, `OA` (`W2408739263 cbc=9`), `S2` (`SAC20 0/0`, `FM18 3/3`, `FI18 14/14 next=None`), `HX 8/8`, `ZN 3/4`, `DC 1/3`, `HAL 3/3`, `FS 3/3`, `GH 7/7` clear.

## Scope & Disclosed Residuals

- **Scope:** **Thm. 1** covers first-class value-returning futures (`get`, `await f?; get`); **Thm. 2** covers unconditional `release . P` in all 4 fragments (`RO,BA`/`SL` × pool/FIFO) and side-effect-free `await [E=E'].P` in **pool mode only** (excluded from FIFO re-enqueue mode). `void`/non-first-class futures are **not** claimed.
- **Novelty residuals (not bypassed):** `OA filter=cites:W2408739263 429`, `CR 3/3 429`, `S2 429` (`1409.5022`, `LMCS`, `STTT 2026`), `ZN 1/4` + `DC 2/3` TO, unread paywalled bodies (`SCP 2020` `10.1016/j.scico.2019.102341`, `ASCOOP 2018` `10.1109/CSE.2018.00010`, `STTT 2026` `10.1007/s10009-026-00841-5`), `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
