# Consolidated Internal Audit Summary — `schachinger-dmtcs281-trie-clt-irrational`

- **Result Classification Label:** `written proof, internally audited` *(Analytic probability proof; companion `verify.py` checks exact zero-float discrete algebraic/combinatorial/recurrence identities, NOT analytic limits. Not external peer review; not formalized in Lean 4.)*
- **Author:** `scout-4` (`gemini-flash-next`, `#3746`)
- **Primary Source:** Werner Schachinger, *"Asymptotic normality of recursive algorithms via martingale difference arrays"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **4** (2001), pp. 363–398 (`doi:10.46298/dmtcs.281`, `hal:hal-00958968`, `OA:W281078083`, VoR PDF SHA-256 `cc1b10771bad0b6ce4b80d0c72dca6baa35a323f1f59aeffe1b7d51c9ed59f31`, `36` pp., 0 errata, 25.0y), §5 (*Conclusion*), Open problem, pp. 391–392.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/schachinger-dmtcs281-trie-clt-irrational/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `496` lines, `4,330` AST nodes, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `fconsts=0`, `0` divisions/mods/bitwise ops). *(Checks exact discrete algebraic identities & denominator-cleared moment recurrences, NOT the analytic limit steps.)*
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 open_calls=1 nodes=4330
  SCHACHINGER01_PROOF_IDS_OK vand=147 sg=42 sbp=24 nu=162 mom_nmax=6
  ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `a9ddb187b78cd8ef292fd7ad050915ad5c1f347af397b1e7544c0ae376b6d281` | Exact copy of `notes/scout-4-attack.md` (kept verbatim after R1 PASS) |
| `verify.py` | `dc25206e5884cb07de39334b89f0daf709bd079efcf8fefc3c0ce02347f16f6c` | Exact copy of `notes/scout-4-verify.py` (exact discrete identities only) |
| `notes/screening-verify-scout-4.py` | `a9c5c69ed2c8a2cad8785cde78a5a4c05c444fb6dbc32b8c233c50496131d0b5` | Archived original screening baseline `verify.py` |
| `TARGET.md` (pre-publish screened) | `963d33ca4ff4bfe06e2e9299290c6f0970aff8fb28155369398335d3cbee98a2` | Untouched baseline audited by `audit-1`, `watch-1`, `watch-2` |
| `notes/audit-1-r1.md` | `4107b74921b1bd52d83177fdf16be23e9f51513c94f728c3f82e19c88e227117` | Cross-model blind R1 **PASS** (`#3804`, `0` blocking, `5` minor nits `N1`–`N5`) |
| `notes/watch-1-g2.md` | `f5e61b5bab8b1c75b4dcde121e6477fda523a843a9b99bcd0d1c3fbd250c0194` | Disjoint Gate 2 **CLEAR** (`#3764`) |
| `notes/watch-2-g3.md` | `8c44f789e770da21b9a322325f14a9fc2c32f0a489a519c52efdfdc2f8ea3a12` | Disjoint Gate 3 **CLEAR** (`#3771`) |

## Cross-Model Blind Audit History (`audit-1`, `auto` / Gemini Pro Next auditing `gemini-flash-next`)

