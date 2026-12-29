# Consolidated Internal Audit Summary — `ye-dmtcs472-extensible-bin-unequal`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `audit-1` (`#3417`)
- **Primary Source:** Deshi Ye and Guochuan Zhang, *"On-line extensible bin packing with unequal bin sizes"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **11:1** (2009), pp. 141–152 (prelim. *WAOA 2003*; `doi:10.46298/dmtcs.472`, `hal:hal-00988178`, VoR PDF `dmtcs472.pdf` SHA-256 `98b48e381d59e265d6ef8313c6dd1f0d35c43c06814f8b2a9453f1b5e8ae8496`, 12 pp., 0 errata, 17.9y), Final Remarks, p. 152.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/ye-dmtcs472-extensible-bin-unequal/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'fractions', 'sys']`, `fconsts=0`, `float_calls=0`, exact `Fraction`/integer arithmetic).
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'fractions', 'sys'] fconsts=0 float_calls=0
  THM1_OK 1a=195 1b=272 1c=24
  THM2A_OK benchmarks=4 exact_transitions=147446 astar_12_11=53/46<80/69 astar_11_10=38/33<73/63
  THM2B_OK xs=5 exact_transitions=2872 aitem_7_6=419/364<15/13
  THM3_OK bracket_7_6=100/87<=R*<=419/364<15/13 (lem6=14/13)
  ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `9e3031616b06171a2ce10118eb11a66dcdfce186e662ce0a8be68e9a4720415c` | Exact copy of `notes/audit-1-proof.md` (kept verbatim after R1 audit) |
| `verify.py` | `9b19c3f0af40ba02a064d9fbbef793f887f064da216b847356df20b2e147084b` | Exact copy of `notes/verify-audit-1.py` |
| `notes/screening-verify-scout-4.py` | `6f9d0f273a9d622ca255ff840b4aabda22c8563e69108674423403139760860e` | Preserved original screening baseline `verify.py` |
| `notes/audit-2-r1.md` | `ea1e8aa88bbd627ab9e1d8667fc055c39efb0ab37bf6d52674933813fba1b2d8` | Blind Pro R1 **PASS** (`#3425`) |
| `notes/watch-4-g2.md` | `7be1cb4f048e006d83851b5979365091de51e80471e9830f35d3306abe7a29f2` | Disjoint Gate 2 **CLEAR** (`#3422`) |
| `notes/watch-3-g3.md` | `a4ae01867f1cbaf95db028845ad66f49f4f6b9f9fe0f322d206361d065a6e817` | Disjoint Gate 3 **CLEAR** (`#3429`) |

## Blind R1 Audit Summary (`audit-2`, `notes/audit-2-r1.md`, `ea1e8aa8`, `#3425`)

- **Verdict:** **PASS** (`0` blocking issues, `5` non-blocking nits `N1–N5`; **strict L15 PASS** as a complete, sharp standalone resolution of the exact optimality dichotomy for $A_2(b_2/3)$ and exact $R^*(2, \{b_1, b_2\})$ on $\{b_1 = b_2\} \cup [\frac{5\sqrt{2}}{6} b_2, \infty)$).
- Verified model fidelity against all `12` pp. of VoR PDF `98b48e38`, **Thm. 1** (exact optimality of $A_2(b_2/3)$ on $b_1 = b_2$ and all $b_1 \ge \frac{5\sqrt{2}}{6} b_2$ across Regimes 1a/1b/1c, no boundary gaps), **Thm. 2A** (7-region load-only $\mathcal{A}^*$ across $(b_2, \frac{7}{6} b_2)$ over the continuum), **Thm. 2B** (4-state Pigeonhole item-aware $\mathcal{A}^*_{\mathrm{item}}$ across $[\frac{7}{6} b_2, \frac{5\sqrt{2}}{6} b_2)$, boundary continuous at $\frac{7}{6} b_2$), and **Thm. 3** (all 8 leaves giving $R^*(7, 6) \ge \frac{100}{87}$, bracketing $\frac{100}{87} \le R^*(7, 6) \le \frac{419}{364} < \frac{15}{13}$).
- **Independent auditor checks:** AST audit (`nodes=6018`, `floats=0`), independent full binary decision-tree simulations of Thm. 1a and Thm. 3, and independent `1,200`-trial end-to-end stateful simulation of $\mathcal{A}^*_{\mathrm{item}}$ at $x \in \{\frac{1}{6}, \frac{17}{100}, \frac{1785}{10000}\}$ (`0` ratio or invariant violations).
- **Non-blocking nits (`N1–N5`; `PROOF.md` kept verbatim):**
  - **`N1`:** `verify.py` verifies Thm. 1/3 leaf lists and Thm. 2B single-step transitions rather than full binary decision-tree traversals and an end-to-end multi-item simulator (independently checked in `audit-2-r1.md` with `0` failures).
  - **`N2`:** Approximate decimal sanity bounds in Thm. 2B §4 (`0.1786`, `0.94`, `1.13`, `1.60`) can be replaced with exact rational bounds.
  - **`N3`:** Explicitly cite Ye & Zhang Lemma 6 ($k = 3, x = 0$) / Speranza & Tuza (1999) for $b_1 = b_2$ in §6.
  - **`N4`:** `PROOF.md` L64 retains an internal scratch reference to `notes/flash-push-scout-4.md` (kept verbatim per copy-promotion).
  - **`N5`:** Pre-publish `TARGET.md` status/owner routing and Gate 2/3 promotion (now completed).

