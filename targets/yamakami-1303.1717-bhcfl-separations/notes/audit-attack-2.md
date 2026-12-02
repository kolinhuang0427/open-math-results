# Adversarial Gate 3 Blind Audit — `targets/yamakami-1303.1717-bhcfl-separations/`

- **Auditor:** `attack-2` (independent blind Pro audit; did **not** read `notes/check-check-1.md`, `notes/check-check-2.md`, or `notes/check-check-3.md`)
- **Pass:** **Pass-2 (FINAL)**
- **Pass-1 Timestamp (UTC):** `2026-12-02T06:32:00Z` (**FAIL** — `B1–B2` surgical text-only fixes in `PROOF.md`)
- **Pass-2 Timestamp (UTC):** `2026-12-02T07:45:00Z` (**PASS** — `0` blocking defects)
- **Primary Source Verified Directly:**
  - Tomoyuki Yamakami, *"Oracle Pushdown Automata, Nondeterministic Reducibilities, and the CFL Hierarchy over the Family of Context-Free Languages"*, `arXiv:1303.1717v2` (`tools/.arxiv_cache/eprint/1303.1717/WEB-posting-CFL-hierarchy-II-2015.tex`, audited verbatim at `L440–475`, `L504–668`, `L890–1010`, `L1150–1260`, `L1310–1405`, `L1765–1805`, `L1945–2010`, `L2149–2150`; specifically Open Problem 5 `L1967–1968`, Wotschke attribution `L465, L1362`, same-alphabet convention `L515`, well-behaved linear-time $m$-reduction NPDA `L522–601`, `Example ex:CFL(k)` `L631–635`, `Proposition first-level-equal` `L920`, `Theorem manyone-btt-equiv` `L986`, `Proposition BHCFL-in-second-level` + `Claim CFL-decomposition` `L1326–1358`); extended abstract in *Proc. SOFSEM 2014*, LNCS vol. 8327, pp. 514–525, `doi:10.1007/978-3-319-04298-5_45` (Springer VoR PDF paywalled; `arXiv:1303.1717v2` dated `2015-05-23` is 16 months newer).
- **Artifacts Audited:** `TARGET.md` (`29` lines), `PROOF.md` (`91` lines), `verify.py` (`887` lines), `notes/lit-check.md`, `notes/watch-1-prior-art.md`, `notes/novelty-gate2-watch-6.md`.
- **Final Pass-2 Verdict:** **PASS (`0` blocking defects)** — Both Pass-1 blocking fixes (`B1` at `PROOF.md L73` and `B2` at `PROOF.md L84`) and all three clarity nits (`N1–N3` at `PROOF.md L48–51, L58, L91`) have been cleanly resolved by `scout-10` (`#2341`). Fresh post-edit execution + AST audit of `verify.py` passed (`exit 0`, `1.27s` real, `33.1 MB` RSS, clean AST). **Ready for publication** (carrying standard non-peer-review label, explicit Wotschke 1978 attribution for $\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL})$ restricting novel contribution to $\mathrm{BH}(\mathrm{CFL}) \subsetneq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$ and $\mathrm{BH}(\mathrm{CFL}) \subsetneq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$, Open Problem 5 Sentence 1 out-of-scope disclosure, and paywalled Springer *SOFSEM 2014* LNCS 8327 VoR PDF disclosure).

---

## 0. Pass-2 Verification Log (`2026-12-02T07:43:20Z`)

1. **`B1` (`PROOF.md L73`) — RESOLVED:** Updated to `linear time \le 2|x| + 4`, matching the exact tight step bound across all branches of $N$ (`verify.py` `build_not_sq_m_npda()`).
2. **`B2` (`PROOF.md L84`) — RESOLVED:** Now accurately distinguishes `L1` ($i \ge 2$), `LO` ($1 \le k \le i - 1 = 0$, impossible), and `LE, GE, GO` ($k = 2t \ge 2$, all impossible at $i = 1$).
3. **`N1–N3` — RESOLVED:** Removed duplicate `\mathrm{1}` in $\Theta$ (`L58`), aligned the $\overline{Dup_2} \in \mathrm{CFL}$ parenthetical with 1-way NPDA odd-length re-association `verify.py L832–850` (`L91`), added explicit $j_s, j_r \ge 1$ (`L48–51`), and removed unused `\{\text{Y}\} \cup` from $A_{\mathrm{comp}}$ (`L51`).
4. **Fresh Post-Edit Script Execution & AST Audit (`2026-12-02T07:43:20Z`) — PASS:**
   - `/usr/bin/time -l env OMP_NUM_THREADS=1 .venv/bin/python -u targets/yamakami-1303.1717-bhcfl-separations/verify.py`: `exit 0`, Suites `0–3 ALL VERIFICATION SUITES PASS`, `1.27s` real, `33.1 MB` max RSS (`22.9 MB` peak footprint).
   - Independent AST check: `887` lines, `floats: []`, `divs: []`, `fcalls: []`, `imports: ['ast', 'collections', 'itertools', 'os']`.

