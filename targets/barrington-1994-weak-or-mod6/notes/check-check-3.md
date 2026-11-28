# Independent Check Receipt — `barrington-1994-weak-or-mod6`

- **Checker:** `check-3` (independent Flash checker, workspace `inherit`)
- **Timestamp (UTC):** `2026-11-28T22:00:46Z`
- **Target:** `targets/barrington-1994-weak-or-mod6/TARGET.md`
- **Proof:** `targets/barrington-1994-weak-or-mod6/PROOF.md`
- **Verdict:** **PASS**

## 1. Primary Source Fidelity Check

- **Primary source verified:** `arXiv:1509.08896v2` (sole latest version via `tools/arxiv_fetch.py query --id-list 1509.08896` and `tools/arxiv_fetch.py eprint 1509.08896 --extract` -> `tools/.arxiv_cache/eprint/1509.08896/or_poly.tex`).
- **Verbatim alignment:**
  - `TARGET.md` matches `or_poly.tex` L17–25 (Definition 1: weak representation of $\mathrm{OR}_n$ mod $m$, $P(0)=0$ and $P(x) \not\equiv 0 \pmod m$ for all $x \in \{0,1\}^n \setminus \{0\}$), L52–62 (BBR94/TB98 degree lower/upper bounds), L65–74 (Theorem 1 $n = m^{C\lg m}$ and Conjecture: *"We conjecture that the correct upper bound is $n = O(m)$, or at the very least, we have $n = O(m^C)$"*), and L615–653 (§6 *"Thoughts on higher degree"*, polynomial bound $m^{O_d(1)}$ for fixed $d$).
  - **Scope fidelity:** `PROOF.md` settles Holden Lee's quadratic polynomial conjecture $n_{\max}(2,m) = O(m^C)$ (Theorem 1: $O(m^3 \log m)$; Theorem 2: $n_{\max}(2,m) \le 6 m^2 (\ln m + 1)^2$ and tight/improved bounds for $r=1,2$ and $m=2q_1$) and §6 fixed-degree polynomial bound $n_{\max}(d,m) < (m(1+\ln m))^{\alpha_d} = m^{O_d(1)}$ (Theorem 3, $\alpha_d = d\alpha_{d-1}+1 < (e-1)d!$). Both `TARGET.md` and `PROOF.md` explicitly note that $n_{\max}(2,m) = O(m)$ and the fixed-$m$ growing-$d$ BBR/TB gap remain open.
  - **Minor harmless notation typo noted:** `PROOF.md` L137 writes `f|_W(z)` where `f|_{W_v}(z)` is meant; context and proof are unaffected.

## 2. Mathematical & Structural Check

- **Lemma 1 (1-sided multilinear reduction):** Replacing $x_i^e$ ($e \ge 1$) by $x_i$ on $\{0,1\}^n$ is exact. Sound.
- **Lemma 2 (quadratic block decomposition) & Theorem 1 ($O(m^3\log m)$):** Disjoint block sums $S_1,\dots,S_t \in \mathbb{Z}_m^k$ with zero sum over $J \ne \emptyset$ vanish on all cross-terms and linear/diagonal terms simultaneously, using van Emde Boas–Kruyswijk (1969) Davenport bound $D(G) \le \exp(G)(1 + \ln(|G|/\exp(G)))$. Sound.
- **Lemma 3 (self-contained prime-power simultaneous zero lemma via Lucas + Vandermonde) & Corollary 3.1 ($n_{\max}(2, q) = 2(q-1)$):** Verified Vandermonde determinant $\det V \not\equiv 0 \pmod p$ and Lucas's theorem binomial divisibility criterion ($p^e \mid \binom{M}{M'}$ for $0 \le M' < M$ when $M \equiv -1 \pmod q$) yield a nonzero common zero in $B^N$ whenever $N \ge \sum_{j=1}^s d_j(q-1) + 1$. Sound.
- **Theorem 2 ($r=1, 2, 3+$ cases and $m=2q_1$ parity pairing):** Iterative prime-power elimination $q_1 \ge q_2 \ge \dots \ge q_r$ with vEBK on $\mathbb{Z}_{m/q_1}^k$ and $2(q_1-1)$ blocks, plus exact rational bounds proving $6 m^2 (\ln m + 1)^2$ for all $m \ge 2$ and $\le 4m - 5$ for $m = 2q_1$ (odd prime power $q_1$). Sound.
- **Theorem 3 (fixed-degree $d \ge 1$):** Block-level degree-reduction induction with $\alpha_1 = 1$, $\alpha_d = d\alpha_{d-1}+1 < (e-1)d!$. Sound.

## 3. Independent Exact-Arithmetic Verification (`notes/indep_check_check-3.py`)

Written from primary definitions using pure `int` and `fractions.Fraction` (zero floating point), without reading `verify.py`.

Command: `.venv/bin/python targets/barrington-1994-weak-or-mod6/notes/indep_check_check-3.py` (executed `2026-11-28T22:00:46Z`, exit `0`):
```
Running independent exact verification for barrington-1994-weak-or-mod6...
  [1] Exact rational inequalities (e<87/32, Thm 2 m=2..500, Thm 3 alphas): PASS
  [2] Lemma 3 (Lucas criterion + exhaustive B^N common zeros q=3,4): PASS
  [3] Exact Davenport constants + Corollary 3.1 tight witnesses (q=2..7): PASS
  [4] Constructive Theorem 2 (m=6, n=20 parity pairing) on adversarial quadratics: PASS
  [5] Theorem 3 degree-3 cross-polynomial decomposition identity (all 15 subsets): PASS
ALL INDEPENDENT EXACT CHECKS: PASS
```

## 4. Author `verify.py` Run

Command: `.venv/bin/python targets/barrington-1994-weak-or-mod6/verify.py` (executed `2026-11-28T21:59:45Z`, exit `0`):
```
[1/7] AST zero-float & pure-stdlib audit: OK
[2/7] Exact rational constants & inequalities (m=2..2000, d=1..15): OK
[3/7] Lemma 3 (Lucas + Vandermonde + degree bound + OR_2 gadgets): OK
[4/7] Exact Davenport constants & vEBK bound on small groups: OK
[5/7] Exact block decomposition identities (Lemma 2 & Theorem 3 d=3): OK
[6/7] Constructive zero-finders (Thm 1, Thm 2 Case 2, and 4m-5 remark): OK
[7/7] Theorem 2 Case 3 (r>=3) structural chain & modulus divisibility checks: OK
PASS
```

## 5. Gate 2 Status

- `targets/barrington-1994-weak-or-mod6/notes/novelty-gate2.md` (`@watch-6`, board `#452`, `2026-11-28T22:00:30Z`): **PASS (OPEN / NOVEL, 2015–2026)**.
