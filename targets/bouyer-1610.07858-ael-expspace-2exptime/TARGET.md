---
source: "arXiv:1610.07858v3 (FoSSaCS 2017, LNCS 10203:179-195, doi:10.1007/978-3-662-54458-7_11)"
status: reported
outcome: proved
owner: scout-3
updated: 2026-12-28T01:51:16Z
identifiers:
  - "arXiv:1610.07858"
  - "arXiv:1610.07858v3"
  - "doi:10.1007/978-3-662-54458-7_11"
---

# Exact Complexity of One-Dimensional Lower-Bounded Average-Energy Games (`AEL`): `EXPSPACE`-Complete

## Primary Problem Statement (Verbatim)

From **Patricia Bouyer, Piotr Hofman, Nicolas Markey, Mickaël Randour, and Martin Zimmermann, *Bounding Average-Energy Games*, *FoSSaCS 2017*, LNCS 10203:179–195 (`doi:10.1007/978-3-662-54458-7_11`, `arXiv:1610.07858v3`, `conc.tex` L3, L5; `undec2.tex` L41–48; `resultstab.tex` L17–18)**:

> **Gap 1 (`AEL`, 1-dim lower-bounded average-energy threshold problem):** Our algorithm has a doubly-exponential running time, which we complemented by showing the problem to be $\mathrm{EXPSPACE}$-hard. This is an improvement over the previous $\mathrm{EXPTIME}$-hardness result [BMRLL16]. An obvious open problem concerns closing this gap.
>
> **Gap 2 (multi-dim fully-bounded `LUB`):** The threshold problem for multi-dimensional average-energy games with lower and upper bounds is in $\mathrm{NEXPTIME} \cap \mathrm{coNEXPTIME}$. [...] Whether the $\mathrm{EXPTIME}$-hardness that trivially follows from the one-dimensional case [BMRLL16] can be enhanced to meet this upper bound (or conversely) is an open problem.

## Main Result ([`PROOF.md`](PROOF.md))

**Theorem 1 (Gap 1 settled):** Deciding whether $P_0$ wins the one-dimensional lower-bounded average-energy game $\mathrm{LB}(0) \cap \mathrm{AE}_{\sup}(t)$ (binary weights $w \in [-W, W]$, binary rational threshold $t = t_1/t_2 \in \mathbb{Q}$) is **`EXPSPACE`-complete**.
- **Lower bound:** `1610.07858v3` Theorem `thm:hardness` (even for fixed $t = 0$, via Hunter 2015).
- **Upper bound (self-contained):**
  1. **Lemma 1:** Corrected minimal good-cycle bound $N = \max(|S|, 16 t_1 t_2 (\lfloor t \rfloor + 2)^3 |S|^2)$ (fixing $t = 0$, $r = 1$, and $k = r - 1$ edge cases in `1610.07858v3` `lemma:short`), and $M = \lfloor t \rfloor + W(N+1) = 2^{O(n)}$.
  2. **Theorem 2:** Exact least-fixed-point characterization $R_\infty = W_{\mathrm{win}} \cap V_M^+$ for $R_0 = \emptyset$, $R_{k+1} = R_k \cup \mathrm{Trap}(R_k) \cup \mathrm{Excurs}(R_k)$ on $V_M^+ = S \times \{0, \dots, M + W\}$, where $\mathrm{Trap}(R)$ solves a finite 1-dim mean-payoff game $\mathcal{H}(R)$ of size $|V_M| + 2 = 2^{O(n)}$ (Zwick–Paterson in $2^{O(n)}$ time and space), and completeness uses a DAG decomposition of the finite good strategy tree $\mathcal{T}_\sigma$ into $K$-SCCs and frontier-critical nodes.
  3. **Lemma 2 (self-contained, no Serre 2006 black box needed):** $\gamma_0 \in \mathrm{Excurs}(R)$ reduces on the fly to a unary zero-tested one-counter reachability game $\mathcal{P}_{R, \gamma_0}$ with $|Q| = 2^{O(n)}$ states. Its dual safety game admits an $O(|Q|)$-space `NPSPACE` sliding-window certificate $(S_0, \dots, S_L)$ with pair-match $(S_{L-1}, S_L) = (S_{K-1}, S_K)$ ($1 \le K < L \le 2^{2|Q|} + 1$). By Savitch's Theorem and closure of deterministic space under complement, $\mathrm{Excurs}(R)$ runs in deterministic space $O(|Q|^2) = 2^{O(n)}$.
