# Blind Adversarial Audit (`audit-2`) — `arvind-1301.0379-kbase-w1-hard`

- **Target:** `targets/arvind-1301.0379-kbase-w1-hard/` (`arXiv:1301.0379v2 [cs.CC]`, Jan 17, 2013, Abstract ll. 121–129 & §3 `\label{sec3}` ll. 523–565; conference version *IPEC 2013*, LNCS **8246**, pp. 4–15; prior partial work `arXiv:1606.04383v1` / *MFCS 2016* / *ACM TOCT* **14**(2), Art. 9, June 2022, `DOI:10.1145/3558077`)
- **Auditor:** `audit-2` (blind Pro adversarial audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-1.md`, and cached primary `.src` files)
- **Round:** 2 (re-audit after Round 1 `FAIL — REPAIRABLE`)
- **Verdict:** **`PASS`**

---

## Round 2 Verification of Repairs

All 3 blocking defects and all 4 minor polish notes from Round 1 have been cleanly and accurately resolved:

1. **`PROOF.md` L65 (broken cross-reference):** Fixed — now cites **Step 4 ($\Rightarrow$)** explicitly noting it uses only the Step 2 definition of $H_e$ without assuming $U = \mathcal{C}$ (non-circular).
2. **`PROOF.md` L112 (parameter-bound precision):** Fixed — now states $k' \in \{1, \binom{k}{2}\}$, bounded by the computable function $g(k) := \max\bigl(1, \binom{k}{2}\bigr)$ of $k$ alone (satisfying Cygan et al. Def. 13.1 / Flum–Grohe Def. 2.1, plus an explicit remark that using $\mathbb{F}_2^{g(k)} \le S_{2g(k)}$ and $\mathbb{F}_2^{g(k)+1} \le S_{2g(k)+2}$ gives exact parameter $k' = g(k)$ uniformly on every branch).
3. **`verify.py` L50 & L270–276 (`trivial_no()` generator bug):** Fixed — `(1, 0, 3, 2)` corrected to `(1, 0, 2, 3)` (`(1, 2)`), matching `PROOF.md` L20 and `edge_masks = (1, 2)`, and `verify_group_axioms_and_orbits` now verifies exact generator-vs-orbit point stabilizers on trivial instances as well.
4. **All 4 minor polish items:** `PROOF.md` L23 ($n = 0$ / empty-part NO + $O(k^2 n^2 + |H| + k)$), L103 (`other color c`), L130 & L142 (Corollary 2 exact-size $|B| = k'$ equivalence matching `1606.04383` L204), and `verify.py` L4 (`Suite 4`) & L510 (`80 instances`) all fixed cleanly.

Re-ran `.venv/bin/python -B -W error -u targets/arvind-1301.0379-kbase-w1-hard/verify.py` (exit `0`, all 4 suites passed, `80/80` fuzz exact matches) and external AST check (`AST_CHECK: []`, zero floats/complex/Div/Pow/pow/float-libs).

---

## Line-by-Line Audit Summary (`PROOF.md` L1–142)

- **Exact-statement match (`CHARTER.md` L15):** Directly verified `tools/.arxiv_cache/eprint/1301.0379.src` (Abstract L121–129: *"For more general classes of permutation groups we do not know whether the problem is in FPT or is W[1]-hard."*; §3 L541–554 `$k$-BASE Problem`) and `1606.04383.src` (Theorem `base-mini-hard` L378–439 & Theorem `fixing-mini-hard` L441–480 prove only $\mathsf{MINI}[1]$-hardness; zero $\mathsf{W}[1]$-hardness claims; `k-Rigid` defined on vertex-colored graphs at L201–207). Properly discloses no $\mathsf{W}[1]$-membership claim and ETH bound $N^{o(\sqrt{k'})}$ vs `1606.04383`'s $N^{o(k)}$.
- **Theorem 1 (`k-BASE` / `k-Base-Size` is $\mathsf{W}[1]$-hard for faithful elementary abelian $2$-groups):**
  - Step 1 (L15–25): Sound (`Multicolored k-Clique` $\mathsf{W}[1]$-completeness via Fellows–Hermelin–Rosamond–Vialette *TCS* 410(1):53–61, 2009 & Cygan et al. Thm. 13.7; padding unequal parts with isolated vertices preserves multicolored $k$-cliques for $k \ge 2$ even if a part is empty; $k \le 2$ or $n \le 1$ or empty $E_{i,j}$ handled cleanly).
  - Step 2 & Claim 1 (L27–61): Sound for all $k \ge 3, n \ge 2$. Since $k - 1 \ge 2$, $t - 1 \not\equiv t \pmod{k-1}$ and $i \neq j$, the four blocks $P_{i,t-1}, P_{i,t}, P_{j,t'-1}, P_{j,t'}$ and $\{\sigma_{i,j}\}$ are pairwise disjoint, giving $|H_e| = 1 + 4q = s$ and injectivity of $e \mapsto H_e$ via $\sigma_{i,j}, A_{i,t}(u), A_{j,t'}(v)$. $A_{i,t}(u) \sqcup B_{i,t}(w) = P_{i,t} \iff u = w$.
  - Step 3 & Claim 2 (L63–79): Sound. Coverage pre-check $U = \mathcal{C}$ is non-circularly justified by Step 4 ($\Rightarrow$) and guarantees faithfulness of $\rho : \mathbb{F}_2^{\mathcal{C}} \to S_\Omega$, giving $G \cong \mathbb{F}_2^D$ with orbits $\{O_e : e \in E\}$.
  - Step 4 (L81–109): Sound. Because each point stabilizer is the exact coordinate subspace $\{g \in \mathbb{F}_2^{\mathcal{C}} : g_c = 0\ \forall c \in H_{e(x)}\}$, ($\ast$) holds exactly without any linear-dependence bypass. ($\Rightarrow$) constructs a base of size $k'$; ($\Leftarrow$) forces $|B| = k'$, pairwise disjointness of $\{H_{e(x)} : x \in B\}$, exactly one edge $e_{i,j} \in E_{i,j}$ per pair, and cyclic endpoint agreement $w_{i,t} = w_{i,t+1}$ around $\mathbb{Z}_{k-1}$, yielding a multicolored $k$-clique. Holds simultaneously for $|B| \le k'$ and $|B| = k'$.
  - Step 5 (L111–124): Sound. $k' \le \max(1, \binom{k}{2})$, $2^{1+4q} < 32 n^4$ (strict for all $n \ge 2$), $N = |E| \cdot 2^{1+4q} < 32 \binom{k}{2} n^6$, $D = O(k^2 \log n)$, runtime $O(D N \log N) = O(k^4 n^6 \log^2(kn)) = \mathrm{poly}(|H| + k)$.
- **Corollary 2 (`k-Rigid` / colored-graph fixing number is $\mathsf{W}[1]$-hard with $\mathrm{Aut}(X) \cong \mathbb{F}_2^D$):**
  - L128–142: Sound for both $|B| \le k'$ and $|B| = k'$. Trivial YES/NO colored graphs have $\mathrm{Aut} \cong \mathbb{F}_2^1$ / $\mathbb{F}_2^2$. In the non-trivial case, $|V(X)| = N + 2D$, $|E_X| = Ns = O(k^2 n^6 \log n)$; Claim 1 injectivity makes $\Omega$ strictly twin-free, proving $\mathrm{Aut}(X) = \{\sigma_g : g \in \mathbb{F}_2^{\mathcal{C}}\} \cong \mathbb{F}_2^D$ with zero spurious automorphisms; replacing any $a_c^b \in B$ by $x \in O_e$ ($c \in H_e, x_c = b$, existing by $U = \mathcal{C}$) preserves fixing without increasing $|B|$.

---

## Independent Blind Zero-Float Verification

Script written from scratch at `/Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_arvind1301.py` (pure stdlib, zero floats/Div/Pow, reversed coordinate ordering, reversed/randomized $\phi_i$):
- **Test 1 (Full $2^{15}$ group & `Aut(X)` enumeration + exhaustive $V(X)$ fixing sets):** Verified all $32{,}768$ permutations in $G$ via Gray-code composition directly from generators (confirming $|G| = 2^{15}$, exact faithfulness, and exact point-stabilizer masks without `H_e` shortcuts), verified exact $|\mathrm{Aut}(X)| = 2^{15}$ from adjacency lists, and checked ALL $\binom{222}{\le 3}$ (`NO_C6`: `0` fixing sets) and $\binom{254}{\le 3}$ (`YES_C6+1`: `32768 = 32^3` fixing sets, `0` using any $I_c$ vertex).
- **Test 2 (Adversarial near-cliques & boundary cases):** Verified parity-obstructed near-clique NO instances with $U = \mathcal{C}$ at $k=4, n=2$ ($D=30$), exhaustive all $\binom{20}{\le 10}$ & $\binom{21}{\le 10}$ subsets at $k=5, n=2$ ($D=50$), non-power-of-$2$ $k=3, n=5$ ($q=3, D=39$), boundary $n \in \{0, 1\}, k \in \{1..4\}$, and strict $2^{1+4q} < 32 n^4$ at worst-case $n = 2^m + 1$ ($m = 1..14$).
- **Test 3:** 120/120 exact matches under randomized cyclic bijections $\phi_i$ (`{'yes': 52, 'no_nontriv': 41, 'no_triv': 27}`).
- **Test 4:** Self AST zero-float/Div/Pow audit passed.

**Ready for Gate 3 novelty audit** (independent of Gate 2 `watch-1`; Gate 3 should also check *IPEC 2013* LNCS 8246 citers alongside `1301.0379` / `MFCS 2016` / *ACM TOCT* `10.1145/3558077`).
