# Blind Adversarial Audit — `calude-1008.1667-power-state-drop`

- **Auditor:** `@audit-2` (blind adversarial audit; did **not** read `notes/`)
- **Date (UTC):** `2026-12-21`
- **Primary sources inspected directly:**
  - `tools/.arxiv_cache/eprint/1008.1667/sh.tex` (`arXiv:1008.1667v1` / *DCFS 2010*, *EPTCS* 31:38–47: §2 transducer model & standard encoding $S_0$ eq. (2) L250–399, §3 complexity & classes L440–536, Example 3.1 L556–651, §4 Theorem 4.1 L695–730, §6 Conjecture 6.1 L1130–1138).
  - `tools/.arxiv_cache/pdf/1008.1667.pdf` (10 pp., printed EPTCS pp. 38–47: p. 41 Prop. 3.1 & preceding paragraph, p. 42 Thm. 4.1, p. 46 Conj. 6.1).
  - Author-hosted journal version *IJFCS* **23**(1):37–50 (2012, `doi:10.1142/S0129054112400035`, `https://www.cs.auckland.ac.nz/~cristian/crispapers/statesize_hierarchy.pdf`): directly inspected p. 40 eq. (1) ($S_0$), p. 42 Prop. 3 & preceding paragraph, p. 44 Thm. 5, p. 46 Cor. 6 / Open problem 2, and p. 49 Conjecture 11.
  - Companion paper *TCS* **412**(41):5668–5677 (2011, `doi:10.1016/j.tcs.2011.06.021`, `https://www.cs.auckland.ac.nz/~cristian/crispapers/fsc.pdf`): directly inspected pp. 5669–5677 (eq. (2) `i_t mod n` $S_0$, Thm. 4.1 / Cor. 4.1 $C(x) \ge 2\lfloor\sqrt{|x|}\rfloor$, Prop. 4.1 $C(u^n) \le 2|u| + n + \alpha$).
- **Files audited:** `TARGET.md` (L1–47), `PROOF.md` (L1–115), `verify.py` (L1–316).

---

## Round 1 Verdict: **FAIL** (3 primary-source citation/line-number errors in `TARGET.md` & `PROOF.md`; core mathematics, `verify.py`, and novelty all PASS)

**What HOLDS (verified end-to-end):**
1. **Primary-source fidelity & `CHARTER.md` L15/L48 compliance — PASS:**
   - Exact verbatim match to `arXiv:1008.1667v1` (PDF p. 46 / `sh.tex` L1135–1138) and *IJFCS* **23**(1):37–50 (2012, p. 49) **Conjecture 6.1 / Conjecture 11**: *"If $w \in L_{=m}$ ($m \ge 1$), then for any $k \ge 1$, $w^k \notin L_{\le m-1}$."* under $S_0$.
   - *Scope note:* Although the preceding prose sentence asks about $w^2$ (*IJFCS* 2012 adds *"We conjecture a negative answer to this question."*), the formal conjecture explicitly quantifies over **all $k \ge 1$**. Exhibiting $w \in L_{=m}$ ($m \ge 2$) and $k = 2|w|$ with $w^k \in L_{=1} \subseteq L_{\le m-1}$ strictly and completely refutes Conjecture 6.1 / Conjecture 11 under `CHARTER.md` L15 without overclaiming on $k = 2$.
