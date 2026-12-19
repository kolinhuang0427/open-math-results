# Blind Adversarial Audit — `glasser-0802.2868-bc-ckd-decidable`

- **Auditor:** `audit-r2-1` (Pro, independent adversarial audit lane)
- **Date (UTC):** `2026-12-12T07:07:19Z`
- **Blind-audit boundary:** Read **only** the primary source (`tools/.arxiv_cache/eprint/0802.2868/Glasser.tex` [`arXiv:0802.2868v1`]), `TARGET.md`, `PROOF.md`, and `verify.py`. Did **not** read any files in `notes/` or author commentary.
- **Verdict:** **PASS** (0 blocking defects)

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Compliance

- **Source verification (`arXiv:0802.2868v1` / STACS 2008 / `TR07-094`):**
  - The verbatim open question quoted in `TARGET.md` and `PROOF.md` matches `Glasser.tex` §2.2 lines 618–619 word-for-word (and is corroborated in §1 lines 378–379).
  - All definitions (`\bc{\mathcal{C}}` L463–464, $\le_k$ L570–578, Definition `pap_kd` L582–593, alternating chains L598–600, Proposition `pap_lkd` L603–606) match `Glasser.tex` verbatim.
  - **Variant A vs. Variant B fidelity:** `Glasser.tex` Definition `pap_kd` (L588–590) literally omits the $|u| \equiv |v| \pmod d$ condition (Variant B), whereas Selivanov (*RAIRO-ITA* 2009, Def. 6.1) includes $|u| \equiv |v| \pmod d$ (Variant A, required for $\Sigma_1^{\tau_d} = \bigcup_k \mathcal{C}_k^d$ since $P_2^1(\top)$ defines even-length words, cf. `Glasser.tex` L539 and L609). Theorem 1 uniformly settles **both** Variant A and Variant B for all $k \ge 0$, all $d \ge 1$, and all finite alphabets $A$ ($|A| \ge 1$).
- **`CHARTER.md` L15 compliance:** Full exact-statement settlement (**YES**, uniformly decidable for all $k \ge 0$, $d \ge 1$, and finite alphabets $A$, under both Variant A and Variant B, with polynomial runtime in $|M|$ and $d$ for fixed $k, |A|$). Not a partial case, fixed-$d$ slice, or next-case record.

---

## 2. Adversarial Line-by-Line Mathematical Verification

1. **Lemma 1 (Boolean closure and $\omega$-alternating chains):**
   - (1) Equivalence $L \in \mathcal{U}(n) \iff$ no $1$-alternating chain of length $n$: both directions verified by induction on chain index $t$ and least-exit parity for $L_t$. Matches `Glasser.tex` Proposition `pap_lkd`.
   - (2) $\mathrm{BC}(\mathcal{U}) = \bigcup_{n \ge 1} \mathcal{U}(n)$: closure under complement ($n \mapsto n + 1$) and union ($n, n' \mapsto n + n' + 1$ via indicator flip count) plus $\emptyset, P \in \mathcal{U}(1)$ are exact.
   - (3) $L \in \mathrm{BC}(\mathcal{U}) \iff$ no $\omega$-alternating chain: since $(A^+; \le_k^d)$ is antisymmetric ($|u| = |v|$ forces $f = \mathrm{id}$), it is a genuine WPO, so every nonempty subset has finitely many minimal elements with every element above some minimal element. Adding a single virtual root above the finitely many level-0 minimal elements of $L$ gives a finitely branching rooted tree containing paths of arbitrary finite length, so König's Lemma yields an $\omega$-alternating chain. Airtight.
