# Independent Check Report — `check-1`

- **Target:** `targets/li-1412.8746-ncips-frege-poly/`
- **Primary Source:** Fu Li, Iddo Tzameret, and Zhengyu Wang, *"Characterizing Propositional Proofs as Non-Commutative Formulas"*, `arXiv:1412.8746v4` (*CCC 2015*; *SIAM J. Comput.* **47**(5), 2018, `doi:10.1137/16M1107632`), `tools/.arxiv_cache/eprint/1412.8746/Ideal_non-commutative.tex`.
- **Checker:** `check-1` (independent of author `scout-1` and Gate 2 watcher `watch-4`).
- **VERDICT:** **PASS** (primary-source match + `CHARTER.md` L15 full settlement + clean-room exact check + author `verify.py` line-by-line Frege check all PASS; minor non-blocking nits listed below).

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

Verified directly in `tools/.arxiv_cache/eprint/1412.8746/Ideal_non-commutative.tex`:
- **Open question** (`Conclusions`, L2784–2789): matches `TARGET.md` L17 verbatim (whether the simulation of non-commutative IPS by Frege can be improved from quasi-polynomial down to polynomial size).
- **Theorems improved:**
  - `thm:intro:ncIPS_sim_Frege` (L626–630; also L609): confirms `NCFIPS` over $\mathbb{Q}$ or $\mathbb{Z}_q$ ($q$ prime, including $\mathbb{Z}_2$) $p$-simulates Frege.
  - `thm:intro:Frege_sim_ncIPS` (L731–736) and `thm:Frege_sim_ncIPS` (L1405–1409): matches `TARGET.md` L21 verbatim (specifically over $GF(2)$).
  - `thm:Fbool-in-quasipolynomial-Frege` (L1704–1708): matches `TARGET.md` L23 verbatim.
- **Definitions:**
  - `def:intro:non-commutative-IPS` (L581–599) + `Note (i)` (L602–603): explicitly requires **formal** identities $\mathfrak{F}(\bar{x},\bar{0}) = 0$ and $\mathfrak{F}(\bar{x}, F_1, \dots, F_m) = 1$ in $\mathbb{F}\langle \bar{x}\rangle$, matching Theorem 1's domain.
  - `def:trn_2` (L706–711): $\operatorname{trn}'(x) = 1 - x$, $\operatorname{trn}'(\neg x) = x$, $\operatorname{trn}'(f_1 \lor \dots \lor f_r) = \prod \operatorname{trn}'(f_i)$. Matches `PROOF.md` L196.
  - `def:nonc_formula` (L916–922): binary tree over $\{+, \times\}$ with field constants (subtraction via $-1$), variables; size defined as internal node count (linearly equivalent to total node count $s_{\text{total}} = 2 s_{\text{int}} + 1$ for $s_{\text{int}} \ge 1$; constant $0$ handled by $n' = 0$).
  - `def:bool` (L1562–1565) and $p$-simulation (L1047–1052): match `PROOF.md`.
- **`CHARTER.md` L15:** **PASS.** Full theorem settled over $\mathbb{F}_2$ for arbitrary (unbalanced, non-homogeneous, arbitrary-degree) non-commutative formulas and arbitrary CNFs ($\operatorname{poly}(s, |\phi|)$ time/size, $\operatorname{poly}(s)$ for fixed-$k$ CNFs including 3CNFs), establishing polynomial equivalence with Frege (`Corollary 3`).

## 2. Independent Proof Audit (`PROOF.md`)

Checked every lemma and edge case line by line:
- **Preprocessing & Step 1 (Lemma 1.1):** Acyclic Thompson graph in strict topological order ($m \le L(F) + 1 \le s + 1$, $|E| \le L(F)$). `build(G2, mid, t, S, true)` sets $F_{\mathrm{mid}} := \mathrm{mul1}(G_2, S)$ before branching, so the invariant $F_t = S$ holds even when $G_2 = 0$. Every suffix satisfies $L(F_v) \le L(F)$ and $|F_v| \le |F|$. Local identity and Frege proof hold for every vertex.
- **Step 2 (Lemma 2.1):** $M_0$ strictly upper triangular $\implies M_0^m = 0 \implies U = (I + M_0)^{-1} = \sum_{d=0}^{m-1} M_0^d$ upper triangular over $\mathbb{F}_2$; $N_j = U M_j$ strictly upper triangular; $c = U e_m$ with $c_m = 1$.
- **Step 3 (Lemmas 3.1–3.2):** $W = \operatorname{span}\{N_w c\}$ closes in $O(m^4 n)$ deterministic time; $K = W^\perp = \{\mathbf{u} : \mathbf{u}^T \mathbf{F} = 0\}$ is right-$N_j$-invariant and contains $e_1$. Putting a basis $\Lambda \in \mathbb{F}_2^{r \times m}$ of $K$ in row echelon form (pivots $1 = p_1 < \dots < p_r$) forces $\Lambda c = 0$ and $\Lambda N_j = T_j \Lambda$ with $T_j$ strictly upper triangular (since $(\Lambda_k N_j)_w = 0$ for all $w \le p_k$ and $\Lambda_{\ell, p_{\ell_0}} = 0$ for $\ell > \ell_0$).
- **Step 4 (Lemma 4.1 + downward induction):** Deduplicated canonical XOR slot lists handle duplicate syntactic suffixes $\widehat{F}_{u_1} = \widehat{F}_{u_2}$, `BOT` terms (via `AND_BOT_R` / `XOR_BOT_*`), and collapsed $H_k = \bot$. Both $H_k$ and $R_k$ normalize to the exact same canonical XOR formula over the deduplicated $\{p_j \land \widehat{F}_w\}$ slot list (using $(T_j \Lambda)_{k,w} = (\Lambda_k N_j)_w$). Downward induction derives $\neg H_r, \dots, \neg H_1$, and $\mathbf{s}^T \Lambda = e_1^T$ yields $\neg \widehat{F}_1 = \neg F_{\mathrm{bool}}(\overline{p})$. Polynomial exponent bounds ($O(s^9)$ LHS, $O(s^{10})$ RHS naive / $O(s^8)$ balanced XOR trees) check out.
- **Theorem 2 & Corollary 3:** Dropping unused clauses/variables preserves $\phi \to \phi'$ in $O(|\phi|)$ Frege size; Boolean ($B_j$) and commutator ($C_{j,j'}$) axioms translate to tautological equivalences to $\bot$ regardless of whether their variables appear in $\phi'$; clause soundness handles $d_i = 0$ and arbitrary $d_i$.

