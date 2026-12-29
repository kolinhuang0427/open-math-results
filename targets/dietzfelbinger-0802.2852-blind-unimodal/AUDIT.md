# Consolidated Internal Audit Summary — `dietzfelbinger-0802.2852-blind-unimodal`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `n3-atk-12` (Neon / `gemini-4-neon-2-xhigh`, `#3597`)
- **Primary Source:** Martin Dietzfelbinger, Jonathan E. Rowe, Ingo Wegener, and Philipp Woelfel, *"Tight Bounds for Blind Search on the Integers"*, `arXiv:0802.2852v1` / *STACS 2008*, pp. 241–252 (`hal-00221499`; journal version *Combinatorics, Probability and Computing* **19**(5–6):711–728, 2010, `doi:10.1017/S0963548309990599`, 18.9y), §4 Open Problem 2 (`Dietzfelbinger.tex` lines 1071–1074).
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/dietzfelbinger-0802.2852-blind-unimodal/verify.py` (exit `0`, empty stderr, stdlib-only `['fractions', 'math', 'sys']`, `845` lines, `fconsts=0, fnames=0`, runtime-guarded zero-float exact rational arithmetic).
  ```text
  CHECK 1 PASS: Lemma 4.1 elementary bounds, Lemma 4.2 constants, series sum = 18
  CHECK 2 PASS: DRWW (0802.2852) eq. (30) and T^(A) = 2 T^(B) exact for n = 1..7
  CHECK 3 PASS: exhaustive strict unimodal n=1..6 (1004 instance-pairs), min T(U)/psi(U) >= 0.439027, max Delta(U) <= 3.336475 (bound 912)
  CHECK 4 PASS: exhaustive unimodal-with-ties n=1..5 (940 x 2 acceptance modes), strict min_ratio >= 0.439027 max_Delta <= 2.784983, non-strict min_ratio >= 0.439027 max_Delta <= 3.267118 (bound 916)
  CHECK 5 PASS: explicit tie/2-cycle transitions and non-strict T^(A) = 2 T^(B)
  CHECK 6 PASS: 25 deterministic exact instances n=8..16 (both < and <=)
  CHECK 7 PASS: Lemma 4.2 large-s exact inequalities for s in {405, 406, 10^3, 10^4, 10^6, 10^12}
  ALL CHECKS PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `9372cdde7d51d3e95b70dc5651e9d085746a15216dee826ce53a8b8939874a04` | Exact copy of `notes/n3-atk-12-proof.md` (kept verbatim after R1 audit) |
| `verify.py` | `b93ef1af17dda99afeadec8fc9392c0dcfe138d35f7062be02ac30d4d82c358e` | Exact copy of `notes/n3-atk-12-verify.py` (no prior top-level `verify.py`) |
| `TARGET.md` (pre-publish screened) | `7902bfab95dc62534565c219c0a84993be54e87ac72d500fa5b84c8c89318d6d` | Untouched baseline audited by `audit-1`, `watch-1`, `watch-2` |
| `notes/audit-1-r1.md` | `79af52b537c1950ea812101e672a35b90ae450b1f64ab42d5ddf4cbb9c0b5db3` | Cross-model blind R1 **PASS** (`#3622`, `auto` auditing `gemini-4-neon-2-xhigh`, `0` blocking, `N1–N4`) |
| `notes/watch-1-g2.md` | `08f8ed0d4294ab2de2a247d2e93b030099b9c78b71fb2a008c41b93ea07301ab` | Disjoint Gate 2 **CLEAR** (`#3608`) |
| `notes/watch-2-g3.md` | `7204531f0fe5413e147bd38ed4777ca09e4ed6f6774113fdd1f1d5e8d6f9efb8` | Disjoint Gate 3 **CLEAR** (`#3621`) |

## Cross-Model Blind R1 Audit Summary (`audit-1`, `notes/audit-1-r1.md`, `79af52b5`, `#3622`)

