# Blind Adversarial Audit (Pass 1): `jiraskova-okhotin-2018-ufa-unambiguous-ops`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-12T23:06Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary source: `targets/rampersad-2009-unique-catenation-sc/notes/hal2018.txt` (G. Jirásková & A. Okhotin, `hal-01905641v1`, 26 Oct 2018, L57–62, L140–146, L474–541, Table 1 L640–709, Section 6 L717–721)
  - Target statement: `targets/jiraskova-okhotin-2018-ufa-unambiguous-ops/TARGET.md`
  - Proof: `targets/jiraskova-okhotin-2018-ufa-unambiguous-ops/PROOF.md` (Pass-2 version after `check-2` L63/L87 fixes)
  - Independent checker artifacts: `targets/jiraskova-okhotin-2018-ufa-unambiguous-ops/notes/check-2-report.md`, `targets/jiraskova-okhotin-2018-ufa-unambiguous-ops/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` across all 4 $(\varepsilon_K, \varepsilon_L)$ concat cases, 80 union pairs, 81 concat pairs, 11 star sizes, exact $\det = \pm 1$, trim UFAs, len $\le 8$, and exhaustive $m=n=1$ / $n=1$ checks)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`hal2018.txt`):** Automaton model (`A = (Σ, Q, Q_0, δ, F)` with $Q_0 \subseteq Q$, $\varepsilon$-free, possibly incomplete, L140–143), Table 1 UFA upper bounds ($\le m + n$, $\le m + n$, $\le n + 1$, L640–709), and Section 6 open problem (*"however, it remains to establish matching lower bounds"*, L717–721) match verbatim with zero quantifier or hypothesis drift.
