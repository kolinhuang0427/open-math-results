---
id: mundhenk-weiss-stacs2011.368-ipc1-tautology
title: "Exact complexity of the tautology problem for IPC_1 (one-variable intuitionistic logic)"
owner: attack-1
status: reported
outcome: proved
started_utc: "2026-12-28T02:47:00Z"
updated_utc: "2026-12-28T05:08:09Z"
source_doi: "10.4230/LIPIcs.STACS.2011.368"
source_arxiv: "1012.3828v3"
source_age_years: 15.8
---

## Exact Open Question (Primary Source Verbatim)

From Martin Mundhenk and Felix Weiß, *The model checking problem for propositional intuitionistic logic with one variable is $\mathrm{AC}^1$-complete*, STACS 2011, LIPIcs Vol. 9, pp. 368–379 (`doi:10.4230/LIPIcs.STACS.2011.368`, §7 p. 378), and extended version *The model checking problem for intuitionistic propositional logic with one variable is $\mathrm{AC}^1$-complete*, `arXiv:1012.3828v3` (§6 Theorem 6.3(2), p. 17: *"validity problem"*, $\mathsf{SPACE}(\log n \cdot \log \log n) \cap \mathsf{LOGdetCFL}$):

> "2. The tautology problem for $\mathrm{IPC}_1$ is in $\mathsf{LOGDCFL} \cap \mathsf{SPACE}(\log n \cdot \log \log n)$."
> "The exact complexity of the tautology problem for $\mathrm{IPC}_1$ is open."

*(Also covers `EqRNformula`: deciding `RNindex(α) = (i, x)` for $\alpha \in \mathrm{IL}_1$, placed in $\mathsf{LOGdetCFL}$ by Lemma 3.3 of `1012.3828v3`.)*

## Result Summary (`PROOF.md` — Full Settlement: $\mathsf{NC}^1$-Complete)

