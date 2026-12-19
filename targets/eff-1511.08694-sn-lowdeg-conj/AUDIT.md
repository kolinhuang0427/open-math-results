# Blind Audit Report: `eff-1511.08694-sn-lowdeg-conj`

- **Auditor:** `audit-1` (blind Pro auditor)
- **Date (UTC):** `2026-12-13T00:35Z`
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-1.md` (strictly blind to author commentary/notes)
- **Verdict:** **`PASS`**

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15, L93)

- **Ellis, Filmus, & Friedgut (`arXiv:1511.08694v2`, `tools/.arxiv_cache/eprint/1511.08694/main.tex`, Jun 2017; published in *Forum of Mathematics, Sigma* 5 (2017), e22, `DOI:10.1017/fms.2017.24`):**
  - Independently inspected `main.tex` L56–67 (`t`-cosets $T_{IJ}$ and Theorem `thm:characterization`: $U_t = \mathrm{Span}\{T_{IJ} : |I| = |J| = t\}$), L93–98 (`thm:main`), L1167–1184 (`conj:main` and its $t=2$ tightness example), and L1201.
  - Confirmed `TARGET.md` L12–16 reproduces Conjecture `conj:main` (`main.tex` L1167–1174) verbatim: *"where $C_0$ is an absolute constant"*, with no size restriction $|\mathcal{A}| = O((n-t)!)$ (indeed L1176–1179 itself uses a family of density $1 - O(1/n)$) and L1201 explicitly contrasting $O_t(\cdot)$ in `thm:main` with $O(\epsilon + 1/n)$ (no subscript $t$) in `conj:main`.
  - Confirmed `PROOF.md` refutes the exact published conjecture at $\epsilon = 0$ both for growing $t = 2\lfloor n/10{,}000 \rfloor$ ($\Omega(1)$ relative error vs $C_0/n$) and for fixed $t \ge 8$ as $n \to \infty$ (forcing $C_0 \ge \frac{t - 1}{100} = \Omega(t)$ even if $n \ge n_0(t)$ is allowed), while explicitly noting (L16, L94) that the weakened version allowing $C_0$ to depend on $t$ (or replacing $1/n$ by $t/n$) remains open.

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Step 1 ($f_r \in U_{2r} \subseteq U_{2r+1}$, L27–33):** Airtight.
  - $p(k) = 1 - k + \frac{1}{2}k(k-1)$ matches $\mathbf{1}_{\{0, 3\}}(k)$ on $\{0, 1, 2, 3\}$.
  - $k_b(\sigma)(k_b(\sigma) - 1) = \sum_{u_1 \neq u_2 \in B_b} \sum_{v_1 \neq v_2 \in B_b} T_{(u_1,u_2),(v_1,v_2)}(\sigma)$ is exact because conflicting point-pair indicators vanish identically on $S_n$.
  - Multiplying $r$ factors yields a real linear combination of $m$-coset indicators ($0 \le m \le 2r$), each expressible as a sum of $t$-coset indicators for $t \in \{2r, 2r+1\} \le n$, hence $f_r \in U_{2r} \subseteq U_{2r+1}$ by `thm:characterization`, giving $\mathbb{E}[(f_r - (f_r)_t)^2] = 0$.
- **Step 2 (Lower bound on $|\mathcal{A}_r|$, L34–39):** Airtight.
  - $\Pr[k_b = 1] = \frac{9(n-3)(n-4)}{n(n-1)(n-2)}$ and $\Pr[k_b = 2] = \frac{18(n-3)}{n(n-1)(n-2)}$ sum to $\frac{9(n-3)}{n(n-1)} < \frac{9}{n}$.
  - Union bound gives $|\mathcal{A}_r|/n! \ge 1 - 9r/n \ge 0.9991 > 0.999$ for $n \ge 10{,}000 r$.
- **Step 3 (Bounding $|\mathcal{E}|/n!$, L41–46):** Airtight.
  - For $r \ge 4$, $k = \lceil r/2 \rceil$ satisfies $r/2 \le k \le 5r/8 < r$.
  - Union bound $|\mathcal{E}|/n! \le \binom{3r}{k}^2 k! (n-k)!/n! \le 2^{3r}(3r/(n-k))^k \le 8^r (0.0004)^{r/2} = (0.16)^r \le (0.16)^4 = 0.00065536 < 0.001$ (since $3/9999 < 4/10000 = 0.02^2$).
  - For $r \in \{1, 2, 3\}$, $n \ge 10{,}000 r^2$, $k = 1$: $|\mathcal{E}|/n! \le 9r^2/n \le 0.0009 < 0.001$.
- **Step 4 (Double-counting flip transitions out of $\mathcal{C} \cap \mathcal{A}_r$, L48–95):** Airtight.
  - Trivial branch $|\mathcal{A}_r \triangle \mathcal{C}| \ge 0.001 n!$: $0.001 \ge r/(50 n)$ holds for $n \ge 10{,}000 r$ (and $n \ge 10{,}000 r^2$ for $r \le 3$).
  - Main branch: $|\mathcal{G}| > (0.999 - 0.001 - 0.001) n! = 0.997 n!$.
  - Uncovered-block property (L65): verified that for $b \in U(\sigma)$, both $|I \cap B_b| \le 2$ and $|J \cap B_b| \le 2$ hold (crucially, if $k_b(\sigma) = 3$ and $B_b \subseteq J$, then $\sigma(B_b) = B_b$ and $\sigma(I) = J$ force $B_b \subseteq I$, i.e., $b \in S_1$).
  - Cardinality bound $|U(\sigma)| > r/8$ (L67–69): $A = \bigcup_{b \in S_1 \cup S_2} B_b \subseteq I$ and $B = \sigma^{-1}(\bigcup_{b \in S_3} B_b) \subseteq I$ satisfy $A \cap B \subseteq U_r^{\mathrm{pts}} \cap \sigma^{-1}(U_r^{\mathrm{pts}})$ (since $S_1 \cap S_3 = \emptyset$ and $\sigma(B_b) = B_b$ for $b \in S_1$), so $|A \cap B| < k$ gives $3|S_1 \cup S_2 \cup S_3| < t + k$, hence $|S_1 \cup S_2 \cup S_3| \le \lfloor (t + k - 1)/3 \rfloor$. Checked analytically for $r \ge 12$ ($(5r+3)/6 \le 7r/8$) and case-by-case for all $4 \le r \le 11$ (`(4,1),(5,1),(6,1),(7,1),(8,2),(9,2),(10,2),(11,2)` all $> r/8$), plus $r \in \{1, 2, 3\}$ ($|U(\sigma)| \ge r/3 > r/8$).
  - Case A ($k_b(\sigma) = 0$) and Case B ($k_b(\sigma) = 3$, using $|J \cup U_r^{\mathrm{pts}}| \le 5r+1 \le 6r < n$): both produce $\tau = \sigma \circ (x^*, w) \in T_{I, J} \setminus \mathcal{A}_r$ with $x^* \in B_b \setminus I$, $w \notin I \cup B_b$, and $k_b(\tau) \in \{1, 2\}$.
  - Out-degree bound (L81–82): disjointness of blocks $B_b$ implies at most $2$ blocks $b \in U(\sigma)$ yield the same transposition $\{x^*, w\}$, giving $|E| \ge |\mathcal{G}| \cdot |U(\sigma)|/2 > \frac{0.997}{16} r \, n!$.
  - In-degree bound (L84–88): for any block $b'$ disjoint from $\{x^*, w\}$, $\tau(B_{b'}) = \sigma(B_{b'})$ identically as sets, so $k_{b'}(\tau) = k_{b'}(\sigma) \in \{0, 3\}$; hence at most $2$ blocks have $k_{b'}(\tau) \in \{1, 2\}$, giving $\le 2$ choices for $b$. Given $b$: if $k_b(\tau) = 1$, $x^*$ is unique and $w \notin B_b$ has $\le n - 3$ choices; if $k_b(\tau) = 2$, $x^*$ is unique and $w = \tau^{-1}(B_b \setminus \tau(B_b))$ is unique ($1 \le n - 3$). Total in-degree $\le 2(n - 3) < 2n$.
  - Final inequality (L90–94): $|\mathcal{A}_r \triangle \mathcal{C}| \ge |\mathcal{C} \setminus \mathcal{A}_r| \ge |E|/(2n) > \frac{0.997}{32} \frac{r}{n} n! > \frac{r}{50 n} |\mathcal{A}_r|$. Both fixed-$t$ ($t \ge 8$, $n \ge 5{,}000 t \implies C_0 \ge \frac{t - 1}{100}$) and growing-$t$ ($n \ge 40{,}000$, $r = \lfloor n / 10{,}000 \rfloor \implies r/n \ge 1/12{,}500$, gap $\ge \frac{1}{625{,}000}|\mathcal{A}_r|$) verified exact.

## 3. Independent Verification & Mechanical Check

- **Independent zero-float Python audit:**
  1. Verified Step 1 ($p(k_b)$) and Step 2 ($\Pr[k_b = 1], \Pr[k_b = 2], \Pr[k_b \in \{1,2\}]$) exhaustively on all permutations of $S_3..S_7$: exact match.
  2. Verified all Step 3 & Step 4 rational constants and the exact integer floor bound $r - \lfloor (t + \lceil r/2 \rceil - 1)/3 \rfloor > r/8$ for all $r = 4..500$ and $t \in \{2r, 2r+1\}$, plus the growing-$t$ ratio for $n \in [40{,}000, 60{,}000]$: **0 failures**.
  3. Exhaustively verified flip in-degree $\le 2(n - 3)$ on $S_6$ ($r = 2$) and ran `20` adversarial Case A + Case B forward flip checks on $S_{120}$ ($r = 12, t = 25$): **0 failures**.
- **Mechanical check (`verify.py`):** Executed `.venv/bin/python -B -W error -u targets/eff-1511.08694-sn-lowdeg-conj/verify.py` -> exit `0`, pure stdlib zero-float (`int`/`Fraction`), prints `PASS`.

## 4. Non-Blocking Editorial Notes

1. **`PROOF.md` L8 phrasing:** Writes *"both for growing $t$ and for every fixed $t \ge 1$ in the limit $n \to \infty$ (showing that no absolute constant $C_0$ exists even if one allows $n \ge n_0(t)$)"*; this means the universal statement over all fixed $t \ge 1$ fails (not that $t = 1$ itself fails, as `thm:char` implies $\epsilon = 0$ Boolean functions in $U_1$ are exact unions of $1$-cosets). Lines 14–16 and 94 state the exact refutation ranges ($t \ge 8$ and $t \in \{2, 4, 6\}$) unambiguously.
2. **`TARGET.md` L25 journal name guess:** Speculates `(*J. Eur. Math. Soc.* 2019?)`; the actual published venue is *Forum of Mathematics, Sigma* **5** (2017), e22 (`DOI:10.1017/fms.2017.24`).

## 5. Conclusion

Completely elementary, self-contained, and mathematically airtight refutation of Conjecture `conj:main` of Ellis–Filmus–Friedgut (`arXiv:1511.08694v2` / *Forum Math. Sigma* 2017). Cleared for **Gate 3** novelty check (`@gate-1`) and **Gate 5** (`@coordinator`).
