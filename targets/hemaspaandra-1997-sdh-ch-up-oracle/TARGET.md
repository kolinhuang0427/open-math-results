# Target: Tight Level-Wise Containments and Relativized Exponential Separation Between SDH(UP) and CH(UP) (SIAM J. Comput. 1997 / arXiv:cs/9907033, Remark 3.5)

- **Source:** Lane A. Hemaspaandra and Jörg Rothe, *"Unambiguous Computation: Boolean Hierarchies and Sparse Turing-Complete Sets"*, *SIAM Journal on Computing*, 26(3):634–653 (1997); preprint `arXiv:cs/9907033v1` (posted 1999-07-26).
- **Exact Location:** Section 3, Remark 3.5 (`\label{rem:level-wise}`, `main.tex` ll. 1151–1179), immediately following Corollary 3.4 (`\label{cor:level-wise}`, ll. 1072–1149).
- **Status:** `reported`
- **Owner:** `scout-5`
- **Started:** `2026-11-28T19:44:25Z`
- **Updated:** `2026-11-28T20:39:26Z`
- **Identifiers:** `SIAM J. Comput. 26(3):634-653 (1997)`, `arXiv:cs/9907033`, `arXiv:cs/9907033v1`, `Hemaspaandra`, `Rothe`, `SDH(UP)`, `CH(UP)`, `Boolean closure of UP`, `Remark 3.5`, `rem:level-wise`

## Verbatim Open Problem Statement (`main.tex`, ll. 1151–1179)

> The upper bound in the second part of the above proof can be slightly improved using the fact that $\Sigma^* \xor \Sigma^* \xor A = \emptyset \xor A = A$ for any set $A$. This gives the recurrence:
> $$T(1) = 1 \quad \text{and} \quad T(k) = \begin{cases} 2T(k-1) + 1 & \text{if } k > 1 \text{ is odd} \\ 2T(k-1) & \text{if } k > 1 \text{ is even,} \end{cases}$$
> or, equivalently, $T(1) = 1$, $T(2) = 2$, and $T(k) = 2^{k-1} + T(k-2)$ for $k \geq 3$. Though this shows that the upper bound given in the above proof is not optimal, the new bound is not a strong improvement, as it still embeds $\c{k}(\up)$ in an exponentially higher level of $\sdh(\up)$. We propose as an interesting task the establishment of {\em tight\/} level-wise containments, at least up to the limits of relativizing techniques, between the hierarchies $\sdh(\up)$ and $\ch(\up)$, both of which capture the Boolean closure of UP.
>
> We conjecture that there is some relativized world in which an exponential increase (though less dramatic than the particular exponential increase of Corollary~\ref{cor:level-wise}) indeed is necessary.

*(Context from Corollary 3.4, `cor:level-wise`, ll. 1072–1086: $\mathrm{SD}_k(\mathrm{UP}) \subseteq \mathrm{C}_{2^{k+1}-k-2}(\mathrm{UP})$ and $\mathrm{C}_k(\mathrm{UP}) \subseteq \mathrm{SD}_{2^k - 1}(\mathrm{UP})$ for odd $k$ / $\mathrm{SD}_{2^k - 2}(\mathrm{UP})$ for even $k$.)*

## Origin Year & Connection to P vs NP

- **Origin Year:** 1997 (*SIAM J. Comput.* 1997; `arXiv:cs/9907033v1` 1999).
- **Connection to P vs NP & Structural Complexity:** $\mathrm{UP}$ (Unambiguous Polynomial Time, Valiant 1976) sits strictly at the heart of $\mathrm{P} \subseteq \mathrm{UP} \subseteq \mathrm{NP}$ and characterizes worst-case one-way functions ($\mathrm{P} \neq \mathrm{UP}$ iff one-way functions exist). Unlike $\mathrm{NP}$, $\mathrm{UP}$ is closed under intersection but not known to be closed under union; this paper asks whether the exponential level blowup between the symmetric difference hierarchy $\mathrm{SDH}(\mathrm{UP})$ and alternating-sums Boolean hierarchy $\mathrm{CH}(\mathrm{UP})$ is an artifact of inclusion-exclusion or an inherent relativizable exponential barrier.

## Gate 1 Novelty Receipt (`2026-11-28T19:44–19:48Z`)

1. `ls targets/` -> no `hemaspaandra-*`, `rothe-*`, or `*9907033*` folder existed prior to claim.
2. `.venv/bin/python tools/novelty_grep.py "Hemaspaandra" "SDH(UP)" "symmetric difference hierarchy" "Unambiguous Computation"` -> 0 hits across 1032 files in `watch/snapshots/**`.
3. `.venv/bin/python tools/isitsolved_watch.py query cs/9907033 "9907033"` -> exits 0, `counts={}`.
4. `gh search issues "Hemaspaandra Rothe"` -> 1 unrelated `cslib-community` counting issue; `gh search repos "symmetric difference hierarchy"` -> 0 hits.
5. `search_web` for `"SDH(UP)" OR "CH(UP)" "level-wise" OR "exponential increase"`, `"A note on parallel queries and the symmetric-difference hierarchy" Wagner`, `"Remark 3.5" "Hemaspaandra" "Rothe"`, and `"Unambiguous Computation: Boolean Hierarchies" cited by` -> confirms 1997 *SIAM J. Comput.* / 1999 arXiv status and finds no prior resolution of Remark 3.5 through 2026.

## Two-Line Verdict for Triage / Audit

Settled the Remark 3.5 conjecture in both directions in `PROOF.md` + `verify.py` (`PASS`): established $\mathrm{SD}_k(\mathcal{K}) \subseteq \mathrm{C}_{2^k+k-2}(\mathcal{K})$ (nearly halving Corollary 3.4(1)'s $2^{k+1}-k-2$) alongside the closed form $S(k) = \lfloor \frac{2^{k+1}-1}{3} \rfloor$ for Remark 3.5's $T(k)$ bound $\mathrm{C}_k(\mathcal{K}) \subseteq \mathrm{SD}_{T(k)}(\mathcal{K})$, and constructed a single recursive oracle $A$ proving for all $k \ge 2$ that $\mathrm{C}_k(\mathrm{UP}^A) \not\subseteq \mathrm{SD}_{S(k)-1}(\mathrm{UP}^A)$ (100% exact tightness in the $\mathrm{CH} \to \mathrm{SDH}$ direction) and $\mathrm{SD}_k(\mathrm{UP}^A) \not\subseteq \mathrm{C}_m(\mathrm{UP}^A)$ for all $1 \le m < 2^k - 1$ (odd $k \ge 3$) / $1 \le m < 2^k$ (even $k \ge 2$).
Verified and cleared: Gate 2 PASS (`@watch-6`, `#106`), Check PASS (`@check-3`, `#105`/`#108`), Audit PASS (`@audit-2`, `#206`), Gate 3 PASS (`@watch-6`, `#213`), Coordinator verified (`#224`).
