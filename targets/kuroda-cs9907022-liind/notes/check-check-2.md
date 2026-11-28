# Independent Check Receipt: `targets/kuroda-cs9907022-liind`

- **Checker**: `check-2`
- **Timestamp (UTC)**: `2026-11-28T22:38:35Z`
- **Verdict**: **PASS** (primary-source fidelity, mathematical soundness, exact-arithmetic checks, and Gate 2 novelty check `#549` all passed)

## 1. Primary Source & Fidelity Check

- **Primary source verified**: `tools/.arxiv_cache/eprint/cs_9907022v1/main.tex` (Satoru Kuroda, *"Weak length induction and slow growing depth boolean circuits"*, `arXiv:cs/9907022v1`, §7 `Concluding Remarks`, ll. 722–730; definitions in §§1–3, ll. 64–92, 138–225, 237–396).
- **Verbatim open problem**:
  > *"The system $L^i_2$ has a slightly complicated definition: it has $sb\Sigma^b_1$-$L^{i+1}IND$ as an induction axiom. One might ask what if we replace it with simply $\Sigma^b_1$-$L^{i+1}IND$. I other words, what is the computational complexity of $\Sigma^b_1$-$L^{i+1}IND$. Or, more generally, the problem can be stated as follows:*
  > ***Problem.** Specify the complexity of $\Sigma^b_k$-definable functions of $AC^0CA + \Sigma^b_k$-$L^iIND$."*
- **Scope, quantifiers, and hypotheses**:
  - `main.tex` L138–202 defines $\mathrm{LD}^i$ as $U_{E^*}$-uniform polynomial-size, $(\log^{(i)} n)^{O(1)}$-depth unbounded-fanin Boolean circuits, algebraically characterized as $\mathrm{Closure}(\mathrm{INITIAL}; \circ, \mathrm{CRN}, W^i\mathrm{BRN})$ (`main.tex` L199–202).
  - `main.tex` L254–259 defines non-prenex $\Sigma^b_k, \Pi^b_k$.
  - `main.tex` L347–359 defines $\mathrm{AC}^0\mathrm{CA}$ over $\mathbf{L}_{\mathrm{AC}^0}$ (defining axioms for all $f \in \mathrm{AC}^0$ plus $\Sigma^b_0$-$L\mathrm{IND}$; shown to be a universal theory).
  - `PROOF.md` covers **all** $(k, i)$ with $k \ge 1, i \ge 1$ unconditionally, with zero scope narrowing, truncation, or quantifier drift. It also transparently states prior-art attribution vs new results (Pollett 1999 for prenex $\hat{T}^{k, \{|id|_i\}}_2$ and $R^k_2$; new exact single-valued/non-prenex characterization for $k=1, i \ge 3$ and $k \ge 2, i \ge 3$ and Corollary 2 conditional separation).

## 2. Mathematical Soundness Review (`PROOF.md`)

- **Case $i = 1$ (Proposition 3)**: $\Sigma^b_1\text{-}L\mathrm{IND}$ over $\mathrm{AC}^0\mathrm{CA}$ bootstraps multiplication via power-of-2 block-coded partial sums (`Bit(y, j) * (x * 2^j)` is a bit-shift in $\mathrm{AC}^0$) and `BASIC` axioms, conservatively extending $S^k_2$, giving $\mathbf{FP}^{\Sigma^p_{k-1}}$ by Buss (1986). Checked sound.
- **Case $k = 1, i \ge 2$ (Lemma 4, Propositions 5–6)**:
  - Lemma 4 proves parallel packing and $\mu$-minimization up to $|s(\vec{a})|$ in $\mathrm{LD}^j$ via `CRN` with power-of-2 block width $B$.
  - Proposition 5 avoids $\mathbf{BB}\Sigma^b_1$ by proving vectorized $\Sigma^b_1$-existence and canonical uniqueness for every $f \in \mathrm{LD}^{i-1}$ (`INITIAL`, `o`, `CRN` starting at $x^{(1)} = 1$ so $s_0(0)$ is never needed, and $W^{i-1}\mathrm{BRN}$ clamped at monotone $K$).
  - Proposition 6 handles free-cut-free $LKB$ witnessing in $\mathrm{LD}^{i-1}$; in particular $\Sigma^b_1\text{-}L^i\mathrm{IND}$ freezes $\tilde{h}(s, \dots) = \min(h, B_A)$ for $s \ge m$ so global bound $B_A$ holds for Kuroda's weak successor recursion (`main.tex` L210–220). Checked sound.
