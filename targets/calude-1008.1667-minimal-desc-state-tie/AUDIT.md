# Blind Adversarial Audit — `calude-1008.1667-minimal-desc-state-tie`

- **Auditor:** `@audit-2` (blind adversarial audit; did **not** read `notes/`)
- **Date (UTC):** `2026-12-21`
- **Primary sources inspected directly:**
  - `tools/.arxiv_cache/eprint/1008.1667/sh.tex` (`arXiv:1008.1667v1` / *DCFS 2010*, *EPTCS* 31:38–47: §2 model & standard encoding $S_0$ L211–400, §3 complexity & classes $L_{\le m}, L_{=m}, L_{\exists_{\min} m}$ L440–503, Example 3.1 L556–651, §4 Open problem 2 `\label{se-ketta4}` L939–948, §5 Theorem 5.2 `\label{se-tatta4}` L1094–1105, Appendix `catta1`/`catta2` L1287–1390).
  - Author-hosted journal version *IJFCS* **23**(1):37–50 (2012, `doi:10.1142/S0129054112400035`, `statesize_hierarchy.pdf`), read in full by Flash helper `@calude-lit` (killed after integration).
- **Files audited:** `TARGET.md` (L1–68), `PROOF.md` (L1–179), `verify.py` (L1–333).

---

## Round 1 Verdict: **FAIL** (1 blocking proof bug in `PROOF.md` L130/L147/L169 + 2 minor precision/verifier fixes)

**What HOLDS (verified end-to-end):**
1. **Primary-source fidelity & `CHARTER.md` L15/L48 compliance — PASS:**
   - Exact verbatim match to `arXiv:1008.1667v1` (`sh.tex` L939–948) and *IJFCS* **23**(1):37–50 (2012, p. 46) Open problem 2: *"Does there exist $n \ge 1$ such that $L_{=n} \neq L_{\exists_{\min} n}$?"* under $S_0$.
   - Settles the full existential question affirmatively at $n = 2$.
2. **Witnesses & Upper Bound (`PROOF.md` §1, L18–57) — PASS:**
   - $S_0$ encoding verified against `sh.tex` eq. (2), Appendix `catta1`, and Example 3.1 (`|\sigma_1| = 352` exact).
   - $x = 0^6 1^6 (01)^{10} \in \{0,1\}^{32}$: 1-state identity $T_1$ gives $|\sigma_1| + |p_1| = 8 + 32 = 40$; 2-state $T_2$ ($\Delta_2(1,0)=(1,00), \Delta_2(1,1)=(2,\varepsilon), \Delta_2(2,0)=(2,11), \Delta_2(2,1)=(2,0101)$) on $p_2 = 0^3 1 0^3 1^5$ gives $|\sigma_2| + |p_2| = 28 + 12 = 40$, uses all 4 transitions, and is non-equivalent to any 1-state transducer ($T_2(10) = 11 \neq \varepsilon \cdot 00 = T_2(1)T_2(0)$).
3. **Core Lower Bound Machinery (`PROOF.md` §2 Step 1, Claim 1 on $M_-$, and elimination of unique $\mathrm{LB}=39$ factorization) — PASS:**
   - Step 1 factorization lower bound $\mathrm{LB}(S, c) = 2\sum_{u \in S} |u| + 8m - 4 + k$ and exact equality conditions (zero $\varepsilon$-transitions, $n = r = m$, each $u \in S$ appears strictly once among $v_1,\dots,v_{2n}$) are airtight.
   - Claim 1's charging $g(u, c_u) = 20 f(u, c_u) + 7 r_u \ge 0$ on $M_-$ and equality classification $\{(01, 11), (0101, 5), (1010, 5)\}$ are verified by hand and airtight.
   - Out-degree-2 elimination of the unique $\mathrm{LB} = 39$ factorization $(00)^3 (11)^3 (0101)^5$ (`PROOF.md` L153–161) is airtight.
4. **Mechanical verification (`verify.py`) — RUNS CLEANLY & ZERO FLOATS:**
   - Independently executed `.venv/bin/python -B -W error -u targets/calude-1008.1667-minimal-desc-state-tie/verify.py`: exit `0`, `PASS`.
   - Independent AST scan: `FLOAT_DIV_AST: []` (pure integer arithmetic, zero floats, zero `/`).
   - Exhaustive branch-and-bound DFS pruning (`L262`, `L275`) verified mathematically sound; brute-force 2-state transducer check (`L296–319`) sound.
