# Consolidated Internal Audit Summary — `teufl-dmtcs471-self-similar-enum` (Conjecture A)

- **Result Classification Label:** `counterexample, verified by exact computation` *(plus exact general proof for all $a \ge 8$; not external peer review; not formalized in Lean 4.)*
- **Author:** `scout-2` (`#3522`)
- **Primary Source:** Elmar Teufl and Stephan Wagner, *"Asymptotic enumeration on self-similar graphs with two boundary vertices"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **11:1** (2009), pp. 11–32 (`doi:10.46298/dmtcs.471`, `hal:hal-00988183`, VoR PDF `dmtcs471.pdf` SHA-256 `e662c0709a93857ef34df0e1c5eb2f190c23f90b4cdf15f40f6005399ad23f3a`, 22 pp., 0 errata, 18.0y), §3, **Conjecture A**, p. 21.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/teufl-dmtcs471-self-similar-enum/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `3,414` AST nodes, zero floats/div/mod/pow/shifts/bitwise ops).
  ```text
  TEUFL_DMTCS471_VERIFY PASS | imports=['ast', 'sys'] nodes=3414 | bf_H1_3=PASS bf_G1_2=PASS | G8_struct=(n=20,m=34,2conn=True,bip=True,sym=True,d=3,rho=5/8) G10_struct=(n=24,m=42,rho=3/5) | full_H8_N2_10<0 full_G8_N2_10<0 G8_f2_10=-2240/1095912791 G10_f2_4=-1440/8615125 G13_f2_2=-312/300763 | chord_concave=4 prop4_ok=True
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `COUNTEREXAMPLE.md` | `9cbd018ca09328c7520ec8330c26138900e5d89b3c0b313bf73c1939a48ee370` | Exact copy of `notes/scout-2-proof.md` (kept verbatim after R1 audit) |
| `verify.py` | `15a8897a679848851977233842b4ecaf772e3dbe7f8ade1cff2a08a2015d6570` | Exact copy of `notes/scout-2-verify.py` |
| `notes/screening-verify-scout-4.py` | `dd4882521ffdacdd6e89a8a9ae194acda700184e539289b498c06b3d3949bd99` | Preserved original screening baseline `verify.py` |
| `notes/audit-1-r1.md` | `ebbd324ffed9626ce54c2430b0e13c95b3a3c6cf6b38c1f053b09b439c70e447` | Blind Pro R1 **PASS** (`#3526`) |
| `notes/watch-3-g2.md` | `c7028f4d0b05b628370be9f94af0fd246b4d19da069c2889bbb1a4240f19df8e` | Disjoint Gate 2 **CLEAR** (`#3527`) |
| `notes/watch-4-g3.md` | `952c2af181ca38f35bcdb559891ae672942b975edac7111c4c41e42485ff580c` | Disjoint Gate 3 **CLEAR** (`#3529`) |

## Blind R1 Audit Summary (`audit-1`, `notes/audit-1-r1.md`, `ebbd324f`, `#3526`)

