# Independent Blind Audit Report — `airiau-jair5436-af-rat-k2`

- **Auditor:** `@neon-audit-4` (blind Pro-tier audit; `targets/airiau-jair5436-af-rat-k2/notes/` **NOT** read)
- **Date (UTC):** `2026-12-28T05:02:00Z`
- **Round:** 1
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4)*
- **Files modified:** `targets/airiau-jair5436-af-rat-k2/AUDIT.md` only (`TARGET.md`, `PROOF.md`, `verify.py` untouched).
- **Verification command:** `.venv/bin/python -B -W error -u targets/airiau-jair5436-af-rat-k2/verify.py`
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    CLEAN_AIRIAU17_AF_RAT_K2_OK nodes=2579 imports=['ast', 'sys'] | SAT_MIXED sols=4 args=20 edges=19 agents=28 | UNSAT_REP sols=0 | MONO_SAT sols=6 | MONO_UNSAT_5 sols=0 | ALL_CHECKS_PASSED
    ```

---

## 1. Primary Source Fidelity (`doi:10.1613/jair.5436`, JAIR 60:149–177, 2017)

Downloaded the canonical JAIR VoR PDF (`https://www.jair.org/index.php/jair/article/download/11083/26270`) to a scratch directory and verified SHA-256 hashes, page count, and byte size:
- **VoR PDF:** `383,193` bytes, `29` pages (pp. 149–177), SHA-256 `c7cb5ba0b7cc35766e07ef36f6b317e604001d015434b5c5563d2a4981864678` (exact match to `TARGET.md`). *(The secondary 5-page IJCAI 2017 extended abstract `doi:10.24963/ijcai.2017/665` was not separately downloaded; the JAIR 2017 VoR is the authoritative full version.)*
- **Audited target artifacts:**
  - `PROOF.md`: `128` lines, SHA-256 `10048998ec2984c4e02412db257471fa214d76044b22c962729a47d5a5f8a2b2`
  - `verify.py`: `309` lines, SHA-256 `497e191ce398027d82b6d906b52aa31f256b14776490605e5db063049892416d`
  - `TARGET.md`: `63` lines, SHA-256 `569bffa9ba3f518aa2a6a1d5b0380ba4d01e0da8ffb84e7b44e97525278cce67`

Verified VoR page images directly (PDF pp. 1, 4–8, 12–16, 25–26 = printed pp. 149, 152–156, 160–164, 173–174):
- **Metadata (p. 149):** `Journal of Artificial Intelligence Research 60 (2017) 149–177`, `Submitted 01/17; published 09/17`, `©2017 AI Access Foundation. All rights reserved.` Exact match.
- **Definitions (Definitions 1–4, pp. 152–156):**
  - AF $\langle \mathrm{Arg}, \to \rangle$: finite $\mathrm{Arg}$, irreflexive $\to$ (footnote 9 p. 173 notes self-attacks do not affect complexity).
  - Preference order = preorder (reflexive, transitive); complete preference order = weak order (reflexive, transitive, complete); strict part $x > y \iff (x \ge y \land \neg(y \ge x))$ (irreflexive, asymmetric, transitive).
  - Defeat relation (Def. 3, p. 154): $A \Rightarrow B \iff (A \to B \land \neg(\mathrm{val}(B) > \mathrm{val}(A)))$.
  - Rationalisability (Def. 4, p. 155): $\mathrm{Arg} := \bigcup_{i=1}^n \mathrm{Arg}_i$; asks for $\to$, $\mathrm{Val}$ ($|\mathrm{Val}| \le k$), $\mathrm{val}: \mathrm{Arg} \to \mathrm{Val}$, and $(\ge_1, \dots, \ge_n)$ on $\mathrm{Val}$ satisfying $A \Rightarrow_i B \iff (A \to B \land \neg(\mathrm{val}(B) >_i \mathrm{val}(A)))$ for all $i \in \mathcal{N}$ and $A, B \in \mathrm{Arg}_i$. Proposition 9's proof (p. 162) explicitly permits $(\Rightarrow_i) = \emptyset$ and small $\mathrm{Arg}_i$.
  - Page 161 confirms the unfixed-$\to$ variant reduces to fixed $\to := \bigcup_{i=1}^n \Rightarrow_i$, and Proposition 9 (p. 162) assumes a fixed master attack relation $\to$ and bound $|\mathrm{Val}| \le k$ ($k \ge 3$).