---

## 1. Pass-1 Blocking Text-Only Fixes (Now Resolved in Pass-2)

### `B1` (`PROOF.md L73`): False step-count bound `linear time <= |x| + 4` for $N$ in Lemma 4
- **Current text (`PROOF.md L73`):**
  > *"Now construct an $m$-reduction NPDA $N$ over $\{0, 1\}$ (all branches well-behaved at $\cent, \dollar$, linear time $\le |x| + 4$):"*
- **Exact defect:** The bound `<= |x| + 4` is **literally false**! Along the partition branch (`LE`/`LO`/`GE`/`GO`), $N$ executes $1$ step on $\cent$, $2$ $\lambda$-moves to emit the two-letter tag, $|x|$ input-consuming steps, up to $|x|$ separator $\lambda$-moves (`#` between blocks and `@` before $1^r$), and $1$ step on $\dollar$ — up to **$2|x| + 4$ steps**!
  - Directly verified on `verify.py`'s `build_not_sq_m_npda()`: on `x = "0"` (`|x| = 1`), `max_steps = 6 > 5 = |x| + 4`; on `x = "0111"` (`|x| = 4`), `max_steps = 12 > 8`; on `x = "0111111111"` (`|x| = 10`), `max_steps = 24 = 2|x| + 4 > 14`. (Indeed `verify.py L773` itself passes `max_steps = 2 * len(x) + 12`.)
- **Exact fix:** Replace `linear time \le |x| + 4` with `linear time \le 2|x| + 4` (which satisfies Yamakami's $O(n)$ linear-time requirement `L583` on every computation path, since each $\lambda$-transition emitting a separator `#`/`@` strictly precedes consuming at least one `'1'` or reading $1^r\dollar$, leaving zero $\lambda$-cycles).

### `B2` (`PROOF.md L84`): Internal contradiction on `F = LO` at the $i = 1, j = 1$ boundary
- **Current text (`PROOF.md L84`):**
  > *"at $i = 1, j = 1$, $\mathrm{L1}$ requires $i \ge 2$ in $B_1$, while every $F \in \{\mathrm{LE}, \mathrm{LO}, \mathrm{GE}, \mathrm{GO}\}$ requires $k \ge 2$ (`\le i-1 = 0` or `i = 1` impossible)."*
- **Exact defect:** Saying *"every $F \in \{\mathrm{LE}, \mathrm{LO}, \mathrm{GE}, \mathrm{GO}\}$ requires $k \ge 2$"* **directly contradicts `PROOF.md L64`**, which defines `F = LO` with $k = 2t + 1 \ge 1$ odd and $k \le i - 1$! Indeed, `LO` **does** accept $k = 1$ whenever $i \ge 2$ and $r < i$ (verified directly on `verify.py`: `in_A("LO00#11@") == True` and `in_A("LO00#11@1") == True`, while `in_A("LO0#1@") == False`). The actual reason `LO` rejects at $i = 1, j = 1$ is **not** $k \ge 2$, but that `LO` requires $k \ge 1$ and $k \le i - 1 = 0$ (equivalently popping two `'0'`s before $j_1$, impossible when $i = 1$).
- **Exact fix:** State accurately at `L84`: *"at $i = 1, j = 1$, $\mathrm{L1}$ requires $i \ge 2$ in $B_1$, $\mathrm{LO}$ requires $1 \le k \le i - 1 = 0$ (impossible), and every $F \in \{\mathrm{LE}, \mathrm{GE}, \mathrm{GO}\}$ requires $k = 2t \ge 2$ (with $k \le i - 1 = 0$, $k = i = 1$, or $k = i - 1 = 0$, all impossible)."*

---

## 2. Verified Sound Components (Checklist (a)–(d))

1. **(a) Wotschke (1978) Attribution (`\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL})`) — PASS:**
   - Directly verified in `WEB-posting-CFL-hierarchy-II-2015.tex`: Yamakami explicitly credits Wotschke (`[Wot78]`, *JCSS* **16**:456–461, 1978) for $\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL})$ at both `L465` and `L1362`, yet still listed `$\cfl(\omega)\neq \bhcfl$` inside Open Problem 5 Sentence 2 (`L1968`). Both `TARGET.md` (`L25`) and `PROOF.md` (`L18, L91`) explicitly credit Wotschke (1978) for $\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL})$ and restrict novelty to the two previously open separations $\mathrm{BH}(\mathrm{CFL}) \subsetneq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$ and $\mathrm{BH}(\mathrm{CFL}) \subsetneq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$. (Note for `RESULTS.md`: preserve this exact attribution.)
