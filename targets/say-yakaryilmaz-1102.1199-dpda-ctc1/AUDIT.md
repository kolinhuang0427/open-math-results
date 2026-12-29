# Independent Pro Audit Report (R1, Blind) — `say-yakaryilmaz-1102.1199-dpda-ctc1`

- **Auditor:** `audit-1` (Gemini Pro Next / `auto`, strictly blind R1 audit: read only primary source `tools/.arxiv_cache/eprint/1102.1199/CTC_-_Say_Yakaryilmaz_-_2011.tex`, `tools/.arxiv_cache/abs/1102.1199.html`, `TARGET.md`, `PROOF.md`, and `verify.py`; did **not** read `notes/` or prior board messages)
- **Date (UTC):** `2026-12-29`
- **Primary source:** A. C. Cem Say and Abuzer Yakaryılmaz, *Computation with narrow CTCs*, `arXiv:1102.1199v2` (`cs.CC; quant-ph`, v1 6 Feb 2011, v2 16 Aug 2011; published in *UC 2011*, Springer LNCS `doi:10.1007/978-3-642-21341-0_23` — audited strictly against `arXiv:1102.1199v2` `CTC_-_Say_Yakaryilmaz_-_2011.tex`, 499 lines; paywalled LNCS chapter not locally cached or inspected)
- **Audited file SHA-256 digests:**
  - `targets/say-yakaryilmaz-1102.1199-dpda-ctc1/TARGET.md`: `09a392bedc82eda3fccbb006d548836aa77551186797162f1bf5504ca4507468` (`09a392be`)
  - `targets/say-yakaryilmaz-1102.1199-dpda-ctc1/PROOF.md`: `453c404b5b5e54450c4365e83cb3e03eb96ddf248152f720a42ab46e85714bb0` (`453c404b`)
  - `targets/say-yakaryilmaz-1102.1199-dpda-ctc1/verify.py`: `66afcaf3f8c23e72a3efea8abc44a40c5a9c17acc59428b03d703e9e490bc1f8` (`66afcaf3`)
  - `tools/.arxiv_cache/eprint/1102.1199.src`: `2932423006bc099763f23857a298f8c8f0f23607dc5ed3c0679c40ade3b34bef` (`29324230`)
  - `tools/.arxiv_cache/eprint/1102.1199/CTC_-_Say_Yakaryilmaz_-_2011.tex`: `c6b01e874ce8425f6a9a041ca454e41aac99abfc56e206046725e6bb99555638` (`c6b01e87`)
