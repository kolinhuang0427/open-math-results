# Blind Adversarial Audit — `vorel-roman-dmtcs2103-srcw-nonbinary-ava`

- **Auditor:** `audit-4` (strictly blind Pro Pass-1; `notes/` and prior board summaries unread)
- **Date:** 2026-12-26
- **Verdict:** **`PASS`** (with minor non-blocking nits listed in §5)
- **Target files audited:**
  - `targets/vorel-roman-dmtcs2103-srcw-nonbinary-ava/TARGET.md` (`50` lines)
  - `targets/vorel-roman-dmtcs2103-srcw-nonbinary-ava/PROOF.md` (`184` lines)
  - `targets/vorel-roman-dmtcs2103-srcw-nonbinary-ava/verify.py` (`708` lines)

---

## Executive Summary

The proof of Theorem 1 in `PROOF.md` is **mathematically complete, gap-free, and fully rigorous**: for every alphabet $I$ with $d = |I| \ge 3$ and every word $w = ava$ with $a \in I$ and $v \in I^+ \setminus \{a\}^+$, both $\mathrm{SRCW}_{I,\{w\}}$ and $\mathrm{SRCW}_{I,\{w\}}^{\mathcal{SC}}$ are $\mathsf{NP}$-complete (even on aperiodic, strongly connected directed multigraphs of constant out-degree $d$ containing a self-loop). This resolves both the `general` and `S.C.` entries of the $W = \{ava\}\ (v \notin a^*)$ row for $|I| = 3, 4, \dots$ in Table 3 (p. 304) of Vorel and Roman (*DMTCS* **17**:1, 2015). Both `verify.py` and an independent zero-shared-code clean-room script pass completely. Verdict is **`PASS`** with 3 minor non-blocking nits noted in §5.

---

## 1. Primary-Source Verification

Checked directly against the canonical *DMTCS* Version of Record PDF (`https://dmtcs.episciences.org/2103/pdf`, `404,091` bytes, `24` pages, SHA-256 `bafe30aa2910a1ba12927097e7e70f41bf2b0eb2f7416fd89930a85af8de1902`), HAL API (`hal-01196846`, `version_i: 1`, `dmtcs-17-1-18.pdf`), and Crossref (`10.46298/dmtcs.2103`, published `2015-04-22`, `update-to: None`, `updated-by: None`, zero errata):

- **Masthead (PDF p. 1, visually verified):** *DMTCS* vol. **17**:1, 2015, 283–306; Vojtěch Vorel and Adam Roman; journal metadata matches `TARGET.md:21` (including blank-body p. 306 and the journal header typo `revised 14th Oct. 1998`).
- **Definitions (VoR §2.1–2.2, pp. 285–286):** Directed multigraphs; *aperiodic* = gcd of cycle lengths is 1; *admissible* = aperiodic with equal out-degrees; coloring $\delta : Q \times I \to Q$ respecting edge multiplicities; reset word $|\delta(Q, w)| = 1$. Matches `PROOF.md:7–12` verbatim.
- **Open Problem & Table 3 (VoR §5, pp. 303–304, visually verified):** Verbatim `SRCW` problem box and surrounding prose in `TARGET.md:23–26` match VoR p. 303 word-for-word; Table 3 on p. 304 explicitly shows **`?`** in both `general` and `S.C.` columns for $|I| = 3, 4, \dots$ across the merged rows $W = \{abb\}$, $W = \{ava\}\ (v \notin a^*)$, and `other forms of W`.

---

## 2. Step-by-Step Mathematical Audit of `PROOF.md`

- **Section 1 (NP membership & Fact 1, `PROOF.md:7–41`):**
  - Membership in $\mathsf{NP}$ (`PROOF.md:19`): trivial via coloring certificate of size $O(|Q| d)$ checked in $O(|Q|(|w| + d))$ time.
  - Fact 1 (`PROOF.md:28–41`): $\mathrm{W\text{-}SAT}$ relation $R$ has exact cardinality $8$ and violates all six Schaefer tractability clones ($0$-valid, $1$-valid, Horn, dual-Horn, bijunctive, affine); witnesses $(0,0,0,0)$, $(1,1,1,1)$, $(1,0,0,1)\wedge(0,1,1,0)$, $(1,0,1,0)\vee(0,1,0,1)$, $\mathrm{maj}((1,0,0,0),(0,1,0,0),(0,0,1,0))$, and $\mathrm{xor}((1,0,0,0),(0,1,0,0),(0,0,1,0))$ are all verified valid. Trivial inputs ($n = 0$ or $m = 0$) are handled directly.
- **Section 2 (Factorizations of $w = ava$, `PROOF.md:45–53`):**
  - Every $w = ava$ with $v \in I^+ \setminus \{a\}^+$ has $\ge 3$ maximal constant-letter runs, yielding a unique suffix factorization $w = u_0 \cdot x y^k a^l$ ($k, l \ge 1$, $y \in I \setminus \{a\}$, $x \in I \setminus \{y\}$, covering both $x = a$ and $x \notin \{a, y\}$) and a unique prefix factorization $w = a^\alpha c_1 \cdots c_\beta a u_1$ ($\alpha, \beta \ge 1$, $c_1, \dots, c_\beta \in I \setminus \{a\}$, $u_1 \in I^*$). Every maximal block in $(I \setminus \{a\})^+$ inside $w$ has length $\le |w| - 2$.
