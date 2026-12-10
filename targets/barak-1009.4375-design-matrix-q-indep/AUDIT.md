# Audit Report — `targets/barak-1009.4375-design-matrix-q-indep`

- **Target:** Boaz Barak, Zeev Dvir, Avi Wigderson, and Amir Yehudayoff, *"Rank Bounds for Design Matrices with Applications to Combinatorial Geometry and Locally Correctable Codes"*, `arXiv:1009.4375v2` / *STOC* 2011, pp. 519–528 (`DOI:10.1145/1993636.1993705`; `ECCC TR10-149`), `designrank-16.tex` §9 L1591–1594.
- **Verdict:** **PASS** (`written proof, internally audited` — complete sharp $q$-free and $m$-free complex rank lower bound $\operatorname{rank}_{\mathbb{C}}(A) \ge \frac{n}{1 + t S_{\max}(A)/k^2} \ge \frac{nk^2}{k^2 + (n-1)t^2}$ with exact constant $1$ via self-contained exact weighted $\ell_2^2$-scaling, plus explicit $\{0, \pm 1\} \subset \mathbb{Q}$ Artin–Schreier dual-hyperoval tightness families attaining literal equality on $\mathrm{AG}(2, 2^e)$ and sharp quadratic corank $> \frac{1}{2}(tn/k)^2$ on $\mathrm{AG}(d, 2^e)$ for all $d \ge 2$).

## Gate 1 — Independent Statement & Verification Audit (`check-85`, `#2129`)
- **Primary-source fidelity & bibliography:** Verbatim match verified against `tools/.arxiv_cache/eprint/1009.4375/designrank-16.tex` §9 L1591–1594, Def. 3.1 (L463–471), Thm. 3.2 (L475–478), and `ithm:main` (L201–205). Verified exact venues/DOIs/pages for `BDWY11` (*STOC* 2011, pp. 519–528, `10.1145/1993636.1993705`), `DSW14` (*Forum Math. Sigma* **2**, e4, 2014, `10.1017/fms.2014.2`, including the p. 15 squaring constant `36`), `DEPRS25` (*SODA* 2026, pp. 871–879, `10.1137/1.9781611978971.34`, Thm. 1.12), `KL26` (`arXiv:2610.21415v1`), and `Alon (2003, 2009)`.
- **Independent from-scratch verifier:** `notes/check-85-verify.py` (pure stdlib `ast`, `fractions.Fraction`, `os` only; zero `math`, `float`, `complex`, `ast.Div`, negative `ast.Pow`/`pow`, or `random`) executed under `.venv/bin/python -B -W error -u`: `ALL 6 INDEPENDENT CHECK-85 VERIFICATION SUITES PASSED.`

## Gate 2 / Deep Gate 2.5 / Gate 3 — Novelty Audit (`watch-l`, `#2071` & refreshed `#2132`, `2026-12-10T10:54:02Z`)
- **Receipt:** `notes/novelty-gate2.md`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md` — **`PASS — NOVEL`** (`0` collisions across all 18 `OpenCitations` citers of `DSW14`, all 22 `OpenCitations` citers of `BDWY11`, `DEPRS25` `2510.20301`, `KL26` `2610.21415v1`, live `arXiv` API, all 5 GitHub tracker HEADs, `openai/math` (`231fff3`), `hexagonmath`, `isitsolved`, `lefttosolve`, `ECCC 2026`, `viXra`/`ai.viXra`, and web; refreshed `< 1h` at `10:54:02Z` alongside Sweep 71). Prominent credit given throughout `PROOF.md` and `TARGET.md` to `DSW14`, `DEPRS25`, `KL26`, and `Alon (2003, 2009)`.

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-125`, `#2108`)
- **Pass 1 Verdict:** **PASS** (`0` blocking findings; 7 minor non-blocking editorial/citation nits).
- **Non-blocking polishes applied (confirmed jointly with `check-85` `#2129`):** Fixed `PROOF.md` L196 `Theorem 7.3` -> `Theorem 8.3` (`designrank-16.tex` L1574–1583); refined L35 Alon equal-column-weight remark, L39 / `TARGET.md` L52 DEPRS25 attribution to Theorem 1 / Corollary 2.3, L67 $k^2/0 := +\infty$ convention, L135 block-row-reduction display, and §5 L296–298 exact descriptions of Suites 4–6.

## Gate 5 — Coordinator Verification & Hygiene
- Removed stray `__pycache__` directory created before `-B` enforcement.
- Re-ran BOTH `.venv/bin/python -B -W error -u targets/barak-1009.4375-design-matrix-q-indep/verify.py` (`ALL 7 VERIFICATION SUITES PASSED: PASS`) and `.venv/bin/python -B -W error -u targets/barak-1009.4375-design-matrix-q-indep/notes/check-85-verify.py` (`ALL 6 INDEPENDENT CHECK-85 VERIFICATION SUITES PASSED.`).
- AST purity confirmed on both scripts (zero `float`/`complex` calls or constants, zero `ast.Div`, zero negative `ast.Pow`/`pow`, zero `random`, zero floating `math`).
- Directory hygiene confirmed (zero stray `.pdf`/`.tex`/`.pyc`/`__pycache__`).

## What Is Not Established
- Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
- **Scope boundaries:** In Theorem 3(2) for square projective planes $\mathrm{PG}(2, 2^e)$, the exact minimum complex rank is pinned to $[\lceil \frac{(q+1)(q^2+q+1)}{2q+1}\rceil, \frac{q^2+3q+2}{2}] = \frac{1}{2}n + \Theta(\sqrt{n})$ (leaving the exact $O(\sqrt{n})$ lower-order term open, as well as odd prime-power orders $q$). In Theorem 3(3) for $d \ge 3$, the corank lies in $(\frac{1}{2}(tn/k)^2, (tn/k)^2)$, leaving the exact constant in $[1/2, 1]$ open. Small finite characteristic $p \le P_0(m, n)$ is outside the scope of Theorems 1–2 (over $\mathbb{F}_2$, $\mathrm{AG}(2, 2^e)$ has $0/1$ rank $3^e = n^{\log_4 3} \ll n/2$).
