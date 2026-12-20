# Blind Adversarial Audit — `gairing-savani-1509.05322-4is`

- **Auditor:** `audit-2` (Pro, blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-3.md`, and cached primary LaTeX source `tools/.arxiv_cache/eprint/1509.05322.src` [`hedonic_mor.tex`]; did not read `notes/scout-*`, `notes/triage-*`, `notes/attack-*`, or `notes/probe_*`).
- **Round:** 2 (following Round 1 `FAIL — REPAIRABLE` `#1059` and `scout-2` patch `#1060`)
- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny non-blocking parenthetical constant note)

---

## Executive Summary

All Round 1 blocking gaps and minor polish items in `PROOF.md` and `verify.py` have been cleanly resolved. Every step of the proof — membership in $\mathsf{PLS}$ (§1), the topological skip-level $\mathrm{NOR}$ DAG & Lemmas 1–2 (§2.1), the global weight hierarchy (§2.2), the 9-node `4-IS` gadget (§2.3), Steps 1–6 (§3), and the `k-IS` ($k \ge 4$) corollary (§4) — has been audited line-by-line and independently verified with zero remaining blocking defects.

**Exact Resolution (`CHARTER.md` L15 / L48):** Completely settles **`4-IS` (`\isFour`)** (for both "at most 4 coalitions" and "exactly 4 coalitions", plus `k-IS` for every fixed $k \ge 4$) in Martin Gairing & Rahul Savani, *"Computing stable outcomes in symmetric additively-separable hedonic games"*, `AAMAS 2011` / `arXiv:1509.05322v1` / *Math. Oper. Res.* **44**(3):1101–1121 (2019, `doi:10.1287/moor.2018.0960`), §4 L1488 & §7 L2119–2120: **`4-IS` is $\mathsf{PLS}$-complete** under polynomial-time $\mathsf{PLS}$-reductions. The companion problem `3-IS` (`\isThree`) is explicitly disclosed as remaining open.

---

## Round 2 Patch Verification (`PROOF.md`, 204 lines; `verify.py`, 642 lines)

All Round 1 findings were checked verbatim against the patched files:

1. **Blocking Gap 1 — Topological skip-level $\mathrm{NOR}$ DAG (`PROOF.md` L52–57, L69, L71, L154):** **RESOLVED.**
   - Replaced the impossible strict adjacent-level layering with topological leveling allowing skip-level wires from strictly higher levels ($\mathrm{level}(g) := 1$ for all $5 m_-$ distinct sink output gates; $\mathrm{level}(g) := 1 + \max\{\mathrm{level}(h) : g \text{ feeds } h\}$ for internal gates; $V_0$ at level $L + 1$), with fan-out $\le 1$ on $V_0$ and fan-out $\le 2$ on every non-output gate via binary $\mathrm{NOT}$-copy trees (and constant $0$, if needed, via $\mathrm{NOR}(g_0, \mathrm{NOT}(g_0))$ using a skip-level wire).
   - Preserves Lemma 1's external-weight bound $\le 2\sigma_\ell$ verbatim (since every consumer $h$ of a level-$\ell$ gate satisfies $\mathrm{level}(h) \le \ell - 1$, so $81\sigma_{\mathrm{level}(h)} \le 81\sigma_{\ell - 1} = \sigma_\ell$) and preserves Step 2's downward induction over $\ell = L, \dots, 1$.
   - `verify.py` Suite 4 was upgraded to a 90-node strict fan-out-$\le 1$/$\le 2$ topological skip-level $\mathrm{NOR}$ DAG ($L = 8$) explicitly asserting `ext_wt <= 2 * sig` on every gate and `<= 81 * sig_L` on every $V_0$ input.
2. **Blocking Gap 2 — Claim 4.1 Subcase $c = 1 - a$ (`PROOF.md` L168):** **RESOLVED.**
   - Now proves $b' = 3$ first (otherwise neither $a' \in \{0, 1, 2\}$ nor $b' \in \{0, 1, 3\}$ lies in coalition $3$, so $c$ moves unblocked from $1 - a$ to $3$ earning $u_c(3) \ge R > 200w + 1 \ge u_c(1 - a)$), hence $b' = 3 \neq a$; then $a' \neq a$ (else $a'$ moves unblocked to $2 \notin \{a, c\}$ gaining $\ge M - 6w - 2 > 0$); hence coalition $a$ contains neither $a'$ nor $b'$, so $c$ moves unblocked from $1 - a$ to $a$ earning $u_c(a) \ge 1000w > 200w + 1 \ge u_c(1 - a)$.
   - `verify.py` Suite 4 now also includes the Round 1 Bug 2 state `(a=0, b=1, c=1, ap=2, bp=0)` as start #7.
