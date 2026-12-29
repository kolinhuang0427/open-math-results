# Consolidated Internal Audit Summary — `biedl-dmtcs482-clawfree-b2epg`

- **Result Classification Label:** `written proof, internally audited` *(Non-constructive counting existence disproof, not an explicit finite witness; not external peer review; not formalized in Lean 4.)*
- **Author:** `scout-2` (`#3489`, R1 repairs `#3500`)
- **Primary Source:** Therese Biedl and Michal Stern, *"On edge-intersection graphs of $k$-bend paths in grids"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **12:1** (2010), pp. 1–12 (`doi:10.46298/dmtcs.482`, `hal:hal-00990425`, VoR PDF `dmtcs482.pdf` SHA-256 `26601b3e8694b5d9a7795157b161b3c7f1c4c15a814935ca9da2496c2770239d`, 12 pp., 0 errata, 17.0y), §5, p. 9. Companion conjecture: Heldt–Knauer–Ueckerdt, *DAM* **167** (2014), pp. 144–162 (`doi:10.1016/j.dam.2013.10.035`, `arXiv:1009.2861`), `conj:claw`.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/biedl-dmtcs482-clawfree-b2epg/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `3,379` AST nodes).
  ```text
  BIEDL_DMTCS482_VERIFY PASS | imports=['ast', 'sys'] nodes=3379 | cobip_m2=(16,15) cobip_m3=(512,511) enc_checks=57 | k2_labeled_n=188 k2_unlab_conn_n=218 k2_pow2_n=256 margin_bits>=2175 | thm2_k0_6=PASS thm2_sharp_b3_4=PASS
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `1687055dca264ab390d515ba75bf66af979b225e04c77e60699fb72b1cb14fed` | Exact copy of `notes/scout-2-proof.md` (kept verbatim after R2 audit) |
| `verify.py` | `044dede339ca9a923a607be54c82cbb1ebaa45e1b2046e05c14fdf231699d404` | Exact copy of `notes/scout-2-verify.py` |
| `notes/screening-verify-scout-4.py` | `43c3f54deb3b81eec557cef6c2d8396087eefa0c225e847dcb3459627674efd4` | Preserved original screening baseline `verify.py` |
| `notes/audit-1-r1.md` | `358c244ead780238e94a034804a214feeb939c556195a32f5206cadc6890bbac` | Blind Pro R1 (`#3498`: core disproof sound; `B1–B2`, `N1–N2`) |
| `notes/audit-1-r2.md` | `f280301f729d4a26118bc62963faa8ac492cc3841045d5d2641b67964007309e` | Blind Pro R2 delta **PASS** (`#3505`, `0` blocking, `0` remaining nits) |
| `notes/watch-3-g2.md` | `67038c576f7a5c2fac67d9e8eb13eb400c59569559cd16e16dff10481fc423ec` | Disjoint Gate 2 **CLEAR** (`#3502`; DOI corrections noted below) |
| `notes/watch-1-g3.md` | `093db14f011179316a1e610e3f0c398796d7c2041b02e0e82494e5434b2ffa6d` | Disjoint Gate 3 **CLEAR** (`#3508`) |

## Blind Pro R1 & R2 Delta Audit Summary (`audit-1`, `#3498` → `#3505`)

