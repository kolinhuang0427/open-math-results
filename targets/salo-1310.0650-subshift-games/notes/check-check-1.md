# Gate 1 Independent Verification — `salo-1310.0650-subshift-games`

**Verdict: PASS** (zero defects, zero nits; complete disproof for all $|S| \ge 3$ and both $\mathbb{X} \in \{\mathbb{N}, \mathbb{Z}\}$, plus exact sharp threshold $H(1/|S|)$).

## 1. Files, Deduplication & Primary Source
- Confirmed [TARGET.md](../TARGET.md) (35 lines), [COUNTEREXAMPLE.md](../COUNTEREXAMPLE.md) (117 lines), and [verify.py](../verify.py) (306 lines) exist; `CONTESTED.md` is absent.
- Local dedup clean (`INDEX.md:2489` is only scout-2's entry; other `salo-*` targets are distinct papers/questions).
- Extracted `tools/.arxiv_cache/eprint/1310.0650.src` (`WhoWinsJournalFinal.tex`) to scratch and checked verbatim:
  - Conjecture (`WhoWinsJournalFinal.tex:631–633`) matches `TARGET.md` and `COUNTEREXAMPLE.md` verbatim.
  - `prop:WDownwardClosed` (`:162–174`), two-directional `W(X)` definition (`:179–182`), `cor:BinaryEntropy` (`:566`), and `prop:IlkkasGeneralization` + Corollary (`:583–606`) match verbatim.
  - Question 1 (characterizing $W(\mathrm{SFT})$) is explicitly left open and not claimed.

## 2. Independent Audit of `COUNTEREXAMPLE.md`
- **Preliminary Lemma (Gibbs inequality):** Sound. $D_{\mathrm{KL}}(t \| 1/d) = \log_2 d - H(t) - (1-t)\log_2(d-1) > 0$ for all $d \ge 2$, $t \in (0,1) \setminus \{1/d\}$ via strict $\ln x < x - 1$; at $d = 2$ gives $1 - H(p) > 0$ for $p \in (0, 1/2)$.
- **Theorem 1 (Disproof for all $d = |S| \ge 3$, both $\mathbb{X} = \mathbb{N}$ and $\mathbb{Z}$):** Sound.
  - *Step 1:* $X_m = \mathcal{X}_{F_m}$ ($F_m = \{w \in S^m : |w|_b > pm\}$, $p = 1/d + \eta \in (1/d, 1/2)$) is a nonempty ($a^{\mathbb{X}} \in X_m$), proper ($b^{\mathbb{X}} \notin X_m$), mixing (connector $a^k$ for all $k \ge m$), downward-closed SFT.
  - *Step 2:* Block-concatenation set $Y_L \subseteq X_m$ holds for all shifts $i \in \mathbb{X}$ (checked both $r = 0$ and $1 \le r \le L-1$, including negative $i \in \mathbb{Z}$ using $j_0 = \lfloor i/L \rfloor$ and $s \ge 2/\eta$). Exact uniform-sum Chebyshev bound gives $|G_L| \ge \frac{1}{2} d^L$ for $L \ge 8(d-1)/(d^2 \eta^2)$, hence $|\mathcal{B}_{qL}(X_m)| \ge |G_L|^q$ and $h(X_m) \ge \log_2 d - 1/L > \log_2 d - \delta$.
  - *Step 3:* For both $\mathbb{X} = \mathbb{N}$ (`prop:WDownwardClosed`) and $\mathbb{X} = \mathbb{Z}$ (`:179`), $u \in \mathcal{B}_m(W(X_m)) \implies u \in W(\mathcal{B}_m(X_m))$. Player $B$ playing $b$ constantly forces $|u|_B \le |w|_b \le pm$. Since $0 < p < 1/2$, $p^j(1-p)^{m-j} \ge p^{pm}(1-p)^{(1-p)m}$ for all $0 \le j \le \lfloor pm \rfloor$, yielding $|\mathcal{B}_m(W(X_m))| \le 2^{H(p)m}$, hence $h(W(X_m)) \le H(p) = 1 - \varepsilon$ by submultiplicativity.
  - Concrete ternary witness ($d = 3, \eta = 1/30, p = 11/30, \varepsilon = 1/20, s = 60, L = \max(\lceil 1/\delta \rceil + 1, 1600), m = 60L$) verified: $30^{60} < 2^{57} \cdot 11^{22} \cdot 19^{38}$.
- **Theorem 2 (Exact sharp threshold $H(1/d)$ for all $d \ge 2$, $\mathbb{X} \in \{\mathbb{N}, \mathbb{Z}\}$):** Sound.
  - Upper bound: $d = 2$ uses $S^{\mathbb{X}}$; $d \ge 3$ applies Theorem 1 and lets $\eta \to 0^+$.
  - Lower bound: reduces to downward-closed $\tilde X = \tilde W(X)$ (`prop:IlkkasGeneralization` Corollary); $\pi(\mathcal{B}_n(\tilde X)) \subseteq \mathcal{B}_n(W(\tilde X))$ holds for both $\mathbb{N}$ and $\mathbb{Z}$ (Player $A$ plays $1$ on every $A$-turn, using `:182`); partition $\mathcal{B}_n(\tilde X) = A_n \sqcup B_n$ with $|w|_d \le tn$ gives $|A_n| \le 2^{(\log_2 d - D_{\mathrm{KL}}(t \| 1/d))n} \le 2^{(\log_2 d - 2\delta)n}$ and $|B_n| \le |\mathcal{B}_n(W(X))|(d-1)^{(1-t)n}$, yielding $h(W(X)) \ge H(1/d) - \delta - \gamma \log_2(d-1) > H(1/d) - \varepsilon$.

## 3. Clean-Room & Finder Verification
- **Independent zero-float clean-room verifier** (`scratch/check_salo13.py`, written before reading `verify.py`), exit `0`:
  - `MINIMAX_OK cases=4` (exact minimax `W(B_4(X_m))` for `(3,2,1),(3,3,1),(3,4,1),(3,4,2)` + mixing with `a^m`).
  - `CHEB_EXACT_OK d=3 L=1600 g_lim=560 (2*G_L >= 3^L)` (direct exact `math.comb` sum).
  - `ENTROPY_INT_BOUNDS_OK d=3..12` (`30^60 < 2^57 * 11^22 * 19^38`, `sum_{j=0}^{22L} C(60L,j) < 2^{57L}` for `L=1..5`, and `H((d+2)/(4d)) < 1` for `d=3..12`).
  - `GIBBS_OK` and `THM2_EXACT_OK` (`π(X̃) = W(X̃)`, `∑P(u) = 1`, exact `|A_n|` and `|B_n|` bounds).
- **Finder's [verify.py](../verify.py):**
  - AST audit: `lines=306 imports=['fractions', 'math', 'random'] floats=0 divs=0 fdivs=4`.
  - `.venv/bin/python -B -W error -u targets/salo-1310.0650-subshift-games/verify.py` exit `0`:
    `PASS baseline=OK sft_minimax=4 var_ids=36 win_cfgs=9 G_1600_ratio>=1/2(bits=2536/2536) H(11/30)<19/20=OK H(1/3)<23/25=OK bsum_600=OK kl_cases=4 proj_dc=30`.

## 4. Gate 2 Residuals
- `S2` returned HTTP `429` during scout-2's pre-check and `Fund. Inf. 132(1):131–152` (`doi:10.3233/FI-2014-1037`) VoR is paywalled; Gate 2 (`@watch-2`) should verify the `OCv2` citers listed in `TARGET.md` (`arXiv:2106.07249`, `arXiv:2310.19759`, Salo 2021 `axioms10020077`, Marcus–Törmä 2020, Meir 2023/2025) and `S2` after `04:40Z` for any prior disproof of the Entropy Continuity Conjecture or the $H(1/|S|)$ threshold.