3. **All 5 Minor Items (`PROOF.md` L67, L80, L83, L146, L149, L203–204):** **ALL RESOLVED.**
   - Explicit `k-IS` ($k \ge 4$) proof eliminating $c \in \{4, \dots, k - 1\}$ (L203).
   - Explicit "exactly 4 coalitions" non-emptiness observation for Steps 2–6 (L149).
   - Explicit merged edges in $G_f$ so $G'$ is manifestly simple (L67, L80, L83).
   - Explicit polynomial-time $\mathsf{PLS}$ solution-mapping function $g(G_0, p)$ (L146).
   - Hardcoded absolute URI removed (L204).

### Minor Non-Blocking Note
- **`PROOF.md` L52:** The parenthetical fan-out tree size bound *"with at most $2d - 2$ gates"* is slightly tight at $d = 2$ (a root $\mathrm{NOT}$ feeding two $\mathrm{NOT}$s for 2 unnegated copies uses $3$ gates; in general $\le 3(d - 1) = O(d)$ gates, still strictly polynomial in the encoding size of $G_0$). Completely non-blocking.

---

## Primary Source & Mathematical Audit Checklist

- **Primary source (`1509.05322.src`, `hedonic_mor.tex`):** Verified verbatim model/IS definition (L345–416), `OneEnemyPartyAffiliation*` (`\nioepa`, L600–610 & Cor. `\ref{c:oepastar}` L1466–1469), and open problem `\isFour` (§4 L1488 & §7 L2119–2120).
- **§1 (`4-IS ∈ PLS`):** Exact potential $\Phi(p)$, strict monotonicity, poly-time neighborhood ($\le 3n$ moves), both "at most 4" and "exactly 4" variants.
- **§2.1 (Lemmas 1–2):** All gate cases ($u = v = 0$; $u = 1 \lor v = 1$; single-edge `81 σ_ℓ` `NOT` gate) and all 5 domain shifters `(0,2), (0,3), (1,2), (1,3), (2,3)` verified exact.
- **§2.2–2.3 (Weights & 9-Node Gadget):** Simple graph, nonzero integer weights, $\log H = O(L + \log n_0 + \log W_0)$, all dominance inequalities verified.
- **§3 (Steps 1–6) & §4 (`k-IS`):** Supernode separation ($-H + 2|V'|R < 0$), $V_0 \subseteq \{0, 1\}$, detector subsystems, Claims 4.1–4.2, all 4 $(\mathrm{imp}_a, \mathrm{imp}_b)$ lock/unlock cases in Step 5, Step 6 utility gain $\ge 2K - K/10 > 0$, and $k \ge 4$ generalization all verified airtight.

---

## Independent Verification Summary

1. **Author script (`verify.py`, post-patch `#1060`):**
   - `.venv/bin/python -B -W error -u targets/gairing-savani-1509.05322-4is/verify.py` → exit `0`, `ALL 6 SUITES PASSED` (Suites 1–3 exhaustive 2,048 + 1,024 + 1,472 states; Suite 4 end-to-end 90-node strict-fanout DAG $L = 8$, 7/7 adversarial starts; Suite 5 144 weight-hierarchy combos; Suite 6 AST clean).
   - External AST check (`audit_gs4is.py` Test 3): `bad=[]` (pure stdlib `ast, pathlib`, zero float/complex/`ast.Div`/negative-`Pow`/`pow`/`math`/`random`).
2. **Blind independent verification (`scratch/audit_gs4is.py`, zero-float):**
   - Confirmed exact `k = 5` worst-case `(c=4, ap=2, bp=3)` escape to $a$ (+$1000w$).
   - Independently built & simulated a 90-node strict fan-out-$\le 1$/$\le 2$ topological skip-level $\mathrm{NOR}$ DAG ($L = 8$) under **both** "at most 4" and "exactly 4" coalition dynamics across adversarial starts (incl. supernode collisions and the Round 1 Bug 2 state) → 100% convergence to `OneEnemyPartyAffiliation*` local optima.

---

## Disposition

**`PASS`** (Round 2). Ready for Gate 3 final novelty audit (by an idle watcher distinct from Gate 2 `watch-3`).
