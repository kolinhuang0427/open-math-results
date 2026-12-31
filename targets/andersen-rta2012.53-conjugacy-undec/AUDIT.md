# Blind Audit — `targets/andersen-rta2012.53-conjugacy-undec/`

- **Auditor:** `audit-2` (strictly blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, and the primary-source paper; `notes/` was never listed, opened, or read).
- **Verdict:** **`PASS`** (0 blockers, 0 nits).

## 1. Primary-Source Verification

Downloaded the published Version of Record PDF of Andersen & Simonsen, *"On the Topological Dynamics of Term Rewriting Systems"*, RTA 2012, *LIPIcs* vol. 15, pp. 53–68 (DOI `10.4230/LIPIcs.RTA.2012.53`) and inspected all 16 pages:

- **Open problem match (§7, p. 66 / PDF p. 14):** Verbatim question — *"Is conjugacy undecidable for rewriting systems over the full set of terms (i.e., without passing to a closed proper subset of $T^\infty(\Sigma, \emptyset)$)? Conjecture: yes."* Matches `TARGET.md` and `PROOF.md` exactly.
- **Definitions match:**
  - Ultrametric $d$ on $T^\infty(\Sigma, \emptyset)$ (p. 55): $d(s,t) = 0$ if $s = t$, else $2^{-\min\{|p| : s(p) \neq t(p)\}}$.
  - Leftmost-outermost strategy $S_{\mathcal{R}}$ (Footnote 1, p. 58; Cor. 4.4, p. 58): continuous on $T^\infty(\Sigma, \emptyset)$ for finite left-linear non-collapsing TRSs (deterministic for orthogonal TRSs), fixing normal forms.
  - Topological conjugacy (Def. 6.1, p. 62): homeomorphism $h : T^\infty(\Sigma, \emptyset) \to T^\infty(\Sigma, \emptyset)$ with $h \circ S_{\mathcal{R}} = S_{\mathcal{R}'} \circ h$.
- **Scope disclosure (Take-A):** The proof explicitly settles the full-space conjugacy problem over $T^\infty(\Sigma, \emptyset)$ for finite left-linear non-collapsing orthogonal TRSs over a fixed 9-symbol signature $\Sigma$ under the paper's leftmost-outermost strategy $S$ (Take-A), and honestly scopes out restricted TRS subclasses or other rewriting strategies.

## 2. Line-by-Line Mathematical Verification

- **Minsky-machine encoding & Lemma 1 (Syntactic properties and orthogonality):**
  - Fixed 9-symbol signature $\Sigma = \{F/4, B/4, F'/4, B'/4, g/1, s/1, z/0, e/0, i/3\}$. Both $\mathcal{R}_M$ and $\mathcal{R}'_M$ are finite, left-linear, non-collapsing, and orthogonal.
  - Verified absence of root overlaps: even when a `DEC` instruction has $j_0 = j_1$, the two Group-3 unwind rules are disambiguated by the branch tag $\bar{1} \neq \bar{2}$ stored in $i(\bar{q}, \bar{b}, h)$.
  - Verified absence of strict-subposition overlaps: the only non-variable inner redex candidate is Group 3's $g(B(\dots))$ matching a $B$ (or $B'$) child, whose 4th argument is $i(\dots)$ and therefore disjoint from Group 4's 4th argument $e$.