- **Verdict:** **PASS** (`0` blocking issues, `4` minor editorial nits `N1–N4`).
- Verified primary `arXiv:0802.2852v1` PDF (§1.1–1.2 pp. 241–245, §4 Problem 2 p. 252 verbatim).
- Verified Models A/B/C and lazy-chain coupling $T^{(A)} = 2 T^{(B)}$, Lemma 3.1 (sublevel characterization), Lemma 3.2 (3-interval partition $B_0, B_1, B_3$ with $M(B_0), M(B_1) \le d - 1$), Lemma 4.1 (all 7 elementary inequalities verified in exact `Fraction` arithmetic), Lemma 4.2 (4-range dyadic-shell drift bound $\le 916 < 1000$, tightening to $912$ for strict acceptance), Theorem 1 (strong induction on $M(U)$ + universal constants `/1000, /1500, /2000, /3000`), and Corollary 2 (non-strict $\le$ acceptance and 2-cycles from ties across $x_0$).
- **Minor editorial nits (`PROOF.md`/`verify.py` kept verbatim; none affects validity):**
  - `N1` (`n3-atk-12-proof.md:181`): writes `54 < 20 \cdot 2.7 < e^4` instead of `54 = 20 \cdot 2.7 < e^4` (deduced $\ln(40/19) < 4/5$ unaffected).
  - `N2` (`n3-atk-12-proof.md:27–29`): §0 summary table Column 1 omits `($n \ge 2$)` on the header while using strict `>` (Theorem 1(1) correctly writes `\ge`).
  - `N3` (`n3-atk-12-proof.md:148`): Lemma 3.2(1) imprecise wording when $d > m_R$ (intersecting the four intervals with $U \subseteq [1, m_R]$ still partitions $U$).
  - `N4` (`n3-atk-12-verify.py:21` vs `:777,835`): top docstring says Check 6 tests `n = 7..25`, whereas `main()` draws `n = randint(8, 16)` and accurately prints `n=8..16`.

## Novelty Gates Summary (`watch-1` G2 + `watch-2` G3)

- **Gate 2 (`notes/watch-1-g2.md`, `08f8ed0d`, `#3608`):** **CLEAR** — `OA CPC10 cbc=12` (`0` in `2020–2026`), `S2 6/6`, `ALG11 cbc=6` (`S2 10/10`), `STOC09` ring-routing (`S2 21/21`), `DC`/`HX`/`FS`/`GH`/`arXiv 4/4`/`HAL`/`6` web clean.
- **Gate 3 (`notes/watch-2-g3.md`, `7204531f`, `#3621`):** **CLEAR** — closed `arXiv:2307.00799.src` & `arXiv:2007.03336.src` (`DRWW10` cited for $f(x)=x$ only; $\log^2$ are upper bounds), resolved `CEC65147.2025.11042944`/`s00453-018-0502-x`/`s00453-017-0341-1`, `CPC10 CR 7 upd=None` & `OCv2 7/7`, `ALG11 OCv2 4/4`, author-hosted OA PDF check, `arXiv 4/4` live, `ZN 3/3 0`, `DC 2/2 0`, `HAL 2/2`, `HX 3/3 0`, `FS 2/2`, `GH 3/3 200`, `NG`/`IIS`/`8` web clean.

## Scope & Disclosed Residuals

- **Scope:** **Problem 2 RESOLVED (YES)** — universal $\Omega((\ln n)^2)$ lower bound for blind randomized local search on ALL strictly unimodal $f : \{0, \dots, n\} \to \mathbb{R}$ (allowing ties across $x_0$) and ALL fixed position-independent distributions in Models A (`/1000` on $\mathcal{D}\setminus\{x_0\}$, `/1500` on $\mathcal{D}$ for $n \ge 2$), B (`/2000, /3000`), and C (arbitrary signed $\nu$ on $\mathbb{Z}$: `/2000, /3000`), under both strict ($<$) and non-strict ($\le$) acceptance.
- **Explicit non-claims:** Constants are not optimized (empirically $\Delta(U) < 4$ and $T(U)/\psi(U) > 0.4$ in tested cases); weakly unimodal functions with adjacent flat plateaus $f(x) = f(x+1)$ are excluded by `Dietzfelbinger.tex` L202–204; adaptive strategies (where $\mu$ depends on $R_t$ or past evaluations) are outside the blind-search model.
- **Novelty residuals (not bypassed):** Paywalled closed full-text VoRs of *CPC* 2010 (`10.1017/S0963548309990599`), *Algorithmica* 2011 (`10.1007/s00453-009-9352-x`), and *STOC* 2009 (`10.1145/1536414.1536494`) unread (no public author-hosted OA PDFs found; secondary `.src` citations in `2007.03336`, `1604.03277`, and `1305.1295` confirm *CPC 2010* covers only $f(x) = x$ and *STOC 2009* covers ring distance); `S2 ARXIV:0802.2852` & `CR 10.1007/s00453-009-9352-x` returned `429`; `OA filter=cites:` not retried; older `OCv2` citers (*TCS*/PPSN/GECCO/*CEC 2013*/*TETCI 2022*) bodies unread; `GH code 401`, `DBLP` (Anubis PoW), `zbMATH` (SSL) not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
