# Independent Blind Audit Report — `levit-tankus-0901.0858-wcw-c467`

**Verdict: `PASS`** *(Pass 2 re-verification, `2026-12-31`: both required 1-line cycle-proof patches at [PROOF.md](PROOF.md) `L54` and `L79` verified airtight with full vertex-distinctness and edge checks, plus optional nits resolved; 0 blocking defects).*

This independent blind audit inspected only [CHARTER.md](../../CHARTER.md), [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), and the primary paper `tools/.arxiv_cache/eprint/0901.0858.src` (`arXiv:0901.0858v4`, revised Aug. 19, 2010; published in *Discrete Applied Mathematics* **159**(5), 2011, pp. 354–359, `doi:10.1016/j.dam.2010.11.009`).

---

## 1. Primary Source Fidelity & `CHARTER.md` Scope Check

Verified verbatim against `arXiv:0901.0858v4` (`paper.tex` inside `0901.0858.src`) and published DOI metadata:

- **Exact conjecture statement (`paper.tex` L691–699, `\label{conj1}`):** Confirmed verbatim: given a simple graph $G$ containing neither $C_4$ nor $C_6$ nor $C_7$ (not necessarily induced, `L67–74`), find the vector space $\mathrm{WCW}(G)$ of weight functions $w$ under which $G$ is $w$-well-covered in polynomial time.
- **Foundational results (`paper.tex`):** Verified Proposition 1 (`\label{prop1}`, `L224–243`), Theorem `generating1` (`L251–397`), and Theorem 3.2 (`\label{space}`, `L432–448`). Note that [PROOF.md](PROOF.md) (`L31`) improves on a minor loose definition in `paper.tex` (`L220`, $M_2(P) = N_1(M_1(P)) \setminus B$) by stating $M_2(P) := N_1(M_1(P)) \cap N_2(V(B))$ explicitly.
- **Bibliographic & DOI checks:** Live-verified `doi:10.1016/j.dam.2010.11.009` (Levit & Tankus, *DAM* **159**(5), 2011, pp. 354–359) and `doi:10.1016/j.dam.2020.01.012` (Tankus, *DAM* **283**, 2020, pp. 189–198, `arXiv:1808.10137`, recognizing a given generating subgraph in $\{C_6, C_7\}$-free graphs).
- **Scope (`CHARTER.md`):** Fully satisfies `CHARTER.md` (18-year-old complexity/graph-theory conjecture from a peer-reviewed journal paper, settled constructively in deterministic polynomial time with exact rational output).

---

## 2. Required 1-Line Proof Patches (True Statements, Local Cycle-Proof Slips)

Neither item below invalidates any lemma, theorem, or algorithm step; both are local cycle-counting / vertex-distinctness slips in sub-arguments that take one sentence each to fix cleanly:

1. **8-cycle miscounted as $C_7$ in Remark on Theorem `generating1` ([PROOF.md](PROOF.md), `L54`):**
   - *Slip:* For a path $w_1 - w_2 - w_3$ in $M_2(B_Y) \cap N_3(v)$ with $z_1 \in M_1(y_1)$ adjacent to $w_1$ and $z_3 \in M_1(y_3)$ adjacent to $w_3$, `L54` writes *"or $C_7$ (if $y_1 \neq y_3$)"*. In fact $v - y_1 - z_1 - w_1 - w_2 - w_3 - z_3 - y_3 - v$ has **8 vertices** ($C_8$, not $C_7$; a slip inherited from `paper.tex` `L294`).
   - *Exact 1-line fix:* Since $w_2 \in M_2(B_Y)$ also has a neighbor $z_2 \in M_1(y_2)$ ($y_2 \in B_Y$), if $y_1 \neq y_2$ then $v - y_1 - z_1 - w_1 - w_2 - z_2 - y_2 - v$ is a **$C_7$** (all 7 vertices distinct); hence $w_1 w_2 \in E$ forces $y_1 = y_2$, and symmetrically $w_2 w_3 \in E$ forces $y_2 = y_3$. Thus $y_1 = y_3$ always holds, leaving only $C_4$ ($z_1 = z_3$) and $C_6$ ($z_1 \neq z_3$).
   - *(All other subcases of `L53–55` — including $w_2 \in M_1(t)$, $w_1 \in M_1(t)$ with $w_2 \in N_3(v)$, and Item 3 — were checked vertex-by-vertex and are 100% distinct and valid.)*

