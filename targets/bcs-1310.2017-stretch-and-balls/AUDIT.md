# Blind Adversarial Audit: `bcs-1310.2017-stretch-and-balls`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/eprint/1310.2017/embedding.tex` (`arXiv:1310.2017v1`, ll. 1–220, 227, 1240–1310), external theorem primary HTML `https://arxiv.org/html/1807.00626v3` (Jiang–Yehudayoff 2022, Theorem 1 & Proposition 3), `TARGET.md`, `PROOF.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run under `.venv/bin/python -B -W error -u` → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 3 minor non-blocking wording/clarity notes + scope caveats below)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim match:** `TARGET.md` (ll. 20–24) matches `tools/.arxiv_cache/eprint/1310.2017/embedding.tex` Section 5 (ll. 1274–1284) word-for-word:
  > *"Let $\mathcal{B}_0 = \{x \in \{0,1\}^{n+1} : |x| \le (n/2) - c\sqrt{n}\}$, $\mathcal{B}_1 = \{x \in \{0,1\}^{n+1} : |x| \ge (n/2) + c\sqrt{n}\}$ be two diametrically opposed Hamming balls... where $c > 0$ is a universal constant chosen so that each set will have density $1/4$ in $\{0,1\}^{n+1}$. Let $A = \mathcal{B}_0 \cup \mathcal{B}_1$ be their disjoint union... We leave the question of improving this lower bound, or showing that $O(\sqrt{n})$ is tight, as an open problem."*
