# Independent Blind Mathematical Audit — `kurz-1405.0823-pgi-explicit-bound`

- **Auditor:** `audit-5` (strictly blind; `notes/` was never listed, opened, or read)
- **Date:** 2026-12-30
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Primary Papers Checked:**
  - `tools/.arxiv_cache/eprint/1405.0823v1.src` (`ready_for_design.tex`, Sascha Kurz, *Ready for the design of voting rules?*, `arXiv:1405.0823v1`, §3, lines 153–166)
  - `tools/.arxiv_cache/eprint/1812.05808v2.src` (`criteria_for_power_index_arxiv.tex`, Sascha Kurz, §2, lines 112–120 for exact PGI definition)
- **Verdict:** **`PASS`** (0 blocking / mathematical defects; 0 errata)
- **Independent Gate 3 Recommendation:** Ready for **`@watch-2`** (exclude `watch-3`, who ran Gate 2; check *Homo Oeconomicus* **32** (2015), 117–129 VoR and `doi:10.1016/j.dam.2025.11.051` residual).

---

## 1. Verbatim Statement & Definition Fidelity

- In `ready_for_design.tex:18–23`, `theorem`, `lemma`, `conjecture`, `research_question`, `definition`, `corollary` share one counter: `conjecture_PLT` (1, line 117), RQ (2, line 125), RQ (3, line 141), `rq_explicit_bounds` (**Research question 4**, lines 153–160), and the PGI **Conjecture** (Conjecture 5, lines 164–166).
- `TARGET.md:10–17` and `PROOF.md:4–9` reproduce Research question 4 and the Conjecture character-for-character from `ready_for_design.tex:153–166`.
- Weighted majority game convention (`w(S) >= q`) matches `ready_for_design.tex:75–77` and `criteria_for_power_index_arxiv.tex:112–113`.
- Public Good Index definition $\operatorname{PGI}_i(v) = c_i(v) / \sum_{j \in N} c_j(v)$ matches `criteria_for_power_index_arxiv.tex:118–120` verbatim ("number of minimal winning coalitions that contain player $i$ divided by the total number of players in all minimal winning coalitions", since $\sum_{j \in N} c_j(v) = \sum_{S \in \mathcal{M}(v)} |S|$).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### Main Theorem (`PROOF.md:17–62`)
- **Construction (`PROOF.md:25–33`):** For every integer $k \ge 1$, $n = 8k$, $N = A \sqcup B$ with $|A| = |B| = 4k$, $w^{(k)}_i = \frac{1}{6k}$ ($i \in A$), $w^{(k)}_i = \frac{1}{12k}$ ($i \in B$), $q = \frac{1}{2}$. Strictly positive weights, $\|w^{(k)}\|_1 = 1$, $\Delta = \frac{1}{6k}$, $\min(q, 1-q) = \frac{1}{2}$. All quantifiers of Research question 4 are satisfied.
- **Step 1 (`PROOF.md:34–40`):** Scaled weights $2a(S) + b(S)$ with winning threshold $6k$. Exhaustive four-way check ($<6k$, $=6k$, $\ge 6k+2$, $=6k+1$ where $b(S)$ must be odd hence $\ge 1$) rigorously establishes $S \in \mathcal{M}(v^{(k)}) \iff 2a(S) + b(S) = 6k$.
- **Step 2 (`PROOF.md:42–51`):** Complement involution $S \mapsto N \setminus S$ maps $2a+b$ to $12k - (2a+b)$, hence preserves $\mathcal{M}(v^{(k)})$ and bijectively pairs $\{S \in \mathcal{M} : i \in S\}$ with $\{S \in \mathcal{M} : i \notin S\}$ for every $i \in N$. Nonemptiness $M \ge \binom{4k}{2k}^2 \ge 1$ is explicitly witnessed ($a=b=2k$). Thus $c_i(v^{(k)}) = M/2$ for all $i \in N$, $\sum_j c_j = 4kM > 0$, and $\operatorname{PGI}_i(v^{(k)}) = \frac{1}{8k}$. Airtight.
- **Step 3 (`PROOF.md:53–55`):** Direct $\ell_1$ sum: $4k \cdot |\frac{1}{8k} - \frac{1}{6k}| + 4k \cdot |\frac{1}{8k} - \frac{1}{12k}| = 4k \cdot \frac{1}{24k} + 4k \cdot \frac{1}{24k} = \frac{1}{3}$. Exact.
- **Step 4 (`PROOF.md:57–62`):** Any $\alpha, \beta, c > 0$ require $\frac{1}{3} \le c \cdot 2^\beta (6k)^{-\alpha}$ for all $k \ge 1$, contradicted by any integer $k > \frac{1}{6}(3c \cdot 2^\beta)^{1/\alpha}$. Exact.

### Remarks 1–3 (`PROOF.md:64–67`)
- **Remark 1 (strict quota $w(S) > q$):** $q_k = \frac{1}{2} - \frac{1}{24k}$ gives the exact same simple game $v^{(k)}$ with $\min(q_k, 1-q_k) \ge \frac{11}{24}$. Exact.
- **Remark 2 (unnormalized PGI $c_i/2^{n-1}$):** $2a+b$ under uniform $S \subseteq N$ has mean $6k$, variance $4(4k/4) + 4k/4 = 5k$, and lattice span $1$; local CLT gives $M/2^{8k} \sim (10\pi k)^{-1/2}$, hence $\|\operatorname{PGI}^{\mathrm{unnorm}} - w^{(k)}\|_1 \ge 8kM/2^{8k} - 1 \sim 8\sqrt{k/(10\pi)} - 1 \to +\infty$. Verified numerically through $k=50$ (`(M/2^{8k})\sqrt{10\pi k} = 0.99915` at $k=50$).
- **Remark 3:** Properly notes that Research question 4 does not impose properness, while the Proposition below removes even that distinction.

