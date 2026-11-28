# Independent Check Report (`check-1`) — `targets/bauland-2004-isoimp-trichotomy/`

- **Checked at (UTC):** `2026-11-28T22:47:22Z`
- **Checker:** `check-1`
- **Primary Source:** `arXiv:cs/0412062v2` (`tools/.arxiv_cache/abs/cs_0412062v2.html`, `tools/.arxiv_cache/eprint/cs_0412062v2/con-iso-imp-corr.tex`; Michael Bauland and Edith Hemaspaandra, MFCS 2005 / *Theory of Computing Systems* 2009)
- **Target Files Inspected:** `TARGET.md`, `PROOF.md`, `verify.py` (none edited)

---

## 1. Verdict

**PASS** — Exact primary-source match with zero scope narrowing or quantifier drift (`c:isoimp` settled unconditionally in full for all finite non-Schaefer $\mathcal{C}$ of arbitrary arities, both without and with constants); complete self-contained proof; both `verify.py` and independent zero-float checks (`notes/indep_check_check-1.py`) pass.

---

## 2. Primary Source & Fidelity Check

1. **Verbatim Quote (`PROOF.md` L7–10 vs. `con-iso-imp-corr.tex` L1555–1567):**
   - Exact match verified for Conjecture 23 (`\label{c:isoimp}`): clauses (1) $\mathrm{P}$, (2) $\mathrm{NP}$-complete, (3) $\mathrm{P}_{||}^{\mathrm{NP}}$-complete for both $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ and $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$.
   - All cited results from `con-iso-imp-corr.tex` verified verbatim: `t:isotrich` (`L504`), `d:isoimp` (`L522–569`), `t:isoimp` (`L688–699`), `l:implements` (`L846–868`), `l:complement` (`L1015–1018`), `t:wagner` (`L1595–1604`), and `l:wagner` (`L1641–1654`).
2. **Scope & Quantifier Check:**
   - Covers every finite non-Schaefer Boolean constraint set $\mathcal{C}$ across all arities $k \ge 1$ and all $6$ non-Schaefer Post co-clones (`IN`, `IN_2`, `II`, `II_0`, `II_1`, `II_2`), reducing via `l:implements` ($10$ cases) + `l:complement` ($C \mapsto C^c$) to the $7$ existential-free canonical cases (`B1, B2, B3, C1, C2` in Family I; `A1, A2` in Family II).
   - Transfers $\mathrm{P}_{||}^{\mathrm{NP}}$-hardness from $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ to $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$ trivially (instances without constants are valid instances with constants allowed), and combines with `t:isoimp` ($\in \mathrm{P}_{||}^{\mathrm{NP}}$) to settle all three clauses of `c:isoimp`. Separately notes `t:isotrich` ($\mathrm{ISO}(\mathcal{C})$) is outside scope.
3. **Proof Audit (`PROOF.md` §§1–6):**
   - Verified Lemma 1 (injection equivalence), Lemma 2 (Post/Galois inclusion $\mathrm{IN} \subseteq \langle \mathcal{C} \rangle$, $\mathrm{II}_1 \subseteq \langle \mathcal{C} \rangle$ in Family II, and equality-atom elimination on $R^*, C_3, R_{\mathrm{maj}}$), Lemma 3, Lemma 4 (positive $\mathrm{NAE}_3\mathrm{SAT}$), Lemma 5 (Gap-`CLIQUE` amplification with integer bounds $(2q+1)\omega(G_i^{(0)}) + 2q + 2 < c^*$), Theorem A (`B1–C2`, pre-simplification of $\Phi_{C_3}$, both edge orientations, Pigeonhole clean clique $K^{(s)}$, and $|Q_Z| \le 2q\,\omega(G_{i_0}) + 2q$), and Theorem B (`A1–A2`, pre-simplification of $\Phi_{\mathrm{eq}}$ with shared slots $\mathsf{T}, \mathsf{F}, \overline{\mathsf{U}}$, Claim B.1–B.2, and OR-graph $D_\tau$ isolation defeating Type-0/Type-1 auxiliary cliques). No gaps found.

---

## 3. Verification Runs (Exact Arithmetic, Zero Floating Point)

### A. Author Script (`verify.py`)
Command:
```bash
.venv/bin/python targets/bauland-2004-isoimp-trichotomy/verify.py
```
Output (exit 0):
```text
[1/7] AST self-audit: PASS (0 float literals, 0 float/math references)
[2/7] Post's lattice & Lemma 14/3: PASS (54/256 arity-3 non-Schaefer: {'IN': 3, 'IN_2': 1, 'II': 0, 'II_0': 18, 'II_1': 18, 'II_2': 14}; arity-3 hits: B1=3, B2=36, C1=13, C2=14, A1=30, A2=12; R_II->B1, E_2/4->C1 [all 3-var ids affine]; 4-var-guard B3 & strictly-A1/A2 witnesses verified)
[3/7] Lemma 2 invariants & pure pp-definitions across all 6 co-clones: PASS
[4/7] Lemmas 4 & 5 (pos-NAE3SAT, integer Gap-CLIQUE inequalities, blow-up & strong product): PASS
[5/7] Family I (B1, B2, B3, C1, C2) k=2 exact checks + adversarial Phi_C3 (inflation=4, mix=4<=8): PASS
[6/7] Family II (A1 & A2) k=2 exact OR-graph + adversarial Type-0/Type-1 aux checks: PASS
[7/7] Direct concrete pure-E_{2/4} (arity-4) k=2 Wagner instances (YES & NO-MIXING): PASS
PASS
```

### B. Independent Zero-Float Script (`notes/indep_check_check-1.py`)
Built independently from primary definitions without copying `verify.py`. Checks:
- Brute-force Post classification of all $256$ arity-$3$ Boolean relations ($54$ non-Schaefer) and verification that every one implements at least one of the $7$ canonical existential-free targets modulo complementation (`l:complement`).
- Direct verification of Lemma 2 invariants and non-forced-equality across coordinate pairs of $C_3$, $R^*$, $R_{\mathrm{maj}}$, plus $C_3(u,u,v) \equiv (u=v)$.
- Exhaustive integer verification of Lemma 5 Gap-`CLIQUE` amplification bounds for all $q \in [0, 30]$ and $c_{\max} \in [2, 30]$.
- End-to-end exact semantic Wagner $k=2$ `ISO-IMP` verification of Family I case `C1` across all $4$ truth patterns (`YES`, `NO-MIX`, `NO-FF`, `NO-TT`).

Command:
```bash
.venv/bin/python targets/bauland-2004-isoimp-trichotomy/notes/indep_check_check-1.py
```
Output (exit 0):
```text
[1] Post lattice (54 non-Schaefer arity-3) + Lemma 3 (7 cases) PASS
[2] Lemma 2 invariants & Lemma 5 integer Gap-CLIQUE inequalities (q=0..30, c_max=2..30) PASS
[3] Independent end-to-end exact C1 Wagner k=2 IsoImp (4 truth patterns) PASS
ALL INDEPENDENT CHECKS PASS
```