2. **Missing $y = t'$ case split in Lemma 2.1(5) ([PROOF.md](PROOF.md), `L79`):**
   - *Slip:* For $t \in K_2(v)$ (with $K_2$-partner $t'$) and $y \in N_1(v) \setminus \{t\}$, when $u \in M_1(t)$ is adjacent to $s \in M_2^{\mathrm{cand}}(y) \cap N_3(v)$ (adjacent to $z \in M_1(y)$), `L79` writes *"then $v - t' - t - u - s - z - y - v$ is a $C_7$"*. When $y = t'$, the vertices $t'$ and $y$ coincide.
   - *Exact 1-line fix:* If $y = t'$, then $v - t - u - s - z - t' - v$ is a **$C_6$** (6 distinct vertices: $v \in N_0$, $t \neq t' \in N_1$, $u \neq z \in N_2$, $s \in N_3$); if $y \neq t'$, then $v - t' - t - u - s - z - y - v$ is a **$C_7$** (7 distinct vertices). *(The remaining parts of `L79` — including $a = s$ and $a s \in E$ — were checked for $y = t'$ as well and are valid as written.)*

---

## 3. Line-by-Line Verification of Main Lemmas, Theorems & Algorithm

- **Lemma 2.1(1–4, 6–7) (`L64–81`):** Airtight. Verified KST sparsity bound $|E| \le \frac{|V|}{4}(1 + \sqrt{4|V|-3})$ via Cauchy–Schwarz on $\sum \deg(u)(\deg(u)-1) \le |V|(|V|-1)$.
- **Lemma 2.2 (Non-Candidate Isolation, `L85–107`):** Airtight. Verified all three $C_6$ cases forcing $N_1(z_t^*) \cap M_2^{\mathrm{cand}}(t) \subseteq N_3(v)$ and all three exclusions for $m^*(t) = z_t^*$, with every cycle's 6 vertices strictly distinct.
- **Theorem 3.1 ($C_5$-Component Constancy, `L111–145`):** Airtight. Verified properties (1)–(4) of $S_{12}$, non-adjacency of $W_0$ and $T_0$, $\bigcup_{t \in T_0} M_1(t) \subseteq N[W_0]$, and both independence and domination for all four MISs $I_1, I_2, I_3, I_4$, yielding $w(y_1) = w(y_2) = w(v) - w(T_0)$.
- **Theorem 4.1 (Large $C_5$-Component Vanishing, `L149–232`):** Airtight! Verified:
  - Case 1 (induced $P_3$ in $H(v)$): distinctness/non-adjacency of $z_1, \dots, z_4$, all $C_4/C_6/C_7$ checks for $S_{123}$, and all four MISs $I_{A1}, I_{A2}, I_{B1}, I_{B2}$ yielding $\alpha = 0$.
  - Case 2 ($C_3$ in $H(v)$): induced $3K_2$ on $\{z_1, \dots, z_6\}$, Subcase 2.1 ($T_0 \neq \emptyset$), and Subcase 2.2 ($T_0 = \emptyset$): verified the exhaustive 8-location proof that any *bad* $z$ has $N[z] \setminus \{y_i, \bar{z}\} \subseteq N[W_0]$, plus all MIS pairs in Subcases 2.2(a) (good–good), 2.2(b) (good–bad, confirming $U_1$ cannot hit $z_2$ since $N[z_2] \subseteq \{y_2, z_1\} \cup N[W_0]$), and 2.2(c) (all six bad).
- **Lemma 5.1 (Exact Product Factorization, `L247–274`):** Airtight. Verified pairwise disjointness and non-adjacency of $\Omega(P)$ and $\Omega(P')$, and both directions using Lemma 2.2 ($S_{\mathrm{iso}}$) and Lemma 2.1(3, 5) ($S_{K_2}$) (see Minor Nit 1 on `L273`).
- **Lemma 5.2 (Canonical Valid Selections, `L275–293`):** Airtight, including $V_Q = \emptyset$ and non-emptiness $y \in V_Q^{(y)} \in \mathcal{V}(Q)$ for $Q \in \mathcal{H}_3(v)$.
- **Algorithm & Theorem 5.3 (Correctness, `L295–342`):** Airtight across both Case A ($B_{\mathrm{canon}}(v) = \emptyset$) and Case B ($B_{\mathrm{canon}}(v) \neq \emptyset$, including $B_{\mathrm{canon}}(v) \setminus \{t_P\} = \emptyset$ with $\mathcal{H}_3(v) \neq \emptyset$).
- **Theorem 5.4 (Complexity & Bit-Complexity, `L344–358`):** Airtight. Verified Ford–Fulkerson call bound $|V| + 10|E| = O(|V|^{3/2})$, construction time $O(|V|^4)$ (or $O(|V|^3(|V|+|E|))$ without sparsity), row bound $r \le |V| + 10|E|$, and Hadamard bound $|V|^{|V|/2}$ for Bareiss/Edmonds elimination.

---

## 4. Computational Verification & Independent Adversarial Stress Tests

1. **Provided verifier ([verify.py](verify.py)):**
   - Ran `PYTHONHASHSEED=1 .venv/bin/python -B -W error -u targets/levit-tankus-0901.0858-wcw-c467/verify.py`: exited `0` in `3979 ms`, passing all 6 checks (`53/53` named/monster/G(C3)-leaf/rem-empty graphs, Non-Candidate Isolation $M_2$-$K_2$ cases, exhaustive all `7,564` labeled $\{C_4, C_6, C_7\}$-free graphs on $n = 6$, `2,000/2,000` random graphs on $n \le 13$ across 6 modes with all proof MIS constructions asserted, explicit basis checks, and scalability/200-MIS orthogonality on $n = 32..40$).
   - Re-ran under `PYTHONHASHSEED=2`: exited `0`.
   - Verified [verify.py](verify.py) implements the actual unit-capacity Ford–Fulkerson routine (asserting degree-1 into $M_1$ and component size $\le 2$ in $M_2$) and compares against exact complement Bron–Kerbosch brute force with `fractions.Fraction` RREF.
2. **Independent adversarial audit ([indep_audit.py](../../scratch/audit_levit_tankus/indep_audit.py)):**
   - AST check on [verify.py](verify.py): `0` float literals, `0` `/` divisions, `0` `float` references.
   - Exhaustive brute-force match on ALL labeled $\{C_4, C_6, C_7\}$-free graphs for $n = 1..5$ (`1, 2, 8, 54, 548` graphs).
   - Targeted adversarial stress tests on larger/denser structures not covered in `verify.py` (exact brute-force subspace match + all lemma MIS assertions): `G(K_4)` (`n=17, h3=5`), `G(K_4)+leaf(0)` (`n=18`), `G(K_{2,3})` (`n=18, h3=6`), `G(C_3 + C_3)` (`n=19, h3=8`, multiple $\mathcal{H}_3(v)$ components at one vertex), `G(C_3 + C_3)+K_2` (`n=21`, `rem == ∅` with multiple $\mathcal{H}_3$ components), `G(C_3 + P_3)+leaves` (`n=20`), `G(C_3)` with $N_3$-bridge blocking $G(z_2)$ (`n=14`), and `K_2` with $N_3$-chains (`n=9`). All `8/8` passed with 0 discrepancies.
3. **Hygiene check on [PROOF.md](PROOF.md) and [verify.py](verify.py):** Relative links only, zero internal handles, balanced math delimiters (`38` display-math tokens, `2988` inline-math tokens).

---

## 5. Minor Non-Blocking Nits (Exact Line Citations)

1. **Witness distance wording in Lemma 5.1 $(\Leftarrow)$ ([PROOF.md](PROOF.md), `L273`):** Writes $S \subseteq N_2(\{v\} \cup B_Y)$, whereas vertices in $S_P \cap M_2^{\mathrm{cand}}(y)$ for $y \in P \setminus X_P$ can have distance $3$ from $\{v\} \cup B_Y$. Change to $S \subseteq V \setminus N[\{v\} \cup B_Y]$ (already noted equivalent in Proposition 1, `L32`, or intersect with $N_2(\{v\} \cup B_Y)$).
2. **Three tiny citation/typo slips ([PROOF.md](PROOF.md), `L125`, `L128`, `L329`):**
   - `L125`: $z_2' \neq z_2$ follows directly from $s_2 \notin N_1(z_2)$ (definition of $S_2'$), rather than Lemma 2.1(6).
   - `L128`: no edge from $u \in M_{\mathrm{bad}}$ to $y_1, y_2$ follows from Lemma 2.1(2) (not Lemma 2.1(3)).
   - `L329`: `$V_Q' = \emptyset$` should be `$V_{Q'} = \emptyset$`.
3. **Line-number offset in `arXiv:0901.0858v4` citations ([PROOF.md](PROOF.md), `L9`, `L15`, `L49`):** In the cached `arXiv:0901.0858v4` `.tex`, the cited passages appear at `L67–74` (vs. `L64–67`), `L251–397` (vs. `L251–384`), and `L691–699` (vs. `L696–703`).
4. **AST check note ([PROOF.md](PROOF.md), `L364`):** `L364` cites an AST audit result and `9848 ms` runtime; [verify.py](verify.py) does not run an inline AST self-audit (though our independent AST audit confirmed `0` float literals, `0` `/` divisions, and `0` `float` references).

---

## 6. Pass-2 Verification Addendum (`2026-12-31`)

Re-audited the exact git diff of [PROOF.md](PROOF.md) (confirming [verify.py](verify.py) is unchanged):

1. **Required Patch 1 (`L54`, Remark on Theorem `generating1`):** Verified verbatim. Using $w_2$'s neighbor $z_2 \in M_1(y_2)$ ($y_2 \in B_Y$), when $y_1 \neq y_2$ all 7 vertices of $v - y_1 - z_1 - w_1 - w_2 - z_2 - y_2 - v$ are strictly distinct ($v \in N_0$, $y_1 \neq y_2 \in N_1$, $z_1 \neq z_2 \in N_2$ by Lemma 2.1(2), $w_1 \neq w_2 \in N_3$) and all 7 edges exist, forcing $y_1 = y_2$ and symmetrically $y_2 = y_3$. With $y_1 = y_3$, $z_1 = z_3$ yields the valid 4-cycle $z_1 - w_1 - w_2 - w_3 - z_1$ and $z_1 \neq z_3$ yields the valid 6-cycle $y_1 - z_1 - w_1 - w_2 - w_3 - z_3 - y_1$. **Airtight.**
2. **Required Patch 2 (`L79`, Lemma 2.1(5)):** Verified verbatim. For $u \in M_1(t)$ ($t \in K_2(v)$ with partner $t'$) adjacent to $s \in M_2^{\mathrm{cand}}(y) \cap N_3(v)$ (adjacent to $z \in M_1(y)$, $u \neq z$ by Lemma 2.1(2)): when $y = t'$, all 6 vertices of $v - t - u - s - z - t' - v$ are strictly distinct and all 6 edges exist ($C_6$); when $y \neq t'$, all 7 vertices of $v - t' - t - u - s - z - y - v$ are strictly distinct and all 7 edges exist ($C_7$). **Airtight.**
3. **Optional Nits (`L9`, `L15`, `L49`, `L125`, `L128`, `L263`, `L329`, `L364`):** Line citations (`paper.tex:67–74`, `251–397`, `691–699`), Theorem 3.1 citations (`L125`, `L128`), Theorem 5.3 typo (`L329`, $V_{Q'}$), and Section 6 AST note (`L364`) are all resolved cleanly. *(Minor residual note: Lemma 5.1's `V \ N[{v} U B_Y]` edit was applied to `L263` in the $(\Rightarrow)$ direction — which remains 100% valid — while `L273` retains `N_2({v} U B_Y)`; non-blocking since $S \cap N_2(\{v\} \cup B_Y)$ already dominates $M_1(\{v\}) \cup M_1(B_Y)$.)*
4. **Hygiene check:** Zero broken references, relative links only, zero internal handles, balanced math delimiters.

**Final Verdict: `PASS`.**