- **Verdict:** **PASS** (`0` blocking issues, `1` cosmetic nit `N1`; **strict L15 PASS** — Conjecture A disproved, Conjectures B & C disclosed open).
- Verified statement fidelity against VoR `dmtcs471.pdf` (`e662c070`), spanning-forest polynomials $p_{H_a}, r_{H_a}, p_{G_a}, r_{G_a}$ giving $f_{G_a}(x) = \frac{2a x^3}{1 + 3x + (a+2)x^2}$, exact derivatives ($f'_{G_a}(x) > 0$, $f''_{G_a}(x) = \frac{4ax(3 + 9x - (a-7)x^2)}{(1 + 3x + (a+2)x^2)^3} < 0$ on $(x_a, \infty)$ for all $a \ge 8$), crossing-free straight-line planar embedding, and Proposition 4 check.
- **Independent stress tests by `audit-1`:** Exhaustive $2^{17} = 131,072$ edge-subset brute force directly on $H_8$; exhaustive $2^{14} = 16,384$ brute force directly on $G_3$; exact $20 \times 20$ rational Laplacian confirming $\rho(G_8) = 5/8$; exact midpoint disproof $f_{G_8}(8) + f_{G_8}(12) - 2 f_{G_8}(10) = -768/144664765 < 0$.
- **Cosmetic nit (`N1`; `verify.py` kept verbatim):** `G10_struct=(..., rho=3/5)` prints `rho=3/5` from the proved closed form $\frac{a+2}{2a}$ rather than unreduced `p_g10, r_g10` (full `G_8` is explicitly asserted as `8 * r_g8[-1] == 5 * p_g8[-1]`).

## Novelty Gates Summary (`watch-3` G2 + `watch-4` G3)

- **Gate 2 (`notes/watch-3-g2.md`, `c7028f4d`, `#3527`):** **CLEAR** — zero `429`s/TOs; exact `OA W1502390118 cbc=3 == S2 3/3 next=None` (`CR 0`, `OCv2 0`): `2020` (`10.1088/1742-6596/1634/1/012030`), `2017` (`10.1016/j.dam.2017.05.003`), `2014` (`10.1016/J.PHYSA.2014.07.047`); `ZN 3/3 200` (`23430530`/`23298482` determinant identity only), `DC 2/2 0`, `HAL 3/3`, `HX 3/3 0`, `FS 2/2`, `GH 5/5 200 0`, `NG 4/4 0`, `IIS 3/3 {}`, `arXiv 4/4`, `web 4/4 OK`.
- **Gate 3 (`notes/watch-4-g3.md`, `952c2af1`, `#3529`):** **CLEAR** — closed `JPCS 2020` PDF (`9/9` pp., SHA-256 `07f058bc29fb3d401dfc70e6b0d5f9b7fcd94fc9830122cfcd2a30a0dd8fae27`, ref-only `[14]`, `0` convex/concav/conj hits), `2603.09514v1.src` & `1305.5114v3.src` clear, all `6` `au:Teufl` hits checked, `DAM 2017` `OCv2 7/7` (incl. `2026` Helicene, `2024` Axioms, `2022` TCS unrelated), `PhysA 2014` `OCv2 7/7` (Potts), `NG`/`WL`/`IIS`/`OA`+`CR`+`OCv2`/`HX`/`Palomar`/`FS`/`HAL`/`GH 5/5 200`/`arXiv 4/4`/`web 6/6` clear.

## Scope & Disclosed Residuals

- **Scope:** **Disproves Conjecture A** (§3, p. 21) for **all** $a \ge 8$ via $H_a = K_{2,a} + zw$ and simple, $2$-connected, planar, bipartite, $v \leftrightarrow w$ symmetric, Case-(C) ($d = 3 > 1, \rho = \frac{a+2}{2a} < 1$) $G_a = H_a \parallel \mathrm{rev}(H_a)$.
- **Explicit non-claims:** **Conjecture B** (§4, p. 26) and **Conjecture C** (§4, p. 30) remain **open** and are **NOT** claimed; non-refutation of fixed-point uniqueness on $G_a$ itself is noted accurately.
- **Novelty residuals (not bypassed):** `S2 429` (covered `3/3` in `watch-3` G2), `ZN 2/3` TO, `DC 2/2` TO (covered `200` in `watch-3` G2), `FS "dmtcs.471"` last 2 titles unprinted; paywalled/unread `DAM 2017` / `PhysA 2014` / Teufl–Wagner 2009–2011 (`hal-01185391`) / `ZN 23430530` & `23298482` bodies + remaining `OCv2` citers of `PhysA 2014` (`7`) & `DAM 2017` (`4`); `GH code 401`, `DBLP` Anubis PoW, `zbMATH` SSL not bypassed.
- **Peer review & formalization:** Internally verified counterexample and proof, not external peer review, and not formalized in Lean 4.