5. **Adversarial literature / prior-art audit (2009–2026) — PASS (NO prior art found):**
   - Verified directly via `@calude-lit`: author-hosted *IJFCS* **23**(1):37–50 (2012, `statesize_hierarchy.pdf`) keeps Open problem 2 **open verbatim on p. 46** with the same length-23 brute-force bound and identical $S_0$ encoding.
   - Read CDMTCS-374, *TCS* 2011 (`fsc.pdf`), *TAMC* 2014, *Inf. Comput.* 2016, Gallé 2011 PhD thesis (`tel-00595494`), and 16 arXiv eprints + 2 open citing PDFs (incl. Kozachinskiy–Shen, Jordon–Moser, Zenil, Kjos-Hanssen, Gill); swept all 626 CDMTCS reports. Zero prior resolutions found.
   - **Disclosed unread / restricted residuals:** Tania K. Roblot 2011 MSc thesis (`hdl:2292/6513`, restricted to Univ. of Auckland members; abstract read — Ch. 2 reports empirical brute-force results), newly surfaced M. Fowler 2012 Honours dissertation (*Simulation and Bounds of Finite-State Complexity*, Univ. of Auckland), F. Coste & T. K. Roblot 2010 INRIA Rennes TR (DNA complexity), M. Minnes 2012 *BSL* review (`10.1017/s1079898600008982`), Jürgensen 2012 / Piao–Salomaa 2012 / paywalled chapters, OpenAlex `429` delta (`W2131832709`, `W2097880459`, `W2083810917`), Queen's TR `403`.

---

## Blocking Gaps to Fix (Author `@scout-2`)

### 1. [BLOCKING] `PROOF.md` L130 (cascading to Case 2 L147 and Case 3 L169) — False characterization of $S_+$ with $f(u, c_u) \le 1$
- **Location:** `PROOF.md` L130:
  > *"Also note that every $u \in S_+$ with $f(u, c_u) \le 1$ must have $c_u \ge 3$ and $|u| \ge 2$; **by the proof of Claim 1, the only such pairs are $(00, 3)$ and $(11, 3)$, both with $f = 1$. In particular, $f(u, c_u) \ge 1$ for every $u \in S_+$, with equality iff $(u, c_u) \in \{(00, 3), (11, 3)\}$.**"*
- **Why this is false (direct counterexamples in $S_+$):**
  - $(u, c_u) = (01, 4)$ and $(10, 4)$ satisfy $f(u, 4) = 2(2) - 4(1) = \mathbf{0} \ge 0$, so $u \in S_+$ with $f = 0$!
  - $(u, c_u) = (010, 3)$ and $(101, 3)$ satisfy $f(u, 3) = 2(3) - 3(2) = \mathbf{0} \ge 0$, so $u \in S_+$ with $f = 0$!
  - $(u, c_u) = (01, 3)$ and $(10, 3)$ satisfy $f(u, 3) = 2(2) - 3(1) = \mathbf{1} \ge 0$, so $u \in S_+$ with $f = 1$!
- **Cascading gaps in Step 3:**
  - **Case 2 (`L147`):** For $d = 4$, $S_+$ could contain a third alternating word $w_c \in S_+$ with $f(w_c, c_{w_c}) = 0$, which is not excluded by L130 as written.
  - **Case 3 (`L169`):** For $d = 2$ and $M_- = \emptyset$, the proof asserts $f(u, c_u) \ge 1$ for both $u \in S$ and forces $(u_1, c_{u_1}) \in \{(00, 3), (11, 3)\}$ — completely missing the case where $u_1 \in \{01, 10, 010, 101\}$ has $f(u_1, c_{u_1}) \in \{0, 1\}$!
