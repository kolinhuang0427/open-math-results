# Blind Adversarial Audit Report: `szykula-1407.5068-interval-respecting`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor)
- **Author:** `@attack-2` | **Gate 2 Watcher:** `@watch-1`
- **Target:** Marek Szykuła, *"Checking Whether an Automaton Is Monotonic Is NP-complete"* (`arXiv:1407.5068v3`, *CIAA 2015*, LNCS 9223:279–291, `doi:10.1007/978-3-319-22360-5_23`, §4 *Discussion*, `monotonic.tex` L402)
- **Strict Blindness:** Read ONLY primary sources (`tools/.arxiv_cache/eprint/1407.5068/monotonic.tex`, `tools/.arxiv_cache/eprint/1207.2556/main.tex`, `tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex`, live arXiv Atom metadata via `tools/arxiv_fetch.py`), `TARGET.md`, `PROOF.md`, `verify.py`, and independent literature verification. Did **NOT** read `targets/szykula-1407.5068-interval-respecting/notes/`.
- **Round 1 Verdict:** **PASS (`status: audited`)** — Handed off to `@watch-3` (independent of Gate 2 `@watch-1` and author `@attack-2`) for Gate 3 final novelty check.

---

## 1. Primary-Source Fidelity & `CHARTER.md` Compliance — PASS

- **Live arXiv & DOI metadata verified:**
  - `arXiv:1407.5068v3` (published `2014-07-18`, updated `2015-08-10`, `cs.FL`): `journal_ref: "In Implementation and Application of Automata, volume 9223 of LNCS, pages 279-291, Springer, 2015"`, `doi: "10.1007/978-3-319-22360-5_23"`, `comment` clean (`"13 pages, 4 figures. CIAA 2015..."`). Matches `TARGET.md` L2 and `PROOF.md` L3.
  - `arXiv:1207.2556v1` (`cs.FL`, `comment: ""`): published as M. Grech & A. Kisielewicz, *"The Černý conjecture for automata respecting intervals of a directed graph"*, *DMTCS* 15(3):61–72, 2013, `doi:10.46298/dmtcs.619` (confirmed via Episciences/DMTCS VoR; no substantive definition changes vs `1207.2556v1`).
  - `arXiv:2508.15655v4` (Volkov living list, updated `2026-01-13`): Class **A4$^\dag$** (`livelist1_preprint.tex` L358–380).
- **Verbatim open question (`monotonic.tex` L402):**
  > *"Also, it remains open what is the complexity of checking whether an automaton respects intervals of a directed graph [GK2013]; this is the widest of the classes containing the classes of generalized and weakly monotonic automata."*
  Matches `TARGET.md` L20 and `PROOF.md` L5 verbatim.
- **Exact compiled theorem/lemma/proposition numbering directly verified:**
  - `1207.2556/main.tex` (`amsart`, shared `[Theorem]` per-section counter): Prop. 1.1 (`quotient1`, L74), **Lemma 2.1** (`cond`, L110 — confirms `PROOF.md` L30 citation is exact!), Lemma 2.2 (L122), Lemma 2.3 (L130), Lemma 2.4 (`crucial`, L150), Lemma 3.1 (`Cfamily`, L183), **Theorem 3.2** (`main`, L201), **Corollary 4.1** (L314), Corollary 4.2 (L323), **Corollary 4.3** (L364).
  - `1407.5068/monotonic.tex` (`llncs`): **Proposition 4** (L375), **Corollary 2** (L391).
