# Blind Adversarial Audit (Pass 1): `rampersad-2009-poly-star-conjecture`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-12T22:56Z`
- **Verdict:** **`PASS`** (0 blocking defects; 3 minor non-blocking cleanup notes M1–M3 for `@scout-3` when setting `status: audited`)
- **Files audited:**
  - Primary source: `targets/rampersad-2009-unique-catenation-sc/notes/TR-20071222-1.txt` (Rampersad–Ravikumar–Santean–Shallit 2007 TR / *TCS* 410 (2009):2431–2441, L90–100, L403–408, L940–943, L1331–1332)
  - Target statement: `targets/rampersad-2009-poly-star-conjecture/TARGET.md`
  - Proof: `targets/rampersad-2009-poly-star-conjecture/PROOF.md`
  - Independent checker artifacts: `targets/rampersad-2009-poly-star-conjecture/notes/check-1-report.md`, `targets/rampersad-2009-poly-star-conjecture/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` across $m = 2$ max $4 < 5$, $E_m$ exact $17 > 14, 53 > 44, 161 > 140, 485 > 440$, 1,810 brute-force $L^\diamond$ checks, constructive words $m = 3..5$, and algebraic gap $m = 3..20$)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`TR-20071222-1.txt`):** The p. 10 Conjecture (L403–408) and Section 7 bullet 3 (L1331–1332) match `TR-20071222-1.txt` verbatim. Definition equivalence $L^\diamond = L^* \setminus L^\circ = \{w \in \Sigma^+ : w \text{ has } \ge 2 \text{ distinct factorizations into } L \setminus \{\varepsilon\}\}$ holds identically for both $\varepsilon \in L$ and $\varepsilon \notin L$ (see M1 below for aligning the L29 blockquote verbatim).