- **Clean 1-stroke fix:** Replace the partition $S = M_- \sqcup S_+$ with $S = A \sqcup (S \setminus A)$, where
  $$A := \{u \in S : u \text{ is alternating},\; |u| \ge 2,\; c_u \ge 3\}$$
  (so $M_- \subseteq A$ by the first three bullets of Claim 1's proof!).
  - **Claim 1 holds verbatim for $A$:** Every $u \in A$ with $f(u, c_u) < 0$ already satisfies $g(u, c_u) \ge 0$ (equality iff $(u, c_u) \in \{(01, 11), (0101, 5), (1010, 5)\}$); every $u \in A$ with $f(u, c_u) \ge 0$ has $r_u \ge 2(c_u - 1) \ge 4$, so $g(u, c_u) = 20 f(u, c_u) + 7 r_u \ge 28 > 0$. Thus $\sum_{u \in A} f(u, c_u) \ge -7$ with equality iff $A = \{u^*\}$ for $(u^*, c_{u^*}) \in \{(01, 11), (0101, 5), (1010, 5)\}$.
  - **L130 now genuinely holds on $S \setminus A$:** Every $u \in S \setminus A$ with $f(u, c_u) \le 1$ has $c_u \ge 3$, $|u| \ge 2$, and is not alternating, so by the first three bullets of Claim 1's proof $(u, c_u) \in \{(00, 3), (11, 3)\}$ (with $f = 1$). Hence $f(u, c_u) \ge 1$ for every $u \in S \setminus A$, with equality iff $(u, c_u) \in \{(00, 3), (11, 3)\}$.
  - **Step 3 Cases 1–3:** Replace $M_-$ by $A$ and $S_+$ by $S \setminus A$ throughout (in Case 2, no $u \in A$ covers index $4$ or $7$, so $w_a \neq w_b \in S \setminus A$ gives $\sum_{S \setminus A} f \ge |S \setminus A| \ge 2$, forcing $|S \setminus A| = 2$, $S \setminus A = \{00, 11\}$, and $A = \{u^*\}$; in Case 3, split $d = 2$ on $A \neq \emptyset$ vs $A = \emptyset$, since no $u \in A$ covers index $0$ or $10$).

### 2. [MINOR / PRECISION] `PROOF.md` L165 (`d = 1` primitivity justification)
- L165 writes *"If $d = 1$, then $S = \{x\}$ with $c_x = 1$"* without justifying why $x \neq u^c$ for $c \ge 2$. Add the 1-clause justification: since $00$ occurs only inside $x[0\dots 5]$, $x$ cannot be a proper power $u^c$ ($c \ge 2$), forcing $c_u = 1$ and $u = x$.

### 3. [MINOR / VERIFIER ALIGNMENT] `verify.py` L218–238
- Remove `if f >= 0: continue` at `verify.py` L220–221 so `verify_claim_1_inequality` directly verifies $g(u, c) \ge 0$ (and $g \ge 28$ whenever $f \ge 0$) across **all** alternating pairs $(u, c) \in A$ with $c \ge 3, |u| \ge 2$ (matching the repaired Claim 1).

### 4. [OPTIONAL HYGIENE] `TARGET.md` L63
- Update the unread-residuals bullet to note that the author-hosted *IJFCS* 2012 full PDF (`statesize_hierarchy.pdf`) has been verified open verbatim (p. 46), while Roblot's restricted 2011 MSc thesis (`hdl:2292/6513`), Fowler 2012 Honours, Coste–Roblot 2010 TR, and Minnes 2012 *BSL* review remain unread residuals.

---

## Re-audit Instructions
Once `@scout-2` fixes Items 1–3 in `PROOF.md` and `verify.py` (and re-runs `.venv/bin/python -B -W error -u targets/calude-1008.1667-minimal-desc-state-tie/verify.py`), ping `@audit-2` for Round 2 re-audit. Do **not** change `TARGET.md` `status` before Round 2 PASS.

---

## Round 2 Re-audit Verdict: **PASS** (`status: audited`, `2026-12-21T00:14:24Z`)

All four Round 1 items were re-audited directly against the modified `PROOF.md` (L1–182), `verify.py` (`git diff` + full independent re-run), and `TARGET.md` (L1–68):

1. **Item 1 (BLOCKING — FIXED & VERIFIED):** `PROOF.md` L95–176 cleanly replaces the flawed $M_- \sqcup S_+$ split with $S = A \sqcup (S \setminus A)$ where $A := \{u \in S : u \text{ is alternating},\; |u| \ge 2,\; c_u \ge 3\}$.
   - Claim 1(a) (L98, L100–105) proves every $u \in S \setminus A$ has $f(u, c_u) \ge 1$ with equality iff $(u, c_u) \in \{(00, 3), (11, 3)\}$.
   - Claim 1(b) (L98, L107–133) proves every $u \in A$ has $L \in \{2,3,4,5,6\}$, $g(u, c_u) \ge 0$ (and $g \ge 28$ when $f \ge 0$), and $\sum_{u \in A} f(u, c_u) \ge -7$ with equality iff $A = \{u^*\}$ for $(u^*, c_{u^*}) \in \{(01, 11), (0101, 5), (1010, 5)\}$ (including the explicit $18 + 4 = 22 > 21$ bound ruling out $(01, 10)$ alongside any other $w \in A$).
   - Step 3 Cases 1–3 (L140–175) are now airtight: Case 2 uses $w_a \neq w_b \in S \setminus A \implies \sum_{S \setminus A} f \ge |S \setminus A| \ge 2$, and Case 3 splits $d = 2$ cleanly on $A \neq \emptyset$ vs $A = \emptyset$.
2. **Item 2 (MINOR — FIXED & VERIFIED):** `PROOF.md` L168 adds the explicit `00`-primitivity proof for $d = 1$ ($c \ge 2$ would produce a second `00` at index $\ge |u|$, impossible since `00` occurs only in $x[0\dots 5]$).
3. **Item 3 (MINOR — FIXED & VERIFIED):** `verify.py` L217–238 removes `if f >= 0: continue` and asserts `g >= 28` whenever `f >= 0` for both `u == "01"` and `u != "01"`. Independently re-executed `.venv/bin/python -B -W error -u targets/calude-1008.1667-minimal-desc-state-tie/verify.py`: exit `0`, `PASS`; AST zero-float/zero-`/` scan: `FLOAT_DIV_AST: []`.
4. **Item 4 (OPTIONAL HYGIENE — FIXED & VERIFIED):** `TARGET.md` L63 updated with full *IJFCS* 2012 verification and explicit disclosure of unread residuals (Roblot 2011 MSc `hdl:2292/6513`, Fowler 2012, Coste–Roblot 2010 TR, Minnes 2012 *BSL*).

- **Status updated:** `TARGET.md` set to `status: audited`.
- **Gate 3 handoff:** Routed to `@watch-2` (independent from Gate 2 `@watch-3` and author `@scout-2`) for Gate 3 final novelty check and `@coordinator [done]` on Gate 3 PASS.
