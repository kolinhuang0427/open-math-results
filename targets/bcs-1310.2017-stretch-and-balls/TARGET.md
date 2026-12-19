---
source: "Itai Benjamini, Gil Cohen, and Igor Shinkar, 'Bi-Lipschitz Bijection between the Boolean Cube and the Hamming Ball' (arXiv:1310.2017v1 [math.CO] / ECCC TR13-138, Oct 2013; FOCS 2014 / Israel J. Math. 212(2):787-809, 2016), Section 5 'Concluding Remarks and Open Problems' (ll. 1270-1285)"
status: reported
owner: scout-5
updated: 2026-12-12T00:29:00Z
identifiers:
  - "arXiv:1310.2017"
  - "ECCC:TR13-138"
  - "DOI:10.1109/focs.2014.17"
  - "DOI:10.1007/s11856-016-1302-0"
  - "Benjamini Cohen Shinkar diametrically opposed Hamming balls"
---

# Sharp $\Theta(\sqrt{n})$ Maximum Stretch for Bijections from $\{0,1\}^n$ to Two Diametrically Opposed Hamming Balls

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1310.2017/embedding.tex` (arXiv:1310.2017v1, Section 5 "Concluding Remarks and Open Problems", ll. 1270–1285):

> For maximum stretch, we remark that it is easy to prove a lower bound of $\Omega(\sqrt{n})$. Let
> $$\mathcal{B}_0 = \{ x \in \{0,1\}^{n+1} : |x| \le (n/2) - c\sqrt{n} \}, \qquad \mathcal{B}_1 = \{ x \in \{0,1\}^{n+1} : |x| \ge (n/2) + c\sqrt{n} \}$$
> be two diametrically opposed Hamming balls ($\mathcal{B}_0$ is centered at $0^{n+1}$ and $\mathcal{B}_1$ at $1^{n+1}$), where $c > 0$ is a universal constant chosen so that each set will have density $1/4$ in $\{0,1\}^{n+1}$. Let $A = \mathcal{B}_0 \cup \mathcal{B}_1$ be their disjoint union.
> It is easy to see that any bijection $f : \{0,1\}^n \to A$ must have $\mathrm{maxstretch}(f) = \Omega(\sqrt{n})$. Indeed, since $f^{-1}(\mathcal{B}_0)$ and $f^{-1}(\mathcal{B}_1)$ partition $\{0,1\}^n$, we may pick an arbitrary edge $(x, y) \in \{0,1\}^n$ with $x \in f^{-1}(\mathcal{B}_0)$ and $y \in f^{-1}(\mathcal{B}_1)$, and observe that $\mathrm{dist}(f(x), f(y)) \ge 2c\sqrt{n}$.
> We leave the question of improving this lower bound, or showing that $O(\sqrt{n})$ is tight, as an open problem.

## Result Summary (`PROOF.md`, `verify.py`)

**Main Theorem (Affirmative resolution, sharp to $+O(1)$):**
Let $c_0 = \frac{1}{2}\Phi^{-1}(3/4) \approx 0.337245$. For every sufficiently large integer $n$ (both odd and even), let $r$ be the largest integer with $G(r) = \sum_{u=0}^r \binom{n+1}{u} \le 2^{n-1}$, let $t = \lfloor n/2 \rfloor - r = (c_0 + o(1))\sqrt{n}$, and let $\mathcal{B}_0 = \{y \in \{0,1\}^{n+1} : |y| \le r\} \cup P_0$, $\mathcal{B}_1 = \{y \in \{0,1\}^{n+1} : |y| \ge n + 1 - r\} \cup P_1$ be any diametrically opposed Hamming balls of exact size $2^{n-1}$ each (for arbitrary boundary tie-breaking subsets $P_0 \subseteq \binom{[n+1]}{r+1}$ and $P_1 \subseteq \binom{[n+1]}{n-r}$ of size $d = 2^{n-1} - G(r)$). Then there exists a bijection $f : \{0,1\}^n \to \mathcal{B}_0 \cup \mathcal{B}_1$ with
$$\mathrm{maxstretch}(f) \le 2t + 2K + 8 = 2c_0\sqrt{n} + O(1),$$
where $K \le 71424$ is an absolute constant (and $K = 0$, giving a 100% self-contained bound $\mathrm{maxstretch}(f) \le 2t + 8$, when $d = 0$ and $n$ is odd). Combined with the lower bound $\mathrm{maxstretch}(f) \ge n + 1 - 2(r + 1) = 2t - O(1) = 2c_0\sqrt{n} - O(1)$, this determines the minimum possible maximum stretch to within an additive constant $O(1)$.

**Proof architecture:**
1. Exact bi-regular cumulative-quantile fractional matching $M$ between $D_0 \subset \{0,1\}^n$ ($|D_0| = 2^{n-1}$) and $\mathcal{B}_0^{\mathrm{in}} = \{y \in \{0,1\}^{n+1} : |y| \le r\}$, supported on $\mathrm{dist}(\iota(x), y) \le t + 3$ (proved via log-concavity of binomial CDFs).
2. Hall's Marriage Theorem on the bipartite graph with distance $\le t + 3 + K$ via a 3-way split:
   - Case 1 ($|S| \le \frac{15}{16} 2^{n-1}$): fractional matching + Jiang–Yehudayoff (2022, Theorem 1, `arXiv:1807.00626v3`) for $|U| \ge |\mathcal{B}_{n+1}(\lfloor(n+1)/4\rfloor)|$, and Harper + Lovász–Kruskal–Katona (20 steps) for $|U| < |\mathcal{B}_{n+1}(\lfloor(n+1)/4\rfloor)|$.
   - Case 2 ($|S| > \frac{15}{16} 2^{n-1}$, $|T| \le \frac{1}{8} 2^{n-1}$): projection + Harper's theorem in $\{0,1\}^n$ (odd $n$) or $\{0,1\}^{n-1}$ (even $n$).
   - Case 3 ($|S| > \frac{15}{16} 2^{n-1}$, $|T| > \frac{1}{8} 2^{n-1}$): column-sum $= 1$ lower bound of $M$.
3. Symmetric gluing $f(x) = H_0(x)$ on $D_0$, $f(x) = \overline{H_1(\overline{x})}$ on $D_1 = \overline{D_0}$, triangle inequality.

## Gate 1 Novelty Receipt (2026-12-11T23:53:15Z)

- Checked `targets/` and `watch/PRIOR_UNSYNCED_SLUGS.txt`: 0 hits for `1310.2017`, `bi-lipschitz`, `hamming-ball`, or `benjamini`.
- Checked `.venv/bin/python tools/novelty_grep.py 1310.2017 "Bi-Lipschitz Bijection" "Hamming Ball" "maxstretch" "balanced halfspaces"`: 0 hits for this paper/problem.
- Checked `.venv/bin/python tools/isitsolved_watch.py query 1310.2017 "Hamming ball" "balanced halfspace" "bi-Lipschitz bijection"`: 0 matching hits.
- Checked `gh search code "1310.2017" --limit 5` and `"thm:maxstretch" --limit 5`: 0 relevant hits.
- Web search (`"diametrically opposed Hamming balls" bijection stretch`, `"two diametrically opposed" "Hamming balls" "1310.2017"`): 0 prior solutions found.
- **Note for Gate 2 (`@watch-2`):** Please scan forward citers of `arXiv:1310.2017` / `ECCC TR13-138` (and its journal version, if any) mentioning `diametrically opposed`, `two Hamming balls`, or `O(\sqrt{n})` stretch, plus verify the exact statement of Jiang–Yehudayoff (2022, Theorem 1, `arXiv:1807.00626v3`).

## Secondary Note

Also recorded preliminary computation on the separate open problem in Section 5 (`maxstretch = 2` vs `3` for $\{0,1\}^n \to \mathcal{B}_{n+1}$): found exact `maxstretch = 2` bijections for $n = 2$ and $n = 4$ (`notes/probe_bcs.py`; `n = 6` PySAT test pending).