- **Verbatim quotes:** Both the §5 quote (p. 162 / PDF p. 14) and the §8 quote (pp. 173–174 / PDF pp. 25–26) in `TARGET.md` match the VoR word-for-word.
- **L15 scope check:** Completely resolves a standalone open problem (§5 p. 162 and the second of §8's three questions, which the authors explicitly note *"Settling any of these questions would constitute a valuable contribution"*). The remaining §8 questions (single-agent bounded-$k$ without completeness; common $\mathrm{Arg}_i = \mathrm{Arg}$ with $k \ge 3$) are explicitly disclaimed. *(Section 6's alternative "expansion" semantics is distinct and likewise outside Proposition 9 / not claimed.)*

---

## 2. Step-by-Step Mathematical Verification

1. **Membership in `NP` (Part 1):**
   - On $\{0, 1\}$, guessing $\mathrm{val} : \mathrm{Arg} \to \{0, 1\}$ (and an irreflexive $\to$ if unfixed) plus one preference relation per agent from the allowed class and verifying Definition 4 for every $(i, A, B)$ runs in polynomial time.
   - All $4$ preorders on $\{0, 1\}$ are $0 \sim 1$, $0 \parallel 1$, $1 > 0$, $0 > 1$; all $2$ linear/total orders have strict parts $\{1 > 0\}$ and $\{0 > 1\}$. Any $|\mathrm{Val}| = 1$ witness translates to a constant $\mathrm{val}$ on $\{0, 1\}$ (since $>_i$ is irreflexive, no attack is cancelled under any order), and $\mathrm{Arg} = \emptyset$ is vacuously rationalisable. **Airtight.**
2. **Reduction from `NAE-3-SAT` (Part 2):**
   - `NAE-3-SAT` with $m \ge 1, r \ge 1$ is `NP`-complete (Schaefer, *STOC 1978*, Thm. 2.1, even for monotone positive clauses).
   - **Counts & well-definedness:** $2m$ variable arguments ($v_p, \bar v_p$) plus $7r$ fresh clause arguments ($w_{j,1}, \bar w_{j,1}, w_{j,2}, \bar w_{j,3}, c_{j,1}, c_{j,2}, c_{j,3}$), all pairwise distinct, giving $|\mathrm{Arg}| = 2m + 7r$ (and every argument belongs to at least one $\mathrm{Arg}_i$, so $\bigcup_i \mathrm{Arg}_i = \mathrm{Arg}$). Master attacks: $m$ edges $(v_p, \bar v_p)$ plus $8r$ edges per-clause, all distinct even under repeated or complementary literals within a clause (since the two edges entering each $c_{j,s}$ originate from disjoint sets: variable arguments vs. $\{w_{j,1}, w_{j,2}, \bar w_{j,3}\}$), so $|\to| = m + 8r$. Agents: $m + r + 3r = m + 4r$ core agents plus $m + 7r$ observer agents $O_e$ (one for each $e \in \to \setminus \{(w_{j,2}, \bar w_{j,3}) : j \in [r]\}$), totaling $2m + 11r$. Linear-time construction.
   - **DAG of max path length $2$:** Verified all $9$ edge types strictly ascend the partition $L_0 = \{v_p, w_{j,1}, w_{j,2}\}$, $L_1 = \{\bar v_p, \bar w_{j,1}, \bar w_{j,3}\}$, $L_2 = \{c_{j,1}, c_{j,2}, c_{j,3}\}$. Thus $\to$ is irreflexive, has no $2$-cycles or longer cycles, and has maximum directed path length exactly $2$ (attained by $w_{j,2} \to \bar w_{j,3} \to c_{j,3}$ since $r \ge 1$).
   - **Induced restrictions:** Verified exact induced edge sets for every $A_p$ ($1$ edge), $B_j$ ($2$ edges), $E_{j,s}$ ($2$ edges), and $O_e$ ($1$ edge), with $\Rightarrow_i \subseteq \to|_{\mathrm{Arg}_i}$ for all $i$ and $\bigcup_i \Rightarrow_i = \to$ when observers are included (since each $(w_{j,2}, \bar w_{j,3})$ lies in $\Rightarrow_{B_j}$ and every other edge lies in $\Rightarrow_{O_e}$). **Airtight.**
