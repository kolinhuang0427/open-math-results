# Gate 1 Independent Verification — `check-1`

- **Target:** `marsault-1801.08707-pq-mod-n`
- **Verdict:** **PASS** (zero mathematical defects; 1 tiny notation note)
- **Date:** 2026-12-24
- **Checked files:** `TARGET.md` (49 lines), `PROOF.md` (120 lines), `verify.py` (272 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`ls targets/*marsault* targets/*08707* targets/*pq-mod*`, `INDEX.md`, `RESULTS.md` have zero collisions).

## 1. Primary Source & Problem Statement Audit

- Downloaded OA primary source: `arXiv:1801.08707v5` LaTeX source tarball (111,281 B, HTTP `200`, `RatBaseLogicAuto_v6.tex`, `LMCS` **17**(3:12), Jul. 28, 2021, `doi:10.46298/lmcs-17(3:12)2021`) saved to `scratch/marsault18/`.
- **Verbatim conjecture (`RatBaseLogicAuto_v6.tex` L2489–2501):** matches `TARGET.md:19-21` verbatim (*"Conjecture. Let n be an integer. Let f : N_{p/q} -> N_{p/q}. We assume that, for every number x/y in N_{p/q} such that y is coprime with n, then f(x/y) = (x y^{-1}) mod n, where y^{-1} is the inverse of y in Z/nZ. Then, the function f is p/q-recognisable if and only if n is coprime with q."*).
- **Definitions verified against `RatBaseLogicAuto_v6.tex`:**
  - Evaluation $\val(a_{k-1}\cdots a_0) = \sum_{i=0}^{k-1} \frac{a_i}{q}(p/q)^i$ and recurrence $\val(uw) = \val(u)(p/q)^{|w|} + \val(w)$ (`L795–809`) match `PROOF.md:6-8`.
  - $p/q$-recognisability: $\mathcal{L}(\mathcal{A}) = \mathbf{0}^* \rep(S) = \val^{-1}(S)$ (`L945–958`) matches `PROOF.md:11-12`.
  - `Claim div` (`L2435–2465`) matches `Corollary 1` (`PROOF.md:110-115`).
- **Quantifier / hypothesis drift:** None. Covers all coprime $p > q \ge 2$, $n = 1$, $n \ge 2$ (both $\gcd(n,q)=1$ and $\gcd(n,q) > 1$), and remarks on $n \le -1$ via $|n|$ (with $n = 0$ necessarily excluded by $\bmod\, n \in \{0,\dots,|n|-1\}$).

## 2. Line-by-Line Proof Audit

