# Gate 1 Independent Check Report — `yianni-2611.30887-explicit-robust`

- **Checker:** `@check-2` (blind to `verify.py` and author scratch notes)
- **Verdict:** **PASS**
- **Target:** `targets/yianni-2611.30887-explicit-robust/`
- **Primary Source:** `arXiv:2611.30887v1` [`cs.CC`, `math.CO`] (*A $(17/7-o(1))n$ Circuit Lower Bound for Binary-Encoded 3-SAT*, Theodoros Yianni & Sahibzada Allahyar; `tools/.arxiv_cache/eprint/2611.30887/main.tex`) and `arXiv:2404.17013` (Li & Zhong, `tools/.arxiv_cache/eprint/2404.17013.src`).
- **Gate 2 Status:** **PASS x3** (`notes/novelty-gate2-watch-1.md`, `notes/novelty-gate2-watch-5.md`, `notes/novelty-gate2-watch-6.md`).

## 1. Primary Source & Statement Verification
- **Metadata & Verbatim Quotes:** Confirmed `main.tex` labels (`def:deg`, `lem:odd`, `def:cond`, `def:robust`, `prop:explicit`, `thm:main`, `lem:embedg`, `lem:transfer`, `thm:compB`, `eq:treesize`, `sec:conclusion`), verbatim Section 9 Conclusion quote (`L1273–1276`) and `prop:explicit` (`L445–456`) in `TARGET.md` (`md5 1e861791d55f91d1d455d4c8c24a08eb`).
- **External Dependency Verification (`arXiv:2404.17013`):** Directly inspected cached `2404.17013.src` (`introduction.tex` Def 1.3 & Thms 2, 4; `prelim.tex` Def 2.1; `nmext-polylog.tex` L162–164; `nmext-const.tex` `thm:anmext-ce` L189–192), confirming exact affine tampering without fixed points and entropy/error statements used in Theorem 1.
- **Mathematical Audit of `PROOF.md` (`md5 5eac8cf5a457b6a08d30183f98cd8939`):**
  - **Lemma 1 & Lemma 2:** Verified full-degree single-point patching (`g_0 \oplus \prod x_s`) and deterministic $\mathbb{F}_{2^s}$ BCH parity-check matrix ($d = \lceil k/2 \rceil \lceil \log_2(r+1) \rceil$) with $k$-wise $\mathbb{F}_2$-linear independence via Frobenius + Vandermonde.
  - **Theorem 1:** Verified $Z_{a,b} = z_0 + a u_i + b u_j + M_H Y$ has min-entropy $k-2$, fixed-point-free affine shift $f_w(z) = z + w$, collision probability $\le 1/2 + \varepsilon \le 5/8 < 1$, and loss $O(n\log\log n / \log n)$ via `lem:embedg`, `lem:transfer`, `thm:compB`.
  - **Theorem 2:** Verified information-theoretic bound $2^{2^{k-2}} \ge r - k + 2$ (`k = \Omega(\log\log r)`) and exact degree-2 barrier $k \ge \lceil r/2 \rceil$ ($r \ge 5$).
  - **Theorem 3a & Section 4.2:** Verified degree-3 cofactor quadratic identity, balanced RS+Hadamard code parameters, exhaustive Legendre $g^{\mathrm{QR}}_r$ improvements (`r=8,10,12`), and clause-to-variable ratio `m >= w(2^w - 1)` bounds.

## 2. Independent Zero-Float Exact Verification (`notes/check-check-2.py`, `630` lines, `md5 b0e88fdbadaf57b5471b52ad1a9e2127`)

Zero floating-point arithmetic (`int` and `Fraction` only, enforced by AST check):
- **Suite 0:** Primary source `2611.30887` & `2404.17013` verbatim quotes, labels, and honest scope.
- **Suite 1:** Concrete Lemma 1 full-degree patching (`r=8` even-weight `g_{8,t}` and `r=6` degree $\le 3$ polynomial), and deterministic Lemma 2 BCH matrix construction + exhaustive $\le k$-column rank checks over $\mathbb{F}_2$ for $(r,k) \in \{(7,3),(7,4),(10,4),(12,5),(15,6)\}$.
- **Suite 2:** Exact integer monotonicity and floor bounds in Theorem 2(2) ($r \in [5,200]$), $54$ degree-$\le 2$ tests on $r=7$ failing $3$-robustness, and Theorem 2(1) threshold checks.
- **Suite 3:** Exhaustive $r=6$ verification of Theorem 3a's degree-2 cofactor identity and explicit $q=4$ ($M=32, r=16$) balanced RS+Hadamard code check (exact weight $16$, distance $\ge 8$).
- **Suite 4:** Exhaustive `(S4)` & full-degree checks confirming `g^{QR}_8` ($k=6$ vs `7`), `g^{QR}_{10}` ($k=6$ vs `8`), and `g^{QR}_{12}` ($k=7$ vs `9`), plus clause-to-variable ratio arithmetic (`w = 5..30`).

- **Command:** `.venv/bin/python -u targets/yianni-2611.30887-explicit-robust/notes/check-check-2.py`
- **AST check:** `AST_CHECK [] [] []`
- **Exit code:** `0`
- **Fingerprints:**
  - `TARGET.md`: `1e861791d55f91d1d455d4c8c24a08eb`
  - `PROOF.md`: `5eac8cf5a457b6a08d30183f98cd8939`
  - `notes/check-check-2.py`: `b0e88fdbadaf57b5471b52ad1a9e2127`
- **Output:**
```text
Suite 0 PASS: primary source 2611.30887 & 2404.17013 quotes, labels, and scope verified.
Suite 1 PASS: Lemma 1 full-degree patching and Lemma 2 BCH k-wise independence verified.
Suite 2 PASS: Theorem 2 info-theoretic LB and exact degree-2 barrier verified.
Suite 3 PASS: Theorem 3a cofactor degree-2 identity and balanced RS+Hadamard code verified.
Suite 4 PASS: Exhaustive Legendre QR (r=8,10,12) improvements over prop:explicit and ratio bounds verified.
PASS
AST_CHECK [] [] []
```