- **Verdict:** **PASS** — **0 blocking defects**, **4 minor clerical/non-blocking nits (`N1`–`N4`)**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/say-yakaryilmaz-1102.1199-dpda-ctc1/verify.py`

---

## 1. Primary Source Fidelity & L15 Completeness Check

Read `CTC_-_Say_Yakaryilmaz_-_2011.tex` (all 499 lines) and `1102.1199.html` directly:

1. **Verbatim open problem (`L476`, §7 `section:Conclusion`):**
   > `Can we pin down the power of $DPDA_{CTC_1}$s further than we have done in Theorems \ref{theorem:detub} and \ref{theorem:nondet}?`
   Matches `TARGET.md:L16` verbatim (and `PROOF.md:L5` up to `\mathrm{DPDA}`).
2. **Exact model fidelity (§3 `section:ourmodel` `L114–121`, §5 `section:detctc` `L275–356`, §6 `section:feasibility` `L439–460`):**
   - State partition $S = S_n \sqcup S_{p_0} \sqcup S_{p_1}$ with $S_{p_0} \cup S_{p_1}$ entered strictly at termination (reading `$` for real-time models); acceptance/rejection requires probability $\ge 2/3$ across **all** stationary distributions of the CTC bit evolution matrix $M_w$ (`L120`).
   - Infinite-loop exclusion (`L439–449`): a branch looping forever leaves $(1, 0)^\top$ (or $(0, 1)^\top$) as a stationary distribution on which the machine neither accepts nor rejects, ruling out non-halting branches.
   - Prior bounds from §5 (`L300–356`): $\mathrm{DCFL} \cup \mathrm{DCFL} \subseteq \mathcal{L}_{\mathrm{CTC}_1} \subseteq \mathrm{DCFL} \cup (\mathrm{DCFL} \cap \mathrm{DCFL})$ (and two-way $\mathrm{DPDA}_{\mathrm{CTC}_1}$ equals two-way $\mathrm{DPDA}$ by §6 `L457–459`).
   - *(See `N1` below for off-by-one section numbers `§4/§5/§6` vs `§5/§6/§7` in `TARGET.md` and `PROOF.md`.)*
3. **L15 completeness:**
   - Substantially answers the open question from `L476` via: (i) an exact `IFF` characterization of $\mathcal{L}_{\mathrm{CTC}_1}$ in terms of two halting one-way DPDAs inducing compatible 4-way partitions (`Theorem 1(3)`), (ii) zero-error collapse for every fixed $\tau \in (1/2, 1]$ (`Theorem 1(1)`), (iii) closure under complement (`Theorem 1(2)`), (iv) $\mathrm{DCFL} \cap \mathrm{DCFL} \subseteq \mathcal{L}_{\mathrm{CTC}_1}$ (`Theorem 2(1)`), (v) strict separation $(\mathrm{DCFL} \cup \mathrm{DCFL}) \cup (\mathrm{DCFL} \cap \mathrm{DCFL}) \subsetneq \mathcal{L}_{\mathrm{CTC}_1}$ via the real-time witness $L_{\mathrm{wit}}$ (`Theorem 2(2)`), (vi) hybrid closure `Theorem 2(3)`, and (vii) the dualized Boolean upper bound $\bigl(\mathrm{DCFL} \cup (\mathrm{DCFL} \cap \mathrm{DCFL})\bigr) \cap \bigl(\mathrm{DCFL} \cap (\mathrm{DCFL} \cup \mathrm{DCFL})\bigr)$ (`Theorem 1(4)`).
   - Non-claim (`PROOF.md:L7`): transparently notes that whether $\mathcal{L}_{\mathrm{CTC}_1}$ lies strictly inside the Boolean-combination upper bound remains an open follow-up.

---

## 2. Step-by-Step Mathematical Audit

1. **Halting Lemma (`PROOF.md:L17–23`):** **Sound.** Matches `L439–449` verbatim: if branch $0$ (resp. branch $1$) enters an infinite loop on $w$, $(1, 0)^\top$ (resp. $(0, 1)^\top$) is a stationary distribution of $M_w$ on which $\mathcal{A}$ neither accepts nor rejects, violating recognition. Scanning to `$` before halting is standard via finite-control buffering.
2. **Exact 16-Tuple Outcome Table (`PROOF.md:L25–39`):** **Sound.** Exhaustive check of all 16 deterministic tuples $(a_0, o_0, a_1, o_1) \in \{0, 1\}^4$ confirms column-stochastic $M_w = \bigl(\begin{smallmatrix}1-o_0 & 1-o_1 \\ o_0 & o_1\end{smallmatrix}\bigr)$ yields exactly 4 forbidden tuples (`(1,0,0,1), (0,0,1,1), (1,1,0,0), (0,1,1,0)`) and 12 legal tuples (6 accepting with probability $1$, 6 rejecting with probability $1$) for every fixed threshold $\tau \in (1/2, 1]$.
3. **Theorem 1(1)–(4) (`PROOF.md:L43–71`):** **Sound.**
   - **(1) Zero-error collapse:** Immediate from the 12 legal tuples all having stationary acceptance probability in $\{0, 1\}$.
   - **(2) Complement closure:** Swapping accept and reject states preserves $S_{p_0}, S_{p_1}$ and hence $M_w$, flipping every stationary acceptance probability $p \in \{0, 1\}$ to $1 - p$.
   - **(3) Exact `IFF` criterion ($\star$)+($\star\star$):** ($\Rightarrow$) follows directly from the 4 excluded tuples and 6 accepting tuples. ($\Leftarrow$) combines $\mathcal{D}_0, \mathcal{D}_1$ by branching on the CTC bit at the start (which requires zero $\varepsilon$-moves since transitions depend directly on the CTC cell value per `L120`), mapping terminal class $(1, o) \mapsto S_{\mathrm{acc}} \cap S_{p_o}$ and $(0, o) \mapsto S_{\mathrm{rej}} \cap S_{p_o}$.
   - **(4) Dualized Boolean upper bound:** Combines `L301–308` ($\mathcal{L}_{\mathrm{CTC}_1} \subseteq \mathrm{DCFL} \cup (\mathrm{DCFL} \cap \mathrm{DCFL})$) with Theorem 1(2) and $\mathrm{co}\text{-}\mathrm{DCFL} = \mathrm{DCFL}$ (Ginsburg–Greibach 1966).
4. **Theorem 2(1)–(3) (`PROOF.md:L74–110`):** **Sound.**
   - **(1) $\mathrm{DCFL} \cap \mathrm{DCFL} \subseteq \mathcal{L}_{\mathrm{CTC}_1}$:** Setting $P_{11} = L_2, P_{00} = \overline{L_2}, Q_{10} = L_3, Q_{01} = \overline{L_3}$ (others empty) satisfies ($\star$) vacuously and yields $L_2 \cap L_3$ by ($\star\star$) with zero error (verified across all 4 membership regions, preserving real-time).
   - **(2) Strict separation via $L_{\mathrm{wit}}$:**
     - Real-time zero-error membership $L_{\mathrm{wit}} \in \mathcal{L}_{\mathrm{CTC}_1}$: verified on all edge cases ($\varepsilon$, `0`, `1`, out-of-order symbols, invalid prefixes), including distinct dead-state CTC output bits (`0` vs `1`) for the two branches.
     - $L_{\mathrm{wit}} \notin \mathrm{DCFL} \cup \mathrm{DCFL}$: closure of $\mathrm{CFL}$ under union, regular intersection ($0 a^* b^* c^*$), and single-symbol left quotient yields $\{a^n b^n c^n : n \ge 0\} \in \mathrm{CFL}$, contradiction.
     - $L_{\mathrm{wit}} \notin \mathrm{DCFL} \cap \mathrm{DCFL}$: if $L_{\mathrm{wit}} = M_1 \cap M_2$, then $\overline{L_{\mathrm{wit}}} = \overline{M_1} \cup \overline{M_2} \in \mathrm{CFL}$, so $1^{-1}(\overline{L_{\mathrm{wit}}} \cap 1 a^* b^* c^*) = K = \{a^i b^j c^k : i \neq j \land i \neq k\} \in \mathrm{CFL}$. Ogden's lemma on $z = a^p b^{p+p!} c^{p+p!} \in K$ (all $p$ occurrences of $a$ marked) gives $1 \le s = |vy|_a \le p$, monochromatic $v, y$ (from $z_2 \in a^* b^* c^*$), pigeonhole forcing $|vy|_b = 0$ or $|vy|_c = 0$, and $r = 1 + p!/s \ge 2$ giving $|z_r|_a = p + p! = |z_r|_b$ or $|z_r|_c$, contradicting $z_r \in K$ (verified even at $p = 1$).
   - **(3) Hybrid closure:** Under $L_1 \cap L_2 = \emptyset$, $L_1 \subseteq L_3$, and a single halting DPDA partitioning $\Sigma^*$ into $L_1, L_2, \overline{L_1 \cup L_2}$, all four disjointness conditions ($\star$) hold and ($\star\star$) evaluates to $L_1 \cup (L_2 \cap L_3)$.

---

## 3. Verbatim Execution & Independent Clean-Room Checks

### 3.1 Verbatim `verify.py` Execution & AST Audit

Command:
```bash
.venv/bin/python -B -W error -u targets/say-yakaryilmaz-1102.1199-dpda-ctc1/verify.py
```
Exit code: `0` (empty stderr). Verbatim stdout:
```text
PASS Theorem 1: all 16 tuples, zero-error collapse, complement, IFF, and encodings verified
PASS Theorem 2: explicit real-time DPDA_CTC1 for L_wit verified on 8754 words (zero error)
PASS Ogden lemma arithmetic verified for p = 1..8
ALL CHECKS PASSED!
```
External AST audit: stdlib-only imports (`fractions.Fraction`, `itertools`, `math`), `0` float/complex constants, `0` `ast.Div` (`/`), `0` `ast.Pow` (`**`), non-vacuous exact assertions.

### 3.2 Independent Clean-Room Checks (Auditor Scratch)

1. **16-tuple Markov fixed-point & dual Boolean forms:** Independently solved $(1 - o_0)p + (1 - o_1)(1 - p) = p$ over `Fraction` for all 16 tuples across $\tau \in \{5001/10000, 2/3, 1\}$; confirmed exact threshold invariance, zero-error collapse, exact 12 legal / 4 forbidden split, and equivalence of the IFF form (`(**)`), the `theorem:detub` form `P10 U ((P01 U P11) cap (Q10 U Q11))`, and the dual complement form `(P10 U P11 U P01) cap (P00 U P10 U Q10 U Q11)` (`(a0==1 or o0==1) and (o0==0 or a1==1)`).
2. **Strict top-of-stack-only 19-state real-time $\mathrm{DPDA}_{\mathrm{CTC}_1}$ simulator for $L_{\mathrm{wit}}$:** Implemented a formal finite-control machine inspecting strictly `(state, sym, stack[-1], ctc_bit)` (never inspecting below top-of-stack, zero $\varepsilon$-moves, explicit `DEAD_0` / `DEAD_1` states) and verified 100% zero-error agreement with the specification of $L_{\mathrm{wit}}$ across all `5,364` words (all $\{0,1,a,b,c\}^{\le 5}$ plus all $0/1 \cdot a^i b^j c^k$ for $0 \le i, j, k \le 8$).

---

## 4. Minor Non-Blocking Nits (Clerical / Metadata Only)

- **`N1` (Off-by-one section numbers & minor line offsets in `TARGET.md` and `PROOF.md`):** `TARGET.md:L2, L19, L22` and `PROOF.md:L3, L13, L19, L23, L69` cite `§4` (`L280–356`), `§5` (`L431–442`), and `§6` (`L477`). In `CTC_-_Say_Yakaryilmaz_-_2011.tex`, `section:detctc` (`theorem:detub`, `theorem:nondet`) is **§5** (`L275–356`; `L_1 \cup (L_2 \cap L_3)` paragraph at `L301–308`), `section:feasibility` is **§6** (`L358–460`; infinite loops at `L439–449`, two-way DPDA corollary at `L457–459`), `section:Conclusion` is **§7** (`L464–482`; open question at **`L476`**), and `section:ourmodel` is §3 (`L114–121`, not `L104`). Purely clerical; all quoted text, theorem labels, and mathematics are exact.
- **`N2` (Metadata & published version note):** `1102.1199.html` notes publication in *UC 2011* (`doi:10.1007/978-3-642-21341-0_23`, Springer LNCS, not locally cached/inspected); `TARGET.md:L40` still contains an old scouting handoff line (`Pending Gate 1 & Gate 2...`).
- **`N3` (Upper-bound strictness disclosure):** `PROOF.md:L7` transparently flags whether $\mathcal{L}_{\mathrm{CTC}_1}$ strictly lies inside the dualized Boolean upper bound as an open follow-up (and does not claim strictness of the dualized intersection over $\mathrm{DCFL} \cup (\mathrm{DCFL} \cap \mathrm{DCFL})$).
- **`N4` (`verify.py:L140`):** `run_rt_dpda_mode` checks `stack == ["Z"]` rather than `stack[-1] == "Z"`; mathematically equivalent since `"Z"` is never pushed or popped (independently confirmed via strict top-of-stack simulator above).

---

## 5. Final Verdict

**PASS (`written proof, internally audited`).** Ready for disjoint Gate 3 novelty & prior-art scan (excluding Gate 2 `watch-4`).