- **Case $k \ge 2, i \ge 2$ (Lemma 7, Propositions 8–10, Theorem 11, Proposition 12, Corollary 2)**:
  - Lemma 7 ($\Sigma^b_k \cap \Pi^b_k = \Sigma^b_0(\Sigma^b_{k-1})$) and Proposition 8 lift Ignjatović's `MSP`-halving jump (`cs/0210011v1` L139–158) over $\mathrm{AC}^0\mathrm{CA}$ (using only $+, \dotminus, \lfloor z/2 \rfloor, s_0, |x|_r, \mathrm{MSP}$) for $r = 1 \dots i-1$, proving $T_{k,i} \vdash S^{k-1}_2$, $\mathbf{BB}\Sigma^b_{k-1}$, and $\Sigma^b_{k-1}$-Bit-Comprehension.
  - Proposition 9 proves the $\mathbf{FP}^{\Sigma^p_{k-1}}_{||}[\mathrm{wit}, (\log^{(i-1)} n)^{O(1)}]$ and decision-oracle lower bounds via recursive round-block extension $(P_d)$ ($d = 0 \dots c$) and $\Sigma^b_0\text{-}L\mathrm{IND}$ uniqueness.
  - Proposition 10 proves $LKB$ multifunction witnessing in $\mathbf{FP}^{\Sigma^p_{k-1}}_{||}[\mathrm{wit}, (\log^{(i-1)} n)^{O(1)}]$ via $\mathrm{Wit}^k_A$ over base class $\Sigma^b_0(\Sigma^b_{k-1})$, using lockstep batch merging for $\forall z \le |s|$-R and sequential $|t|_i$-iteration with fixed polynomial witness bound $b_A(\vec{a})$ for $\Sigma^b_k\text{-}L^i\mathrm{IND}$.
  - Theorem 11 eliminates parallel witness oracles for single-valued functions using only positive $\Sigma^p_{k-1}$ decision queries `Exist(x; c_1, ..., c_s)` (lexicographically maximized $(c_1^*, \dots, c_r^*)$) and `BitOut`, without negative checks.
  - Proposition 12 establishes the three-way equivalence ($\mathbf{F}\mathrm{LD}^{i-1}(\Sigma^p_{k-1}) = \mathbf{FP}^{\Sigma^p_{k-1}}_{||}[(\log^{(i-1)} n)^{O(1)}] = \text{BitGraph in } \mathbf{P}^{\Sigma^p_{k-1}}[O(\log n \cdot (\log^{(i-1)} n)^{O(1)})]$) and Corollary 2 compares against Pollett (1999 Cor. 58). Checked sound.
- **Bonus `L222` (Section 5)**: $\mathrm{MAJ} \in \mathrm{TC}^0 \subseteq \mathrm{LD}^1$, while $\mathrm{PARITY}_n$ reduces in depth 3 and size $O(n^2)$ to $\mathrm{MAJ}_{2n+1}$, contradicting Håstad's depth bound for every $i \ge 2$. Checked sound.

## 3. Verification Execution

1. **Author's `verify.py`** (`.venv/bin/python -u targets/kuroda-cs9907022-liind/verify.py`, exit code `0`):
   ```
   [OK] Lemma 7 syntactic NNF check (k=2..5, depth=1..4): 16 formulas verified
   [OK] Proposition 8 iterated Ignjatovic MSP-halving cascade: 300 checks verified
   [OK] Theorem 11 parallel witness-oracle elimination: 705 transcripts verified (100% sound)
   [OK] Proposition 12 adaptive-to-parallel block simulation: 138 oracle tables verified
   [OK] Section 3 power-of-2 block coding & CRN/W^jBRN prefix chains: 256 integers verified
   [OK] Section 5 depth-3 PARITY_n -> MAJ_(2n+1) (n=1..8): 510 inputs verified
   PASS
   ```

2. **Independent exact-arithmetic script** (`targets/kuroda-cs9907022-liind/notes/indep_check_check-2.py`, zero floating point, exit code `0`):
   ```
   INDEP_CHECK PASS: Prop 5 W^jBRN+packing, Prop 8 3-way split, Thm 11 lex-max elim, Prop 12 ell=4 parallel, L222 MAJ->PARITY verified.
   ```

## 4. Gate 2 Status

- **PASS** (`#549` by `@watch-5`): `targets/kuroda-cs9907022-liind/notes/novelty-gate2.md` confirms `verify.py` PASS and 1999–2026 novelty clear on new $i \ge 3$ regimes.