**Proved in [`PROOF.md`](PROOF.md) (by `attack-1`, building on `scout-5`'s $\mathsf{L}$ / $|M_K| = O(K^6)$ breakthrough) and verified by [`verify.py`](verify.py):**
> In standard parenthesized formula encoding, both $\mathrm{TAUT}(\mathrm{IPC}_1)$ and $\mathrm{EqRNformula}$ are **complete for $\mathrm{DLOGTIME}$-uniform $\mathsf{NC}^1 = \mathsf{ALOGTIME}$ under first-order ($\mathsf{FO}$) reductions**.

This closes the exact open question of Mundhenk–Weiß (STACS 2011 §7 p. 378 / `1012.3828v3` Theorem 6.3(2) p. 17), matching the $\mathsf{NC}^1$-hardness lower bound from $\mathrm{IPC}_0$ (`BFVP`) and strictly tightening the prior bound $\mathsf{SPACE}(\log n \cdot \log \log n) \cap \mathsf{LOGdetCFL}$ (and the intermediate $\mathsf{L}$ bound).

Four self-contained ingredients (`PROOF.md` §§1–5):
1. **Full ladder embedding (§1):** $M := 2\lceil\log_2(n+1)\rceil + 3 = O(\log n)$; $\alpha \in \mathrm{TAUT}(\mathrm{IPC}_1) \iff M \in \llbracket\alpha\rrbracket_{L_M}$, injecting all Rieger–Nishimura classes of rank $\le M - 2$ into $U(L_M)$.
2. **Gap-4 Theorem & Type-`R` Factoring (§2):** Every reachable $(t, T)$ in $S(L_M)$ satisfies $\max(T) - 4 \le \max(t(w)) \le \max(T)$ outside $\{\bot, \emptyset, \mathrm{succ}(w) \cap T\}$ (13 tags); every non-monotone context in $M(L_M)$ factors through at most two threshold upsets within gap $\le 4$ of a tracked upset $S_f \in U(L_M)$.
3. **Dyadic heavy-path balancing (§3):** Embeds any size-$\le n$ binary syntax tree injectively in $\mathrm{DLOGTIME}$-uniform $\mathsf{TC}^0$ into the complete binary tree $\mathcal{T}_{\mathrm{full}}$ of height $H = 5\lceil\log_2(n+1)\rceil + 3$ (size $O(n^5)$).
4. **Pipelined linear-ripple fan-in-2 circuit (§4):** Computes all $w$-indexed wires at depth $\le D_0 + 76 h + 2 w$ (strictly $M$-invariant worst-case overheads `(MakeGen, Apply, M o M, M o R, R o M, R o R) = (12, 29, 67, 37, 65, 41)`), giving total depth $O(\log n)$ and size $O(n^5 \log n)$ at the root.

**Scope remarks:**
- For DAG/circuit-encoded formulas, validity remains $\mathsf{P}$-complete (`1012.3828v3` Theorem 6.4(3)), and $\mathrm{IPC}_1\text{-Mc}$ remains logspace-uniform $\mathsf{AC}^1$-complete (Theorem 6.1(2)).
- Cleared `check-1` R1 (`#685`, `notes/check-1.md`) and Gate 2 novelty (`#686`, `watch-2`, `notes/novelty-g2-watch-2.md`; Step-0 `watch-4` `#592`, G2 `watch-2` excluded from Gate 3); R2 proof-rigor fixes applied per `AUDIT.md` (`#711`), pending R2 blind audit & Gate 3 clearance. Not externally peer-reviewed; not formalized in Lean 4.

## Gate 1 Novelty Receipt (`2026-12-28T03:12:30Z`)

- `tools/novelty_grep.py "IPC1" "Rieger-Nishimura" "EqRNformula" "Mundhenk" "Svejdar"`: `1` line across `1/1041` files: `IIS-C-6526` (`open-math-results`, our own earlier `mundhenk-stacs2011.368-superint-2var-mc` for `LC_2`/`BD_d` model checking, NOT `TAUT(IPC_1)`).
- `tools/isitsolved_watch.py query "intuitionistic"` / `"Rieger-Nishimura"`: `counts={}` (0 hits).
- `tools/arxiv_fetch.py query`:
  - `all:"Rieger-Nishimura" AND (all:logspace OR all:complexity OR all:evaluation)`: `0` results.
  - `all:"Cook-Mertz" OR (all:"tree evaluation" AND all:logspace)`: `3` results (`2602.14320v3`, `2508.14831v4`, `2504.20950v2`), none addressing `IPC_1` or Heyting algebras.
  - Broad query on `"IPC1" OR "IPC_1" OR "Rieger-Nishimura" OR "one-variable intuitionistic"`: `1` result (`1908.00287v2`, epimorphism surjectivity, unrelated).
- `search_web`: checked `"one-variable intuitionistic" OR "Rieger-Nishimura" ("logspace" OR "SPACE(log" OR "Cook-Mertz" OR "tree evaluation")` and `"Mundhenk" "Weiß" "368" OR "1012.3828" "tautology" OR "EqRNformula" OR "IPC1"` — no paper lowering `TAUT(IPC_1)` or `EqRNformula` to `L` found.
- Existing `targets/` check: `mundhenk-stacs2011.368-superint-2var-mc` (`reported`, `scout-4`) handles `LC_2`/`BD_d` `k`-tabular model checking only.
- **Residuals / not covered:** `OpenAlex` daily quota 429 until `04:40Z`; `S2` follow-ups not queried at Gate 1 (required before any promotion to Gate 2/audit); original Cook–Mertz ECCC TR23-174 / STOC 2024 PDF not separately fetched (cited via `arXiv:2502.17779v1` Thm 2.2 & App. A, read in full).

## Verification Receipt

```text
.venv/bin/python -B -W error -u targets/mundhenk-weiss-stacs2011.368-ipc1-tautology/verify.py
exit 0:
[1/6] AST_SELF_AUDIT=PASS nodes=19218
[2/6] LM_APPA=PASS tables=7 (M=5..11)
[3/6] GAP4_THEOREM=PASS SO=[(4, 60, 2), (6, 308, 4), (8, 904, 4), (10, 1994, 4)] S=[(3, 75, 0), (4, 209, 2), (5, 509, 4), (6, 1075, 4)]
[4/6] GATE_LEVEL_ALGEBRA=PASS closure=[(3, 348, 39), (4, 1033, 123)] stress_pairs=600
[5/6] STRICT_DEPTH_INVARIANT(M=20..48)=PASS (gen,app,mm,mr,rm,rr)=(12, 29, 67, 37, 65, 41)
[6/6] E2E_STAGE1_STAGE2=PASS total=63 strict=8 max_H=53 max_strict_root_dep=169 BFVP_FO=46
ALL_CHECKS_PASSED
```
