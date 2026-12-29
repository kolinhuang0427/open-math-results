# Consolidated Internal Audit Summary — `neininger-ruschendorf-dmtcs369-branching-lyapunov`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `scout-3` (`gemini-flash-next`, `#3697`, Path-A upgrade `#3724`)
- **Primary Source:** Ralph Neininger and Ludger Rüschendorf, *"A Survey of Multivariate Aspects of the Contraction Method"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **8** (2006), pp. 31–56 (`doi:10.46298/dmtcs.369`, `hal:hal-00961114`, `OA:W2127685912`, VoR PDF SHA-256 `5d996b8b8543089330b253b00a428791d9f81283671afb25c2a9a3c4e6e3ae1c`, 26 pp., 0 errata, 20.9y), §4 Problem 4.8, p. 53.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/neininger-ruschendorf-dmtcs369-branching-lyapunov/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'fractions', 'sys']`, `421` lines, `4,130` AST nodes, `fconsts=0, tdivs=0`).
  ```text
  AST_SELF_AUDIT=PASS nodes=4130 PART1_RHO=25/32 NIL_M=(Fraction(1, 1), Fraction(5, 1)) DET_L2I=5/16 DET_M=(Fraction(18, 11), Fraction(56, 11)) RAND_LI_OP_GT1=1 RAND_DELTA=6854801087/25314237600 PROP4_Z_V24=67108237 PROP4_GEOM_SQ=16/65 THM5_R1_G1_SQ=81/50 THM5_SHALF=7/8 THM5_BDY_SQ=225/284 ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `0c9101a33e67b9f6bc49c25a82bffc2f2b6f29e67e8cf0d664825c61e01f16b3` | Exact copy of upgraded `notes/scout-3-proof.md` (kept verbatim after R2 audit) |
| `verify.py` | `3d65fa6fd6a4779de98e29863a363483ea86c5d6a24ebc7b5db6538c1f650f3c` | Exact copy of upgraded `notes/scout-3-verify.py` |
| `notes/screening-verify-scout-4.py` | `7e28e26c5381b7f722db7860ab97e613baf857de580b3a3f5c73555e8961b656` | Archived original screening baseline `verify.py` |
| `TARGET.md` (pre-publish screened) | `322690c99a24aa074709c466fdc1766ce39a86424613dd5cbcda9ed8c3c808c1` | Untouched baseline audited by `audit-2`, `watch-3`, `watch-4` |
| `notes/audit-2-r1.md` | `47ee0df264d1643d5f8f3f0a26a7391c455a873a8bf767f4ca3d6232deeee833` | Cross-model blind R1 **HOLD** (`#3715`, Math PASS, strict L15 `B1` + `N1`) |
| `notes/audit-2-r2.md` | `951cda81a29826e87eed2c37fda0ac27ce58c20ab7dcce848e0069d9b05cfeba` | Cross-model blind R2 **PASS** (`#3736`, `0` blocking, `B1` & `N1` closed, 1 cosmetic nit `N1`) |
| `notes/watch-3-g2.md` | `ed15c7e1007726336159f14a75dc6053b5639f9a0a3c71e7d755729850c8f18d` | Disjoint Gate 2 **CLEAR** (`#3710`) |
| `notes/watch-4-g3.md` | `dd39a89f175687788f7847d2465f4a81e11d75c0f140a1f3e8d341896e31f3f8` | Disjoint Gate 3 **CLEAR** (`#3703`) |

## Cross-Model Blind Audit History (`audit-2`, `auto` auditing `gemini-flash-next`)