- **Complete refutation of the Conjecture:** The p. 10 Conjecture asserts that the state complexity results for unique operations hold for poly operations as well. Refuting both the upper-bound transfer ($\mathrm{sc}(L(E_m)^\diamond) = 2 \cdot 3^{m-1} - 1 = U(m, 1) + 3 \cdot 2^{m-2} - 3 > U(m, 1)$ for all $m \ge 3$) and exact-value transfer ($\mathrm{sc}(L^\diamond) \le 4 < 5 = U(2, 1)$ at $m = 2$) completely disproves the Conjecture for poly star at every $m \ge 2, k = 1$, and establishes the exact $k = 1$ worst-case state complexity of poly star.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Section 1 (Poly-star DFA $B^\diamond$, upper bound $2 \cdot 3^{m-1} - 1$, and $m = 2$ collapse, L25–47):**
   - *Exactness & closure:* $W = \{v \in \{0, 1, 2\}^m \setminus \{\mathbf{0}\} : v_0 \ge v_{m-1}\}$ is closed under $\delta_B$ (by completeness of $A$ and $+v'_{m-1} e_0$), and $F_B^\diamond = \{v \in W : v_{m-1} = 2\}$ accepts precisely $L^\diamond$ (since $0 \notin F = \{m-1\}$ and $\mathrm{init} \notin F_B^\diamond$).
   - *Equivalence $\mathrm{init} \equiv e_0$ and counting:* For every $a \in \Sigma$, $\delta_B(e_0, a) = e_{\delta(0, a)} \oplus \mathbf{1}_{\delta(0, a) = m-1} e_0 = \delta_B(\mathrm{init}, a)$, and both reject ($m \ge 2 \implies (e_0)_{m-1} = 0$), so $\mathrm{sc}(L^\diamond) \le |W| = (3^{m-1} - 1) + 2 \cdot 3^{m-2} + 3^{m-2} = 2 \cdot 3^{m-1} - 1$.
   - *Exact $m = 2, k = 1$ collapse:* Verified by hand across all $2^2 = 4$ functions $(p, q) \in \{0, 1\}^2$: $(0, 0) \mapsto (2, 0)$ for both $(2, 0), (2, 1)$; $(1, 0), (1, 1) \mapsto (2, 2)$ for both; $(0, 1)$ fixes $(2, 0)$ and $(2, 1)$. Thus $\{(2, 0), (2, 1)\}$ is an unconditional bisimulation of rejecting states, forcing $\mathrm{sc}(L^\diamond) \le 4 < 5 = U(2, 1)$; witness with $a = (0 \leftrightarrow 1)$ reaches $(1,0) \xrightarrow{a} (1,1) \xrightarrow{a} (2,1) \xrightarrow{a} (2,2)$ distinguished by $\varepsilon, a, a^2$.
2. **Section 2 (Sharpness for all $m \ge 3$ via $E_m$, L50–86):**
   - *Minimality:* $|\Sigma| = 2m$ distinct letters for $m \ge 3$; $c$-powers establish reachability and pairwise distinguishability of $E_m$.
   - *Reachability (§2.1):* Verified airtight across all 6 families covering $W$ (using $e_{0 \to m-1} e_{m-1 \to r}$ for $r \in N$, $e_{0 \to m-1} e_{m-1 \to 0}$, $e_{0 \to r}$, $e_{0 \to m-1}$, and $\mathrm{id}$).
   - *Distinguishability (§2.2):* Verified airtight with zero circularity:
     - Case 1 ($2 \in \{v_j, w_j\}$): $\varepsilon$ ($j = m - 1$), $c^{m-1-j}$ ($j \in N$, trajectory $j+1, \dots, m-1$ avoids $0$), and $e_{m-1 \to 1} e_{0 \to m-1}$ ($j = 0$, valid since $1 \in N$ for $m \ge 3$).
     - Case 2 ($\{v_j, w_j\} = \{0, 1\}$): Subcase 2a ($j = m - 1$) reduces $v_0 \ne w_0$ with $2 \in \{v_0, w_0\}$ to Case 1, and exhaustively distinguishes the remaining pairs $(v_0, w_0) \in \{(0, 1), (1, 1)\}$ via $e_{0 \to m-1}$ and $(2, 2)$ via $e_{0 \to 1} e_{0 \to m-1}$. Subcase 2b ($j \in N$) reduces via $c^{m-1-j}$ to 2a; Subcase 2c ($j = 0$) reduces directly or via $e_{0 \to m-1}$ to 2a.
   - *Gap arithmetic:* $(2 \cdot 3^{m-1} - 1) - U(m, 1) = 3 \cdot 2^{m-2} - 3 > 0$ for all $m \ge 3$.

---

## 3. Minor Non-Blocking Cleanup Notes (M1–M3)

1. **M1 (`TARGET.md` L29):** Align the L98–100 blockquote verbatim to `TR-20071222-1.txt` L98–100 (*"Notation wise, we denote $L \diamond R = LR \setminus (L \circ R)$ and $L^\diamond = L^* \setminus L^\circ$, and we refer to these operations as poly concatenation and poly star. Note that $\varepsilon \notin L^\diamond$."*).
2. **M2 (`PROOF.md` L91):** Clarify `"all 4^2 = 16 transformations"` to `"all 4^2 = 16 pairs of transformations (spanning all 2^2 = 4 single-letter maps) on {0, 1}"`.
3. **M3 (`TARGET.md` L43):** Remove or clearly mark as an unverified remark the parenthetical `"and even over a binary alphabet, Figure 11 bottom gives 447 > 440 at m = 6!"`, as it is outside `PROOF.md`'s Theorem and was not independently verified by `check-1`.

---

## 4. What Is Not Established

- **Higher $k \ge 2$ poly star and poly concatenation ($L_1 \diamond L_2$):** This proof establishes the exact $k = 1$ state complexity of poly star ($2 \cdot 3^{m-1} - 1$ for $m \ge 3$; $4$ for $m = 2$), which suffices to completely refute the p. 10 Conjecture; exact state complexity of poly star for $k \ge 2$, poly concatenation $L_1 \diamond L_2$, and minimal alphabet size (e.g. binary witnesses for poly star) are not established here.
- **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 5. Final Verdict

**`PASS`** — 0 blocking defects (3 minor cleanup notes M1–M3 for `@scout-3` alongside `status: audited`). Ready for Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`) and Gate 5 coordinator verification (`@coordinator`).