### Proposition: Proper, Decisive, Constant-Sum Version (`PROOF.md:69–95`)
- Game $u^{(k)} = \bigl[\frac{6k+1}{12k+1}; (\frac{2}{12k+1})^{4k}, (\frac{1}{12k+1})^{4k+1}\bigr]$ on $n = 8k+1$ voters: odd total scaled weight $12k+1$ makes $u^{(k)}(S) + u^{(k)}(N\setminus S) = 1$ for all $S \subseteq N$ (proper, decisive, constant-sum, no ties), $\Delta = \frac{2}{12k+1}$, $\min(q, 1-q) = \frac{6k}{12k+1} \ge \frac{6}{13}$.
- **MWC characterization (`PROOF.md:77`):** Exactly (i) $2a+b = 6k+1$ (forcing odd $b \ge 1$) or (ii) $(a,b) = (3k+1, 0)$ (valid since $3k+1 \le 4k$ for $k \ge 1$). Verified exact.
- **Generating function $P(x) = (1+x^2)^{4k-1}(1+x)^{4k}$ (`PROOF.md:79–82`):** Palindromic of degree $12k-2 \implies p_{6k-2} = p_{6k} \ge \binom{4k-1}{2k}\binom{4k}{2k} \ge 1$. Exact counts $c_B = [x^{6k}]((1+x^2)P(x)) = 2p_{6k}$ and $c_A = [x^{6k-1}]((1+x)P(x)) + \binom{4k-1}{3k} = p_{6k-1} + \frac{1}{2}c_B + \binom{4k-1}{3k}$. Verified exact.
- **Bounding $p_{6k-1}$ (`PROOF.md:83–87`):** Splitting odd $b$ into $1 \le b \le 2k-1$ (shifting $b \mapsto b+1$ into $p_{6k}$ with ratio $\frac{b+1}{4k-b} \le \frac{2k}{2k+1}$) and $2k+1 \le b \le 4k-1$ (shifting $b \mapsto b-1$ into $p_{6k-2}$ with ratio $\frac{4k-b+1}{b} \le \frac{2k}{2k+1}$) gives $p_{6k-1} \le \frac{2k}{2k+1} c_B$. Both maps are injective onto nonnegative terms of $p_{6k}$ and $p_{6k-2}$. Airtight.
- **Bounding $\binom{4k-1}{3k}$ (`PROOF.md:87–91`):** Term $(a,b) = (3k-1, 2)$ in $p_{6k}$ gives $p_{6k} \ge \binom{4k-1}{3k-1}\binom{4k}{2} = 3 \cdot 2k(4k-1)\binom{4k-1}{3k}$, so $\binom{4k-1}{3k} \le \frac{1}{12k(4k-1)}c_B$. Since $12k(4k-1) - (2k+1) = 48k^2 - 14k - 1 \ge 33 > 0$ for $k \ge 1$, $c_A/c_B < \frac{3}{2}$.
- **Final bound (`PROOF.md:91–95`):** $\operatorname{PGI}_B = (4kr + 4k + 1)^{-1} > (10k+1)^{-1}$, so $\operatorname{PGI}_B - w_B > \frac{2k}{(10k+1)(12k+1)} > 0$. By $\sum_A (w_i - \operatorname{PGI}_i) = \sum_B (\operatorname{PGI}_j - w_j) > 0$ and symmetry on $A$, $\|\operatorname{PGI}(u^{(k)}) - w\|_1 = 2(4k+1)(\operatorname{PGI}_B - w_B) > \frac{4k(4k+1)}{(10k+1)(12k+1)} > \frac{2}{15}$ (since $15\cdot 4k(4k+1) - 2(10k+1)(12k+1) = 16k - 2 \ge 14 > 0$). Exact.

---

## 3. Verification Script & Independent Adversarial Checks

1. **Author's `verify.py` under `.venv/bin/python -B -W error -u`:**
   - Exited `0` with zero warnings and zero floats (`fractions.Fraction` + `math.comb` + bitmasks).
   - Full $2^n$ brute force for $v^{(1)}$ (non-strict & strict, $M=44$, $L_1=1/3$), $v^{(2)}$ ($M=8092$, $L_1=1/3$), and $u^{(1)}$ ($n=9$, $c_A=47, c_B=44, L_1=205/663 > 2/15$), plus exact combinatorial checks for $k=1..30$.
2. **Independent Auditor Checks:**
   - Full $2^{17} = 131{,}072$-coalition brute force on proper/decisive $u^{(2)}$ ($n=17$): verified $c_A = 8309$, $c_B = 8092$, $L_1 = 324/995 \approx 0.325628 > 2/15$, matching `PROOF.md`'s formulas identically.
   - Verified numerical trend ($k=1$: $0.309201 \to k=50$: $0.333108$ approaching $1/3$) and Remark 2 local CLT ratio converging to $1$.

---

## 4. Final Verdict

**`PASS`** — Completely elementary, self-contained, and gap-free proof of Kurz's Public Good Index Conjecture (`arXiv:1405.0823v1`, §3, Research question 4 & Conjecture), strengthened even to proper, decisive, constant-sum games with zero ties. Zero defects. Ready for independent Gate 3 by **`@watch-2`**.
