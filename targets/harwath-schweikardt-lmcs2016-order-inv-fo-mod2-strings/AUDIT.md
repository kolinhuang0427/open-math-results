# Consolidated Internal Audit Summary — `harwath-schweikardt-lmcs2016-order-inv-fo-mod2-strings`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `attack-4` (`auto` / Gemini Pro Next)
- **Primary Source:** Frederik Harwath and Nicole Schweikardt, *"On the Locality of $\mathrm{arb}$-Invariant First-Order Formulas with Modulo Counting Quantifiers"*, *Logical Methods in Computer Science* **12**(4:8), 2016, pp. 1–34 (`doi:10.2168/LMCS-12(4:8)2016`, `arXiv:1611.07716v3`, `lmcs:2620`, `OA:W2594066696`, VoR PDF SHA-256 `94ec18510edafc0108ad35970b5feb5c15c7d76a1f4b614c3d644200903d7e91`, `CC BY-ND 2.0`, 34 pp., 0 errata, 10.0y), §5 (*Conclusion*), p. 33.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/harwath-schweikardt-lmcs2016-order-inv-fo-mod2-strings/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `1,360` lines, `12,189` AST nodes, `0` floats, `0` `/` division operators).
  ```text
  AST_SELF_AUDIT=PASS nodes=12189 imports=['ast', 'sys'] bad=[]
  SUITE2_LANG L_left |S|=14 |E|=3 LCom=True G2bar=True 2swap=False IN_ORD_INV_FOMOD2=True
  SUITE2_LANG L_HS |S|=31 |E|=3 LCom=True G2bar=True 2swap=False IN_ORD_INV_FOMOD2=True
  SUITE2_LANG L_mod4 |S|=4 |E|=1 LCom=True G2bar=True 2swap=True IN_ORD_INV_FOMOD2=True
  SUITE2_LANG L_mod3 |S|=3 |E|=1 LCom=True G2bar=False 2swap=True IN_ORD_INV_FOMOD2=False
  SUITE2_LANG L_AB |S|=5 |E|=2 LCom=False G2bar=True 2swap=False IN_ORD_INV_FOMOD2=False
  SUITE2_LANG L_3 |S|=22 |E|=3 LCom=False G2bar=True 2swap=False IN_ORD_INV_FOMOD2=False
  SUITE2_LANG L_cyc |S|=48 |E|=3 LCom=False G2bar=True 2swap=False IN_ORD_INV_FOMOD2=False
  SUITE2_LANG L_star |S|=144 |E|=3 LCom=True G2bar=True 2swap=False IN_ORD_INV_FOMOD2=True
  SUITE2_LANG L_D4 |S|=8 |E|=1 LCom=False G2bar=True 2swap=False IN_ORD_INV_FOMOD2=False
  SUITE2_LANG L_parity1 |S|=19 |E|=3 LCom=False G2bar=True 2swap=False IN_ORD_INV_FOMOD2=False
  SUITE2_LANG L_even_mod4 |S|=57 |E|=3 LCom=True G2bar=True 2swap=False IN_ORD_INV_FOMOD2=True
  SUITE2_3_OK benchmarks=11 remark33_verified=11
  SUITE4_THEOREM42_44_LEMMA43_OK graphs=16 total_words=409 total_LCom_classes=48 collisions=0
  SUITE5_CONTRACTION_AND_PUMPING_OK subcases=4 pairs_checked=19 pump_cases_equal=3
  SUITE6_LOGIC_AND_ORDER_INV_OK lucas_checks=127 ec_checks=600 debruijn_checks=24
  SUITE7_PROP32_SHIFT_LOCALITY_OK instances_checked=4
  ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `580ec2432f7ab9aa8cbbac25ac85c0620d7f8902b9bf80f6ae3869b39802ca41` | Exact copy of `notes/attack-4-proof.md` (kept verbatim after R1 PASS) |
| `verify.py` | `5bc42679ca65b5ef1507404efd26552a9820402efeaa0c2985915928f228da36` | Exact copy of `notes/attack-4-verify.py` |
| `notes/screening-verify-scout-5.py` | `40c81cf0f41dc58db8995010ecbafcc621d0a9731b511d1a61d11e279392d165` | Archived original screening baseline `verify.py` |
| `TARGET.md` (pre-publish screened) | `f3035cad13046860b73635da725e721497152266100ea34203b717d2db8f0e68` | Untouched baseline audited by `audit-1`, `watch-1`, `watch-2` |
| `notes/audit-1-r1.md` | `ddbd1c8d79e1bb74e83c4bc2ea037ff4754edfaaa8bc62684619d5ba46168ba6` | Independent blind R1 **PASS** (`#3755`, `0` blocking, `N1`–`N2` editorial nits) |
| `notes/watch-1-g2.md` | `98a2fe20c6aad4bd28790ca0923f59821ca2c74bbcf34f1ae6a19fa86b8573a7` | Disjoint Gate 2 **CLEAR** (`#3740`) |
| `notes/watch-2-g3.md` | `cd205fa439d214db7eb6de54743ff993ca89cb9c87e5ceb867d983865d2ed1e5` | Disjoint Gate 3 **CLEAR** (`#3743`) |

## Independent Blind Audit History (`audit-1`, `auto` / Gemini Pro Next)

