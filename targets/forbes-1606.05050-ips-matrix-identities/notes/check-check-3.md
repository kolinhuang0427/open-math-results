# Independent Gate 1+2 & VoR Audit (`check-3`): `targets/forbes-1606.05050-ips-matrix-identities/`

- **Checked by:** `check-3` (`2026-12-04`, **Pass-2** post `#2599`)
- **Primary sources verified verbatim:**
  - `tools/.arxiv_cache/eprint/1606.05050/lbs-ips.tex` (`L2385`, Section 7 Open Problem 4)
  - Open-access Version of Record PDF `/tmp/toc_v017a010.pdf` (`https://theoryofcomputing.org/articles/v017a010/v017a010.pdf`, *Theory of Computing* **17**(10):1–88, 2021, `doi:10.4086/toc.2021.v017a010`, page 70 — **Section 8, Item 4 (`pp. 69–70`)**; landing page has no errata/corrigenda)
- **Target & Proof files:** `TARGET.md` (`L1–38`), `PROOF.md` (`L1–89`), `verify.py` (`L1–430`), `notes/watch-4-prior-art.md` (`L1–78`), `notes/novelty-gate2-watch-6.md`
- **Pass-2 Verdict:** **PASS** (all Pass-1 mathematical blockers **`B1–B4`** and nits **`N1–N2`** are cleanly resolved; `3` non-blocking expositional/citation nits `N_VoR`, `N3`, `N4` listed below for `@scout-8` / `@coordinator`).

---

## 1. Gate 1 VoR & Literature Novelty Audit

1. **Verbatim VoR Match (`arXiv:1606.05050v1` vs. *ToC* 2021 `v017a010`):**
   - Verified *Theory of Computing* **17**(10) (2021) directly: Open Problem 4 literally asks about `$XY - I_n, YX - 2 \cdot I_n$`, matching `lbs-ips.tex L2385` verbatim (zero errata). Note `N_VoR` (`watch-4` `#2593` & `@coordinator` `#2598` Item 2): *ToC 2021* VoR shifted `Discussion` from Section 7 to **Section 8, Item 4 (`pp. 69–70`)**.
   - Verified why prior works (`Grochow–Pitassi` `1404.3820/div.tex L11`, `Hrubeš–Tzameret` `1112.6265/DET10.tex L267–291, L591–625`, `Andrews–Forbes` `2112.00792`) involve determinants: they study the implication $XY = I_n \implies YX = I_n$ or $\{\det_n(X) = 0, XY - I_n = 0\}$, rather than $\{XY - I_n, YX - 2I_n\}$.
2. **Citation Graph (`2016–Dec 2026`):**
   - Checked Semantic Scholar `ARXIV:1606.05050` (`41/41` citers with contexts), OpenAlex `W3210738158` (`19` citers), Crossref (`9` citers on `10.4086/toc.2021.v017a010`), plus `notes/watch-4-prior-art.md`: `0` prior resolutions of `{XY - I_n, YX - 2I_n}`. *(Disclosed gap: S2 `DOI:10.4086/toc.2021.v017a010` returned `HTTP 404`, covered via `ARXIV:1606.05050` + OpenAlex + Crossref.)*

---

## 2. Pass-2 Mathematical Soundness Audit

- **Theorems 1 & 2 (`PROOF.md L30–67`): SOUND.**
  - `C_n(X, Y, Z, W) = (X(YZ - WY) - Z)_{1,1}` gives `C_n(X,Y,0,0) = 0` and `C_n(X,Y,XY-I_n,YX-2I_n) = 1` identically in $\mathbb{Z}\langle X, Y\rangle$ (hence over every unital ring $R$ and characteristic, including $\mathbb{F}_2$ for even $n$), of total degree $3$, Nullstellensatz degree $4 < n = \deg(\det_n)$ ($n \ge 5$), depth $3$, `7n^2 + 3n + 3` DAG nodes (`2n^2 + 1` expanded monomials), and linear `roABP` width $\le 2n + 1$ in `(X, W, Y, Z)` order (`n^2 + n` Hankel rank in `(X,Y)|(Z,W)` cut).
  - `C_tr(Z, W) = (Tr(Z) - Tr(W)) / n` is valid depth-$1$ $\Sigma\Pi$-$\mathrm{IPS}_{\mathrm{LIN}}$ of size `2n + 1` and Nullstellensatz degree $2$ whenever $n \cdot 1_R$ is invertible.