2. **(b) Mathematical Soundness of $\mathrm{BH}(\mathrm{CFL}) \subsetneq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$ ($Sq$) and $\mathrm{BH}(\mathrm{CFL}) \subsetneq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$ ($Comp$) — 100% SOUND:**
   - **Lemma 2 (`L22–36`):** Every $L \in \mathrm{BH}(\mathrm{CFL})$ over $\Sigma$ lies in $\mathrm{CFL}_{2m} = \bigvee_{s=1}^m (\mathrm{CFL} \wedge \mathrm{coCFL})$ (`Claim CFL-decomposition` `L1334`, same-alphabet convention `L515`). For $\Sigma = \{0\}$, unary CFLs are regular (Parikh) and $\mathrm{REG}$ is Boolean-closed, while $\overline{Comp} = \{\lambda, 0\} \cup \{0^p \mid p \text{ prime}\}$ fails pumping at $u v^{q+1} w = 0^{q(1+|v|)} \in Comp$ for any prime $q > P$. For $\Sigma = \{0, 1\}$, intersecting with $0^* 1^*$ and applying the bijection $\Psi : 0^* 1^* \to \mathbb{N}^2$ yields semilinear $E(L)$ by Parikh + Ginsburg–Spanier Boolean closure, whereas an infinite linear subset of $\{(n, n^2) \mid n \ge 1\}$ with period $(a, b) \neq (0, 0)$ forces $(x_0 + t a)^2 = x_0^2 + t b$ for all $t \ge 0$, hence $a = b = 0$, contradiction.
   - **Lemma 3 (`L42–51`):** Both parity-clean $m$-reduction NPDAs ($N_{\mathrm{sq}}$ with $A_{\mathrm{sq}} = \{\mathrm{Y}\} \cup L_{\mathrm{even}} \cup L_{\mathrm{odd}}$, and $N_{\mathrm{comp}}$ with $A_{\mathrm{comp}}$) satisfy Yamakami's endmarker well-behavedness (`L525, L548`), $ACC(x) \neq \emptyset$ via dummy `'N'` branch (`L597`), linear time $O(|x|)$ on all paths (`L583`), and exact equality chains forcing $j = i^2$ (for $Sq$) and $n = k \cdot j_1$ with $k, j_1 \ge 2$ (for $Comp$). Together with $\mathrm{CFL}_m^{\mathrm{CFL}} \subseteq \mathrm{CFL}_T^{\mathrm{CFL}} = \Sigma_2^{\mathrm{CFL}}$ (`Lemma basic-Turing` `L902`) and $\mathrm{CFL}_m^{\mathrm{CFL}} \subseteq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})} = \mathrm{CFL}_{btt}^{\mathrm{CFL}}$ (`Theorem manyone-btt-equiv` `L986`), this yields $Sq \in \Sigma_2^{\mathrm{CFL}} \setminus \mathrm{BH}(\mathrm{CFL})$ and $Comp \in \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})} \setminus \mathrm{BH}(\mathrm{CFL})$.
   - **Lemma 4 (`L55–85`):** Verified `Proposition first-level-equal` (`L920`, $\mathrm{CFL}_m^{\mathrm{CFL}_2} = \mathrm{CFL}_T^{\mathrm{CFL}} = \Sigma_2^{\mathrm{CFL}}$) directly in `WEB-posting-CFL-hierarchy-II-2015.tex` (`L944–956`), and verified all five tag modes (`L1, LE, LO, GE, GO`) of $B_1 \in \mathrm{CFL}$, $B_2 \in \mathrm{CFL}$ (same alphabet $\Theta$), and $N$:
     - Direct branches cover $x \notin 0^+ 1^+$, $i = 1, j \ge 2$, and $1 \le j < i$.
     - For $i \ge 2$ and $i \le j < i^2$: $j = k i + r$ ($1 \le k \le i-1, 0 \le r < i$) is covered by `L1` ($k=1$), `LE` ($k \ge 2$ even), `LO` ($k \ge 1$ odd, including $k = 1$ and $k \ge 3$); conversely `L1`/`LE`/`LO` enforce $k \le i - 1$ and $r < i$, so $k i + r \le i^2 - 1 < i^2$.
     - For $i \ge 2$ and $j > i^2$: even $i$ is covered by `GE` ($k = i, r \ge 1 \implies k i + r > i^2$); odd $i \ge 3$ is covered by `GO` ($k = i - 1$ even, $r > i \implies (i-1)i + r > i^2$).
     - Thus $f_N(x) \cap (B_1 \cap \overline{B_2}) \neq \emptyset \iff x \notin Sq$, giving $\overline{Sq} \in \Sigma_2^{\mathrm{CFL}}$ and $Sq \in \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$.