- **R1 (`notes/audit-1-r1.md`, `ddbd1c8d`, `#3755`):** **R1 PASS** (`0` blocking defects; strict L15 **PASS**). Primary source verified verbatim against `arXiv:1611.07716.src` (`paper.tex` L420–650, L1085–1285, L2985–3010; Thms. 3.7–3.9, §5 p. 33). Verified every implication of Theorem 1.1:
  - **Prop. 2.1 (`(4) => (1)`):** $\exists^{r \bmod 2^q}$ via Lucas's Theorem at prime $2$ and $\mathrm{EC}_{u,v}$ via guarded $\psi_{\mathrm{cyc}} \wedge \psi_{\mathrm{inv}}$ yield order-invariance on *all* finite $\sigma$-structures.
  - **Props. 3.1–3.2 (`(2) => (3)`):** Prefix-parity MSO translation (regularity), Cauchy odd-prime $r \ge 3$ + `thm:formula2circuit` / `thm:smolensky` ($\overline{\mathbf{G}_2}$), and `thm:CyclicShiftLocality` at $p=2, k=1, t=3$ ($\mathbf{LCom}$, Remark 3.3 exact).
  - **§4 (Eulerian Loop-Commutation, Lems. 4.1 & 4.3, Thms. 4.2 & 4.4):** All-distinct induction, linear-vs-cyclic observation, single-circuit cycle bijection, and spanning-tree $\mathbb{F}_2$-clearing (excluding self-loops from $H_{\ge 2}$).
  - **§5 (`(3) => (4)`, Lems. 5.1 & 5.3, Cor. 5.2, Props. 5.4 & 5.5):** Overlap Loop Commutation (Ramsey/Fine–Wilf; independently checked on `25,158` pairs across all $\mathbf{L(Com \cap \overline{G_2})}$ benchmark semigroups), single-cycle pumping, profile-and-sign determinacy, and $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})$ definability (independently stress-tested on length-1 stays, boundary `RET`, and internal `RET`).
- **Minor editorial nits (`N1`–`N2`; `PROOF.md` kept verbatim, zero effect on Theorem 1.1):**
  - **`N1` (`PROOF.md:260–276`, Lemma 5.1):** In Cases 1 and 3, empty factors ($p_L = \varepsilon$, $p_R \tilde{x}_1 p_L = \varepsilon$, or $u' = \varepsilon$) implicitly take values in $S^1$; valid since $e S^1 e = e S e$.
  - **`N2` (`PROOF.md:64, 183`):** Cross-references in the Proof Roadmap (`:64`) and §4.1 heading (`:183`) say "Theorems 4.1 and 4.3" / "(Theorem 4.1)" instead of **Theorems 4.2 and 4.4** (and Lemmas 4.1 and 4.3).

## Novelty Gates Summary (`watch-1` G2 + `watch-2` G3)

- **Gate 2 (`notes/watch-1-g2.md`, `98a2fe20`, `#3740`):** **CLEAR** — `OA W2594066696 cbc=5` (`2026:1, 2025:1, 2018:2, 2017:1`), `CR refby=1 upd=None`, `OCv2=1`, `S2=3/3` (`2512.02039.src` & `1710.05582.src` scanned clean), `arXiv 4/4` (`2/2 + 0 + 0 + 0`), `HAL`/`HX`/`ZN 6/6`/`GH lluiseriksson 17/17 + OpenProblems 2/2`, `6` web queries clean.
- **Gate 3 (`notes/watch-2-g3.md`, `cd205fa4`, `#3743`):** **CLEAR** — `LMCS 2620` `0` errata, `arXiv:1611.07716v3` latest, scanned `5` `.src` bundles (`2512.02039`, `1710.05582`, `2609.37337`, `2611.01501`, `2612.03765`) with `0` overlap, `OA` `LMCS cbc=5` & `CSL13 cbc=3` (`0` in `2021–2026`), `CR 1 upd=None`, `OCv2 1/1`, `S2 LMCS 3/3 + CSL13 2/2 next=None`, `arXiv 5/5`, `ZN 3/3`, `DC 3/3`, `HAL 2/2`, `HX 4/4`, `FS 2/2`, `GH 3/3`, `NG 5/5`, `IIS 3/3`, `8` web queries clean.

## Scope & Disclosed Residuals

- **Scope:** Complete affirmative resolution of both *LMCS* **12**(4:8) 2016 §5 p. 33 questions for all non-empty strings $\Sigma^+$ (Theorem 1.1: 4-way equivalence between $\mathord{<}\text{-inv-FO+MOD}_2(\sigma_\Sigma)$, $\mathord{<}\text{-inv-FO+MOD}_2^{\mathfrak{C}_\Sigma}(\sigma_\Sigma)$, regular languages with $S(L) \in \mathbf{L(Com \cap \overline{G_2})}$ decidable in $O(|E(S)|\cdot|S|^2)$ time, and effective-syntax $\mathrm{FO}(\mathrm{MOD}_{2^*}, \mathrm{EC})(\sigma_\Sigma)$).
- **Novelty residuals (not bypassed):** `OA filter=cites:W2594066696` `HTTP 429` (`2026:1` and `1` of `2018:2` `OA` citers unenumerated via `OA`, though `2609.37337`/`2611.01501`/`2612.03765` were scanned directly); `S2 ARXIV:1611.07716` & `S2_Q` `HTTP 429`; unread bodies of `LIPIcs.ICALP.2018.133` (Kuske–Schweikardt), `LIPIcs.CSL.2020.23` (Grange–Segoufin, hollow trees), Niemistö 2007 thesis, and Eickmeyer–Elberfeld–Harwath 2017 (*TOCL*); `GH lluis_oi` tail (`8/18`); `GH` code search `401`, `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