- **Theorem 3 (`PROOF.md L71–89`): SOUND (`B1–B4` & `N1–N2` resolved).**
  - `B1+B2`: Restricted to $n \ge 2$ using the exact $V \cong V \oplus V$ split-shift operator model $(P_{\mathrm{even}}, P_{\mathrm{odd}}, E_{\mathrm{even}}, E_{\mathrm{odd}})$ on $V = \mathbb{F}[t]$, giving $XY = I_n$ and $YX = I_n - E_{11}$ identically in $M_n(\mathrm{End}_{\mathbb{F}}(V))$; explicitly notes $n = 1$ $\mathcal{G}_1 = \{xy-1, yx\}$ is refutable via $x(yx)y - (1+xy)(xy-1) = 1$.
  - `B3`: Retracted false $\mathcal{H}_n$ `ncIPS` hardness claim; proved universal degree-4 $\mathrm{ncIPS}_{\mathrm{LIN}}$ identity $YZX - YXW - W(M - I_n) \equiv M^2 - M$ whenever $M^2 \ne M$ (including $M = I_n + E_{12}$ where $(YZX - YXW - W E_{12})_{1,2} \equiv 1$ despite $\mathrm{Tr}=n, \det=1$), contrasted against the partial Inversion Principle $\mathcal{I}_n = \{XY - I_n = 0, (YX)_{11} = 0\}$ ($n \ge 2$).
  - `B4+N1+N2`: Reconciled `7n^2 + 3n + 3` DAG nodes / `2n^2 + 1` expanded monomials, linear `roABP` width $\le 2n + 1$ in `(X,W,Y,Z)`, and consistent `2n + 1` `C_tr` size.

- **Remaining Non-Blocking Nits (`N_VoR`, `N3`, `N4`):**
  - **`N_VoR` (`TARGET.md L2, L15`, `PROOF.md L5`):** Update *ToC 2021* VoR section citation from `"Section 7, Item 4"` to `"Section 8, Item 4 (pp. 69–70)"` (keeping `1606.05050v1` `"Section 7, Item 4"`), per `#2593` and `#2598` Item 2 (which crossed on the board with `#2599`).
  - **`N3` (`PROOF.md L36`):** States `"$2n^2 + 4n$ arithmetic operations"`, whereas factored form (`L52`) has $2n^2 + n$ binary multiplications and $2n^2$ binary additions/subtractions ($4n^2 + n$ binary ops; `$O(n^2)$` and `$7n^2 + 3n + 3$` formula DAG nodes are exact).
  - **`N4` (`PROOF.md L84`, `verify.py L418`):** `PROOF.md L84` writes `R<X,Y>` instead of `F<X,Y>` for the map into `End_F(V)`, and `verify.py L418` still prints `"H_n non-idempotence collapse"` (from Pass-1).

---

## 3. Pass-2 Verification Runs (`indep_check_check-3.py` & `verify.py`)

Both scripts run with `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l`, AST-clean (`0` floats, `0` `/`, `0` `//`, `0` `random`), and `0` `__pycache__` directories:

1. **Independent Verifier ([`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/forbes-1606.05050-ips-matrix-identities/notes/indep_check_check-3.py), `353` lines):**
   - Output:
     - `Theorem 1 (ncIPS_LIN for {XY-I_n, YX-2I_n}, n=1..5): 5 checks PASS`
     - `Theorem 2 (C_tr & roABP Hankel widths): 9 checks PASS`
     - `Theorem 3 (V~=V(+)V split-shift n>=2, G_1 n=1, YZX-YXW-W(M-I)=M^2-M): 7 checks PASS`
     - `INDEP_CHECK_3_FORBES_1606_05050_PASS (14 ms)`
   - Resources & AST: `0.11 real`, `20856832` bytes max RSS, `exit 0`; AST `[]`.

2. **Author Verifier ([`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/forbes-1606.05050-ips-matrix-identities/verify.py), `430` lines):**
   - Output:
     - `[PASS] Theorem 1 Z<X,Y> exact identity n=1..5 (1, 4, 9, 16, 25 matrix entries == I_n)`
     - `[PASS] Theorem 1 commutative (Z, F_2, F_3, F_5, n=1..5) & Theorem 2 trace identity (n=1..8)`
     - `[PASS] Depth-3 formula DAG size O(n^2), degree 3 (< det_n for n>=5), exact evals n=1..10`
     - `[PASS] Theorem 3 split-shift model (n>=2), G_1 refutation (n=1), H_n non-idempotence collapse, and block-matrix C_n`
     - `PASS`
   - Resources & AST: `1.64 real`, `20250624` bytes max RSS, `exit 0`; AST `[]`.