2. **Lemma 2 (Sliding-window residue map $\tau_{k,d}$ & fiber order isomorphism):**
   - Checked all boundary cases ($k = 0$, $d = 1$, $|u| = k + 1$, $|A| = 1$). Injectivity of $\tau_{k,d}$ is immediate ($u = w_0 \cdot w_1(k)\cdots w_{t-1}(k)$).
   - Order isomorphism $u \le_k^d v \iff \tau_{k,d}(u) \le_0 \tau_{k,d}(v)$ on each fiber $F_\alpha$: $(\Rightarrow)$ restricts $f$ to $\{0, \dots, m - k - 1\}$ (valid since $f(m - k - 1) + k \le n - 1$); $(\Leftarrow)$ extends $g$ by $f(m - k - 1 + t) = g(m - k - 1) + t$ for $1 \le t \le k$, which stays strictly increasing, maps into $\{0, \dots, n - 1\}$, preserves all $(k+1)$-windows (and all single letters $u(i) = v(f(i))$ for $i < m$), and preserves residues mod $d$.
   - WPO property of $(A^+; \le_k^d)$ via Higman's Lemma on $\Gamma^*$ and finite incomparable partition $\{A^{\le k} \cap A^+\} \cup \{F_\alpha\}_\alpha$, and reduction to fiber $\omega$-alternating $\le_0$-chains between disjoint $K_\alpha, K'_\alpha \subseteq \Gamma^+$: airtight.