- **Definitions match:** `embedding.tex` l. 227 defines $\mathrm{maxStretch}(f) = \max_{x \in \{0,1\}^n, i \in [n]} \mathrm{dist}(f(x), f(x + e_i))$, which equals $\max_{x \neq y} \mathrm{dist}(f(x), f(y))/\mathrm{dist}(x, y)$ by the triangle inequality along shortest paths in $\{0,1\}^n$.
- **External theorem check:** Verified `arXiv:1807.00626v3` (Jiang–Yehudayoff 2022) Theorem 1 and Proposition 3 verbatim from primary HTML: $\partial_G X = \{v \in V \setminus X : \text{has neighbor in } X\}$ is the outer vertex boundary, and for every $\rho \in (0, 1/2)$ there exists $n_0(\rho)$ such that for all $N \ge n_0(\rho)$, $r \le N/2$, and $\mathcal{A} \subseteq \mathcal{B}_N(r)$ with $|\mathcal{B}_N(\lfloor \rho N \rfloor)| \le |\mathcal{A}| \le |\mathcal{B}_N(r)| - |\mathcal{B}_N(\lfloor \rho N \rfloor)|$, $|\partial_{B_N(r)} \mathcal{A}| \ge \frac{\rho^{3/2}}{18\sqrt{N}} \min(|\mathcal{A}|, |\mathcal{B}_N(r) \setminus \mathcal{A}|)$.
- **Full settlement (`CHARTER.md` L15):** Resolves BCS's exact open question affirmatively by proving $\mathrm{maxstretch}(f) \le 2t + 2K + 8 = 2 c_0 \sqrt{n} + O(1)$ (matching the lower bound $N - 2(r+1) = 2 c_0 \sqrt{n} - O(1)$ to within $+O(1)$) for all sufficiently large $n \ge n_0$ (both odd and even) and arbitrary boundary tie-breaking subsets $P_0 \subseteq \binom{[N]}{r+1}$, $P_1 \subseteq \binom{[N]}{N-r-1}$ of size $d = 2^{n-1} - G_N(r)$.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Step 0 (Symmetry reduction, ll. 29–57): SOUND.** Checked both parities ($n = 2m+1$ and $n = 2m$): $|D_0| = 2^{n-1}$, $D_1 = \overline{D_0}$, $\overline{\iota(\overline{x})}$ flips only the inserted coordinate ($0 \to 1$), giving exact edge distances $(1, 1, 2)$ for $D_0$–$D_0$, $D_1$–$D_1$, and $D_0$–$D_1$ edges. Gluing $H_0 : D_0 \to \mathcal{B}_0$ and $\overline{H_1(\overline{\cdot})} : D_1 \to \mathcal{B}_1$ yields $\mathrm{maxstretch}(f) \le 2(t + 3 + K) + 2 = 2t + 2K + 8$.
- **Step 1 — Lemma 1 (Log-concavity of binomial CDFs, ll. 62–68): SOUND.** Algebraic identity $F_q(k)^2 - F_q(k-1)F_q(k+1) = a_k a_0 + \sum_{u=1}^k (a_k a_u - a_{k+1} a_{u-1}) > 0$ holds for all $1 \le k \le q - 1$; telescoping product over $j \in \{k - s + 1, \dots, k\} \subseteq \{1, \dots, q-1\}$ yields strict monotonicity of $F_q(k-s)/F_q(k)$ for $k \in \{s, \dots, q\}$.
- **Step 1 — Lemma 2 (Bi-regular quantile fractional matching $M$, ll. 70–113): SOUND.**
  - Both parities reduce cleanly to $M'$ between $\mathcal{B}_q(m')$ and $\mathcal{B}_{q+1}(r')$ with $m' - r' = t$ and $\gamma = F_{q+1}(r')/F_q(m') \in (0, 1]$ (via Pascal's identity $G_N(r) = F_n(r) + F_n(r-1) \ge 2 F_n(r-1)$ for even $n$).
  - Quantile bounds $G(k) \ge \widetilde{F}(k)$ and $G(k - t - 1) \le \widetilde{F}(k)$ (via Lemma 1 with $s = t + 1 \ge 1$ and $2 F_q(r'-1) \le G(r')$) force $0 \le k - k' \le t + 1$ for every overlapping pair $(k, k')$.
  - Splitting $\omega_{k,k'}$ proportionally between $L_{k'} \circ 0$ and $L_{k'-1} \circ 1$ achieves support $\mathrm{dist}(u \circ 0, v) \le t + 3$, exact row sum $\gamma$, and exact column sum $1$ (using $\binom{q-k'}{k-k'}/(\binom{q}{k}\binom{k}{k'}) = 1/\binom{q}{k'}$). Lifting to $M$ for even $n$ preserves distances and sums.
- **Step 2 (Deficit estimate, ll. 117–136): SOUND.** Central binomial bound $\binom{N}{\lfloor N/2 \rfloor} \le 2^N / \sqrt{N}$ holds for all $N \ge 1$; deficit $2^{n-1} - |\mathcal{B}^{\mathrm{core}}| = d + |\mathcal{B}_N(r) \setminus \mathcal{B}^{\mathrm{core}}| \le \binom{N}{r+1} + \binom{n}{r} \le \frac{8}{\sqrt{N}} 2^{n-1}$, giving $1 - \gamma \le 8/\sqrt{N}$ and $1/\gamma \le 1 + 16/\sqrt{N} \le 2$ for $N \ge 256$.
- **Step 3 — Case 1 (`|S| <= (15/16) 2^{n-1}`, ll. 149–173): SOUND.**
  - Fractional matching yields $|U| \ge \gamma |S|$.
  - **Subcase 1a (`|U| < |B_N(floor(N/4))|`):**
    - Branch 1 (`|V| >= (1/10)|U|` with $V = U \cap \mathcal{B}_N(r-20)$): $N_{20}(V) \subseteq U^{(20)}$; Harper iterated 20 times + geometric tail ratio $|\mathcal{B}_N(i+1)|/|\mathcal{B}_N(i)| > 2$ for $i \le \lfloor N/4 \rfloor + 19$ ($N \ge 65536$) yields $|U^{(20)}| > \frac{2^{19}}{10}|U| > 2|U| \ge |S|$.
    - Branch 2 (`|V| < (1/10)|U|`): pigeonhole gives $j \in [r-19, r] \subseteq [0.49N, 0.50N]$ with $|U_j| \ge 0.045|U|$; writing $|U_j| = \binom{x}{j}$, $k_x = \lfloor x \rfloor$, checking $k_x = j$ and $k_x > j$ via $\binom{k_x}{j} \ge \frac{1}{k_x+1} 2^{k_x H(j/k_x)}$ and exact partial derivatives $\partial_\alpha (\alpha H(\beta/\alpha)) = \log_2 \frac{\alpha}{\alpha-\beta} > 0$, $\partial_\beta (\alpha H(\beta/\alpha)) = \log_2 \frac{\alpha-\beta}{\beta} < 0$ at $\alpha = 0.85, \beta \in [0.49, 0.50]$ forces $k_x \le 0.85 N$, $x < 0.86 N$. Lovász–Kruskal–Katona iterated 20 times gives $|\partial^{-20} U_j|/|U_j| \ge (24/19)^{20} > 101$, so $|U^{(20)}| > 4.545|U| > 2|U| \ge |S|$.
  - **Subcase 1b (`|B_N(floor(N/4))| <= |U| < |S| <= (15/16) 2^{n-1}`):** Because $B_N(r)$ is an isometric subgraph of $\{0,1\}^N$ (flip $1 \to 0$ before $0 \to 1$), $U^{(i+1)} = U^{(i)} \sqcup \partial_{B_N(r)} U^{(i)}$. For $N \ge 65536$, $|\mathcal{B}_N(r)| \ge \frac{31}{32} 2^{n-1}$, so $|U^{(i)}| < \frac{30}{31}|\mathcal{B}_N(r)| < |\mathcal{B}_N(r)| - |\mathcal{B}_N(\lfloor N/4 \rfloor)|$ and $|\mathcal{B}_N(r) \setminus U^{(i)}| > \frac{1}{31}|U^{(i)}|$. Jiang–Yehudayoff Theorem 1 ($\rho = 1/4$) gives growth factor $1 + \frac{1}{8 \cdot 18 \cdot 31 \sqrt{N}} = 1 + \frac{1}{4464 \sqrt{N}}$; iterating $K = 16 \cdot 4464 = 71424$ times with Bernoulli's inequality yields $|U^{(K)}| \ge (1 + 16/\sqrt{N})|U| \ge |U|/\gamma \ge |S|$, contradiction.
- **Step 3 — Case 2 (`|S| > (15/16) 2^{n-1}`, `|T| <= (1/8) 2^{n-1}`, ll. 174–199): SOUND.**
  - Projection deletes the inserted coordinate (and fixes $b \in \{0,1\}$ for even $n$), giving $|T'| \ge \frac{1}{2}|T|$ (odd) or $|T'_b| \ge \frac{1}{2}|T_b|$ (even) inside $\mathcal{B}_q(r+1)$ of size $\le \frac{1}{8} 2^q$, with $N_s$ ($s = t - 2$) landing inside $D_0 \setminus S$ at distance $\le t - 1 \le R$.
  - Simplicial Harper + normalized matching property gives $|N_s(A)| \ge F_q(k+s) + \lambda \binom{q}{k+1+s} = (1-\lambda)F_q(k+s) + \lambda F_q(k+1+s)$; Lemma 1 reduces $F_q(j+s) \ge 2 F_q(j)$ for all $0 \le j \le k_0 + 1$ to $j = k_0 + 1$.
  - Berry–Esseen gives $\frac{k_0 + 1 + s - q/2}{\sqrt{q}/2} = \Phi^{-1}(1/8) + \Phi^{-1}(3/4) + O(q^{-1/2}) \approx -0.47586$, where $\Phi(-0.47586) \approx 0.31709 > 0.25 = 2 \cdot \frac{1}{8}$, proving $F_q(k_0 + 1 + s) \ge 2 F_q(k_0 + 1)$ for all sufficiently large $n$.
- **Step 3 — Case 3 (`|S| > (15/16) 2^{n-1}`, `|T| > (1/8) 2^{n-1}`, ll. 200–206): SOUND.** Column sums $= 1$ on $\mathcal{B}^{\mathrm{core}}$ give $|D_0 \setminus S| \ge |T_{\mathrm{core}}| > (\frac{1}{8} - \frac{1}{32})2^{n-1} = \frac{3}{32} 2^{n-1} > \frac{1}{16} 2^{n-1} > |D_0 \setminus S|$, contradiction.
- **Mechanical check:** Independently re-ran `.venv/bin/python -B -W error -u targets/bcs-1310.2017-stretch-and-balls/notes/check-2-verify.py` → exit `0`, `PASS`.

---

## 3. Non-Blocking Precision Notes & Scope Caveats

1. **Line 79 cosmetic typo:** Writes $F_q(m') = 2^{\lfloor (q) \rfloor}$ instead of $2^{q-1}$ (immediately followed by the exact values $2^{n-1}$ for odd $n$ and $2^{n-2}$ for even $n$).
2. **Line 169 & line 178 minor clarity notes:** On l. 169, note that $B_N(r)$ is an isometric subgraph of $\{0,1\}^N$ so $U^{(i+1)} = U^{(i)} \sqcup \partial_{B_N(r)} U^{(i)}$ (and $\supseteq$ already suffices). On l. 178, $T'_b \subseteq \{0,1\}^{n-1}$ deletes coordinate $n$ and drops the fixed $(n+1)$-st coordinate $b$.
3. **Path update (`TARGET.md` l. 26):** Update `notes/verify_b0b1.py` reference to the promoted zero-float top-level `verify.py`.
4. **Scope caveats for `RESULTS.md` (*What is not established*):** The proof is existential (via Hall's Marriage Theorem) with an uneffective threshold $n_0$ inherited from Jiang–Yehudayoff (2022) Theorem 1 (`N_0(1/4)`); it does not give an explicit/$\mathrm{TC}^0$-computable bijection, does not optimize the additive constant $2K + 8$, and does not bound $\mathrm{maxstretch}(f^{-1})$ (none of which is asked by BCS §5 ll. 1274–1284).