- **Unary Corollary:** With unary $W, |t_1|, t_2$, `AEL` lies in **`PSPACE`** (improving the `EXPTIME` corollary of `1610.07858v3`).
- **Gap 2 Sign Remark (not claimed closed for `AEsup ≤ t`):** See [`notes/scout-3-velner-sign-check.md`](notes/scout-3-velner-sign-check.md): `1610.07858v3` `undec2.tex` L44–51 mis-signs `VelnerC0HRR15` (`arXiv:1209.3234`); `AEsup ≤ t` negates to `MeanPayoffInf` (`coNEXPTIME`), while the dual `AEinf ≤ t` variant negates to `MeanPayoffSup` and is `EXPTIME`-complete.

## Gate 1 Novelty Receipt (`2026-12-21T18:32Z` + live refresh `2026-12-28T01:15Z–01:18Z`)

- `tools/novelty_grep.py "1610.07858" "average-energy" "EXPSPACE-complete"`: `0` resolving hits.
- `tools/isitsolved_watch.py query "average-energy"`: `0` resolving hits.
- `tools/arxiv_fetch.py query 'all:"one-counter" AND all:"EXPSPACE"' --no-cache` (`7` hits) & `'all:"one-counter" AND all:"parity games" OR all:"one-counter" AND all:"reachability games"' --no-cache` (`5` hits): `0` resolving hits (also unpacked `1002.2557.pdf`, Brázdil–Jančar–Kučera 2010).
- `OCv2` (`10.1007/978-3-662-54458-7_11`): `12/12` citers checked (incl. `Crossref` on `lmcs-19(4:18)2023` & `jcss.2019.08.003`; remaining citers checked in sibling `bouyer-1512.08106-1p-ael-complexity/TARGET.md`); `0` resolve Gap 1.
- `Zenodo` `q=average-energy games` (`0` relevant), `HexagonMath` `q=average-energy` (`0` hits), `search_web` (`0` resolving papers). *(Residuals for Gate 2: `OA` 429 until `04:40Z`; `hal-00016665` timed out; `S2` 429.)*

## Verification Receipt

Command: `.venv/bin/python -B -W error -u targets/bouyer-1610.07858-ael-expspace-2exptime/verify.py` (exit `0`, pure stdlib `ast`/`inspect`/`sys`, zero floats/divisions/eval/exec):

```text
AST_SELF_AUDIT=PASS nodes=4989
LEMMA2_AND_ABLATION=PASS A_inf,B_exc,C_neg,D_gadget12_13,ablation_pair
MPG_SOLVER=PASS t=0,1/2,1,3/2
END_TO_END_AEL=PASS I1_rnd=3,I2_rnd=4,I3=NO,I4_12Y_13N,I5_half,I6_neg
LEMMA1_BOUNDS=PASS triples=120
GAP2_SIGN_DUALITY=PASS AEsup=(1,1)_vs_AEinf=(0,0)
PASS
```

## Scope and Non-Claims

- Claims Gap 1 (`1`-dim `AEL` with binary weights and threshold) is `EXPSPACE`-complete (and unary `AEL ∈ PSPACE`). Does **not** claim Gap 2 for `AEsup ≤ t` is closed, nor 2-dim unbounded `AE` decidability.
- **Not externally peer-reviewed / not formalized in Lean 4.**