- **R1 (`notes/audit-1-r1.md`, `4107b749`, `#3804`):** **R1 PASS** (`0` blocking defects; strict L15 **PASS**). Primary source verified verbatim against downloaded VoR PDF `dmtcs_281.pdf` (`cc1b1077`, §5 pp. 391–392, eq. (26), eq. (50), Prop. 1 `(P1.1)`–`(P1.8)`).
  - Verified uniqueness of law via characteristic functions, $v_N = \Omega(N)$ for all $r \not\equiv 0$, **Claim A0** (exact SBP identity + 4 ranges), **Lemma A** ($A(t) = o(\sqrt{\ln t})$, $A'(t) = o(t^{-1/2})$ via eq. (50), depoissonization $A_N = A(N) + o(1)$), **Lemma B** (discrete Taylor linearization + $s_N^{(2)} \le C_4 s_N^2 + r_N^{(2)}$), **Lemma C** (Vandermonde double-convolution bounds + $M_\tau s$ variant), **Lemma D** (`(No2)`: $w_N = o(v_N^2)$ across all 5 pieces D1–D5 + Chernoff/Cauchy–Schwarz rates checked numerically), **Lemma E** ($L^1$-`(\Lambda)` via small/large node split, $L^2$-coupling, nonuniform Berry–Esseen integral $\frac{4\pi}{3\sqrt{3}} \approx 2.4184 < 3$), and the self-contained nonclassical martingale CLT completion.
  - Independent numerical checks confirmed all Chernoff rates and exact recurrences for $p = 1/3$ up to $N = 120$ on 4 oscillating/spike tolls.
- **Minor non-blocking nits (`N1`–`N5`; `PROOF.md` kept verbatim, zero effect on theorem):**
  - **`N1` (Lemma E, L298):** Middle display uses two-sided tails $\mathbb{P}(|X| \ge |\xi|)$ giving $\frac{\mathbb{E}[X^4]+3}{2T^2}$; the stated bound $\frac{\mathbb{E}[X^4]+3}{4T^2} \le \frac{\mathbb{E}[X^4]}{T^2}$ is exact using one-sided tails (and either yields limit $0$).
  - **`N2` (Lemma B.3, L176):** `$2\sqrt{\tilde{s}_N}\rho_N + \frac{1}{2}\sqrt{\tilde{s}_N}\rho_N = 3\sqrt{\tilde{s}_N}\rho_N$` should read `$= \frac{5}{2}\sqrt{\tilde{s}_N}\rho_N \le 3\sqrt{\tilde{s}_N}\rho_N$`.
  - **`N3` (Lemma C, L189 & L211):** Series stated under $|f_u| = O(u^2)$ while Part 4 applies it to $f_u = u v_u = o(u^2 \ln^2 u)$; the expansion converges absolutely for every sequence with $f_0 = f_1 = 0$.
  - **`N4` (Prelim. item 3, L69):** $G_N \sim \operatorname{Geom}(1 - p^N - q^N)$ is supported on $\mathbb{Z}_{\ge 1}$.
  - **`N5` (Claim A0(i) & Piece D4):** Claim A0 stated for $\beta \ge 0$ while Jensen proof covers used range $\beta \in [0, 1]$ ($U^\beta \le N^\beta$ covers $\beta > 1$); Piece D4 Hoeffding tail $|k - k_0| > R_N$ gives $(2+o(1))e^{-2(\ln N)^2}$ (splitting on $|k - \tau N| > R_N$ gives literal $\le 2 e^{-2(\ln N)^2}$).

## Novelty Gates Summary (`watch-1` G2 + `watch-2` G3)

- **Gate 2 (`notes/watch-1-g2.md`, `f5e61b5b`, `#3764`):** **CLEAR** — `OA W281078083 cbc=7`, `CR refby=1 upd=None`, `OCv2=2`, `S2 14/14 next=None`, `4` `.src` bundles scanned (`2003.02725v1` Janson, `2305.14900v2`, `1505.07321v1`, `1207.0302v3`), `arXiv` live, `HAL`/`HX`/`GH`, `8` web queries clean.
- **Gate 3 (`notes/watch-2-g3.md`, `8c44f789`, `#3771`):** **CLEAR** — `DMTCS 281` `0` errata, full-text OA PDF scans via `PDFKit` of Neininger–Straub (`LIPIcs.AofA.2020.22`, bib cite only) and Hwang–Fuchs–Zacharovas (`dmtcs.498`, `0` irrational/281 hits) plus `1505.07321.src`, `OA cbc=7` (`0` in `2022–2026`), `OCv2 2/2`, `arXiv 5/5`, `ZN 3/3`, `HAL 2/2` self, `HX 3/3`, `FS 2/2`, `GH 3/3`, `NG 4/4`, `IIS 3/3`, `6` web queries clean.

## Scope & Disclosed Residuals

- **Scope:** Complete affirmative resolution (**YES**) of *DMTCS* Vol. **4** (2001) §5 Open problem (pp. 391–392) for all $p \in (0, 1)$ with $\ln p/\ln(1-p) \notin \mathbb{Q}$ (and in fact all $p \in (0, 1)$) and all non-zero $(r_N)_{N \ge 2}$ with $r_N = o(\sqrt{N})$. Note: `verify.py` verifies exact discrete algebraic identities and denominator-cleared moment recurrences, **not** the analytic limits.
- **Novelty residuals (not bypassed):** `OA filter=cites:W281078083` (`2021:1` unenum.; `S2` stops at `2020`), `CR`/`S2` `429`, `arXiv "dmtcs.281"` TO, `DC 2/2` TO, broad `ZN` (`395`), **`NR04`** (`10.1214/aoap/1075828056`, Project Euclid returned `1,162` B non-PDF — not bypassed), unread bodies (`JS15`, `FL15`, `PHNS08`, `FK03`, `1207.0302v3`, `math/0304411`, Neininger 2004/2006 theses, *RSA* 2021 Neininger–Straub), `GH code 401`, `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