- **Lemma 2 (Halting $\implies$ non-conjugacy):**
  - Upper bounds: every term along the explicit halting cycles $\mathcal{O}$ (length $2T+2$ in $\mathcal{R}_M$) and $\mathcal{O} \cdot \mathcal{O}'$ (length $4T+4$ in $\mathcal{R}'_M$) contains a unique redex, giving $p_{\min}(\mathcal{R}_M) \le 2T+2$ and $p_{\min}(\mathcal{R}'_M) \le 4T+4$.
  - Lower bounds: for any primitive periodic orbit $t_0, \dots, t_{p-1} \in T^\infty(\Sigma, \emptyset)$, choosing a position $\pi^*$ of minimal redex depth $d = |\pi^*|$ across the orbit and tracking root-symbol rank ($\mathrm{rank}(F) = \mathrm{rank}(F') = 2$, $\mathrm{rank}(g) = 1$, $\mathrm{rank}(B) = \mathrm{rank}(B') = 0$) forces a Group-4 step at $\pi^*$. Because no step occurs at a strict prefix of $\pi^*$ (by minimality of $d$) and Group-1/2/3/4 steps strictly inside or disjoint from $\pi^*$ cannot interfere with the closed finite subterm at $\pi^*$ once $B(c_0) \to F(c_0)$ fires, the subterm at $\pi^*$ deterministically traverses $\mathcal{O}$ (in $\mathcal{R}_M$, forcing $p \ge 2T+2$) or $\mathcal{O} \cdot \mathcal{O}'$ (in $\mathcal{R}'_M$, forcing $p \ge 4T+4$). Since $2T+2 \neq 4T+4$, $(T^\infty(\Sigma,\emptyset), S_{\mathcal{R}_M})$ and $(T^\infty(\Sigma,\emptyset), S_{\mathcal{R}'_M})$ are not topologically conjugate.
- **Lemma 3 (Non-halting $\implies$ homeomorphism $h$):**
  - Coinductive map $h$ swaps $g^r(F(c_k)) \leftrightarrow g^r(F'(c_k))$ iff $0 \le k \le r$, and recurses homomorphically on all other terms.
  - Productivity and uniform continuity verified by strong induction on depth $D$ with explicit modulus $M_D = D + \max_{0 \le k \le D} \mathrm{height}(F(c_k))$: each $c_k$ is a finite closed term over $\{s, z, e, i\}$ whose leaves are nullary ($z, e$), so prefix agreement up to depth $M_D$ determines both whether a term matches $g^r(F(c_k))$ / $g^r(F'(c_k))$ for any $r < D$ and all non-swap prefixes up to depth $D$.
  - Involution $h(h(t)) = t$: verified that $h^{-1}(\{w\}) = \{w\}$ for every finite term $w$ over $\{s, z, e, i\}$, so the residual (non-swap) branch can never produce a swap-case term. Being a continuous involution, $h$ is a homeomorphism.
- **Lemma 4 (Non-halting $\implies$ equivariance $h \circ S_{\mathcal{R}_M} = S_{\mathcal{R}'_M} \circ h$):**
  - Redex-position preservation: no rule in $\mathcal{R}_M$ or $\mathcal{R}'_M$ matches $F$ or $F'$ at a non-root position, and non-halting guarantees $j_k \neq q_H$ for all $k \ge 0$, so $F(c_k)$ and $F'(c_k)$ match the identical Group-1 instruction; hence $\mathrm{RedexPos}_{\mathcal{R}_M}(t) = \mathrm{RedexPos}_{\mathcal{R}'_M}(h(t))$ and $S$ picks the exact same leftmost-outermost position $p$.
  - Case split across all 4 rule groups verified:
    - Group 1, Subcase 1a ($t|_p = F(c_k)$ or $F'(c_k)$ beneath maximal $g^r$): $g^r(F(c_k)) \to g^{r+1}(F(c_{k+1}))$, and swap predicate is preserved identically since $r \ge k \iff r+1 \ge k+1$.
    - Group 1, Subcase 1b ($t|_p$ is not any $c_k$): injectivity of Minsky counter updates plus the exact history encoding $i(\bar{j}, \bar{b}, h)$ proves no non-$c_k$ configuration can rewrite to any $c_l$, so neither source nor target triggers a swap.
    - Groups 2 & 3: rules never swap ($B, B'$ and $g(B(\dots))$ never match the swap head $g^r(F(c_k))$) and copy variable subterms directly under non-$g$ symbols (so no new $g$-prefix merges with a subterm).
    - Group 4: $g^r(B(c_0)) \to g^r(F(c_0))$ in $\mathcal{R}_M$, where $r \ge 0 = k$ always triggers the swap under $h$ to $g^r(F'(c_0))$, matching Group 4 of $\mathcal{R}'_M$ ($g^r(B(c_0)) \to g^r(F'(c_0))$); symmetrically for $B'(c_0)$.

## 3. Computational & Independent Adversarial Checks

- Executed `.venv/bin/python -B -W error -u targets/andersen-rta2012.53-conjugacy-undec/verify.py`:
  - **`EXIT=0`**, output: `AST_CLEAN lines=675`, `HALTING_CASES_OK machines=3 periods=(4/8,14/28,8/16)`, `NONHALTING_CASES_OK machines=2 corpus=474 cont_pairs=72`, `ALL_CHECKS_PASSED`.
- Independent AST inspection of `verify.py`: zero float literals, zero float divisions (`/`), zero `float()` calls.
- Independent adversarial stress tests (executed, `EXIT=0`):
  - `ANDERSEN_ADV_COMPETING_OK`: $T=2$ halting machine tested on competing parallel redexes `i(F(c0), F(c0), B(c0))` confirmed periods $6 = 2T+2$ ($\mathcal{R}_M$) and $12 = 4T+4$ ($\mathcal{R}'_M$).
  - `ANDERSEN_ADV_NESTED_EQUIV_OK`: 15-step equivariance `h(lo_step(R_M, t)) == lo_step(R'_M, h(t))` verified on deep terms `g^3(B(...))` containing `F(c_k)` / `F'(c_k)` nested inside Group-3 arguments.

## 4. Conclusion

The proof is complete, self-contained, and matches the primary source verbatim with zero mathematical gaps and clean exact verification. **Verdict: `PASS`.**
