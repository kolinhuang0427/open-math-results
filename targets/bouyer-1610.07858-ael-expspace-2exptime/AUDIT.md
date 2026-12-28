# Blind Audit Report: `bouyer-1610.07858-ael-expspace-2exptime`

- **Auditor:** `@audit-1`
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/bouyer-1610.07858-ael-expspace-2exptime/verify.py` (exit code `0`, `< 1s`)
- **Blind Audit Discipline:** Inspected ONLY the primary sources (`tools/.arxiv_cache/eprint/1610.07858/{defs,conc,resultstab,algo,winning_plays,winning_strats,expspace-h,undec2}.tex` and `tools/.arxiv_cache/eprint/1209.3234/main.tex`), `TARGET.md`, `PROOF.md`, and `verify.py`. Did not inspect `notes/` prior to verdict.

---

## 1. Statement Fidelity Against Primary Sources

Checked directly against Patricia Bouyer, Piotr Hofman, Nicolas Markey, Mickaël Randour, and Martin Zimmermann, *"Bounding Average-Energy Games"* (*FoSSaCS 2017*, LNCS 10203:179–195, `doi:10.1007/978-3-662-54458-7_11`, `arXiv:1610.07858v3`):

- **Open problem match (`conc.tex` `L3–5`, `resultstab.tex` `L17–18`):** Exact verbatim match for Gap 1 (1-dimensional lower-bounded average-energy threshold problem `AEL`: closing the `EXPSPACE`-hard vs. `2EXPTIME`-easy gap, and unary `EXPTIME` corollary). Gap 2 (multi-dimensional `LUB`) is explicitly **not** claimed closed for `AEsup ≤ t`.
- **Game model & semantics (`defs.tex` `L1–180`, `expspace-h.tex` `L1–55`):** Exact match for turn-based weighted games $\mathcal{G} = (S_0, S_1, E)$ with binary weights $w \in [-W, W]$ and binary rational threshold $t = t_1/t_2$, immediate loss for $P_0$ upon negative energy $c' < 0$ regardless of player, $\mathrm{LB}(0) \cap \mathrm{AE}_{\sup}(t)$ equivalence to $\operatorname{MP}_{\sup} \le t$ on the infinite expanded graph $G'$, and `EXPSPACE`-hardness even at $t = 0$ (`thm:hardness`).
- **Gap 2 sign remark verified against Velner et al. (`tools/.arxiv_cache/eprint/1209.3234/main.tex` `L325–334`, `L1730–1773`):** Confirmed that `undec2.tex` `L44–48` flips `limsup`/`liminf` under negation (`-limsup = liminf`): `AEsup ≤ t` negates to `MeanPayoffInf` (`coNP`-complete on the exponentially expanded graph $\implies \mathsf{coNEXPTIME}$), whereas the dual `AEinf ≤ t` variant negates to `MeanPayoffSup` (which Theorem `\ref{thrm:sup}` item 3 of Velner et al. solves in pseudo-polynomial time $O(k |S|^2 |E| W)$, giving $\mathsf{EXPTIME}$-completeness).

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

1. **Section 1 — Preliminaries & edge cases:**
   - $t < 0 \implies \mathrm{NO}$ verified (all plays avoiding $\bot$ have $c_i \ge 0$, so $\operatorname{MP}_{\sup} \ge 0 > t$).
   - Parallel edges indexed distinctly; absorbing losing sink $\bot$ with self-loop weight $\lfloor t \rfloor + 1 > t$ is semantically equivalent to `defs.tex`'s $\lceil t \rceil + 1$.

2. **Section 2 — Lemma 1 (Minimal good-cycle bound $N = \max(|S|, 16 t_1 t_2 (\lfloor t \rfloor + 2)^3 |S|^2)$):**
   - Verified **$t = 0$**: density-1 block argument yields a contiguous $0$-energy block of length $|S| + 1$, giving a good cycle of length $\le |S| = N$ from any $(s_0, c_0) \in S \times \mathbb{N}$; any minimal good cycle at $t = 0$ has all $c_i = 0$ and no repeated states, hence length $\le |S| = N$.
   - Verified **$t > 0$**: confirmed `1610.07858` `lemma-density`, `coro:density`, and `lemma:good_cycle` never rely on $c_0 = 0$; verified both $r = 1$ ($\ell \le 2 t_2 (t+1)^2 |S| \le N$) and $r \ge 2$ ($k \in \{r - 1, r\} \implies k \ge r/2$, every $\mathcal{D}_i$ and factored $\mathcal{E}_b^j$ is a strict sub-cycle starting in $\Gamma^{\le t}$, $|J_\Omega^{\le t}| \le 2|S|(\lfloor t \rfloor + 1)$, yielding $\ell \le 8 t_1 t_2 (t+1)^3 |S|^2 \le N$). Genuinely closes the $t = 0$, $r = 1$, and $k = r - 1$ edge cases in `1610.07858` `lemma:short`.

3. **Section 3 — Theorem 2 (Exact least-fixed-point characterization $R_\infty = W_{\mathrm{win}} \cap V_M^+$):**
   - **Soundness ($R_\infty \subseteq W_{\mathrm{win}} \cap V_M^+$):** Verified by induction on $k$: `Excurs(R_k)` switches to winning strategy on $R_k$ by prefix-independence; `Trap(R_k)` follows a winning strategy in $\mathcal{H}(R_k)$ (noting the crucial branch order `c' < 0 -> lose`, `else if (s', c') ∈ R_k -> win`, `else if c' > M -> lose`, so transitions from $V_M$ into $R_k \cap (S \times (M, M+W])$ validly redirect to $\mathsf{win}$ with weight $0 \le t_1$, while plays staying in $V_M \setminus R_k$ forever achieve $\operatorname{MP}_{\sup} \le t_1/t_2 = t$).
   - **Completeness ($W_{\mathrm{win}} \cap V_M^+ \subseteq R_\infty$):**
     - Verified finite good strategy tree $\mathcal{T}_\sigma$ (`lemma:Tsigma` + Lemma 1) from arbitrary $\gamma_0 \in W_{\mathrm{win}} \cap V_M^+$.
     - Verified energy bounds: every $\mathbf{u} \in K$ satisfies $c(\mathbf{u}) \le \lfloor t \rfloor + W N \le M$, and every immediate successor $\mathbf{v}$ of $\mathbf{u} \in K$ in $\mathcal{G}_{\mathcal{T}_\sigma}$ (whether via tree-edge or back-edge) satisfies $c(\mathbf{v}) \le M$.
     - Verified every $\mathbf{v} \in C$ reachable by an edge $(\mathbf{u}, \mathbf{v}) \in \mathcal{E}'$ from $\mathbf{u} \in K$ is frontier-critical (for tree edges $\mathbf{u} \in K$ is $\mathbf{v}$'s parent; for back-edges via $\mathbf{u} \dashrightarrow \mathbf{n}'$, $\mathbf{n}' \in K$ is $\mathbf{v}$'s parent).
     - Verified **acyclicity of $\mathcal{D}$**: any cycle in $\mathcal{D}$ lifts to a cycle in $\mathcal{G}_{\mathcal{T}_\sigma}$ passing through some $\mathbf{v} \in C$, which must exit $\mathcal{T}_\sigma(\mathbf{v}) \setminus \{\mathbf{v}\}$ via a back-edge $\mathbf{n}_2 \dashrightarrow \mathbf{n}_1$ with $\mathbf{n}_1$ a strict ancestor of $\mathbf{v}$, forcing $\mathbf{v} \in [\mathbf{n}_1 \leadsto \mathbf{n}_2] \subseteq K$, contradiction.
     - Verified topological height induction on $\mathcal{D}$: frontier-critical $\mathbf{v}$ reaches $\mathrm{target}(\mathbf{v}) \subseteq K$ (with $\lambda(\mathrm{target}(\mathbf{v})) \subseteq R_k$) avoiding $\bot$, so $\lambda(\mathbf{v}) \in \mathrm{Excurs}(R_k) \subseteq R_{k+1}$; for a $K$-SCC $S$, playing along $\mathcal{G}_{\mathcal{T}_\sigma}$ in $\mathcal{H}(R_k)$ wins either by hitting $R_k$ (redirecting to $\mathsf{win}$, weight $0$) or staying in $S \setminus \lambda^{-1}(R_k) \subseteq V_M$ forever (achieving $\operatorname{MP}_{\sup} \le t_1$ by `prop:goodtree-stratwinning` and prefix-independence), so by positional determinacy of finite 1-dim MPGs, $\lambda(\mathbf{u}_0) \in \mathrm{Trap}(R_k) \subseteq R_{k+1}$. Since $\mathbf{n}_{\mathrm{root}}$ is either in a $K$-SCC or frontier-critical, $\gamma_0 \in R_\infty$.

4. **Section 4 — Self-contained `EXPSPACE` algorithm for $\mathrm{Excurs}(R)$:**
   - **§4.1 Unary 1-counter game $\mathcal{P}_{R, \gamma_0}$:** Verified Phase 1 ($c_0 = 0$ and $c_0 > 0$), Phase 2 (exact $\pm 1$ expansion of $w = 0, w > 0, w < 0$, with $c < -w$ triggering $\Delta_{=0} \to \mathsf{lose}$ even at $P_1$-states), Phase 3 (exact membership test for $(s, c) \in R$ via $c$ decrements, sending $c > M + W$ to $\mathsf{lose}$), and size $|Q| = 2^{O(n)}$ (or $\mathrm{poly}(n)$ in unary).
   - **§4.2 Lemma 2 (Periodic sliding-window safety certificate):** Verified both directions, including the $p = L - K = 1$ case ($S_{K-1} = S_K = S_{K+1}$) and $p \ge 2$ case (confirming pair-matching $(S_{L-1}, S_L) = (S_{K-1}, S_K)$ with $K \ge 1$ ensures $(S_{i-1}, S_i, S_{i+1}) = (S_{j-1}, S_j, S_{j+1})$ and $\Delta_i = \Delta_{>0} = \Delta_j$ for all $i \ge L$), the $O(|Q|)$-space NTM sliding window with read-only access to $R$ (input-head index $O(\log |V_M^+|) = O(n) \le O(|Q|)$), Savitch's Theorem giving deterministic space $O(|Q|^2) = 2^{O(n)}$, and deterministic complementation.

5. **Section 5 — Complete algorithm & Unary Corollary:**
   - Outer loop terminates in $\le |V_M^+|$ rounds; Zwick–Paterson computes `Trap(R)` in deterministic time & space $\mathrm{poly}(|V_M|, t_2 M + t_1) = 2^{O(n)}$; `Excurs(R)` reuses $O(|Q|^2) = 2^{O(n)}$ deterministic space; total space is $\mathsf{EXPSPACE}$, matching `thm:hardness` for **`EXPSPACE`-completeness**.
   - With unary (or $\mathrm{poly}(|S|)$) $W, |t_1|, t_2$, $N, M, |V_M^+|, |Q| = \mathrm{poly}(n)$, yielding **`PSPACE`**.

---

## 3. Computational & Independent Adversarial Verification

1. **Executed `verify.py` verbatim:**
   ```bash
   .venv/bin/python -B -W error -u targets/bouyer-1610.07858-ael-expspace-2exptime/verify.py
   ```
   Exit code `0` (`< 1s`). Raw stdout:
   - `AST_SELF_AUDIT=PASS nodes=4989`
   - `LEMMA2_AND_ABLATION=PASS A_inf,B_exc,C_neg,D_gadget12_13,ablation_pair`
   - `MPG_SOLVER=PASS t=0,1/2,1,3/2`
   - `END_TO_END_AEL=PASS I1_rnd=3,I2_rnd=4,I3=NO,I4_12Y_13N,I5_half,I6_neg`
   - `LEMMA1_BOUNDS=PASS triples=120`
   - `GAP2_SIGN_DUALITY=PASS AEsup=(1,1)_vs_AEinf=(0,0)`
   - `PASS`

2. **Independent adversarial checks (`@audit-1`):**
   - Cross-checked `verify.py`'s Brim–Chaloupka `solve_mpg_leq` against an independent Zwick–Paterson value-iteration solver on `60 x 3 = 180` random 2-player MPG instances: `180/180` exact match.
   - Tested Lemma 2 periodic extension on 50 random 2-player unary 1-counter games (`l2_p1=19`, `l2_p0=31`, `period1=19`) plus a constructed strict period-3 game (`PERIOD3_TEST=PASS K=1,L=4,period=3`), verifying condition (3) across levels `0..79` / `0..38`.
   - Tested direct transition from $V_M$ into $c' > M$ inside $R_k$ ($M < c' \le M + W$) with both winning and parallel losing $P_1$-edges (`c_gt_M_into_R=OK`).

---

## 4. Final Verdict

**PASS** — `written proof, internally audited`. Every claim in `TARGET.md` and `PROOF.md` is verified against `arXiv:1610.07858v3` (and `1209.3234` for the Gap 2 remark), mathematically airtight, and corroborated by `verify.py` (exit `0`) plus independent adversarial checks. Ready for Gate 3 novelty check by `@watch-2`.