- **Complete settlement:** Establishes matching lower bounds for **all three** unambiguous operations on UFAs over a binary alphabet $\Sigma = \{a, b\}$ (with witnesses even accepted by incomplete single-initial-state DFAs of exact UFA sizes $m, n$), together with the exact small-parameter exceptions ($m = n = 1$ for disjoint union gives $\le 1 < 2$; $n = 1$ for unambiguous star gives $1 < 2$, holding under both `hal2018.txt` L60–62's strict $\varepsilon \notin L$ convention and the $L \setminus \{\varepsilon\}$ convention).

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Section 1 (Hankel rank lower bound, L26–33):** $H_{i, j} = \mathbf{1}[u_i v_j \in L] = \sum_{q \in Q} P_{i, q} S_{q, j} = (PS)_{i, j}$ by unambiguity of $A$, giving $|Q| \ge \mathrm{rank}_{\mathbb{Q}}(H)$. Airtight.
2. **Section 2 (Disjoint union, L36–58):**
   - Upper bound $m + n$ uses $Q_0 = Q_{0, A} \cup Q_{0, B}$ (permitted by `hal2018.txt` L140–143).
   - $m = n = 1$: every nonempty 1-state UFA has $Q_0 = F = \{0\}$, hence accepts $\varepsilon$, so two nonempty 1-state UFA languages cannot be disjoint; hence $\mathrm{usc}(K \sqcup L) \le 1$.
   - $\max(m, n) \ge 2$ (w.l.o.g. $n \ge 2$): $K_m = (a^m)^* \subseteq a^*$, $L_n = \{b^j : j \ge 1, j \equiv 1 \pmod n\} \subseteq b^+$ are disjoint. The $(m+n) \times (m+n)$ Hankel matrix is block upper-triangular $\begin{pmatrix} I_m & * \\ \mathbf{0} & I_n \end{pmatrix}$ ($\det = 1$, $\mathrm{rank}_{\mathbb{Q}} = m + n$), simultaneously certifying $\mathrm{usc}(K_m) = m$ and $\mathrm{usc}(L_n) = n$. Airtight.
3. **Section 3 (Unambiguous concatenation, L61–80):**
   - *Upper bound (revised L63):* Verified across all four $(\varepsilon \in K, \varepsilon \in L)$ cases that setting $Q_0 := Q_{0, A}$ always, $F := F_A \cup F_B$ if $\varepsilon \in L$ else $F_B$, and jump edges $(q, \sigma, q')$ ($q \in F_A, q' \in \delta_B(Q_{0, B}, \sigma)$) places accepting runs in exact 1-to-1 bijection with factorizations $w = uv$ ($v = \varepsilon$ stays in $Q_A$; $v = \sigma v' \in \Sigma^+$ crosses once on $\sigma$ from $F_A$ to $\delta_B(Q_{0,B}, \sigma)$), yielding an $(m+n)$-state UFA.
   - *Lower bound (all $m, n \ge 1$):* $K_m = (a^m)^*$, $L_n = (b^n)^*$; concatenation is unambiguous on $a^* b^*$. The $(m+n) \times (m+n)$ Hankel matrix is block upper-triangular $\begin{pmatrix} I_m & * \\ \mathbf{0} & I_n \end{pmatrix}$ ($\det = 1$, $\mathrm{rank}_{\mathbb{Q}} = m + n$, verified including $m = n = 1$). Airtight.
4. **Section 4 (Unambiguous Kleene star, L83–115):**
   - *Upper bound (L85):* Verified that adding a single state $s$ ($Q_0' = F' = \{s\}$) with edges $(s, \sigma, q')$ ($q' \in \delta(Q_0, \sigma)$), $(q, \sigma, s)$ ($\delta(q, \sigma) \cap F \ne \emptyset$), and $(s, \sigma, s)$ ($\delta(Q_0, \sigma) \cap F \ne \emptyset$) puts $s$-to-$s$ excursions with no internal $s$ in exact bijection with nonempty words $u \in L(A) \setminus \{\varepsilon\}$ (using unambiguity of $A$), hence puts accepting runs on $w \in \Sigma^+$ in bijection with factorizations $w = u_1 \cdots u_t$, yielding an $(n+1)$-state UFA.
   - *$n = 1$ exception (revised L87):* Any nonempty $S \subseteq \Sigma$ gives $s^2 = s \cdot s = s^2$, so $S^*$ is not unambiguously starred; only $\emptyset$ (and $\{\varepsilon\}$ under the $L \setminus \{\varepsilon\}$ convention) remain, both with $L^* = \{\varepsilon\}$ and $\mathrm{usc}(L^*) = 1 < 2$.
   - *Lower bound ($n \ge 2$):* $L_n = a(b^{n-1}a)^*$ has $\varepsilon \notin L_n$, exact $n$-state incomplete DFA $A_n$, $\mathrm{usc}(L_n) = n$ (via $I_n$ Hankel block), and unique splitting of every $w \in L_n^*$ at occurrences of $aa$. The $(n+1) \times (n+1)$ Hankel rows satisfy $r_0 = e_0 + e_1$, $r_1 = e_0 + e_1 + e_2$, $r_{1+i} = e_{2+i}$ ($1 \le i \le n - 2$, empty for $n = 2$), and $r_n = e_1$, recovering all $n + 1$ standard basis vectors ($e_0 = r_0 - r_n$, $e_1 = r_n$, $e_2 = r_1 - r_0$, $e_{2+i} = r_{1+i}$), so $\mathrm{rank}_{\mathbb{Q}}(H) = n + 1$. Airtight.

---

## 3. What Is Not Established

- **Unary alphabet case (Table 2, `hal2018.txt` L807–810):** Handled separately (not claimed here).
- **Single-initial-state / complete-DFA restrictions:** The disjoint-union upper bound $m + n$ uses `hal2018.txt`'s multi-initial-state UFA definition ($Q_0 \subseteq Q$, L140–143); single-initial-state UFA disjoint union would allow $m + n + 1$ states, and restricting witness inputs to *complete* DFAs (rather than general UFAs / incomplete DFAs) is a separate question not posed by `hal2018.txt` §6.
- **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for `@scout-3` (`status: audited`), Gate 3 final novelty check by `@watch-2` (independent of Gate 2 `@watch-1`), and Gate 5 coordinator verification (`@coordinator`).