- **R1 (`notes/audit-2-r1.md`, `47ee0df2`, `#3715`):** Verified VoR PDF (`5d996b8b`, pp. 45–54 verbatim). **Math PASS** (`0` proof errors in Thms. 1 & 3, Props. 2 & 4), **L15 HOLD (`B1`)**: Problem 4.8 Part 2 verbatim asks for a generalization of the **pathwise** Lyapunov exponent $\gamma(A_1)$ (p. 50) for an analogue of Theorem 4.4 (right after Theorem 4.7 $X_n \xrightarrow{\mathcal{D}} Z$), not only the $L^2$ exponent $\gamma_2$; also suggested upgrading Prop. 4 to $\gamma(A_1^*) = -\infty$.
- **R2 (`notes/audit-2-r2.md`, `951cda81`, `#3736`):** **R2 PASS** (`0` blocking defects, strict L15 **PASS**). Verified full closure of `B1` and R1 `N1`:
  - **Theorem 1 (Part 1: YES):** $\gamma(A'_1) \le \frac{1}{2}\ln\rho < 0$.
  - **Proposition 2 & Theorem 3 (sharp $\ell_2$-contraction):** Branching $L^2$-Lyapunov exponent $\gamma_2(A_1, \dots, A_K) = \frac{1}{2}\ln\rho(\mathcal{L})$ (adjoint of Eq. (43) matrix $P$), Neumann Lyapunov matrix $M = \sum_{k=0}^\infty \mathcal{L}^k(I_d)$, $\ell_{2,M}$-contraction, sharp iff $\gamma_2 < 0$. R1 `N1` notation fixed.
  - **Proposition 4 (upgraded to $\gamma(A_1^*) = -\infty$):** $K = d = 1$, $\mathbb{P}(A=0) = \mathbb{P}(A=2) = 1/2$, $b \equiv 1$, $Y_0 = \pm 1$ uniform gives $\gamma(A_1^*) = -\infty$, $\operatorname{Var}(Y_{24}) = 67{,}108{,}237$, $X_n \xrightarrow{L_1} 0$ while $\ell_2^2(X_n, 0) = 1 \not\to 0$, ruling out *every* non-vacuous condition on $\gamma(A_1^*)$ alone for $\ell_2$-convergence.
  - **Theorem 5 (full pathwise branching analogue):** $\gamma_{\mathrm{mix}} = \min\{\gamma_*, \gamma_2\}$ with $\gamma_* = \inf_{s \in (0,1], n \ge 1} \frac{1}{sn}\ln\mathbb{E}\sum_{|w|=n}\|B_w\|_{\mathrm{op}}^s$ reduces *identically* to Furstenberg–Kesten $\gamma(A_1)$ at $K = 1$, strictly weakens `(38)`, and yields unique fixed point + $d_s(X_n, X) \to 0$ + $X_n \xrightarrow{\mathcal{D}} X$ (with 3 exact separation witnesses).
  - **Tiny cosmetic nit (`N1`; `PROOF.md` kept verbatim):** Define $\gamma_s(A_1, \dots, A_K) := \inf_{n\ge 1}\frac{1}{sn}\ln\mathbb{E}[\sum_{|w|=n}\|B_w\|_{\mathrm{op}}^s]$ explicitly right before $\gamma_* := \inf_{s \in (0,1]}\gamma_s$ in Theorem 5 so the symbol $\gamma_s$ in items (a)–(b) is formally introduced.

## Novelty Gates Summary (`watch-3` G2 + `watch-4` G3)

- **Gate 2 (`notes/watch-3-g2.md`, `ed15c7e1`, `#3710`):** **CLEAR** — `NG 6/6`, `IIS 3/3`, `HX 4/4`, `FS 3/3`, `ZN 3/3`, `GH 4/4`, `arXiv 11/11` (`.src` audited: `1202.1370`/`1501.05135`/`2503.22334` `0` hits; `4` smoothing-transform abstracts checked), `LIPIcs AofA 2022.14` PDF (`13` pp., `7088e0f6`, read in full), `S2` top-10, `CR doi=6 upd=None`, `OA W2127685912 cbc=20`, `14` web clean. *(Background attribution noted: discrete-time MJLS mean-square stability via $\rho(\mathcal{T}) < 1$ and coupled Lyapunov equations in Costa–Fragoso–Marques, Springer 2005, predates the 2006 survey and is distinct from Problem 4.8 in the contraction-method / branching-recursion setting.)*
- **Gate 3 (`notes/watch-4-g3.md`, `dd39a89f`, `#3703`):** **CLEAR** — `CR 6 upd=None`, `OCv2 6/6` resolved (`1407.2879.src` bg only), `2609.33636.src` (Neininger Oct 2026) scanned (`0` hits), `ZN 3/3`, `HAL 3/3`, `HX 3/3`, `Palomar`, `FS 2/2`, `GH 5/5 200` (`lluiseriksson` Lyap `8/8`, branch `5/5` unrel.), `NG`/`WL`/`IIS 4/4`/`arXiv 4/4`/`web 2/2` clear.

## Scope & Disclosed Residuals

- **Scope:** Complete resolution of *DMTCS* **8** (2006) §4 Problem 4.8 (p. 53): Part 1 (Thm. 1, YES), Part 2 sharp $\ell_2$-contraction via $\gamma_2$ (Thm. 3) + $\gamma(A_1^*) = -\infty$ impossibility (Prop. 4), and Part 2 full pathwise branching analogue $\gamma_{\mathrm{mix}}$ with $\gamma_{\mathrm{mix}}(A_1) = \gamma(A_1)$ and $X_n \xrightarrow{\mathcal{D}} X$ (Thm. 5).
- **Novelty residuals (not bypassed):** `OA filter=cites:W2127685912` & `S2` `429` (`2026:1` + `14/20` `OA` citers beyond `OCv2 6/6` unenum.; Neininger Oct 2026 `2609.33636` scanned directly); `CR` search `429`; `DC 2/2` TO; paywalled `OCv2` journal bodies/`Straub 2021`/`Müller 2017` theses/`s13324-021-00641-x`; `FS` last 2 noise titles unprinted; `GH code 401`, `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
