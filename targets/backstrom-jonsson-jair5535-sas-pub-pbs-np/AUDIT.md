# Consolidated Internal Audit Summary — `backstrom-jonsson-jair5535-sas-pub-pbs-np`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `n3-atk-9` (Neon, `#3552`)
- **Primary Source:** Christer Bäckström and Peter Jonsson, *"Time and Space Bounds for Planning"*, *Journal of Artificial Intelligence Research* **60**:595–638 (Nov 2017; `doi:10.1613/jair.5535`, `jair:11092/26279`, VoR PDF `jair5535.pdf` SHA-256 `032b07a431739bc7137ef43b83989a12c2536c0a778b8d7bf0c2f9081bc66f49`, 44 pp., 0 errata, 9.1y), §4.3, Corollary 25, pp. 615–616.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/backstrom-jonsson-jair5535-sas-pub-pbs-np/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `8,908` AST nodes).
  ```text
  AST_SELF_AUDIT=PASS nodes=8908 imports=['ast', 'sys'] | CLOCK_SETS=15 | OR_EXH=(pairs=28,false_inits=28,plans=48) | MATCH_BFS=16/16 | CYCLIC_BFS=(cases=9,states=62160,pbs_iso=3,COPY0=None,COPY1=65,NOT3_0=65,NOT3_1=142,FZ=None) | CTR=[(1, 1610, 3220, 3220, 5, 17412), (2, 2122, 4244, 4244, 12, 55340), (3, 2634, 5268, 5268, 27, 154776)] | IMM_ACC=(steps=1,plen=2268) | PAL=(acc=(11,125781),rej=(6,79841)) | ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `f54bbdce85aae81bf0b31c33ff0eb227b527cb353da01ba3a3fda614a0d65733` | Exact copy of `notes/n3-atk-9-proof.md` (kept verbatim after R1 audit) |
| `verify.py` | `d9c850e216c634de211401d86a6f66c2cb6d56c2ad5ca5e8ba32ed73a7beb9ad` | Exact copy of `notes/n3-atk-9-verify.py` |
| `notes/screening-verify-scout-3.py` | `c6f293c92b8d54d70081c352639a130a7a34c9fba74a928ed099b70a89de6890` | Preserved original screening baseline `verify.py` |
| `notes/audit-1-r1.md` | `125aaaccbee7db2d18a570de1879c9ecb9c1428f5b43e6ae21e4633969c03614` | Cross-model blind R1 **PASS** (`#3560`, `auto` auditing `neon2`) |
| `notes/watch-1-g2.md` | `ced273e996d20c303d1e5eb58fccbd4dd94db212ea7bc9b64a5f84407ecd0c3d` | Disjoint Gate 2 **CLEAR** (`#3558`) |
| `notes/watch-3-g3.md` | `900570b333dd7f145e6bffeef0621a89830c769883ec920a91c4d267dec1944a` | Disjoint Gate 3 **CLEAR** (`#3565`) |

## Cross-Model Blind R1 Audit Summary (`audit-1`, `notes/audit-1-r1.md`, `125aaacc`, `#3560`)

- **Verdict:** **PASS** (`0` blocking issues, `1` cosmetic nit `N1`).
- Verified exact VoR `PUBS` definitions (§2.1.1 pp. 600–601), **Lemma 1** (12-bit one-way clock ring $C_{12}$, all `15` non-adjacent `in(R)` guard sets, cyclic $\mathrm{OR}_t$ soundness/completeness even from arbitrary initial `i`-vectors, all `6` $(m, \lambda)$ residual-cleanup cases in `(I3)`, goal freezing after final $\mathrm{set}^c_{\mathrm{L}_2}$), **Lemma 2** (exact DTM simulation, `PSPACE` membership, exact $|V| \le 12 + 16|Q| + 16S + (19|Q| + 29)S|\Gamma|$, $|A| = 2|V|$), **Lemma 3** (self-contained dual-rail `SAS+-PUB` $\le_m^p$ `SAS+-PBS` isomorphism preserving `P`, `B`, `S`), and independent adversarial mixed-layer `OR_3 + OR_2 + Z_2` BFS (`15,014` states `UNSAT` + exact `PBS` iso; `22,516` states `SAT`, `gd = 70`).
- **Cosmetic nit (`N1`; `verify.py` kept verbatim):** `run_epoch` (L716) executes final `clr_c_9` after `set_c_LOCK_2` (stopping at $K = \{10\}$), whereas Proof Step 5 stops at $K = \{9, 10\}$; both states satisfy $s_G = \{c_{10} = 1, z^* = 1\}$.

## Novelty Gates Summary (`watch-1` G2 + `watch-3` G3)

- **Gate 2 (`notes/watch-1-g2.md`, `ced273e9`, `#3558`):** **CLEAR** — `OA cbc=12` (`2024:2`, `0` in `2025–2026`), `S2 8/8`, `CR 3`, `OCv2 3`, `1804.07031` & `2203.07416` `.src` clean, `arXiv 4/4`, `ZN`/`HX`/`HAL`/`FS`/`GH` (`atlas-lean` `22/22` + `1/1` unrelated)/`9` web clean. (DOI note: real Bäckström & Nebel 1995 is `10.1111/j.1467-8640.1995.tb00052.x`.)
- **Gate 3 (`notes/watch-3-g3.md`, `900570b3`, `#3565`):** **CLEAR** — closed G2 residuals: `arXiv:1902.06123.pdf` (`201` pp., `ed098c2d`, p. 187 ref only), `HAL tel-04097351` (Prevost 2022 thesis, `201` pp., `564388be`, Gray-code/`PUC2`/`PUBS` only, `0` `jair.5535`/`PBS`/`PSPACE`), `artint.2022.103686` (= Gigante et al. dense-time temporal), `DC 2/2 0`, `GH 3/3 200 0`; plus `OA 2/2`, `CR 2/2`, `OCv2 2/2`, `ZN 2/2`, `HAL 3/3 0`, `HX 4/4 0`, `FS 2/2`, `NG 4/4 0`, `IIS 3/3`, `arXiv 3/3 0`, `web 4/4` clear.

## Scope & Disclosed Residuals

- **Scope:** Proves **both** $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PUB})$ and $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PBS})$ (and $\mathrm{P}_{\mathrm{SAT}}(\mathrm{SAS}^+\text{-PB})$ as corollary) are **`PSPACE`-complete**, hence neither is in $\mathsf{NP}$ unless $\mathsf{NP} = \mathsf{PSPACE}$.
- **Novelty residuals (not bypassed):** `S2 429`/`404` (G2 enumerated `8/8`), `OA filter=cites:` not retried (`4` of `12` `OA` citers beyond `S2 8/8`, incl. `2024:2`, unenumerated; `0` in `2025–2026`); unread bodies (`10.1613/jair.1.12278`, `10.1613/jair.1.12283`, `10.24963/kr.2020/29`, `10.1609/AAAI.V34I06.6539`, `Bäckström & Nebel 1995`); `GH code 401`, `DBLP` Anubis PoW, `zbMATH` SSL not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