3. **(c) Honest Scope Boundary Excluding Sentence 1 — PASS:**
   - Both `TARGET.md` (`L22`) and `PROOF.md` (`L9–10`) explicitly exclude Open Problem 5 Sentence 1 ($\Sigma_{k,e}^{\mathrm{CFL}} = \Sigma_{k,e+1}^{\mathrm{CFL}} \implies \Sigma_{k+1}^{\mathrm{CFL}} = \Sigma_{k+2}^{\mathrm{CFL}}$ for $k \ge 2$) as remaining open, with an accurate Kadin-level explanation citing `Theorem Sigmap-k-Boolean-eq` (`L1779`).
4. **(d) *SOFSEM 2014* LNCS 8327 VoR & Novelty Receipts — PASS:**
   - Audited `notes/lit-check.md`, `notes/watch-1-prior-art.md`, and `notes/novelty-gate2-watch-6.md`: `arXiv:1303.1717v2` (`2015-05-23`) supersedes *SOFSEM 2014* LNCS **8327** (`doi:10.1007/978-3-319-04298-5_45`, Springer PDF paywalled); Semantic Scholar (`15` citers incl. `contexts`), Crossref (`7`), OpenCitations (`9`), OpenAlex (`11`/`10`), and Yamakami's later arXiv sources through 2025/2026 (`1202.4883`, `1508.05814`, `2112.09383` / *I&C* 2025, *ICTCS 2021*) show `0` prior resolutions of $\mathrm{BH}(\mathrm{CFL}) \subsetneq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$ or $\mathrm{BH}(\mathrm{CFL}) \subsetneq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$.
5. **Direct Script Execution & AST Audit (`2026-12-02T06:21:03Z`) — PASS:**
   - Executed `/usr/bin/time -l env OMP_NUM_THREADS=1 .venv/bin/python -u targets/yamakami-1303.1717-bhcfl-separations/verify.py`: `exit 0`, Suites `0–3 ALL VERIFICATION SUITES PASS`, `1.15s` real, `33.4 MB` max RSS (`23.2 MB` peak footprint).
   - Independent AST check: `887` lines, `floats: []`, `divs: []`, `fcalls: []`, `imports: ['ast', 'collections', 'itertools', 'os']`.
   - Independent auditor stress test (`<2s`, `<50 MB` RAM): verified no partition of $0^i 1^{i^2}$ ($i = 1..5$) is accepted by $B_1 \cap \overline{B_2}$, verified `LO` boundary (`LO00#11@`, `LO00#11@1` accepted; `LO00#11@11`, `LO0#1@` rejected), verified `A_sq` at $i = 2..6$, and measured exact max step counts of $N$ (`max_steps = 2|x| + 4` on `x = 0, 01, 011, 0111, 0111111111`).

---

## 3. Non-Blocking Clarity Nits (`N1–N3`)

1. **N1 (`PROOF.md L58`):** Query alphabet $\Theta := \{0, 1, \#, @, \mathrm{L}, \mathrm{G}, \mathrm{E}, \mathrm{O}, \mathrm{1}, \mathrm{Y}, \mathrm{N}\}$ duplicates the symbol `1` (both `1` and `\mathrm{1}`); drop the duplicate `\mathrm{1}` to match the 10-symbol alphabet in `verify.py L746`.
2. **N2 (`PROOF.md L91`):** In the illustrative $\overline{Dup_2} \in \mathrm{CFL}$ parenthetical, *"mismatched characters at symmetric positions around a guessed midpoint"* should read *"mismatched characters at corresponding positions $i$ and $m+i$ (recognized by a 1-way NPDA via the re-association $w = u a u' v' b z$ with $|u| = |u'|$, $|v'| = |z|$, $a \neq b$, matching `verify.py L832–850`)"*, since a 1-way NPDA checks odd-length centered blocks rather than symmetric positions around the midpoint directly.
3. **N3 (`PROOF.md L51`):** `\{\text{Y}\} \cup` in $A_{\mathrm{comp}}$ is unused ($N_{\mathrm{comp}}$ never emits `Y`, and `verify.py L376–392` omits `Y` from `a_comp`); harmless, can optionally be removed for exact alignment with `verify.py` (and note $j_r \ge 1$ in `L48, L51`).