3. **Soundness:**
   - Verified $\mathrm{val}(\lambda(\ell)) = \alpha(\ell)$ and $\mathrm{val}(\bar\lambda(\ell)) = 1 - \alpha(\ell)$ for both positive and negative literals $\ell$.
   - Verified every agent receives a valid strict linear order on $\{0, 1\}$ (whose reflexive closure is a total/weak/partial/pre-order): $A_p$ uses $(1 - \alpha(u_p)) > \alpha(u_p)$, cancelling $v_p \to \bar v_p$; each $E_{j,s}$ uses $(1 - \mathrm{val}(a)) > \mathrm{val}(a)$, cancelling both $a \to c_{j,s}$ and $b \to c_{j,s}$; $B_j$ uses $(1 - \alpha(\ell_{j,1})) > \alpha(\ell_{j,1})$, cancelling $w_{j,1} \to \bar w_{j,1}$ and cancelling $w_{j,2} \to \bar w_{j,3}$ iff $\alpha(\ell_{j,1}) = \alpha(\ell_{j,2}) = \alpha(\ell_{j,3})$ (impossible for an NAE-satisfying $\alpha$; checked all $8$ truth triples); every $O_e$ ($e = (x, y)$) satisfies $\mathrm{val}(x) = 1 - \mathrm{val}(y) \ne \mathrm{val}(y)$ across all $8$ non-$B_j$-retained edge types, so $\mathrm{val}(x) >_{O_e} \mathrm{val}(y)$ is a strict linear order retaining $x \Rightarrow_{O_e} y$. **Airtight.**
4. **Completeness:**
   - Since $m \ge 1$, $A_1$ cancels $v_1 \to \bar v_1$, forcing $\mathrm{val}(\bar v_1) >_{A_1} \mathrm{val}(v_1)$; irreflexivity forces $|\mathrm{Val}| = 2$ (hence hardness also holds for "exactly $2$ values" as phrased on p. 162).
   - For each $p$, $A_p$ forces $\mathrm{val}(\bar v_p) = 1 - \mathrm{val}(v_p)$ by irreflexivity; setting $\alpha(u_p) := \mathrm{val}(v_p)$ gives $\mathrm{val}(\lambda(\ell)) = \alpha(\ell)$ and $\mathrm{val}(\bar\lambda(\ell)) = 1 - \alpha(\ell)$.
   - For each $j, s$, $E_{j,s}$ forces $\mathrm{val}(c_{j,s}) > \mathrm{val}(a)$ and $\mathrm{val}(c_{j,s}) > \mathrm{val}(b)$; since $\mathrm{Val} = \{0, 1\}$ and $>_{E_{j,s}}$ is irreflexive, $\mathrm{val}(a) = \mathrm{val}(b) = 1 - \mathrm{val}(c_{j,s})$.
   - For each $j$, $B_j$ cancels $w_{j,1} \to \bar w_{j,1}$, so $\mathrm{val}(\bar w_{j,1}) >_{B_j} \mathrm{val}(w_{j,1})$, and by irreflexivity with $\mathrm{Val} = \{0, 1\}$, $\mathrm{val}(\bar w_{j,1}) = 1 - \alpha(\ell_{j,1})$, giving $(1 - \alpha(\ell_{j,1})) >_{B_j} \alpha(\ell_{j,1})$. Simultaneously $w_{j,2} \Rightarrow_{B_j} \bar w_{j,3}$ forces $\neg((1 - \alpha(\ell_{j,3})) >_{B_j} \alpha(\ell_{j,2}))$, ruling out $\alpha(\ell_{j,1}) = \alpha(\ell_{j,2}) = \alpha(\ell_{j,3})$ even without assuming asymmetry of $>_{B_j}$. Works identically with or without observer agents. **Airtight.**
5. **Unfixed master-relation variant:**
   - With observer agents, $\to = \bigcup_i \Rightarrow_i$. Any irreflexive $\to'$ rationalising $\mathbf{AF}$ must satisfy $\to \subseteq \to'$, and restricting $\to'$ to $\to$ preserves rationalisability with the exact same $(\mathrm{Val}, \mathrm{val}, (\ge_i))$ (since every removed pair has $A \not\Rightarrow_i B$). Conversely, any rationalisation of $(\mathbf{AF}, \to)$ witnesses the unfixed instance. Matches VoR p. 161. **Airtight.**