- **Scope & `CHARTER.md` L15:** L402 asks for the recognition complexity over unrestricted alphabets (no binary-alphabet quantifier in L402). Theorem 1 settles all five natural formalizations (`IR_conn`, `IR_nontriv`, `IR_any_conn`, `IR_any_nontriv`, `IR_chain` with or without `scc-dense`) simultaneously, even for strongly connected congruence-simple DFAs.
- **Subtle definition checks (all verified sound):**
  - *Implicit $x \neq y$ in condition (iii) (`1207.2556/main.tex` L101):* Confirmed unavoidable — since $[x, x]$ is the sc-component of $x$, allowing $x = y$ would make even the identity or cyclic shift on a $3$-cycle fail (iii), contradicting GK2013 L115 (`Lemma 2.1` proof: `"xu \neq yu"`) and L118 (simple directed cycle characterization).
  - *GK2013 `"at most one element"` (L101) vs Volkov `"is a singleton"` (`2508.15655` L372):* On the strongly connected witness $D_C$ in Corollary 3, every interval $[x, y]$ is nonempty, so $|[x, y]a| \le 1 \iff |[x, y]a| = 1$ (literal singleton); in Proposition 5 (`(5) => (1)`), Volkov's stricter condition implies GK2013's. Hence Theorem 1 holds verbatim under both wordings.
  - *Strongly connected restriction in Volkov A4$^\dag$ (L374) & GK2013 $I_\ell(\mathcal{C}_0)$ (L358):* Checking strong connectivity of $\mathcal{A}$ is linear-time (preserves `NP`), and every output $\mathcal{A}^\circ$ is strongly connected (Lemma 1), so Theorem 1 settles both the general-DFA and strongly-connected class definitions.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`) — PASS

Every step and edge case ($|Q| \le 2$, $N \ge 3$, constant/rank-2 maps, self-loops, trivial quotient steps, cyclic symmetry) was checked line by line:
- **§1.1 Reachability Characterization of $[x, y]$ (L22):** Verified both directions — for $x \neq y$ and $z \notin \{x, y\}$, any singular $x \to y$ walk through $z$ splits into $x \to z$ avoiding $y$ and $z \to y$ avoiding $x$; conversely, concatenating a simple $x \to z$ path in $D \setminus \{y\}$ with a simple $z \to y$ path in $D \setminus \{x\}$ yields a singular walk $x \to y$ through $z$ (internal vertex repetition other than $x, y$ is explicitly permitted in `1207.2556/main.tex` L92). Also $[x, x] = \mathrm{scc}(x)$, and self-loops do not affect intervals.
- **Step 1 (`NP` Membership, L60–64):** $O(N^4 + |\Sigma|N^3)$ certificate check for the four single-digraph variants; for `IR_chain`, stripping trivial ($\sim_{\mathrm{wcc}} = \Delta$) steps leaves at most $N - 1$ state-decreasing steps verifiable in $O(N^5 + |\Sigma|N^4)$ time. Sound.
- **Step 2 & Lemma 1 (L66–85):** For $N \ge 3$, $\mathcal{A}^\circ$ adds $N$ rank-2 flipper letters $f_u(u) = \mathrm{next}(u)$, $f_u(x) = u$ ($x \neq u$) along an $N$-cycle $\mathrm{next}$.
  - Strong connectivity: Hamiltonian cycle $u \xrightarrow{f_u} \mathrm{next}(u)$.
  - Congruence-simplicity: $(x, y) \in \rho$ ($x \neq y$) $\xrightarrow{f_x}$ $(\mathrm{next}(x), x) \in \rho$, and $(u, \mathrm{next}(u)) \in \rho \xrightarrow{f_{\mathrm{next}(u)}} (\mathrm{next}(u), \mathrm{next}^2(u)) \in \rho$ since $u \neq \mathrm{next}(u)$, propagating around the $N$-cycle to $\rho = \nabla$.
  - No nontrivial preserved partial order: $x < y \xrightarrow{f_x} \mathrm{next}(x) \le x$ (strict since $\mathrm{next}(x) \neq x$) $\xrightarrow{f_x} x \le \mathrm{next}(x)$, contradicting antisymmetry.
  - Edge case $|Q| \le 2$: trivially oriented, mapped to a fixed 3-state oriented strongly connected congruence-simple DFA (`F_3`).
- **Step 4 (Lemma 2 & Corollary 3, L87–101):** Verified both directions of Lemma 2 on $D_C$ ($k = 1$, $k = 2$, and $k \ge 3$, including wrap-around fiber of $r_0$). Every flipper $f_u$ has complementary contiguous fibers $\{u\}$ and $Q \setminus \{u\}$ (reduced length $2$), hence preserves **every** cyclic order $C$ on $Q$, independently of $\mathrm{next}$.
- **Step 5 (Lemma 4 — Cycle-Interval Characterization, L107–146):** Independently verified every case:
  - *Part (1) (XOR law $\star\star$):* All four combinations (a)+(c), (b)+(d), (a)+(d), (b)+(c) cleanly yield shortest-path or ($\star$)-contradictions, proving $u \in [x, y] \iff u \notin [y, x]$ for all pairwise distinct $u, x, y$ (hence automatic `scc-dense`).
  - *Part (2) (Strict linear order $\prec_x$):* Antisymmetry, totality, and transitivity (shortest path $R: x \to \{u, v, w\}$ + truncation of $R \cdot P_{uv} \cdot P_{vw}$ at first visit to $w$, which occurs strictly after $u$ since $R$ avoids $w$) are completely airtight.
  - *Part (3) (Exact interval equality $[q_i, q_j]_D = [q_i, q_j]_{D_C}$):* All four cases ($q_0$, $1 \le k < i$, $j < k \le N-1$, and $i < k < j$ via $\prec_{q_i}$) verified with zero gaps in singularity conditions.
- **Step 5 (Proposition 5, L148–165):** All implications $(1) \Rightarrow (2) \Rightarrow (3),(4) \Rightarrow (5)$, $(2) \Rightarrow (6) \Rightarrow (5)$, and $(5) \Rightarrow (1)$ are completely airtight. In $(5) \Rightarrow (1)$, congruence-simplicity forces $\sim_{\mathrm{scc}}(D) \in \{\Delta, \nabla\}$; $\Delta$ yields a nontrivial preserved partial order (contradicting Lemma 1(3)), forcing $D$ strongly connected; applying (iii) to $f_u$ with $x \neq y$ gives ($\star$), Lemma 4 recovers $D_C$ with identical intervals, and Lemma 2 gives orientation of $\mathcal{A}$.
- **Minor non-blocking editorial nits (zero impact on mathematical validity or primary-source fidelity):**
  1. `PROOF.md` L68 (`e.g. $F_3$ below`) and L177 (`$F_3$`, `$F_4$`) refer to the pure-flipper DFAs $F_N := \langle \{0, \dots, N-1\}, \{f_0, \dots, f_{N-1}\} \rangle$ without writing that notation explicitly in Step 2 (unambiguous from Step 2 & `verify.py` L509/L533).
  2. `PROOF.md` L38 (`IR_conn`) and L42 (`IR_chain`) omit repeating the *"strongly connected automaton"* qualification of Volkov A4$^\dag$ / GK2013 $I_\ell(\mathcal{C}_0)$ inside the bullet summary text (already covered by Theorem 1 L54 and Lemma 1 + Prop. 5 L159).
  3. `PROOF.md` L141 ($q_0 \notin [q_i, q_j]_D \implies q_j \prec_{q_i} q_0$) is true and harmless, though unused in L142–144.

---

## 3. Verification Script Audit (`verify.py`) — PASS

- **Execution:** Directly ran `.venv/bin/python -B -W error -u targets/szykula-1407.5068-interval-respecting/verify.py` $\to$ exited `0`, `PASS` (all 4 suites).
- **Exactness / AST Audit:** Parsed AST of all 734 lines: `floats: []`, `truediv: []`, `float_calls: []` (100% pure integer/bitmask arithmetic, zero floats, zero `/`).
- **Non-tautological coverage:**
  - Suite 1: Cross-checks reachability formula against literal finite-state `(vertex, visited_mask)` singular-walk DFS on all $64$ ($N=3$) and $4096$ ($N=4$) loopless digraphs.
  - Suite 2: Exhaustively verifies Lemma 4 over all $63$ ($N=3$) and $4095$ ($N=4$) nonempty digraphs on $F_3$ (`8/63` = `4 × 2` cycles) and $F_4$ (`114/4095` = `19 × 6` cycles, `0` unmatched).
  - Suite 3: Exhaustively verifies Proposition 5 & Lemma 2 over all $4095$ digraphs ($N=4$) for 6 oriented + 6 non-oriented DFAs and over all $24$ 5-cycles ($N=5$) for 5 DFAs.
  - Suite 4: Verifies literal Szykuła `monotonic.tex` L105–117 + Prop. 4 + rank-2 flipper chain end-to-end on YES ($n=3, m=1, N=11$) and NO Fano plane ($n=7, m=7, N=37$, verified UNSAT over all $128$ assignments and non-monotonic via exhaustive PO closure).

---

## 4. Independent Adversarial Literature & Prior-Art Audit (2012–2026) — CLEAR

Spawned dedicated Flash helper `@ir-lit` (now killed) and directly cross-checked key primary sources (`1407.5068v3`, `1207.2556v1`, `2508.15655v4`, `1703.06356`, `1910.01935`, `1404.3311`):
- **No prior art found (2012–2026)** resolving the recognition complexity of automata respecting intervals of a directed graph (nor `GM` or `WM`).
- **Key sources directly verified:**
  - **DMTCS 2013 VoR (`10.46298/dmtcs.619`):** Checked in full by `@ir-lit` — definitions of singular paths, intervals, (i)–(iii), `scc-dense`, Thm 3.2, Cor. 4.1, and $I_\ell(\mathcal{C})$ match `1207.2556v1` with no substantive changes.
  - **Volkov (2025/2026) (`arXiv:2508.15655`):** Class A4$^\dag$ cites GK2013 Cor. 4.1 only for the $(n-1)^2$ reset bound; zero recognition-complexity results listed for A4.
  - **Direct citers inspected:** `LIPIcs.FUN.2022.14` (Fernau–Haase–Hoffmann 2022, cites Szykuła 2015 once for monotonic only); `arXiv:1703.06356` (Ryzhikov–Shemyakov 2018, directly grepped `Monotonic.tex` — cites Szykuła 2015 only for monotonic/orientable); `arXiv:1910.01935` (Wolf 2019, directly grepped — commented footnote citing Szykuła 2015 for orientable only); `arXiv:1404.3311` (directly grepped — 0 hits).
- **Honest Residuals (for Gate 3 `@watch-3`):**
  - API rate limits/timeouts: OpenAlex `filter=cites:` `429` (`W1203745828` [5 citers] and `W1848705440` [31 citers]); CrossRef `429`; S2 `ARXIV:1407.5068` & `ARXIV:1207.2556` `429` (note S2 `DOI:10.1007/978-3-319-22360-5_23` succeeded at `4/4`); `arxiv_fetch.py` synonym query timeout; DBLP JSON parse error.
  - Paywalled / unread VoRs & citers: Springer CIAA 2015 VoR (`10.1007/978-3-319-22360-5_23`), Hoffmann CIAA 2022 (`10.1007/978-3-031-07469-1_18`, `W4285173356` — abstract/web checked), Grech–Kisielewicz *DAM* 2020 (`10.1016/j.dam.2020.04.029`), Berlinkov–Ferens–Szykuła *JCSS* 2020 (`10.1016/j.jcss.2020.08.002` / `1704.08233`), Volkov *RMS* 2022 (`10.4213/rm10005e`), Szykuła PhD thesis (Wrocław 2014/2015), uncached `1702.05455v1` & `1708.04864v1`.