- **Section 3 / Lemma 1 (Base sink-state graph $G_{w,\Phi}$, `PROOF.md:57–128`):**
  - Out-degrees are identically $d \ge 3$ at every vertex; $G_{w,\Phi}[S]$ is a DAG; every vertex of $S$ reaches $q_0$; $q_0$ is the unique self-loop vertex.
  - **Forward (1):** Prefix chains are $d$-parallel, forcing $\delta(u, w') = q_0$ for all $u \in V_{\mathrm{core}}$. The switch $\hat{v}_i$ has exactly $1$ edge to $\hat{z}_i$ and $d - 1$ edges to $\mathrm{W}_i$; since $a \ne y$, $\delta(\hat{v}_i, a) = \hat{z}_i$ and $\delta(\hat{v}_i, y) = \hat{z}_i$ are mutually exclusive. Distance arguments from $\mathrm{W}_i$ (unique distance $l + 1$ to $q_0$) enforce all three $\mathrm{W\text{-}SAT}$ conditions for every clause $C_j$, including repeated variables.
  - **Reverse (2):** Checked every multiplicity assignment — crucially, on $c_1$ (the clause half containing a $\mathbf{1}$-variable), conditions (2)–(3) force a $\mathbf{0}$-variable $x_{i_0}$ distinct from the $\mathbf{1}$-variable $x_{i_1}$, guaranteeing both endpoints appear with multiplicity $\ge 1$ in $c_1$'s edge multiset (whereas $c_2$ needs only a single $\mathbf{0}$-variable, working even if its two listed endpoints coincide into $d$ parallel edges!). Checked $\delta(q, w) = q_0$ exhaustively across all combinations of $k = 1 / k \ge 2$, $l = 1 / l \ge 2$, $|u_0| = 0 / 1 / \ge 2$, $x = a / x \ne a$, and every vertex class ($q_0, V_{\mathrm{core}}, \mathrm{P}_{u,t}$). Completely airtight.
- **Section 4 / Lemma 2 ($B_K(w)$ and $\overline{G}_{w,\Phi}$, `PROOF.md:132–161`):**
  - $K = |w| + 1 \ge 4$, $b^* \in I \setminus \{a\}$, $|I \setminus \{a, b^*\}| = d - 2 \ge 1$.
  - Suffix stability (1), reset to $q_0$ (2), unlabeled distance barrier $d(q_0, b_K) \ge K = |w| + 1$ (3), and strong reachability in $Q_B$ (4) are all exact (even for empty suffix $\sigma = \varepsilon$ and $b_K$ under first letter $a \ne b^*$).
  - $\overline{G}_{w,\Phi}$ has constant out-degree $d$, strong connectivity, aperiodicity via the self-loop at $q_0$, and polynomial size for fixed $d, w$.
- **Section 5 (Proof of Theorem 1, `PROOF.md:163–184`):**
  - **Forward ($\Rightarrow$):** Works for *any* coloring $\overline{\delta}$ of the unlabeled graph $\overline{G}_{w,\Phi}$ and *any* reset target $q^*$. Since $b_K \to \mathrm{F}_{1,0}$ is the unique edge leaving $Q_B$ and every path $q_0 \to b_K$ has length $\ge K = |w| + 1$ (so every path $q_0 \to \mathrm{F}_{1,0}$ has length $\ge K + 1 = |w| + 2$), $q^* = \overline{\delta}(q_0, w) \in Q_B$ (in particular $q^* \notin S$). Every $w$-walk from $s \in S$ must exit $S$ via $q_0$ at some step $r \le |w|$, yielding a valid coloring $\delta$ of $G_{w,\Phi}$ with $\delta(Q, w) = \{q_0\}$, hence $(X, \Phi) \in \mathrm{W\text{-}SAT}$ by Lemma 1(1).
  - **Reverse ($\Leftarrow$):** Checked edge multiplicities and $\overline{\delta}(q, w) = q_0$ on $Q_B$, $S$, and all $\mathrm{F}_{i,p}$ ($p = 0$, $1 \le p \le \beta - 1$, $p = \beta$, including edge cases $\alpha = 1$, $\beta = 1$, $u_1 = \varepsilon$). Completely airtight.
- **Scope and Non-Claims (`PROOF.md:3–5`, `TARGET.md:41–45`):** Accurate and properly bounded (leaves open $|I| \ge 3$ for $W = \{a^l b^k\}$ ($k \ge 2$) and words with distinct first/last letters, binary `S.C.` for $T_3 \setminus \{abb, baa\}$, and non-singleton $W$).

---

## 3. Verifier, AST, and Hygiene Checks

- **`verify.py` execution:** `.venv/bin/python -B -W error -u targets/vorel-roman-dmtcs2103-srcw-nonbinary-ava/verify.py` exited `0`, verbatim stdout:
  ```text
  AST_SELF_AUDIT=PASS nodes=6512 imports=['ast', 'sys'] bad=[]
  WSAT_SCHAEFER_OK tuples=8 all6_violated=True
  BK_EXHAUSTIVE_OK d3_words=116 extra_words=7
  FULL_REDUCTION_OK sat_cases=13 unsat_cases=2
  ALL_CHECKS_PASSED
  ```
- **Independent AST audit:** `nodes=6512`, `imports=['ast', 'sys']`, `floats=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `uops=['Not', 'USub']` (strictly pure-integer arithmetic).
- **Hygiene:** `parse_target_md` clean (`status='candidate'`, `owner='scout-4'`, `updated='2026-12-26T21:46:28Z'`, `contested=False`); `TARGET.md` (`50` L, `raw_dd=0`, `raw_d=164`, `str_dd=0`, `str_d=164`, `has_scope=True`, `0` workflow leaks — only `AST_SELF_AUDIT=PASS` in stdout); `PROOF.md` (`184` L, `raw_dd=4`, `raw_d=1728`, `str_dd=4`, `str_d=1728`, `has_scope=True`, `0` leaks); `0` `CONTESTED.md`; `0` `__pycache__`.

---

## 4. Independent Zero-Shared-Code Clean-Room Verification

Wrote and executed a fresh clean-room verifier in `/tmp` (deleted after execution), verifying:
1. All $16$ Boolean 4-tuples for $\mathrm{W\text{-}SAT}$ relation $R$ (`|R| = 8`) and violation of all 6 Schaefer clones;
2. Exhaustive $B_K(w)$ checks (`475` `(d, w, b*)` triples: all `ava` words for $d = 3$ of length $3 \dots 6$ and $d = 4$ of length $3 \dots 5$, over all $b^* \in I \setminus \{a\}$);
3. Full strongly connected construction $\overline{G}_{w,\Phi}$, exact reachability barrier ($\{v : \mathrm{dist}(q_0, v) \le |w|\} = Q_B \setminus \{b_K\}$, $\mathrm{dist}(q_0, b_K) = |w| + 1$, $\mathrm{dist}(q_0, \mathrm{F}_{1,0}) = |w| + 2$), strong connectivity, aperiodicity, edge-multiset conservation, and reset $|\overline{\delta}(\overline{Q}, w)| = 1$ across `9` adversarial SAT edge cases spanning $(k=1 / k\ge 2) \times (l=1 / l\ge 2) \times (|u_0|=0/1/\ge 2) \times (x=a/x\ne a) \times (\alpha=1/\ge 2) \times (\beta=1/\ge 2) \times (u_1 = \varepsilon / \ne \varepsilon)$, $d \in \{3, 4, 5\}$, and clauses with **repeated variables inside one half** (`(0,0,1,2)` and `(1,2,0,0)`);
4. Exhaustive UNSAT coloring search over all variable-switch and clause permutations on `5` distinct `(d, w)` cases (`d=3, 4`; $k, l \in \{1, 2\}$; $|u_0| \in \{0, 1\}$; $x = a$ and $x \ne a$) plus unlabeled reachability barrier checks on $\overline{G}_{w,\Phi}$.

Verbatim clean-room stdout:
```text
CLEANROOM_DMTCS2103_OK wsat_R=8 bk_checks=475 sat_edge_cases=9 unsat_exhaustive=5
```

---

## 5. Minor Non-Blocking Nits

1. **`TARGET.md:39` (summary off-by-one wording):** States *"Every path from $q_0$ to $\mathrm{F}_{1,0}$ has length $K = |w| + 1 > |w|$"*, whereas paths from $q_0$ to $b_K$ have length $\ge K = |w| + 1$ and paths from $q_0$ to $\mathrm{F}_{1,0}$ have length $\ge K + 1 = |w| + 2 > |w|$ (`PROOF.md:135, 164` and `verify.py:478–479` are exact).
2. **`PROOF.md:157` (fixed-$w$ asymptotic wording):** Writes $N = |V_{\mathrm{core}}| \cdot (|u_0| + 1) = O(|w| \cdot (n + m))$; since $|V_{\mathrm{core}}| = 3m + n(k + l + 1)$ already scales with $|w'| \le |w|$, keeping $|w|$ explicit gives $N = O(|w|^2 n + |w| m)$ (both are $O(n + m)$ since $w$ is fixed, so polynomial-time construction is unaffected).
3. **`TARGET.md:49–50` (verifier metadata polish):** `TARGET.md:49` claims `zero ... unused`, whereas `verify.py` has unused locals/params `alpha, u1` (`verify.py:429`), `b_star` (`verify.py:484`), `u0` (`verify.py:549`), and `meta["w_prime_id"]` (`verify.py:283`); also `TARGET.md:50` joins `verify.py`'s 5 newline-separated stdout lines with ` | ` on a single line (all tokens match verbatim).
