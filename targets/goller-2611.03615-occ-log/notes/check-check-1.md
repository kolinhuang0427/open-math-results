# Independent Check Report (`check-1`): `targets/goller-2611.03615-occ-log/`

- **Checked UTC:** `2026-11-28T20:36:30Z`
- **Primary Source:** Stefan Göller and Amaldev Manuel, *"A Circuit Complexity Trichotomy For Regular Languages"*, `arXiv:2611.03615v1` (2 Nov 2026; sole version), cached via `tools/arxiv_fetch.py` at `tools/.arxiv_cache/eprint/2611.03615/` (`2.tex`, `3.tex`, `6.tex`, `8.tex`).
- **Gate 2 Novelty:** PASS per `@watch-5` (`notes/novelty-gate2.md`, board #197).
- **Overall Verdict:** **PASS** (Fidelity & Scope: exact match to `8.tex` L59–60; Mathematical correctness: sound; Independent & Author verification scripts: PASS)

---

## 1. Primary Source & Fidelity Check

- **Verbatim Primary Statement Match (`TARGET.md` vs. `2611.03615v1`):**
  - `8.tex` `L42–53` (*Closing the logarithmic gap*), `L55–64` (*Size and depth tradeoffs* — *"Can the latter depth be reduced to $O(\log\log n)$, or even to a constant, while preserving the size bound?"*), `6.tex` `L115–128` (`Pro Occ`), `2.tex` `L215–265` (`D Circuit`), `6.tex` `L22–78` (`D Friedman`, `T Friedman`, `Proposition 1`), `6.tex` `L139–179` (`L sort`), and `3.tex` `L1161–1182`, `L1481–1558`, `L1703–1715` (`T log main` and `S Corollaries`): all verified verbatim against the extracted TeX files.
- **Scope:**
  - Theorem 1 & Corollary 1 affirmatively settle the $O(\log\log n)$-depth question (`8.tex` L59–60) for $\textsl{Occ}_t$ (every fixed $t \in \mathbb{N}_{>0}$) and all regular languages in $\SIZE(o(n))$ in strict Definition `D Circuit`, eliminating the Spielman black-box dependency.
  - Theorem 2 & Corollary 2 additionally prove constant depth $O_{t,\varepsilon}(1)$ and size $O_{t,\varepsilon}((\log n)^{1+\varepsilon})$ for every $\varepsilon > 0$.
  - `PROOF.md` transparently notes that $O(1)$ depth at $O(\log n \log\log n)$ size and eliminating the $\log\log n$ size factor (`8.tex` L42–53, L61–64) remain open.
- **Mathematical Soundness:**
  - Dual-rail compilation (`Lemma 2.1`), bottom-up odd-XOR recursive linear codes (`Lemma 3.1`), alphabet amplification (`Lemma 3.2`), consistent/deduplicated depth-2 membership oracle (`Lemma 3.3`), dyadic tree induction (`Lemma 3.4`), Friedman base case (`Lemma 4.2`), block-ECC joint oracle (`Lemma 4.3`), recursive extraction (`Theorem 4.4`, including separating-subset existence claim), and `{<, +j}` constant-depth circuits (`Lemma 5.1`, flattened outer conjunction gives depth $\le 7$, compiled depth $\le 8$) are all mathematically sound.

---

## 2. Independent Verification (`notes/indep_check_check-1.py`) & Author `verify.py`

### Independent Script (`targets/goller-2611.03615-occ-log/notes/indep_check_check-1.py`)
Written from scratch from primary definitions (`arXiv:2611.03615v1` + `PROOF.md`), zero floating-point arithmetic (`fractions.Fraction` + `math.comb` + integers only):
1. **Exact Rational Bounds:** Independently verified Lemmas 3.1 ($b = 1..64$), 3.2 ($b! \ge (b/3)^b$ for $b = 1..50$, union bound for $t = 1..5$), 4.3 ($t = 2..4, b = 1..8$), and Theorem 4.4's $\alpha_r, \gamma_r$ recursion ($t = 2..8, r = 2..12$).
2. **Independent `StrictDCircuit` Validator & Theorem 1 `Occ_t` Circuits:** Enforced every axiom of `2.tex` `D Circuit` (surjective $\lambda(G_0) = [0, n-1] \times 2^\Sigma$, non-empty in-degree on $G_1$, deduplicated wire set $\prec$, verified acyclicity, exact $G_{out}$, longest-path depth); independently generated $\Psi_1..\Psi_3$ and $E_{b_i}$ via LCG; built literal Theorem 1 `Occ_t` circuits and exhaustively verified all $\binom{n}{t}$ valid inputs for $(4, 2)$, $(10, 2)$, $(20, 2)$, $(9, 3)$, and $(7, 4)$ with $\depth \le 10k + 3$.
3. **Lemma 5.1 & Theorem 4.4 Step 3:** Built strict `D Circuit`s for `<` and `+j` ($j \in \{0, 1, 2, 4, 7\}$, $\ell \in \{4, 5\}$) verified exhaustively on all $2^{2\ell}$ pairs (depth $\le 8$), and exhaustively verified the separating-subset Claim ($|S| \le m^* - 1$) across all $m^* \in [1, 4]$ over $3$ blocks.

Command & output:
```text
$ .venv/bin/python targets/goller-2611.03615-occ-log/notes/indep_check_check-1.py
[1] Exact Fraction bounds (Lemmas 3.1, 3.2, 4.3 & Thm 4.4 recursion) PASS
[2] Independent Theorem 1 strict D Circuit & exhaustive Occ_t tests PASS
[3] Independent Lemma 5.1 (<, +j) strict D Circuit & Thm 4.4 Step 3 Claim PASS
ALL INDEPENDENT CHECKS PASS
```

### Author Script (`verify.py`)
```text
$ .venv/bin/python targets/goller-2611.03615-occ-log/verify.py
Suite 1 PASS: All exact Fraction/comb bounds in Lemmas 3.1, 3.2, 4.3 verified.
Suite 2 PASS: Psi_1..3 seeds=[0, 0, 0] verified on all nonzero u; E_{b_i} verified for t in {2,3,4}, b_i in {1,2,4,8}.
Suite 3 PASS: (1,1):|G1|=1,d=1<=3; (3,2):|G1|=580,d=13<=13; (8,2):|G1|=4082,d=23<=23; (16,2):|G1|=13334,d=32<=33; (32,2):|G1|=19090,d=33<=33; (12,3):|G1|=9988,d=23<=23; (16,3):|G1|=27366,d=33<=33; (8,4):|G1|=10093,d=23<=23
Suite 4 PASS: Rational identities t=2..6,r=2..10 verified; Thm 2 r=2: (16,2):|G1|=3510,d=33; (32,2):|G1|=6014,d=33; (10,3):|G1|=17107,d=39
Suite 5 PASS: Lemma 5.1 (< max_d=5, +j max_d=7 <= 8) exhaustively verified on all 2^(2*ell) pairs (ell=4,5); L_3 at n=6 (|G1|=4853, d=28) verified on all 729 words.
Suite 6 PASS: Exact integer size and depth recurrences of Lemma 3.4 verified for k=0..20.
ALL 6 SUITES VERIFIED (5459 ms)
PASS
```

---

## 3. Verdict
- **PASS** — Ready for adversarial Pro audit (`TARGET.md` + `PROOF.md`).