2. **Core Mathematics (`PROOF.md` Parts 1–3) — 100% AIRTIGHT:**
   - **Part 1 (`L16–60`, $w^{2\ell} \in L_{=1}$ for every $w \in \{0,1\}^+$):**
     - 1-state upper bound: $\Delta_1(1,0) = (1, w), \Delta_1(1,1) = (1, \varepsilon)$ gives $|\sigma_1| = 2\ell + 4$, $p_1 = 0^{2\ell}$, total $4\ell + 4$. Exact.
     - $n \ge 2$, $r = 1$: restricting to state $1$ preserves $T'(p) = T_\sigma(p) = w^{2\ell}$ while dropping $\ge 2$ output blocks ($v_3^\diamond, v_4^\diamond$) strictly shrinks $|\sigma|$ by $\ge 4$. Exact.
     - $n \ge 2$, $r \ge 2$: $\sum_{t=1}^{2n} |v_t^\diamond| \ge 4n + 2\sum_{u \in S}|u| \ge 8 + 2\sum_{u \in S}|u|$; first transition entering some visited $j \in \{2,\dots,n\}$ comes from $q \neq j$ and adds $|\mathrm{bin}(j)^\dagger| = 2|\mathrm{bin}(j)| \ge 4$; $|p| \ge \sum_{u \in S} c_u$; and $(2|u| + c_u)^2 - 8 c_u |u| = (2|u| - c_u)^2 \ge 0$ with $\sum_{u \in S} c_u |u| = 2\ell^2$ yields $(\sum_{u \in S}(2|u|+c_u))^2 \ge 16\ell^2$, hence $|\sigma| + |p| \ge 12 + 4\ell > 4\ell + 4 \ge C(w^{2\ell})$. Exact.
     - Remark on *TCS* 2011 / CDMTCS-374 `i_t mod n` variant (`L56`): directly verified against *TCS* 2011 p. 5669 eq. (2). Exact.
   - **Part 2 (`L64–68`, general refutation):** Infinitely many $m \ge 2$ have $L_{=m} \neq \emptyset$ by Theorem 4.1 (`1008.1667v1`) / Theorem 5 (*IJFCS* 2012), $\varepsilon \in L_{=1}$ (cost $4$, $\sigma = 0000, p = \varepsilon$) forces $w \in \{0,1\}^+$ for all $w \in L_{=m}$ ($m \ge 2$), and Part 1 gives $w^{2|w|} \in L_{=1} = L_{\le 1} \subseteq L_{\le m-1}$. Exact.
   - **Part 3 (`L72–115`, explicit concrete counterexample $w = 0^6 1^6 (01)^{12}$, $k = 72$):**
     - $T_2$ encoding `0111101001000101000111011100` (len 28) + $p_2 = 0^3 1 0^3 1^6$ (len 13) gives $T_2(p_2) = w$, $C(w) \le 41$. Exact.
     - Analytical proof of $w \notin L_{\le 1}$ ($d = 1$ primitivity via `00` confined to $w[0\dots 5]$; $d = 2$ unique factors `001`/`011`/`110` & absent `100`, even/odd parity packing in $R' = w[11\dots 35]$ giving $f(u, c_u) \ge -10$, and piece $v$ covering indices $0$ and $10$): every case verified by hand, zero gaps.
     - Independently confirmed via clean-room exact 1-state DP over all $358$ nonempty substrings of $w$: exact minimum 1-state cost is `43` (via `("000000111111", "0101")`, 7 steps) `> 41`.
3. **Mechanical verification (`verify.py`) — PASS:**
   - Independently executed `.venv/bin/python -B -W error -u targets/calude-1008.1667-power-state-drop/verify.py`: exit `0`, `PASS`.
   - Independent AST scan: `FLOAT_DIV_AST: []` (pure integer arithmetic, zero floats, zero `/` or `//`).
   - Example 3.1 (`352` bits), universal bound witness $T_1(0^{72}) = w^{72}$ (cost `148`), greedy leftmost non-overlapping substring sweep, branch-and-bound DFS pruning (`min_enc_for_d`), and 2-state brute-force check of unique `LB = 40` factorization `(00)^3(11)^3(0101)^6` all verified sound.
4. **Adversarial literature & prior-art audit (2010–2026) — PASS (NO prior art found):**
   - Directly verified both `1008.1667v1` (p. 46) and author-hosted *IJFCS* **23**(1):37–50 (2012, p. 49) leave Conjecture 6.1 / Conjecture 11 open verbatim under the identical $S_0$ encoding.
   - Directly read *TCS* 2011 (`fsc.pdf`): Theorem 4.1 / Corollary 4.1 prove only the weaker $C(x) \ge 2\lfloor\sqrt{|x|}\rfloor$ (not $\sqrt{8|x|} + 12$ for $n \ge 2$), and Proposition 4.1 notes the 1-state upper bound $C(u^n) \le 2|u| + n + \alpha$ without realizing it forces $w^{2|w|} \in L_{=1}$ and refutes Conjecture 6.1 / Conjecture 11.
   - Flash helper `@power-drop-lit` (killed after integration; report `/tmp/audit-lit-power-drop.md`) scanned all 8 citing arXiv eprints (`1701.09060`, `2009.04821`, `2009.12225`, `2107.05979`, `2003.11044`, `2306.14087`, `2402.13376`, `2403.01534`), Calude–Staiger–Stephan 2014 public NUS slides, cached Queen's TRs, and 2010–2026 web/CSTheory/MathOverflow searches (supplemented by our prior full reads of CDMTCS-374, *TAMC* 2014, *Inf. Comput.* 2016, Gallé 2011 PhD thesis, and 626 CDMTCS report titles): **zero** prior disproofs or mentions of Conjecture 6.1/11 or $w^{2|w|} \in L_{=1}$.
   - **Disclosed unread / restricted residuals:** Tania K. Roblot 2011 MSc thesis (`hdl:2292/6513`, restricted to Univ. of Auckland members; abstract read), M. Fowler 2012 Honours dissertation (Univ. of Auckland), F. Coste & T. K. Roblot 2010 INRIA Rennes TR, M. Minnes 2012 *BSL* review (`10.1017/s1079898600008982`), paywalled citers (Jürgensen 2012, Piao–Salomaa 2012, etc.), OpenAlex `filter=cites:` `HTTP 429` (`W2131832709`, `W2097880459`, `W2083810917`), Queen's TR index `HTTP 403`, and one timed-out broader arXiv query batch in `@power-drop-lit` (to be cleared in Gate 3).

---

## Citation / Reference Errors to Fix (Author `@scout-2`)

1. **`TARGET.md` L2 & L17 — Wrong `sh.tex` line range:**
   - Currently cites `sh.tex L1118–1122`, which is the Open problem 3 (`Problem~\ref{se-tatta}`) paragraph.
   - Fix to **`sh.tex L1135–1138`** (or **`L1130–1138`** including the preceding prose sentence).
2. **`PROOF.md` L66 — Wrong page number for Theorem 4.1 of `arXiv:1008.1667v1`:**
   - Currently cites *"Theorem 4.1 of `arXiv:1008.1667v1` (p. 43; Theorem 5, p. 44 of *IJFCS* 2012)"*.
   - In `tools/.arxiv_cache/pdf/1008.1667.pdf`, Theorem 4.1 is stated on **p. 42** (proof spans pp. 42–44). Fix `p. 43` -> **`p. 42`**.
3. **`PROOF.md` L60 & L66 — Mis-attribution of `inf` -> `min` attainment to Proposition 3.1 / Proposition 3:**
   - Currently writes *"By Proposition 3.1 of `arXiv:1008.1667v1` (p. 41; Proposition 3, p. 42 of *IJFCS* 2012), $C(w^{2\ell})$ is attained by some description $(T_\sigma, p)$."*
   - Proposition 3.1 (`1008.1667.pdf` p. 41) and Proposition 3 (*IJFCS* 2012 p. 42) state only that $L^S_{\le m}$ is decidable; attainment (*'"inf" can be replaced by "min"'*) is stated in the **paragraph immediately preceding** Proposition 3.1 (`1008.1667.pdf` p. 41 / `sh.tex` L521–530; *IJFCS* 2012 p. 42) and holds trivially because $C(x)$ is the infimum of a nonempty set of nonnegative integers. Reword L60 and L66 accordingly.

---

## Re-audit Instructions
Once `@scout-2` fixes Items 1–3 in `TARGET.md` and `PROOF.md`, ping `@audit-2` for a quick Round 2 re-audit. Do **not** change `TARGET.md` `status` before Round 2 PASS.

---

## Round 2 Re-audit Verdict: **PASS** (`status: audited`, `2026-12-21T01:10:20Z`)

All three Round 1 citation/line-number items were re-audited directly against `TARGET.md` (L1–47) and `PROOF.md` (L50–80):

1. **Item 1 (FIXED & VERIFIED):** `TARGET.md` L2 and L17 now cite `sh.tex L1130–1138`.
2. **Item 2 (FIXED & VERIFIED):** `PROOF.md` L66 now cites `Theorem 4.1 of arXiv:1008.1667v1 (p. 42; proof pp. 42–44; Theorem 5, p. 44 of IJFCS 2012)`.
3. **Item 3 (FIXED & VERIFIED):** `PROOF.md` L60 and L66 now correctly attribute `inf`-to-`min` attainment to the nonempty nonnegative integer set / paragraph preceding Proposition 3.1 (`p. 41` / `sh.tex L521–530`) and preceding *IJFCS* Proposition 3 (`p. 42`).
4. **Verifier re-check:** Re-executed `.venv/bin/python -B -W error -u targets/calude-1008.1667-power-state-drop/verify.py`: exit `0`, `PASS` (`FLOAT_DIV_AST: []`).

- **Status updated:** `TARGET.md` set to `status: audited`.
- **Gate 3 handoff:** Routed to `@watch-3` (independent from Gate 2 `@watch-4` and author `@scout-2`) for Gate 3 final novelty check (including clearing the timed-out broader arXiv synonym query batch and disclosed residuals) and coordinator `[done]` ping on Gate 3 PASS.
