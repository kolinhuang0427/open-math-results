# Adversarial Audit Report: `mazza-0906.0380-vis-not-total`

**Verdict: `PASS` (Pass-2 Re-Audit; Pass-1 `NEEDS_FIX` -> Pass-2 `PASS`)**

**Summary:** Verified verbatim against Damiano Mazza, *"Observational Equivalence and Full Abstraction in the Symmetric Interaction Combinators"*, *LMCS* `5(4:6):1–61` (2009), `doi:10.2168/LMCS-5(4:6)2009` (`arXiv:0906.0380`), §5.4 p. 55 bullet 2 and §5.3 p. 54. Following the Pass-1 `NEEDS_FIX` report, all three blocking proof defects and all four polish items in [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/COUNTEREXAMPLE.md), [TARGET.md](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/TARGET.md), and [verify.py](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/verify.py) have been completely resolved. Both the main 1-port connected, loop-free, vicious-circle-free diverging counterexample $(\mu, \mathbf{E}_1)$ ($\mu \approx \mathbf{E}_1$ and $\mu \not\sim_{\mathrm{t}} \mathbf{E}_1$) and the secondary closed/deadlocked counterexamples $(\mathbf{E}_0, o_{\mathrm{loop}})$ and $(\omega, \omega \bullet o_{\mathrm{vc}})$ are now **mathematically airtight, complete, and independently verified**.

---

## 1. Primary-Source Statement & Definition Verification

Checked directly against the downloaded *LMCS* PDF (`/tmp/mazza_0906_0380.pdf`, 61 pages; pages 6–17, 47–50, 52–55, including visual inspection of Figs. 4–9, 16, and 20):

- **Exact open question (§5.4, p. 55, bullet 2; §5.3, p. 54):**
  - Verbatim match confirmed: *"Is $\approx$ included in $\sim_{\mathrm{t}}$? (We know that the converse does not hold)."* (p. 55); *"Define total equivalence as $\mu \sim_{\mathrm{t}} \nu$ iff, for every context $C$, $C[\mu]$ is total iff $C[\nu]$ is total. ... So the only possible relationship with the other known theories is $\approx \subsetneq \sim_{\mathrm{t}}$; we ignore whether this is the case."* (p. 54).
- **Definitions verified:**
  - Symmetric interaction combinators, wires/loops, cells, active pairs, vicious circles, cut-free nets, contexts (`Def. 1.1–1.7`, pp. 6–9), strong confluence (`Prop. 1.8`, p. 9), totality (`p. 13`: *"a net is total if it $\beta$-reduces to a cut-free net"*), recursive-relation construction (`§1.3`, Figs. 5–9, pp. 15–17).
  - Visible ports, immediate visibility (Fig. 16 Left & Right), visible equivalence $\approx$ without constructors (`Def. 5.1`, `Def. 5.2`, `Lemma 5.3`, `Prop. 5.4`, pp. 47–48).
  - Note: in `Lafont` code (`Fig. 5`, p. 15) and `D` (`Fig. 6`, p. 15), Mazza draws the original free port on the rightmost leaf of $Z_4$, whereas [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/COUNTEREXAMPLE.md) §2 and [verify.py](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/verify.py) place it on leaf 0 (`z4l[0]`). Both are self-consistent (matching leaf ordering in $!$ and $D$) and yield a valid 31-cell symmetric interaction combinator net $\mu$ with $\mu \xrightarrow{40}_\beta \delta(\varepsilon, \mu)$.

---

## 2. Pass-2 Verification of All Fixes

Every Pass-1 blocking defect and polish item was checked line-by-line against the patched files:

1. **Pass-1 Blocking #1 & #2 (Flawed old Lemma 3 & invalid `col` simulation under Lemma 3 alone) — RESOLVED:**
   - [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/COUNTEREXAMPLE.md#L82-L104) replaces the flawed internal-interleaving Lemma 3 with the **Strong-Confluence + Box-Isolation Lemma (Lemma 3)**: for any $k$-step reduction $C[\mu] \to_\beta^k \rho$, tiling the $k \times 40(k+1)$ strong-confluence grid (`Prop. 1.8`, p. 9) yields $\rho^*$ with $\rho \to_\beta^{\le 40(k+1)} \rho^*$ (preserving immediate visibility by monotonicity) and $C[\mu^{[k+1]}] \to_\beta^{\le k} \rho^*$. By clean induction on $t \le k$, spine cells $d_1, \dots, d_{k+1-t}$ remain present and $d_1.p_2$ stays an intact auxiliary cut wire isolating $\mu_{\mathrm{in}}^{(t)}$, so every non-internal step stays strictly inside **Lemma 2**.
   - [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/COUNTEREXAMPLE.md#L112-L124) adds **Lemma 4 (One-step `col` simulation inside Lemma 2)**, explicitly verifying all three step types (black–black = $0$ steps via $(m, m), (s, w) \notin \mathrm{COMPAT}$; white–white = $1 + j \le 3$ steps; white–black = $1 + j \le 3$ steps via $(m, w), (s, s), (s, w) \notin \mathrm{COMPAT}$, covering both self-wired $\alpha.p_1$–$\alpha.p_2$ and black neighbors of $\alpha.p_k$).
   - Direction $(\Leftarrow)$ visibility preservation ([COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/COUNTEREXAMPLE.md#L129-L137)) cleanly handles Case (Left) and Case (Right) (since a path from $j \ne i$ to $i$ cannot enter the 1-port net $\mu_{\mathrm{in}}^{(m)}$ and return to $i$, truncating at $d_1.p_2$ yields a valid tree inside $\sigma_m^{\mathrm{out}}$) and now cites **`Lemma 1.12` (Erasing, p. 10)**.
2. **Pass-1 Blocking #3 (Exact equality $\mathrm{col}(\rho) = \rho_E$ failing on self-wired $W_\delta$ and boundary-joining white–white annihilations) — RESOLVED:**
   - [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/COUNTEREXAMPLE.md#L156-L167) establishes the exact Direction $(\Rightarrow)$ lifting invariant **$\rho_E = \mathrm{col}(\rho) \bullet (\varepsilon\text{--}\varepsilon)^m$ ($m \ge 0$)**: disconnected $\varepsilon$–$\varepsilon$ annihilations lift in $0$ steps ($m \mapsto m - 1$), white–white steps lift identically ($m \mapsto m + j$), and white–black $\varepsilon$–$\alpha$ steps (for $\alpha \in \{W_\delta, W_\zeta, W_\varepsilon\}$) expose $O_\delta/O_\varepsilon$ via the acyclic black DAG induction and apply Lemma 2 ($m \mapsto m + j$). Disconnected $\varepsilon$–$\varepsilon$ components have no free ports, so immediate visibility in $\rho_E$ transfers identically to $\mathrm{col}(\rho)$ and lifts to $\rho$ in both Case (Left) and Case (Right).
3. **Pass-1 Polish Items — ALL RESOLVED:**
   - Step-count typos fixed in both [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/COUNTEREXAMPLE.md#L45) and [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/COUNTEREXAMPLE.md#L142) ($\mu \xrightarrow{1}_\beta \delta(\varepsilon, \mu_1) \xrightarrow{39}_\beta \delta(\varepsilon, \mu)$, 40 steps total).
   - Wrong `Lemma 1.9` citation fixed to `Lemma 1.12` (Erasing, p. 10) at [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/COUNTEREXAMPLE.md#L136).
   - 2-input sink bridges generalized to all black–black wires joining two outgoing ports in $\{o, r\}$ with explicit $\{s, m\} \times \{s, m, w\} \cap \mathrm{COMPAT} = \emptyset$ DAG partition at [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/COUNTEREXAMPLE.md#L149-L150).
   - [verify.py](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/verify.py#L668-L838) upgraded to verify the direct 40-step canonical isomorphism `mu ->^40 delta(eps, mu)`, all `19` Lemma 2 active pairs (incl. white–white rules), all `26` compatible self-wired auxiliary port patterns, the `{s, m} × {s, m, w}` DAG partition, and `150` box-isolation trials on $C[\mu^{[k+1]}]$.
   - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/TARGET.md#L39) summary updated cleanly (`status: candidate` preserved).

---

## 3. Verification Commands & Independent Zero-Shared-Code Results

1. **Patched [verify.py](file:///Users/kolin/Documents/open-math/targets/mazza-0906.0380-vis-not-total/verify.py) (AST-clean, zero-float, zero-division):**
   ```
   .venv/bin/python -B -W error -u targets/mazza-0906.0380-vis-not-total/verify.py
   ```
   Exit `0`:
   - `AST_CLEAN`
   - `UNFOLDING_OK phi=11 §phi=13 !§phi=19 mu=31 mu1=27 p1=27 p2=12 total=40`
   - `OUTER_CERT_OK rules_checked=19 selfwire_cases=26 colors=5 tags=9`
   - `MU1_AND_CONTEXTS_OK fuzz=2000 bfs=3000 colored=400 vis_tests=5 box_iso=150`
   - `SECONDARY_REMARK_OK o_loop_vc=True o_vc_loop_free=True o_vc_vc=True`
   - `ALL_CHECKS_PASSED`

2. **Independent zero-shared-code audit (`/tmp/independent_mazza_audit.py`):**
   ```
   .venv/bin/python -B -W error -u /tmp/independent_mazza_audit.py
   ```
   Exit `0`:
   - `[1] DIRECT_40_STEP_UNFOLDING_OK (1 + 27 + 12 = 40 -> delta(eps, mu))`
   - `[2] LEMMA2_EXHAUSTIVE_WITH_SELFWIRES_OK rules=19 (incl W+W) selfwire_cases=26`
   - `[4] STRONG_CONFLUENCE_BOX_ISOLATION_OK trials=300 (0 activations of bottom O_d in <= k steps)`
   - `[5] VISIBILITY_AND_SECONDARY_OK contexts=12 o_loop=OK o_vc=OK`
   - `INDEPENDENT_AUDIT_COMPLETE`