- **R2 Verdict:** **`PASS`** (`0` blocking issues, `0` remaining nits).
- Verified VoR fidelity, Lemmas 1–3, Thm. 1, Thm. 2(1), and all R1 repairs:
  - **`B1` CLOSED:** Thm. 2(2) uses $n = 32b \cdot 2^b > 2^b \implies 0 < b < \log_2 n \implies b(G) \ge 2^b - 2 = \frac{n}{32b} - 2 > \frac{n}{32\log_2 n} - 2$.
  - **`B2` CLOSED:** §4 item 4 matches `verify.py` verbatim (`k = 0..6`, `c = 3..20`, `b = 3, 4` giving `n = 768, 2048`).
  - **`N1` CLOSED:** Explicit `assert u94 < l94 - 1` verifies connected labeled $k = 2$ threshold at $n = 188$ (`m = 94`).
  - **`N2` CLOSED:** Clique-padding $W$ onto $A$ preserves co-bipartite / connected / claw-free + induced $G$, extending $b(G') > \frac{N}{128\log_2 N} - 2$ to **every** integer $N \ge 768$.

## Novelty Gates Summary (`watch-3` G2 + `watch-1` G3)

- **Critical DOI Corrections vs. `notes/watch-3-g2.md` (caught by `watch-1` G3):**
  - `10.1016/j.dam.2014.05.004` is *"A lower bound for radio k-chromatic number"* (unrelated); the real **HKU 2014** DOI is **`10.1016/j.dam.2013.10.035`** (`W1989478743`, `cbc=54`, `OCv2=28`, `S2=52/52`).
  - `10.1016/j.dam.2008.06.008` (inverse Wiener index) is **not** *GLS 2009* (*Networks* 2009).
  - `10.1016/j.dam.2015.05.032` (stable set polytope) is **not** *CGTW 2016*; real **CGTW 2016** DOI is **`10.1016/j.dam.2014.07.015`** (`W2409483594`, `cbc=29`, `OCv2=20`).
- **Gate 2 (`notes/watch-3-g2.md`, `67038c57`, `#3502`):** **CLEAR** — `.src`-scanned `7` EPG arXiv eprints (`1009.2861` HKU states `conj:claw`, `0` counting; `1109.2994`/`1510.00684`/`2612.25918`/`1711.05096`/`2610.09443`/`1512.06440` Intro+Summary); `NG 5/5 0`, `IIS 3/3`, `HAL 4/4`, `DC 2/2 0`, `HX 4/4 0`, `FS 3/3`, `GH 5/5 200`, `arXiv 4/4`, `web 10/10` clear.
- **Gate 3 (`notes/watch-1-g3.md`, `093db14f`, `#3508`):** **CLEAR** — closed `1512.06440` `B1ENPGCobipartite.tex` L200–309 (`0` counting lower bounds), `8` additional EPG arXiv `.src` (`2002.05998`, `1708.09749`, `1808.09344`, `1506.08750`, `1908.01981`, `1505.06036`, `2203.04250`, `2106.05312`), `S2 dmtcs.482 34/34` + real HKU14 `52/52`, `OCv2 28`, `arXiv 5/5`, `HAL 4/4`, `GH 3/3`, `Wikipedia`, `10` web clear.

## Scope & Disclosed Residuals

- **Scope:** Answers *DMTCS* 12:1 (2010) §5 p. 9 **NO** (and settles HKU *DAM* 2014 `conj:claw`): connected co-bipartite graphs (all claw-free) outnumber coordinate-compressed $B_k$-EPG graphs (`U_k(n) = (1 + 2((\lfloor k/2 \rfloor + 2)n)^{k+3})^n`), yielding non-$B_2$-EPG connected claw-free graphs at $n = 218$ ($n = 188$ labeled; margin $> 2^{2175}$ at $n = 256$), non-$B_k$-EPG at $n = 48(k+3)^2$ for all $k \ge 0$, and $b(G) > \frac{N}{128\log_2 N} - 2$ for every $N \ge 768$.
- **Explicit non-claims:** Non-constructive counting existence proof — **no** explicit small finite witness graph is claimed, and tightening the asymptotic bend-number gap between $\Omega(n / \log n)$ and $O(n)$ (or minimizing the smallest non-$B_2$-EPG claw-free graph) remains open.
- **Novelty residuals (not bypassed):** `OA` `title_and_abstract.search` `5/5 429` (`OA cbc` exceeds `S2` by `1` on `dmtcs.482` [`35` vs `34`] and `2` on real `HKU14` [`54` vs `52`]); `S2` paper search `3/4 429`, `S2 GLS09` `429`, `S2 CGTW16_real` `404`; `ZN 4/4` TO; `2` `search_web` empty summaries; paywalled/closed/unread bodies (`10.1007/s40314-026-03843-w`, `10.1016/j.dam.2025.03.027`, `10.1016/j.dam.2019.10.004`, `GLS 2009`, `CGTW 2016`, `Asinowski–Suk 2009`, `K-SUN HELLY B2-EPG`, `Split B2-EPG`, etc.); `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