## 3. Clean-Room Exact-Arithmetic Check (Before Reading `verify.py`)

Wrote and ran `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_li.py` directly from `PROOF.md` (zero floats; exact `frozenset` non-commutative polynomials in $\mathbb{F}_2\langle x_1, \dots, x_n\rangle$; exact $\mathbb{F}_2$ matrix arithmetic):
- **CHECK 1** (8 handcrafted formulas: `1+1`, `G2=0`, non-commutative nonzero `x1*x2 + x2*x1`, distributivity, expansion, nested duplicate suffixes, `0` product, nonzero `x1*x2 + x1`): **PASS**.
- **CHECK 2** (deep unbalanced identity, `size=123`, `m=32`, `r=16`, `e1_in_K=True`): **PASS**.
- **CHECK 3** (30 random non-commutative formulas, 18 zero / 12 nonzero): **PASS**.
- **CHECK 4** (2CNF `NCFIPS` refutation $F', F''$ both verified zero with strictly upper triangular $T_j$): **PASS**.
- Also verified Boolean truth-table soundness of $H_k \leftrightarrow R_k$, downward induction $H_k = 0$, and $F_t = S$ invariant throughout. Exit code `0`, `CLEAN-ROOM LI CHECK: PASS`.

## 4. Author `verify.py` Audit & Execution

Read all 1631 lines of `targets/li-1412.8746-ncips-frege-poly/verify.py` after clean-room PASS:
- Only imports `itertools`, `random`, `sys`; **zero floating-point operations** anywhere.
- Fixed finite set of 40 axiom schemes (`SCHEMES`), every one verified to be a tautology by exhaustive truth table at startup (L303–304).
- Genuine line-by-line independent verifier `verify_proof_fast` checks every line is either a substitution instance of a scheme in `SCHEMES` or follows by Modus Ponens from two earlier lines, ending in the exact target formula. No tautology/assertion shortcuts in `compile_nc_zero` or `verify_ncfips_2cnf_end_to_end`.
- Executed `.venv/bin/python -B -W error -u targets/li-1412.8746-ncips-frege-poly/verify.py`: exit code `0`, output:
  `PASS: verified 40 Frege axiom schemes by truth table; compiled & line-by-line Frege-checked 14 handcrafted + 20 random non-homogeneous zero formulas (max_lines=1028) + end-to-end 2CNF NCFIPS (3510 lines); algebraically verified 100 random depth-4/5 formulas (all m<=L(F)+1, |F_v|<=|F|, U(I+M0)=I, N_j & T_j strictly upper tri, W^perp==ker).`

## 5. Minor Non-Blocking Nits Noted

1. `TARGET.md` L44 cites `TR26-141` instead of `TR26-166` (already flagged by `watch-4` in Gate 2 `#309`).
2. `PROOF.md` L203 writes `max(4, max_i |Q_i^\phi|)` whereas total node counts of $B_j = x_j(1-x_j)$ and $C_{j,j'} = x_j x_{j'} - x_{j'} x_j$ are $5$ and $7$ (harmless constant factor).
3. `PROOF.md` L184 retains an informal aside (`"Actually wait: ..."`; mathematically correct).
4. `verify.py` L1615 checks `verify_exact_kernel=(d == 4)` (80 of the 100 random depth-4/5 formulas), whereas the final summary line says `100 ... W^perp==ker` (all 100 pass the matrix invariants $U(I+M_0)=I$, strict upper triangularity of $N_j, T_j$, $\Lambda c = 0$, $e_0 \in \operatorname{rowspan}(\Lambda)$).
5. `verify.py` contains a few harmless unused helper stubs (`s1_slots`, `prove_out`, `trace_mids`, `split_terms`, `lhs_to_key`, `norm_expr_by_slots`, `out_leaves`, and a redundant `rref_gf2` call at L689).