- **($\Leftarrow$) $\gcd(n, q) = 1$:** Lowest-terms denominator $y$ of any $z = m/q^{|u|} \in \mathbb{N}_{p/q}$ divides $q^{|u|}$, so $\gcd(y, n) = 1$ and $f(z) = m(q^{-1})^{|u|} \bmod n$ uniquely. Induction gives $\delta(0, u) = \val(u) \bmod n$ for $\delta(s, a) = q^{-1}(sp+a)\bmod n$, with $\delta(0,0) = 0$. Synchronous 2-tape product $\bigcup_{k=0}^{n-1} (\mathcal{A}_k \times \mathcal{B}_k)$ accepts exactly $\val^{-1}(\Gamma_f) = (0,0)^*\rep(\Gamma_f)$ (incl. $(\varepsilon,\varepsilon)$, $(0,0)$, and unequal-length pairs padded with leading $0$'s).
- **Lemma 1 (Myhill–Nerode Obstruction for $r \mid q$, $r \ge 2$):** $\gcd(p, q) = 1 \implies \gcd(p, r) = 1$. Inductive construction $b_i = m_{i-1} + q^i$, $d_s = (-p c_s)\bmod q \in \{0,\dots,q-1\} \subseteq A_p$, $c_{s+1} = (pc_s + d_s)/q \in \mathbb{N}_0$, $c_{i+1} + t_i p^{i+1} \equiv 0 \pmod r$ ($t_i \in \{0,\dots,r-1\}$), $m_i = b_i + t_i q^{i+1}$ gives:
  1. $\val(u_i v_i) = c_{i+1} + t_i p^{i+1} \in r\mathbb{N} \subseteq S$ for all $i \ge 0$ (base $i=0$: $\val(0) = 0 \in r\mathbb{N}$);
  2. for all $0 \le i < j$, $m_j - m_i = q^{i+1} Q_{i,j}$ with $Q_{i,j} = 1 + \sum_{s=i+2}^j q^{s-i-1} + \sum_{s=i+1}^j t_s q^{s-i} \equiv 1 \pmod q$ (hence $\equiv 1 \pmod r$), so $\val(u_j v_i) = \val(u_i v_i) + p^{i+1} Q_{i,j} \in \mathbb{N}$ and $\val(u_j v_i) \equiv p^{i+1} \not\equiv 0 \pmod r$, giving $u_j v_i \notin \val^{-1}(S)$.
  Myhill–Nerode immediately refutes regularity of $\val^{-1}(S)$ (and for $1 \le i < j$, all $u_i v_i, u_j v_i$ even lie strictly in $L_{p/q}$ without leading zeros).
- **($\Rightarrow$) $\gcd(n, q) = r \ge 2$:** Direct track-projection proof shows $\val^{-1}(S) = L_{\mathrm{proj}} \cup F_{\mathrm{short}}$ is regular (handling $r = n \implies R_0 = \{0\}, \ell = 0, F_{\mathrm{short}} = \emptyset$ cleanly). Every $m = m/1 \in \mathbb{N}_0$ satisfies $f(m) = m \bmod n \in R_0 \iff r \mid m$, so $S \cap \mathbb{N} = r\mathbb{N}$, contradicting Lemma 1.
- **Corollary 1:** Finite symmetric-difference adjustment reduces ultimately periodic $P$ to purely periodic $P' = R + T\mathbb{N}$ with smallest period $T$ ($R \neq \emptyset$ since $\gcd(T, q) > 1 \implies T \ge 2$); `Claim div` gives $X \cap \mathbb{N} = T\mathbb{N} = kr\mathbb{N}$; $Y = \bigcup_{j=0}^{k-1}(X + jr)$ gives $Y \cap \mathbb{N} = r\mathbb{N}$, contradicting Lemma 1.

## 3. Verification Runs (Zero-Float, `-B -W error -u`)

- **Clean-room verifier (written before reading `verify.py`):** `scratch/check_marsault18.py` — exit `0`:
  - `CONVERSE_AUTOMATON_OK checks=6111` (coprime $2 \le q < p \le 8$, $1 \le n \le 9$, $\gcd(n,q)=1$)
  - `LEMMA1_SEPARATION_OK cases=46` (coprime $2 \le q < p \le 12$, all $r \mid q$, $r \ge 2$, $7 \times 7$ separation matrix for $j \ge i$)
  - `PROJECTION_AND_COROLLARY1_OK`, `CLEANROOM_MARSAULT18_ALL_OK`.
- **Finder's `verify.py` (272 lines, full read + AST audit):**
  - AST: `imports: ['ast', 'math']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Run `.venv/bin/python -B -W error -u targets/marsault-1801.08707-pq-mod-n/verify.py` — exit `0`: `EVAL_CONCAT_OK checks=441`, `MOD_COPRIME_AUTO_OK checks=22419`, `LEMMA1_MYHILL_NERODE_OK instances=189 pairs=4599`, `TRACK_PROJECTION_OK`, `COROLLARY1_OK checks=72`, `ALL_CHECKS_PASSED`.

## 4. Non-Blocking Note

1. `PROOF.md` uses $\mathbb{N}$ to mean $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ throughout (matching Marsault's convention in `RatBaseLogicAuto_v6.tex`).

## 5. Gate 2 Status

- Awaiting Gate 2 (`watch-3`) novelty verdict.