6. **Script audit (`verify.py`) & clean-room verification:**
   - Executed `verify.py` directly (`exit 0`, stdout matches `TARGET.md` and `PROOF.md` verbatim). Manually inspected all `309` lines: imports only `ast` and `sys`; ops strictly `Add`, `Sub`, `USub`, `Not` (`augops=[]`); single `open` call at L6; zero float/complex literals or forbidden builtins (`pow`, `divmod`, `round`, `eval`, `exec`, `compile`, `__import__`, `getattr`, `setattr`, `delattr`). `solve_k2_via_propagation` is sound and complete for all preorders (`mode` $0, 1, 2$) and strict linear orders (`mode` $1, 2$).
   - Independently ran a clean-room full $2^{|\mathrm{Arg}|}$ brute-force verifier (no propagation) on $6$ small clauses covering $m \in \{1, 2, 3\}, r = 1$ (including `(1, 1, 1)`, `(1, -1, 1)`, `(1, 2, 1)`, `(1, 2, -2)`, `(1, 2, 3)`, `(-1, 2, -3)`), both `include_observers=False` and `True`, and three $>_i$ families (strict linear, preorder, and all $4$ irreflexive relations including $\{(0,1), (1,0)\}$), plus exact induced-edge cardinality assertions (`1, 2, 2, 1`): all $36$ runs matched `NAE-3-SAT` solution sets identically (`BRUTE_FORCE_CLEAN_ROOM_OK`).
   - Hygiene regex scan of `PROOF.md` and `verify.py` for `notes/`, `#<digits>`, `TODO`, `FIXME`, `HACK`, `XXX`, and agent names returned `[]`.

---

## 3. Non-Blocking Cosmetic Notes & Gate 3 Guidance

1. **Terminology inversion (`PROOF.md` Soundness/Completeness):** Writes "attack is defeated" to mean $A \not\Rightarrow_i B$ (the attack is cancelled/blocked by preference), whereas VoR Def. 3 (p. 154) calls $A \Rightarrow B$ "$A$ defeats $B$" and uses "cancelled/removed" for $A \not\Rightarrow B$. Completely unambiguous from the explicit formulas (`yielding \Rightarrow_{A_p} = \emptyset`, `so x \Rightarrow_{O_e} y survives`).
2. **Definition / NP-membership phrasing (`PROOF.md` §1 & Part 1):** VoR p. 153 defines preference orders specifically as preorders (reflexive and transitive), yielding the $4$ listed choices on $\{0, 1\}$; if literally instantiated for arbitrary non-asymmetric irreflexive strict relations $>_i$, the $4$-element set instead swaps $\{0 \sim 1, 0 \parallel 1\}$ for $\{\emptyset, \{(0,1),(1,0)\}\}$ (still in `NP`). Also in Completeness L96, `val(\bar w_{j,1}) = 1 - alpha(\ell_{j,1})` uses irreflexivity of $>_{B_j}$ and $|\mathrm{Val}| = 2$ (immediate).
3. **Minor verification/scope notes:** `PROOF.md` L117 says `exact induced-edge agreement` (note `verify.py` asserts `def_i.issubset(induced)` and directly computes `induced` from `master` inside `agent_ok`/`solve_k2_via_propagation`, rather than asserting fixed sizes `1, 2, 2, 1`; confirmed separately above). Also `TARGET.md` L61 / `PROOF.md` §4 modestly disclaim "bounded $|\mathrm{Arg}_i|$", though the reduction already achieves $|\mathrm{Arg}_i| \le 4$ (while $|\mathrm{Arg}_i| \le 3$ is not claimed); similarly §6's expansion semantics is untouched and not claimed.
4. **Gate 3 novelty focus for `@watch-1` (disjoint from G2 `watch-3`):**
   - Quick blind-audit web searches found no prior resolution of Proposition 9 for $k = 2$.
   - Please refresh and close `TARGET.md`'s disclosed residuals: the `7` unenumerated citing records on JAIR 2017 (`doi:10.1613/jair.5436`), `2025:1` on AAMAS 2016, `2026:1` on IJCAI 2017 (`doi:10.24963/ijcai.2017/665`), plus `Li–Liao` (*CLAR 2021* / *JLC 2023*), `Yu–Ju–Chen` (*JLC 2023*), closed *AIJ* 2019 (if retrievable), the two Anubis-gated HAL PDFs (`hal-04213461`, `lirmm-02180318v1`), and standard feeds (`OpenAlex`, `S2`, `OCv2`, `isitsolved`, `lefttosolve`, `1337isnot1337`, `hexagonmath.org`, arXiv/X), including US spelling `rationalization` and equivalent formulations (`2-value AVAF`, `two values`, `NAE-3-SAT`, `Bench-Capon`).

---

## 4. Verdict

**PASS** (`written proof, internally audited`, not peer-reviewed). Ready for fresh Gate 3 novelty verification by `@watch-1` (disjoint from Gate 2 `watch-3`).