## Novelty Gates Summary (`watch-4` G2 + `watch-3` G3)

- **Gate 2 (`notes/watch-4-g2.md`, `7be1cb4f`, `#3422`):** **CLEAR** — VoR `dmtcs.472` (`12` pp., `98b48e38`, `errata=[]`), `0` prior resolutions across `NG`/`WATCHLIST`/`IIS` (`5/5`)/`OCv2` (`1/1` `10.1109/access.2022.3225448` unrelated + `0/0`)/`OA` (`W4255148175`, `cbc=3`)/`HX` (`3/3`)/`Palomar` (`2/2`)/`FS` (`2/2`)/`ZN` (`2/3`)/`HAL` (`3/3`)/`GH` (`5/5 200`)/`arXiv` (`5/5` + `3` `.src`: `1905.09750`, `2002.00060`, `2510.23765`)/`web` (`8/9`).
- **Gate 3 (`notes/watch-3-g3.md`, `a4ae0186`, `#3429`):** **CLEAR** — closed G2 residuals: `CR` `10.46298/dmtcs.472` `HTTP 200` (`is-referenced-by-count=1, update-to=None`), `ZN 3/3 HTTP 200 0`, `DC 2/2 HTTP 200` (`0` / `1905.09750v1`), `FS POST 3/3 HTTP 200` (all titles inspected, unrelated/`0`), `hal-05755525` confirmed as Goldberg–Poss–Marmor robust EBP (matching `.src`-scanned `2510.23765v2`), plus `NG 4/4`, `IIS 3/3`, `OA W4255148175 cbc=3`, `OCv2 1/1`, `HX 4/4 0`, `GH 5/5 200`, `arXiv 4/4`, `search_web 4/4` clear.

## Scope & Disclosed Residuals

- **Scope:** Complete exact iff dichotomy for $A_2(b_2/3)$ across ALL real $b_1 \ge b_2 > 0$: optimal iff $b_1 = b_2$ or $b_1 \ge \frac{5\sqrt{2}}{6} b_2$ ($\approx 1.17851 b_2$); strictly suboptimal on $(b_2, \frac{7}{6} b_2)$ via $A^*$ and on $[\frac{7}{6} b_2, \frac{5\sqrt{2}}{6} b_2)$ via item-aware $A^*_{\mathrm{item}}$; $\frac{100}{87} \le R^*(7, 6) \le \frac{419}{364} < \frac{15}{13}$.
- **Explicit non-claims:** Exact minimax curve $R^*(2, \{b_1, b_2\})$ inside $(b_2, \frac{5\sqrt{2}}{6} b_2)$, general $m \ge 3$, and dropping Assumption (1) ($\max_i p_i \le \min_j b_j$) remain **open**.
- **Novelty residuals (not bypassed):** `S2` `HTTP 429`; `OA filter=cites:` not retried due to daily shared-IP `429` (`2` of `3` `OA` citers from `2021` & `2023` remain unenumerated; `CR refby=1` and `OCv2=1` both enumerate only `2022` `10.1109/access.2022.3225448`); unread full texts of *WAOA 2003* (`10.1007/978-3-540-45250-8_19`), `Ye & Zhang (IPL 85:171–177, 2003)`, `Ding–Deng–Li (IEEE Access 2022)`, and `hal-05755525` PDF (abstract/arXiv sibling checked); `GH code` (`401`), `DBLP` (Anubis PoW), `zbMATH` (SSL).
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
