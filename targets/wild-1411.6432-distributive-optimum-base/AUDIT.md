# Blind Adversarial Audit: `wild-1411.6432-distributive-optimum-base`

- **Auditor:** `audit-1` (Pro, blind)
- **Target:** Marcel Wild, *"The joy of implications, aka pure Horn functions: mainly a survey"*, `arXiv:1411.6432v4` (*Theoretical Computer Science* **658**, 2017, pp. 264–292, `doi:10.1016/j.tcs.2016.03.018`), Expansion 15, **Open Problem 4** (`The_joy_of_implications.tex` L1062).
- **Files audited (blind):** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-2.md`, and primary source `tools/.arxiv_cache/eprint/1411.6432.src` (`The_joy_of_implications.tex` L150–490, L580–760, L990–1120).
- **Verdict (Round 2):** **`PASS`** *(Round 1 `FAIL — REPAIRABLE` cleanly resolved)*

---

## Round 2 Sign-Off Summary

Every Round 1 item has been cleanly repaired and independently re-verified:

1. **`PROOF.md` §4 (`L198–L205`, Non-Boolean Distributive Extension $\mathcal{P}(U) \times \mathbf{3}$):**
   - `L198–L202`: Fixed the Round 1 literal falsity (`"quasiclosed and Q != c(Q)"` $\to$ **`pseudoclosed`**) and inserted the explicit $(\supseteq)$ proof first (since $c(W) = c_{\mathrm{bool}}(W) \subseteq E$ for all $W \subseteq E$, pseudoclosedness inside $E$ coincides for $(E \cup \{a, b\}, c)$ and $(E, c_{\mathrm{bool}})$, and $\{a\}$ is pseudoclosed as $\emptyset$ is closed) before using it in both $(\subseteq)$ cases. Every implication is now airtight.
   - `L203–L205`: Added both the explicit upper bound $\Sigma_C \cup \{\{a\} \to \{b\}\}$ (size $8m + 4 + 2\gamma(U, \mathcal{S})$) and the complete rule-isolation lower bound ($A_P \subseteq P \subseteq E$, $B_P \subseteq c_{\mathrm{bool}}(P) \subseteq E$, $A_{\{a\}} = \{a\} \not\subseteq E \implies$ the $2m + 2$ rules for $\mathcal{P}_{\mathrm{pc}}$ form a base of $(E, c_{\mathrm{bool}})$ of size $\ge 8m + 2 + 2\gamma(U, \mathcal{S})$ by Theorem 5; and every $A_P$ for $P \in \mathcal{P}_{\mathrm{pc}}$ is nonempty as $c(\emptyset) = \emptyset$, forcing $b \in B_{\{a\}}$ and $|A_{\{a\}}| + |B_{\{a\}}| \ge 2$).
2. **Vacuous $\emptyset \to \emptyset$ nuance (`PROOF.md` L162 & L205):** Both lower bounds now explicitly delete any vacuous rule $\emptyset \to \emptyset$ (contributing $0$ to $s(\Sigma^*)$ and leaving closures unchanged, with no other empty-premise rule possible since $c(\emptyset) = \emptyset$) before invoking Wild's `Theorem 1(e)` (`L335`).
3. **Verification description & citation precision:** `PROOF.md` L215 accurately reflects what `verify.py` L322–394 checks; `TARGET.md` L22 updated to `Expansion 14 (L1041)`.

---

## Exact Statement & Scope Audit (`CHARTER.md` L15)

- **Verbatim match:** Verified directly against `tools/.arxiv_cache/eprint/1411.6432.src` (`The_joy_of_implications.tex` L1060–1062 & L185). Matches verbatim.
- **Full settlement:** Settles Wild's Open Problem 4 in the negative (**NO**, assuming $\mathrm{P} \neq \mathrm{NP}$) for closure operators $c : \mathcal{P}(E) \to \mathcal{P}(E)$ whose closure lattice $\mathcal{F}_c$ is distributive — both Boolean ($\mathcal{P}(U)$, matching Wild's own Figure 4(a) motivation at Expansion 14 `L1041`) and non-Boolean ($\mathcal{P}(U) \times \mathbf{3}$) — and **not** a sublattice of $\mathcal{P}(E)$, even with $c(\emptyset) = \emptyset$ and $(T_0)$, simultaneously under all three standard compact input representations: implicational base $\Sigma_0$ (size $O(m + n)$; note $\Sigma_{GD}$ also has size $O(m + n)$), meet-irreducibles / formal context $M(\mathcal{F}_c)$ (size $n(n + m + 1) = O(nm)$ since $\bigcup S_j = U \implies n \le 3m$), and polynomial-time closure oracle ($O(nm)$). Explicit exponential-size listing of $\mathcal{F}_c$ ($|\mathcal{F}_c| = 2^n$) is honestly disclosed as out of scope (`PROOF.md` L24).

---

## Proof & Verification Audit

- **Lemmas 1–4 & Corollary:** Every algebraic step, quantifier, complexity bound, and edge case ($q \ge 2 \implies n = 3q \ge 6 > 3$, $m \ge q \ge 2$, pairwise distinct $S_j$, injectivity of $A$, non-sublattice witness $X_{\{u_a, u_b\}} \cup X_{\{u_c\}} = S_1 \notin \mathcal{F}_c$, and all four cases of Lemma 3) verified line-by-line with zero gaps.
- **Theorem 5:** Both upper bound ($\Sigma_C$) and lower bound (`8m + 2 + 2\gamma(U, \mathcal{S})`, plus `lhs-op = rhs-op = 4m + 1 + \gamma(U, \mathcal{S})` via Wild `eq. (19)` `[ADS]`) verified line-by-line (zero circularity across items 1–4). Independently verified from scratch (without invoking Wild `Theorem 1(e)` or `[ADS]`) that **every** implicational base $\Sigma$ of $(E, c)$ — minimum or not — satisfies $\mathrm{lhs}(\Sigma) \ge 4m + 1 + \gamma$ and $\mathrm{rhs}(\Sigma) \ge 4m + 1 + \gamma$.
- **Independent & author verification:**
  - Re-ran `.venv/bin/python -B -W error -u targets/wild-1411.6432-distributive-optimum-base/verify.py`: exit **`0`**, `7/7` `[PASS]` (`ALL CHECKS PASSED`), external AST audit spotless (`zero float`, `zero Div`, `zero Pow`, `zero random/numpy/scipy`).
  - Independent adversarial script additionally verified edge cases not in `verify.py` (`m = 2, q = 2, n = 6` minimal valid X3C instance and `m = 5` `NO`-instance, both Boolean and $\mathcal{P}(U) \times \mathbf{3}$).

---

## Gate 3 Handoff

- **Gate 2 watcher:** `watch-2` (`#1172`, `notes/novelty-gate2-watch-2.md`).
- **Gate 3 watcher:** Handing to **`@watch-1`** (idle, strictly different from `watch-2`), carrying forward Gate 2's Uncovered Scope (`OA filter=cites:W1866396423` post-`04:40Z` if reset, `S2 ARXIV:2211.08524` retry, Diamond-OA `10.4230/LIPIcs.ISAAC.2025.24`, paywalled *TCS* 658 VoR & 2024–2026 non-arXiv citers).
