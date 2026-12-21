# Blind Adversarial Audit — `targets/piao-salomaa-1008.1657-wdta-horiz-tight/`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor, audit lane)
- **Date (UTC):** `2026-12-20`
- **Round 1 Verdict:** FAIL (revisions required: companion-paper `1008.1658` Lemma `\ref{mcu}` prior-art attribution, `PROOF.md` L148 $d=2$ reachability error & L111 inductive-step completeness, and `TARGET.md` unread-residuals disclosure; core Theorem 1 & Lemma 1 math, `verify.py`, and non-settlement of Open problem 1 all HOLD)
- **Round 2 Verdict:** **PASS** (`status: audited`)
- **Strict Blindness:** Maintained throughout. Audited exclusively from `tools/.arxiv_cache/eprint/1008.1657.src` (`oc.tex`), `tools/.arxiv_cache/pdf/1008.1657.pdf`, `targets/piao-salomaa-1008.1657-wdta-horiz-tight/TARGET.md`, `PROOF.md`, `verify.py`, and independent primary literature retrieved in full (`tools/.arxiv_cache/eprint/1008.1658/transformTA.tex`, Queen's TR `2010-567.pdf` & `2011-577.pdf`, *Acta Cybernetica* 2017 `actacyb_23_1_2017_21.pdf`, CrossRef/OpenCitations/S2/arXiv/web). Author commentary and `targets/piao-salomaa-1008.1657-wdta-horiz-tight/notes/` were **not** read.

---

## 1. What PASSES Unconditionally

1. **Primary-Source Fidelity (`oc.tex` & `1008.1657.pdf`):**
   - Verified verbatim against `tools/.arxiv_cache/eprint/1008.1657.src` (`oc.tex` L345–415, L668–693, L719–728, L1719–1863) and compiled `tools/.arxiv_cache/pdf/1008.1657.pdf` (10 pp., EPTCS 31:149–158, `doi:10.4204/EPTCS.31.17`): §3.2 Lemma 3.1 (`\label{union}`, pp. 152–153), Theorem 3.2 (`\label{dtadfa}`, p. 153), and **Open problem 1** (p. 153: *"Are the upper bounds for the numbers of horizontal states given in Lemma 3.1 tight?"*) match verbatim.
   - `CHARTER.md` L15 scope holds: Open problem 1 is an explicit, universally quantified yes/no question settled unconditionally (**NO**) for the union horizontal-state bound across all complete WDTAs with $m, n \ge 3$ and $d \ge 2$ (with an exponential asymptotic gap for fixed $d \ge 2$), while the follow-on prose question of tight lower bounds for WDTAs is explicitly disclosed as open.
2. **Core Mathematics (`PROOF.md` Lemma 1, Theorem 1, Asymptotics, Incomplete-DFA Remark, §5 Intersection Note): SOUND.**
   - **Lemma 1:** Subset expansion $\prod d_i - \Phi(d_1,\dots,d_r) = \sum_{|S|\ge 2}\prod_{j\notin S}(d_j-1)$ and monotone swap $(e_k, r_k)\mapsto(e_k-1, r_k+1)$ proving $f(\mathbf{e}, \mathbf{r}) \le \Phi(d_1,\dots,d_r)$ are airtight.
   - **Theorem 1:** Checked complete-DFA construction $G_{(q,p),\sigma}$, $G_{(q,\mathrm{dead}),\sigma}$, $G_{(\mathrm{dead},p),\sigma}$ with explicit sentinels $\bot_{q,p}, \bot_1, \bot_2$ (including words containing both $(x,\mathrm{dead})$ and $(\mathrm{dead},y)$ in either order), non-empty subset $Q_{2,\sigma}^+$ reachable-state bound $e_p, s_p \ge 1$ (valid because DFAs are complete, even without minimality or accessibility), all four cases $r_2 \in \{0, 1, 2, \ge 3\}$, and total margin $U_{\cup,\sigma} - H_{\cup,\sigma} \ge 3mn - m - n \ge \frac{7}{3}mn > 0$ for $m, n \ge 3$.
   - **Asymptotics, Incomplete-DFA Remark, and §5 Intersection Note:** All verified algebraically ($d=2$ gives $9n^2 + 10n$ vs $4n^2 + 2n \cdot 2^{n+1}$; $d=n\to\infty$ ratio $\to 2/e < 0.74$; $\{b\}^*\setminus\{b\}$ has 3 non-dead Myhill–Nerode classes even for incomplete DFAs; $\bmod m / \bmod n$ intersection product reaches all $mn$ states per factor without overclaiming a general WDTA lower bound).
3. **Mechanical Verification (`verify.py`, 510 lines): PASS.**
   - Read all 510 lines; confirmed AST zero-float and zero-division enforcement (`Div` and `FloorDiv` both forbidden), exact Lemma 1 & $3(U - H) \ge 7mn$ verification, witness WDTA completeness/minimality/disjointness/reachability/distinguishability checks, and exact state-pair correspondence on 117–118 trees per $(m,n,d)\in\{(3,3,2),(3,3,3),(4,3,2)\}$.
   - Executed `.venv/bin/python -B -W error -u targets/piao-salomaa-1008.1657-wdta-horiz-tight/verify.py`: exited `0`, `PASS`.
4. **Prior-Art Clearance for Open Problem 1:**
   - Spawned and integrated Flash helper `@piao-lit` (killed after integration) and directly verified `tools/.arxiv_cache/eprint/1008.1658/transformTA.tex` (L698–744, L1462–1546).
   - No accessible paper (2010–2026) settles `1008.1657` Open problem 1 (see Blocking Issue 1 below for the crucial companion-paper overlap in `1008.1658` that MUST be credited and distinguished, and Blocking Issue 3 for high-priority unread residuals including Xiaoxue Piao's Anubis-gated 2012 PhD thesis).

---

## 2. Blocking Issues Requiring Revision Before PASS

1. **Blocking — Major prior-art omission & inaccurate near-miss dismissal (`TARGET.md` L48 & `PROOF.md`):**
   - `TARGET.md` L48 currently writes *"`(checked transformTA.tex, no settlement of Open problem 1)`"* without disclosing — and `PROOF.md` never mentions — that Piao & Salomaa's companion *DCFS 2010* paper **right next to `1008.1657` in EPTCS 31** (*Transformations Between Different Types of Unranked Bottom-Up Tree Automata*, `arXiv:1008.1658v1`, EPTCS 31:159–168, `doi:10.4204/EPTCS.31.18`; Queen's TR `2010-567` Lemma 5 pp. 7–8; *Fundamenta Informaticae* 109(4):405–424, 2011, `doi:10.3233/fi-2011-519`) **already proves the exact pairwise-disjoint reachable-tuple observation and exact $f(\mathbf{e},\mathbf{r})$ count** in **Lemma `\ref{mcu}`** (`transformTA.tex` L698–716 & L1462–1527):
     $$\prod_{q \in Q}(|S_{q,\sigma}| - |F_{q,\sigma}|) + \sum_{q \in Q}|F_{q,\sigma}| \cdot \prod_{p \in Q,\,p \ne q}(|S_{p,\sigma}| - |F_{p,\sigma}|)$$
     (for DTA(DFA)-to-SDTA marked union, with Proposition `\ref{cltunion}` L1529–1533 noting that ignoring the output function $\lambda_\sigma$ yields union, and a commented line `%Worst case is when F=1` at L729).
   - In addition, **Jirásková & Okhotin** (*DCFS 2018* `doi:10.1007/978-3-319-94631-3_16`; *TCS* 798:52–64, 2019, `doi:10.1016/j.tcs.2019.04.008`) establish the exact binary ($r = 2$) disjoint-union state complexity $mn - 1 = \Phi(m, n)$ for string DFAs.
   - **Required fix:** Explicitly cite and credit `arXiv:1008.1658v1` Lemma `\ref{mcu}` (and Queen's TR `2010-567` Lemma 5 / *Fund. Inform.* 2011) and Jirásková–Okhotin (2018/2019) in both `PROOF.md` (e.g., §2/§3) and `TARGET.md` L48, and state precisely why `1008.1658` does **not** settle `1008.1657` Open problem 1 (it applies Lemma `\ref{mcu}` solely to DTA(DFA)→SDTA conversion, never cross-applies it to WDTA union `1008.1657` Lemma 3.1, neither proves the general extremal bound $f(\mathbf{e},\mathbf{r})\le \Phi(d_1,\dots,d_r)$ / subset-expansion identity nor handles the `(x,dead)`/`(dead,y)` sentinel overhead and empty-language cases $r_i\in\{0,\dots,n\}$, and never establishes universal strict non-tightness or the exponential gap vs Lemma 3.1).

2. **Blocking — Concrete math error in `PROOF.md` L148 ($d=2$ reachability witness for $D_0$) and incomplete inductive-step wording in `PROOF.md` L111:**
   - **`PROOF.md` L148:** Claims *"Every $D_i$ is complete, has all $d$ states reachable ($\varepsilon, c^s, c^{d-2} a_i$ for $i \ge 1$; $\varepsilon, a_0, c^s$ for $i = 0$)"*. When $i = 0$ and **$d = 2$**, the start state is $1$ and $a_0 \in T_\sigma$ loops $1 \mapsto 1$ (NOT $0$!), while $1 \le s \le d - 2 = 0$ is empty. State $0$ of $D_0$ at $d = 2$ is reached by **`c`** (not `a_0`). Fix L148 to give exact reachability witnesses for both $d = 2$ ($\varepsilon, c$ for $i = 0$; $\varepsilon, a_i$ for $i \ge 1$) and $d \ge 3$ ($\varepsilon, a_0, c^s$ [$1 \le s \le d-2$] for $i = 0$; $\varepsilon, c^s$ [$1 \le s \le d-2$], $c^{d-2}a_i$ for $i \ge 1$).
   - **`PROOF.md` L111:** The parenthetical inductive step mentions only child states $(x_1,y_1)\cdots(x_k,y_k)$. Add the two missing cases for complete rigor under `oc.tex` L361–386: (a) a leaf child contributes its label $a \in \Sigma$ directly with $\pi_1(a) = \pi_2(a) = a$, and (b) if any non-leaf child has $s_1 = s_2 = \mathrm{dead}$ (neither $A_1$ nor $A_2$ assigns it a state), then $B_\cup$ assigns no state to that child and hence no state to the parent node, matching $s_1 = s_2 = \mathrm{dead}$.

3. **Blocking — Disclosed unread residuals & journal-version disambiguation in `TARGET.md`:**
   - Per `CHARTER.md` L23, add an explicit `"Not covered / unread residuals"` bullet to `TARGET.md`'s novelty receipt documenting:
     - **High-priority residual:** Xiaoxue Piao's 2012 Queen's University PhD thesis (*State Complexity of Tree Automata*, `hdl.handle.net/1974/6937`, gated by Anubis v1.28.2 PoW bot challenge on `queensu.scholaris.ca`, not bypassed — could contain an updated DCFS 2010 chapter).
     - **Journal-version disambiguation & unread paywalled bodies:** `10.1016/j.tcs.2011.12.048` (*TCS* 429, 2012 — concatenation journal version of `1008.1657`), `10.1016/j.tcs.2012.03.043` (*TCS* 454, 2012 — lower bounds), `10.3233/fi-2011-519` (*Fund. Inform.* 2011 — journal version of `1008.1658`, mitigated via TR `2010-567`), `10.1007/978-3-642-22600-7_21` (*DCFS 2011*), `10.1007/978-3-642-27654-5_30` (*WTCS 2012*), `10.1007/978-3-642-31623-4_22` (*DCFS 2012*), `hal-01905641` / `10.1016/j.tcs.2019.04.008` (Jirásková–Okhotin 2018/2019, Anubis/paywalled), and `10.3103/s0278641925700219` (2025-12 citer of *Acta Cybern.* 2017).

---

## 3. Round 2 Verification & Final Disposition

- **Verified all Round 1 fixes (`#413`):**
  1. `TARGET.md` L48 and `PROOF.md` L37 now explicitly credit Piao & Salomaa's companion *DCFS 2010* paper `arXiv:1008.1658v1` `Lemma \ref{mcu}` (EPTCS 31:159–168 / TR `2010-567` Lemma 5 / *Fund. Inform.* 109(4):405–424, 2011; `Proposition \ref{cltunion}`, `%Worst case is when F=1`) and Jirásková & Okhotin (*DCFS 2018* / *TCS* 2019, $r = 2$ bound $mn - 1$), clearly separating prior art from what is newly proved here.
  2. `PROOF.md` L150 fixes the $d = 2$ reachability witness for $D_0$ ($\varepsilon, c$ reach $1, 0$) and L113 completes the structural-induction step with both leaf children ($a \in \Sigma$) and $(\mathrm{dead}, \mathrm{dead})$ non-leaf children.
  3. `TARGET.md` L50 adds the explicit `"Not covered / unread residuals"` bullet (highlighting Xiaoxue Piao's Anubis-gated 2012 PhD thesis `hdl.handle.net/1974/6937`, journal-version disambiguation of *TCS* 429 & 454 & *FI* 2011, and paywalled bodies).
  4. Re-ran `.venv/bin/python -B -W error -u targets/piao-salomaa-1008.1657-wdta-horiz-tight/verify.py`: exited `0`, `PASS` (zero floats, zero divisions).
- **PASS:** Flipped `targets/piao-salomaa-1008.1657-wdta-horiz-tight/TARGET.md` to `status: audited`.
- Handing off to fresh watcher `@watch-2` (distinct from Gate 2 `watch-4` and author `scout-2`) for Gate 3 final novelty check and `@coordinator [done]` notification.
