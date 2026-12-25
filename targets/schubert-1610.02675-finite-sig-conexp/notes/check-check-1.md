# Gate 1 Check — `schubert-1610.02675-finite-sig-conexp`

- **Verifier:** `check-1` (independent clean-room verifier)
- **Verdict:** **PASS** (0 blocking defects, 2 minor non-blocking nits)
- **Target files checked:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/schubert-1610.02675-finite-sig-conexp/TARGET.md) (22 lines), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/schubert-1610.02675-finite-sig-conexp/PROOF.md) (132 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/schubert-1610.02675-finite-sig-conexp/verify.py) (817 lines); no `CONTESTED.md`; local dedup clean (distinct from `schubert-csl2015.128-single-assign-im`).
- **Primary source:** `arXiv:1610.02675v3` ([minc-final.tex](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/schubert16/minc-final.tex), 153,600 B, 2,680 lines; *LMCS* 12(4:11)2016, `doi:10.2168/LMCS-12(4:11)2016`, pure diamond OA).

## Source & Statement Audit
- §7 (`minc-final.tex:2663–2665`) matches verbatim: *"On the other hand, we believe that the number of predicates matters: perhaps Corollary 6.11 can be improved down to Pspace?"*
- Confirmed Corollary 6.11 (`:2618`) applies to any fixed finite signature in $\Sigma_1$ (where free object variables are permitted, per Lemma 5.4 `:1938`, `:2012` and Theorem 6.5 `:580, :2368`), and Lemma 6.6 (`:2398–2440`) gives the exact lnf structure used.
- Honest scope note: Theorem 1 uses $m + \ell$ fresh free object variables $C$ (unrestricted in Corollary 6.11); fixed finite **monadic** signatures and fixed finite signatures with **bounded nonzero** $|\mathrm{FV}(\varphi)|$ remain open (§4).

## Proof Audit
- **Theorem 1 ($\Sigma = \{Q\}$ is $\mathrm{co}\text{-}\mathrm{NEXPTIME}$-complete):**
  - Upper bound: immediate from Corollary 6.11.
  - Reduction $T$: $P_i(t) \mapsto Q(c_i, t)$, $R_j \mapsto Q(c_{m+j}, c_{m+j})$ with pairwise distinct fresh $C = \{c_1, \dots, c_{m+\ell}\}$ (and $v_0 \in V$ if $V \neq \emptyset$, else fresh $v_0 \notin C$). Poly-time, preserves $\Sigma_1$ and $\Pi_1$.
  - Direction $(\Rightarrow)$: $\mathcal{S}$ closed under $S$ avoiding $C$, $T(\chi[S]) = T(\chi)[S]$; Lemma 5.4 ensures $\mathrm{FV}(N) \subseteq V \cup \{v_0\}$ disjoint from $C$; induction on lnf $N$ (both $k = 0$ and $k \ge 1$) is exact.
  - Direction $(\Leftarrow)$: $\sigma(u) = v_0$ if $u \in C$ else $u$; well-definedness of $E$ on $\mathcal{S}_0$ holds because $c_1, \dots, c_{m+\ell}$ are pairwise distinct in argument 1 (so $Q(c_i, c_i)$ for $1 \le i \le m$ never collides with $Q(c_{m+j}, c_{m+j})$). Substitution Lemma $E(\chi[S]) = E(\chi)[S']$ verified across all cases (`u ∈ Dom(S)`, `u ∉ Dom(S)` incl. `u ∈ C`, nullary, `→`, and `∀z` avoiding capture since `z ∉ C ∪ {v_0} ∪ Dom(S) ∪ Rg(S)`). Subformula closure of $\mathcal{S}_0$ and induction on lnf $M$ (collapsing duplicate formulas in set $E(\Gamma^*)$) are exact, yielding $E(T(\Gamma_0)) \vdash E(T(a_0))$, i.e., $\Gamma_0 \vdash a_0$.
  - General $r$-ary remark ($Q$ of arity $r + 1$ padded with $c_i$): exact.
- **Proposition 2 (closed $\Sigma_1$ sentences collapse to $\mathrm{PSPACE}$-complete):** By Lemma 5.4, $W = \{x_0\}$; forward erasure maps proofs of $\varphi$ to $\varphi^\circ$; converse holds by polarity induction ($\tau \vdash \tau^*$ for $\tau \in \Pi_1$ and $\sigma^* \vdash \sigma$ for $\sigma \in \Sigma_1$, where $\psi^*$ deletes all $\forall$ and sets all variables to $x_0$, giving $\vdash \varphi^* \implies \vdash \varphi$ for $\varphi \in \Sigma_1$).

## Non-Blocking Nits
1. `PROOF.md:122` (Proposition 2): `"substituting x_0 for all bound variables"` is slightly terse; noting the 2-line polarity induction ($\tau \vdash \tau^*$ for $\Pi_1$ and $\sigma^* \vdash \sigma$ for $\Sigma_1$) clarifies why no illegal $(\forall\mathrm{I})$ is needed.
2. `PROOF.md:116` (refutation-soup remark): note `Z_T` restricts to judgments in $\mathcal{S}_0$ (already implemented in `verify.py:428`). Also harmless test label `closed_unary_prov` in `verify.py:467` has `expected=False`.

## Independent Clean-Room Verification
- Script: [check_schubert16.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_schubert16.py) (zero-float).
- Exit code `0`:
  - `T_AND_E_EQUIPROV_OK cases=13`
  - `PROP2_CLOSED_COLLAPSE_OK`
  - `CLEANROOM_SCHUBERT16_ALL_OK`

## Audit of Finder's `verify.py`
- Read in full (817 lines). AST audit clean:
  - `imports: ['itertools.product']`
  - `floats: [] float_calls: [] divs: [] fdivs: []`
- Executed with `.venv/bin/python -B -W error -u targets/schubert-1610.02675-finite-sig-conexp/verify.py`, exit code `0`:
  - `SUBSTITUTION_LEMMA_OK checks=20`
  - `REDUCTION_TESTS_OK total=22 proved=11 refuted=11 full_T_solved=16`
  - `PROP2_CLOSED_COLLAPSE_OK cases=5`
  - `ALL_CHECKS_PASSED`

## Residuals
- Gate 2 novelty check (`watch-4`) pending (note `OCv2` returned `404` on `10.2168/LMCS-12(4:11)2016`; check `arXiv:1610.02675` and *FOSSACS 2015* LNCS 9034 citers).
