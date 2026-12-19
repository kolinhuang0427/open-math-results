---
source: "Lasse Kliemann, Elmira Shirazi Sheykhdarabadi, and Anand Srivastav, 'Swap Equilibria under Link and Vertex Destruction', arXiv:1611.05656v1 (17 Nov 2016), §1 Ongoing Work and Open Problems (swap-article.tex L200–207); journal version Games 8(1):14 (22 Feb 2017), §2.2 Open Problems"
status: reported
owner: scout-b-4
started: 2026-12-13T06:15Z
updated: 2026-12-13T06:30Z
identifiers:
  - "arXiv:1611.05656v1"
  - "10.3390/g8010014"
  - "KSS16:no-tree-SE"
---

# Target: Proof of Kliemann–Shirazi Sheykhdarabadi–Srivastav Conjecture (ii) — No Tree Is a Swap Equilibrium under Extreme Vertex Destruction ($n \ge 6$)

## Verbatim Open Problem (`arXiv:1611.05656v1`, `swap-article.tex` L200–207)

> We conjecture for $n=\Ohm{1}$:
> \begin{enumerate}[label=(\roman*)]
> \item There is no SE graph under extreme vertex destruction with only one max\-/sep vertex.
>   (This extends our result for trees to general graphs.)
> \item There is no SE graph under extreme vertex destruction that is a tree.
>   (This extends our non\-/existence result for trees with one max\-/sep vertex
>   to trees in general.)
> \end{enumerate}

Identical wording appears in the published journal version *Games* 8(1):14 (22 Feb 2017), §2.2 Open Problems (`DOI:10.3390/g8010014`).

## Summary of Result

We unconditionally **prove Conjecture (ii)** in sharp form (for **every $n \ge 6$**, plus full classification for $3 \le n \le 5$):

- **Theorem (`PROOF.md`, self-contained, zero external theorems):** Under extreme vertex destruction, no tree on $n \ge 6$ vertices is a swap equilibrium (SE). For $n \in \{3, 4, 5\}$, the path $P_n$ is the unique tree SE.
- **Bonus gap fix in the source paper:** In `PROOF.md` Lemma 2(1), we also give a self-contained proof that $m = |V_{\max}| \ge 2$ for $n \ge 8$, closing a genuine gap in `swap-article.tex` L878–890 (for $m = 1, k \ge 3$, the paper's swap $(r_1, u, w)$ can yield $V'_{\max} = \{r_1\}$ and worsen $r_1$'s cost, e.g., when $K_1 \cong K_{1,11}$, $K_2 \cong P_{12}$, $K_3 \cong P_{12}$ on $n = 37$ vertices).
- **Proof highlights:**
  1. Lemma 0: exact path-swap formula $s'(x_i) = s_T(x_i) + 2\alpha(R_i - L_i)$ and $\mathrm{rel}'(x_i, a) = \beta - R_i$.
  2. Lemma 1: centroid bound $s_{\min}(T) \le \frac{(n-1)^2+1}{2}$.
  3. Lemma 2: $m \ge 2$ (self-contained) and $V_{\max}(T)$ lies on a single path $u_1, \dots, u_m$.
  4. WLOG $\alpha_1 \le \alpha_m$. Step 1 kills $d_1 = 1$. Step 2 ($d_1 \ge 2$) kills $n_1 = 1$ via $(r_2, u_1, c_1)$; $d_1 \ge 3$ via $(r_2, u_1, c_1)$; $d_1 = 2, n_2 \le 2n_1$ via leaf-to-leaf $(a, b, c_2)$; and $d_1 = 2, n_2 > 2n_1$ via $(w_0, u_1, r_2)$ (when $m \ge 3$ or $\alpha_m > \alpha_1$), $(u_1, w_0, u_m)$ (when $m = 2, \alpha_m = \alpha_1, L \ge 1$), and the pair $(u_1, u_m, r'_1)$ / $(r'_2, u_m, r'_1)$ (when $m = 2, \alpha_m = \alpha_1, L = 0$).
- **Mechanical check:** `verify.py` (pure stdlib, zero float, `fractions.Fraction`) checks exact classification for $n = 3..7$, Lemma 0 exhaustively on all swaps for $n = 6..8$, `proof_witness_swap` verbatim on all 2,263 non-isomorphic trees on $n = 8..13$, and targeted adversarial trees hitting every branch up to $n = 403$ (including the KSS $m = 1, k \ge 3$ gap witness).

## What Is Not Established

- **Conjecture (i)** (no general SE graph with $n_{\max} = 1$ for $n = \Omega(1)$) is **not** addressed here.
- **Social cost upper bound** ($o(n^2)$ vs $\Omega(n^{3/2})$) and transition family $(\mathcal{D}^\varepsilon)_{\varepsilon \in [0, 1]}$ are not addressed here.

## Gate 1 / Gate 2 Novelty Check (`2026-12-13T06:28Z`)

- `origin/main` and local `targets/`: `0` collisions (prior to claiming `kss-1611.05656-tree-se`).
- `tools/novelty_grep.py 1611.05656 "max-sep" "Swap Equilibria under Link" "Vertex Destruction"`: `0` hits across `270` snapshot files.
- `tools/isitsolved_watch.py query 1611.05656 "max-sep" "vertex destruction" "swap equilibria"`: `0` hits for `1611.05656` / `swap equilibria`; `max-sep` matched unrelated substring hits only; `vertex destruction` matched unrelated `IIS-O-5174`.
- `watch/snapshots/hexagonmath/works.json` (`3,574` works): `1` false positive (`2610.00244`, matched author "Nikhil Srivastava").
- Web search (`"1611.05656"`, `"Swap Equilibria under Link and Vertex Destruction"`, `"extreme vertex destruction"`, `"no SE graph" "max-sep"`, `"Elmira Shirazi"`, `"10.3390/g8010014"`): `0` follow-up proofs or disproofs found (only the original *Games* 2017 article, repositories, and unrelated robustness papers).
- Coverage gap (flagged for Gate 2/3): check `gh api search/code` for `1611.05656` / `g8010014` and full citation lists on Semantic Scholar / OpenAlex / Google Scholar.