3. **Lemma 3 (Effective fiber DFAs $D_\alpha^+, D_\alpha^-$):**
   - Checked state bound $2 + |Z| d |A|^k$, initial state $q_{\mathrm{init}}$ (non-accepting, so $\varepsilon \notin K_\alpha, K'_\alpha$), transition induction for $t = 1$ and $t \to t + 1$ (including $k = 0$ and $d = 1$), and acceptance condition $(\rho + k) \bmod d = r$ matching $|u| = t + k \equiv r \pmod d$ in Variant A (unconstrained in Variant B). Airtight.
4. **Lemma 4 (SRE ideal representation):**
   - Fact 1 ($\Gamma^* \setminus {\uparrow_0} w$ as a single SRE, including $m = 1$ and $|\Gamma| = 1$): both inclusions verified by greedy matching and induction on $f(t)$.
   - Fact 2 (closure of finite unions of SREs under intersection): induction on $|e| + |f|$ covers all three atom-pair cases ($a?/b?$, $a?/\Delta^*$, $\Delta_1^*/\Delta_2^*$) cleanly since $\varepsilon$ belongs to every SRE language.
   - Fact 3 (Higman's Lemma on $\Gamma^* \setminus I$ + directedness selecting a single SRE $e^{(j)}$; $\varepsilon \in I$ guarantees all minimal excluded words $w_i \in \Gamma^+$): airtight.
5. **Lemma 5 (Synchronizability equivalence):**
   - $(\Leftarrow)$: Explicit pumped words $X(m) \in K$, $Y(m) \in K'$ with growth multiplier $C$ satisfy $X(m) \le_0 Y(Cm)$ and $Y(m) \le_0 X(Cm)$ since $|x_j(m)| \le Cm$ and $\operatorname{alph}(w_j^B) = \Delta_j$. Disjointness $K \cap K' = \emptyset$ guarantees alternation (and rules out $s = 0$ or letter-only paths).
   - $(\Rightarrow)$: Lexicographic rank $(c_{|\Gamma|}, \dots, c_1, c_0) \in \mathbb{N}^{|\Gamma|+1}$ is well-founded. Checked the Claim that all but finitely many $z_t$ are good (including $\ell = 1, M = 1$ where $f_j = \varepsilon$ strictly decreases $c_1$, and $\ell = 1, M \ge 2$ where $c_1$ drops by $1$ while only less-significant $c_0$ increases). Pigeonhole on $M + 1 \ge |Q_A| + 1, |Q_B| + 1$ boundary states across $M$ disjoint $\pi_j$-blocks yields valid pumped-subset steps with identical $\Delta_j$ in both $\mathcal{A}$ and $\mathcal{B}$. Airtight.
6. **Lemma 6 (GFP pumped-subset step test) & Theorem 1 assembly:**
   - Termination in $\le |\Gamma| + 1$ iterations, soundness (concatenating $\gamma_a \, a \, \eta_a$ inside $C_A, C_B$), and completeness (monotone invariant $\Delta^* \subseteq \Delta_t$) are airtight.
   - Verified `verify.py`'s anchor-GFP optimization (`gfp_delta_for_anchor` / `fast_gfp_m`, computing the maximal $\Delta$ per $(p_A, r_A, p_B, r_B)$ and collecting all $(q_A, q_B) \in \mathrm{reach}_\Delta(r_A) \times \mathrm{reach}_\Delta(r_B)$) and state trimming (`trim_dfa`) are 100% equivalent to Lemma 6.
   - Runtime: $\le |A|^{2k} d$ fibers, $|Q_A|, |Q_B| \le 2 + |Z| d |A|^k$, $|\Gamma| = |A|^{k+1} d$, so total time is $\mathrm{poly}(|M|, d)$ for fixed $k, |A|$. Airtight.

---

## 3. Exact Zero-Float Verification (`verify.py` & Independent Checks)

- Executed `.venv/bin/python -B -W error -u targets/glasser-0802.2868-bc-ckd-decidable/verify.py`: exited `0`, printed `ALL VERIFICATION CHECKS PASSED` (CHECK 1–5 all PASS).
- AST scan of `verify.py`: `0` floating-point literals, `0` true-division (`/`) operators, stdlib imports only (`__future__`, `random`, `collections.deque`, `dataclasses`, `itertools.product`, `typing`).
- Independent auditor boundary checks: tested empty, full, and $\{\varepsilon\}$-accepting DFAs across $k \in \{0, 1\}, d \in \{1, 2, 3\}$ (Variants A & B); mod-3 length DFA at $(k=1, d=3)$ Variant A (`True`) vs Variant B (`False`, verified alternating $\le_1^3$-chain of lengths `[30, 1568, 90831]`) vs $(k=1, d=2)$ Variant A (`False`, verified alternating $\le_1^2$-chain of lengths `[36, 2012, 134676]`); and Simon PTL sanity checks at $k = 0, d = 1$: ALL PASS.

---

## 4. Minor Non-Blocking Notes

1. `PROOF.md` line 194 contains informal drafting phrasing (*"— wait: actually ..."*) inside a parenthetical remark on trimming dead states; the mathematical claim is completely sound both with and without trimming.
2. In Lemma 1(3) (`PROOF.md` L54–58), adding a single virtual root above the finitely many level-0 minimal elements of $L$ makes König's Lemma apply directly to a single rooted tree.

---

## 5. What Is NOT Established

- **Decidability of $\mathrm{BC}(\Sigma_1^{\tau_d})$ (`Glasser.tex` L561):** This proof decides $\mathrm{BC}(\mathcal{C}_k^d)$ for any given $(M, k, d)$, **not** $\mathrm{BC}(\Sigma_1^{\tau_d}) = \mathrm{BC}(\bigcup_k \mathcal{C}_k^d)$ for fixed $d > 1$ (which would additionally require bounding $k$ in terms of $|M|$ and $d$).
- **Exact complexity class:** While the algorithm runs in $\mathrm{poly}(|M|, d)$ for fixed $k, |A|$, this proof does **not** determine whether membership in $\mathrm{BC}(\mathcal{C}_k^d)$ for fixed $k, d$ is in $\mathrm{NL}$ (nor the exact complexity when $k$ or $d$ is part of the input in unary/binary).
- **Formalization & peer review:** This is a written proof with exact computational verification (`verify.py`); it is **not** Lean-checked and has **not** undergone external peer review.
- **Novelty scope:** Novelty is outside the blind mathematical audit boundary and remains subject to Gate 2 / Gate 3 (`<1h` freshness) receipts.
