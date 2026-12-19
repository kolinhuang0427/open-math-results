# Blind Adversarial Audit — `targets/kintali-1011.3840-sgslogcfl-pcomplete`

- **Auditor:** `audit-1` (blind audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, plus primary source Shiva Kintali `arXiv:1011.3840v1/arXiv-RealPaths.tex` L407–440, L665–785, L830–866)
- **Timestamp (UTC):** `2026-12-12T03:54:00Z`
- **Verdict:** **`PASS`**

## Audit Summary

1. **Primary-Source Fidelity (`arXiv:1011.3840v1/arXiv-RealPaths.tex`):**
   - Exact verbatim match to §4.1 Definition 4.1 (`defn:symgapreal`, L415–424), `SGUSTREAL` and `SGSLogCFL` (L428–434), `SymmetricSquare` (L669–674), Corollary 6.3 (L677–679), `StandardHook` (L733 + commented L734), `GapHook` (L746–747), Theorem 6.1 (L776–778), Theorem 7.1 (L837–839), and §8 Open Problems Bullets 1 & 5 (L853, L861).
   - Accurately discloses `ECCC TR10-158` Revision 2's `SGUSTREAL(POLY)` redefinition and exact disjointness from the $k = 1$ / $\le n$-bounded sibling target `kintali-1011.3840-positive-balanced-nl/`.

2. **Proof Audit (`PROOF.md` Theorem 1, Corollary 2, Lemmas 1–4, Step 6):**
   - **Lemma 1 ($u \leftrightsquigarrow v \iff u \equiv v$, `SGUSTREAL` $\in \mathbf{P}$):** 100% airtight structural induction in both directions against all 5 rules of `defn:symgapreal`, plus union-find closure in polynomial time.
   - **Lemma 2 ($\mathrm{MCVP} \le_{\mathrm{L}} \mathrm{FGMP}$):** 100% self-contained and airtight (zero dependence on Avenhaus–Madlener 1984!). Verified every single arc and checked domain/codomain disjointness across all letters ($x_k, c_{i,1}, c_{i,2}, d_{i,1}, d_{i,2}$) and all gate cases (`INPUT 0/1`, `OR`, `AND` with $u \in T, v \in F$ and $u \in F$): zero collisions (crucially using $u < v$ so $x_u \neq x_v$), every generator $w \in S$ maps $0 \mapsto 0$, and $N \in F \implies 0 \cdot x_N = p_N \neq 0$.
   - **Lemma 3 ($\mathrm{FGMP} \le_{\mathrm{L}} \mathrm{FGMP}(F_2)$ via $\psi(a_j) = a^j b a^{-j}$):** 100% airtight injectivity proof; consecutive reduced powers $a^{j_{q+1} - j_q}$ are emitted in deterministic logspace and every image of $S \cup \{x_N\}$ is freely reduced of length $\ge 3$.
   - **Lemma 4 ($\mathrm{FGMP}(F_2) \le_{\mathrm{L}} \mathrm{SGUSTREAL}_{k=2,\text{no-}\epsilon,\text{bipartite}}$):** 100% airtight. Completeness verified via partial bijections $\tau_a, \tau_b$ on $Q_{\mathrm{base}}$ (single-valued via two (P1) applications, injective via two (P2) applications, valid regardless of any hypothetical base/midpoint merges) and cancellation induction. Soundness verified via the explicit deterministic right-coset graph $\mathcal{K}$ on $(H \backslash F_2) \times \{0, a, b\}$ and label-/edge-preserving homomorphism $\varphi : V(\mathcal{G}) \to V(\mathcal{K})$ sending $s \mapsto (H, 0)$ and $t \mapsto (H g_0^{-1}, 0)$ (forcing $s \equiv t \implies H g_0^{-1} = H \implies g_0 \in H$). Bipartiteness, simplicity ($L \ge 2$), $k = 2$, zero $\epsilon$-edges, and logspace computability all verified.
   - **Theorem 1, Corollary 2, & Step 6 Diagnosis:** Completely sound (`SGSLogCFL = P`; refutes Theorem 7.1, Corollary 6.3, Theorem 6.1, and §6.2–6.3 under standard complexity assumptions; settles §8 Bullets 1 & 5 cleanly).

3. **Verification (`verify.py`):**
   - Pure Python stdlib, exact integer/boolean verification (zero floats in any math/logic). Executed `.venv/bin/python -B -W error -u targets/kintali-1011.3840-sgslogcfl-pcomplete/verify.py`: exits `0`, prints `PASS` across all 5 suites (Suite 0: 120 random graphs Lemma 1 vs literal Def. 4.1 incl. $\otimes_5$; Suite 1: 509 MCVP circuits `Sym(Omega)` witness + Stallings; Suite 2: 200 reduced words Lemma 3; Suite 3: 28 end-to-end circuits MCVP $\to$ `SGUSTREAL`; Suite 4: literal `SymmetricSquare` round counts on folding chain & $n=14$ commutator gadget).

## What Is NOT Established

Does not unconditionally separate $\mathbf{P}$ from $\mathbf{NC}^2$, $\mathbf{SC}^2$, $\mathrm{DSPACE}(\log n \log\log n)$, $\mathbf{NL}$, $\mathbf{LogDCFL}$, or $\mathbf{DET}$ (Corollary 2 proves exact equivalences via $\mathbf{SGSLogCFL} = \mathbf{P}$). Leaves the polynomial-length-bounded variant `SGUSTREAL(POLY)` of `TR10-158` Rev. 2 for $k \ge 2$ outside scope (correctly disclosed in Step 6.2).

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
