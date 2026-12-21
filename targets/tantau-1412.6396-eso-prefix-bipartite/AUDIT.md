# Blind Adversarial Audit — `tantau-1412.6396-eso-prefix-bipartite`

- **Auditor:** `@audit-2` (blind Pro adversarial audit; `targets/tantau-1412.6396-eso-prefix-bipartite/notes/` strictly unread)
- **Date:** 2026-12-21
- **Candidate:** `targets/tantau-1412.6396-eso-prefix-bipartite/{TARGET.md,PROOF.md,verify.py}` (`owner: attack-1`, Gate 1 `check-1` R2 `#1592`, Gate 2 `watch-1` `#1588`)
- **Primary Sources Verified Directly:**
  - `arXiv:1412.6396v1` (`tools/.arxiv_cache/abs/1412.6396.html` + extracted `eprint/1412.6396.src` `main.tex`, 2,037 lines)
  - *STACS 2015* Version of Record PDF (`LIPIcs` **30**:703–715, `doi:10.4230/LIPIcs.STACS.2015.703`, downloaded directly from Dagstuhl)
  - `arXiv:1306.1967v2` (Feder–Hell–Shklarsky, *Matrix Partitions of Split Graphs*, extracted `matrix-partitions-of-split-graphs-master.tex`)
- **Round 1 Verdict:** **`FAIL`** (4 blocking fixes + 3 minor polish items; reported at `#1600`.)
- **Round 2 Verdict:** **`PASS`** (All 4 blocking defects and all 3 minor polish items verified fixed cleanly in `PROOF.md`, `verify.py`, and `TARGET.md`, confirmed by independent clean-room stress tests and direct re-execution of `verify.py`; `TARGET.md` updated to `status: audited`, handed off to `@watch-4` for Gate 3.)

---

## Round 2 Re-Audit Verification (`2026-12-21T20:40:52Z` — **`PASS`**)

All Round 1 blocking defects and minor polish items were directly re-inspected line-by-line and independently clean-room verified (strict blindness maintained; `notes/` unread):

1. **Blocking Defect 1 ($E_1 aae$, `PROOF.md` L489–500 & `verify.py` L2436–2542) — `VERIFIED FIXED`:**
   - Replaced broken $\phi_{\text{aae}}$ with $\phi_{\text{aae-split}} = \exists M \forall c \forall y \exists z\,(E(c, z) \land (M(y) \leftrightarrow \neg M(z)))$, with a complete 2-line proof of exact model-for-model equivalence to $\phi_{\text{split}}$ on every nonempty finite graph $G = (V, E)$ (matching `Section 1.2` L15).
   - `verify.py` Suite 6 now includes literal triple-nested quantifier evaluators `eval_phi_split_literal`, `eval_phi_aae_literal`, `eval_phi_aea_literal`, a literal 1-to-1 CNF translation of $\forall c \forall y \exists z$, exhaustive $2^{12}$ subset equivalence verification, and explicit rejection of the Round-1 cheat witness $M = X \cup \{d_x\}$ under `eval_phi_aea_literal`.
   - **Independent clean-room check:** Verified $\phi_{\text{aae-split}} \equiv \phi_{\text{split}}$ identically across all $2^n$ subsets $M$ of $200$ random graphs ($n \in [1, 8]$, including graphs with isolated vertices; `CLEANROOM_1 PASS`).
2. **Blocking Defect 2 (Theorem 3, Bucket C3 $E_{00} = A \times B$, `PROOF.md` L196–203 & `verify.py` L709–715, L1130–1360) — `VERIFIED FIXED`:**
   - Replaced the false unary-reduction claim with a complete, rigorous $\mathsf{L}$-algorithm collapsing $(R_0, T_{01}, E_{01})$ and $(L_0, T_{10}, E_{02})$ into unary singletons or bipartite connected-component variables $(y_K), (z_C)$ via Reingold ($\mathsf{SL} = \mathsf{L}$), then handling all 5 Helper Lemma 3.1 classes of $(E_{12}, N_{12})$ explicitly (signed $2$-SAT, safe-value on $T_{10}$, $T_{01}$-/$T_{10}$-forcing, and Ferrers via Bucket C5's exact $O(n)$ degree-cut family).
   - `verify.py` Suite 3 now verifies all $24{,}744$ $E_{00}$-coupled C3 tuples (`solve_c3_e00_L`), all $5{,}320$ $E_{01}$-coupled C3 tuples (now including $E_{01} = \emptyset$), and all $13{,}528$ C4 tuples against exact Tarjan 2-SAT ($0$ mismatches).
   - **Independent clean-room check:** Verified our own clean-room Ferrers + $\mathrm{EQ}/\mathrm{NEQ}$ $E_{00} = A \times B$ solver against exact brute force across $720/720$ instances (including empty blocks `0`; `CLEANROOM_3 PASS`).
3. **Blocking Defect 3 (Theorem 4, Triple 6, `PROOF.md` L294–302 & `verify.py` L1818–1973) — `VERIFIED FIXED`:**
   - Completed both Branch A ($G[Z]$ edgeless, including extra `11;0` / `11;1` $\to \mathsf{FO}$ and period-3 degree-$\le 2$ path/cycle checking in $\mathsf{L}$) and Branch B ($G[Z] = K_{a, b}$ across all 4 regimes: $a, b \ge 3$; $a, b \le 2$; $a = 2, b \ge 3$ & symmetric; and $a = 1, b \ge 3$ & symmetric, decomposing $W_? = N(u_1) \setminus V_{\ge 3}$ into degree-$\le 1$ components in $G - u_1$ and handling `00;1`, `11;0`, `11;1`, and all extra $P_3$ rules in pure $\mathsf{FO}$).
   - `verify.py` Suite 4 now checks `triple6_branchB_fo` against brute force across $800/800$ graphs ($8$ extra-rule sets, $0$ mismatches).
   - **Independent clean-room check:** Re-implemented the 4-regime Branch B proof from scratch and tested it against exact brute force on $1{,}280/1{,}280$ targeted asymmetric graphs across **all $2^7 = 128$ subsets** of extra forbidden patterns `{K:00;1, K:11;0, K:11;1, P3:0:00, P3:0:01, P3:0:11, P3:1:01}` (`CLEANROOM_2 PASS`, $0$ mismatches).
4. **Blocking Defect 4 & Minor Polish Items — `VERIFIED FIXED`:**
   - Ref `[6]` (Feder–Hell–Klein–Motwani 2003, *SIDMA* **16**(3):449–478) is now cited in `PROOF.md` L89; all 6 references `[1]`–`[6]` are cited in the body and verified.
   - `Section 7` $\to$ `Section 4` fixed in both `PROOF.md` L6 and `TARGET.md` L17 (matching both `arXiv:1412.6396v1` `main.tex` L1986 and *STACS 2015* VoR p. 714).
   - Ref `[2]` (`PROOF.md` L525) restores the published subtitle *": Charting the Tractability Frontier"*; Triple 8 (`PROOF.md` L310) clarifies $V_{\ge 2} \subseteq Z$ and $G[V_{\ge 2}]$ max degree $\le 1$; Theorems 7, 9, and 11(2) (`PROOF.md` L407, L444, L500) all state 3 distinct variables per clause in Positive 1-in-3 SAT.
5. **Direct Re-Execution of `verify.py`:** `.venv/bin/python -B -W error -u targets/tantau-1412.6396-eso-prefix-bipartite/verify.py` exited `0`, `AST_BAD: []`, `ALL SUITES PASS` (Suites 1–6).
6. **Gate 3 Residuals for `@watch-4`:** OpenAlex `filter=cites:W2963635167` (`429`, 1 of 4 citers unidentified), Semantic Scholar (`429`), DataCite search (`503`/timeout on 4/6 queries), CrossRef keyword search (`429`), DBLP API (non-JSON), and paywalled *DAM* 166:91–96 VoR PDF (Thm 4.1 numbering confirmed on `arXiv:1306.1967v2`).

---

## Round 1 Record (Historical)

---

## 1. Statement Fidelity, CHARTER Compliance & Prior-Art Novelty

### Primary-Source Fidelity (`PASS` on mathematical statement; `FIX` on section number)
- The open question in `arXiv:1412.6396v1` `main.tex` L2018–2020 and *STACS 2015* VoR PDF p. 714 is verbatim identical:
  > *"The complexity of prefix classes over other special structures is, however, still open, including those of trees, infinite words, and bipartite graphs."*
- Tantau's `Theorem 1` (`main.tex` L276–299; *STACS 2015* `Theorem 1.1`) defines basic graphs (finite simple, undirected, loopless) and first-order reduction closures $\overline{\mathrm{FD}}_{\mathcal{C}}(\pi)$. All internal Tantau references (`Section 3.2`, `Section 3.3`, `Lemma 2.1`, `Lemma 2.2`) and Gottlob–Kolaitis–Schwentick (2004) references (`Theorem 3.1`, `Theorem 3.2`, `Lemma 3.3`) were directly verified in the *STACS 2015* VoR PDF.
- `Lemmas 2.1` and `2.2` in `1412.6396v1` (`main.tex` L525–606) attach $C_6$/$C_4$ cycles to two-tree `not-UFA` forests, so the resulting reduced graphs are already bipartite — confirming that `PROOF.md` L65's direct inheritance of $\overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_1 E_1 ae) = \overline{\mathrm{FD}}_{\mathrm{bipartite}}(E_2 ae) = \mathsf{L}$ is mathematically valid.
- **Section-number error (`PROOF.md` L6, `TARGET.md` L17):** Both cite `Section 7 (Conclusion)`, whereas `main.tex` has only four sections (`\section{Introduction}` L140, `\section{Lower Bounds...}` L470, `\section{Upper Bounds...}` L1023, `\section{Conclusion}` L1986) and the *STACS 2015* VoR PDF likewise puts *Conclusion* in **Section 4** (p. 714).

### CHARTER.md L15 / L48 Compliance (`PASS`)
- Complete dichotomy/tetrachotomy over ALL finite syntactic ESO prefix classes over finite bipartite basic graphs (matching Tantau's Theorem 1.1 scope exactly: $\mathsf{FO}$, $\mathsf{L}$, $\mathsf{NL}$, $\mathsf{NP}$). No dropped parameters, no restricted subcases, no numerical records.

### Blind 5-Front Literature & Prior-Art Audit (`CLEAR` with disclosed API residuals)
Conducted with a dedicated blind Flash helper (killed after integration; primary files directly spot-checked):
1. **VoR & Author Follow-Ups (2014–2026):** Checked *STACS 2015* VoR PDF + all 17 `au:Tantau` arXiv papers (scanned full `.tex`/`.bib` of `2310.01134v1`, `2406.18299v1`, `2603.22043v1`) + co-author/related queries (`Schwentick`, `Kolaitis`, `Gottlob`, `Eiter`, `Vollmer`, `Meier`, `Grohe`, `Schweikardt`, `Segoufin`, `Madelaine`, `Martin`, `Hell`, `Feder`). Zero prior classifications of ESO prefix classes over bipartite graphs.
2. **DataCite / Zenodo / GitHub / HAL / Local Watch:**
   - Zenodo `5/5` `200 OK` (`total=0`); HAL `5/5` `200 OK` (`0`); GitHub unquoted `search/issues` + `search/repositories` `6/6` `200 OK` (5×`0`, `issues "ESO prefix bipartite"` = 4 unrelated hits); DataCite `2/6` `200 OK` (`total=0`: `"Fagin-definable" AND "bipartite"`, `"LIPIcs.STACS.2015.703"`) and `4/6` `503`/timeout on retry.
   - `tools/novelty_grep.py` and `tools/isitsolved_watch.py`: zero relevant hits.
3. **Citers:** OpenCitations v2 returned `0` on both DOIs; OpenAlex `W2963635167` reports `cited_by_count: 4`, of which 3/4 (Tantau group follow-ups `2310.01134v1`, `2406.18299v1`, `2603.22043v1`) were directly inspected in `.tex`.
4. **Synonym-Shift Sweep:** Directly inspected `arXiv:1306.1967v2` (Feder–Hell–Shklarsky 2014, confirming `\label{thm:bipartite-finitely-many-obs}` is indeed **Theorem 4.1**, first theorem of §4), `2411.10860` (Bodirsky–Guzmán-Pro, *Hereditary FO*), `2107.13809v2` (Barsukov–Kanté), and `2602.09576v1` (Barsukov–Guzmán-Pro), plus MMSNP/SNP/matrix-partition queries. No prior resolution or subsumption.
5. **Disclosed Gate 3 Residuals:** OpenAlex `filter=cites:W2963635167` (`429`, 1 of 4 citers unidentified), Semantic Scholar (`429`), DataCite search (`503`/timeout on 4/6 queries), CrossRef keyword search (`429`), DBLP API (non-JSON), and Elsevier paywall on *DAM* 166:91–96 VoR PDF (Thm 4.1 numbering confirmed on `arXiv:1306.1967v2`).

---

## 2. Blocking Defects (Must Fix Before Round 2 Re-Audit)

### BLOCKING DEFECT 1 — Theorem 11(2) (`PROOF.md` L479): $E_1 aae$ Formula $\phi_{\text{aae}}$ Is Semantically Broken (Live Counterexample Reproduced)
`PROOF.md` L477–479 claims that
$$\phi_{\text{aae}} = \exists M \forall c \forall y \exists x\,\big(E(c, x) \land M(x) \land ((E(c, y) \land M(y)) \to y = x)\big)$$
expresses exact-1 open neighborhood hitting ($\forall c\,|N(c) \cap M| = 1$).

- **Why this is false:** Because $\exists x$ sits **inside** $\forall y$, the witness $x$ may depend on $y$. Whenever $|N(c) \cap M| \ge 1$, for every $y$ such that $E(c, y) \land M(y)$ one simply chooses $x := y$ (making $y = x$ trivially true), and for all other $y$ one chooses any $x \in N(c) \cap M$ (making the implication vacuously true). Thus $\phi_{\text{aae}}$ is logically equivalent to $\exists M \forall c \exists x\,(E(c, x) \land M(x))$ (i.e., $|N(c) \cap M| \ge 1$, trivially satisfied on every graph without isolated vertices by $M = V$!), **not** $|N(c) \cap M| = 1$.
- **Live counterexample reproduction:** On the UNSAT Positive 1-in-3 SAT instance from `verify.py` L2090 ($n = 4$, clauses $(0,1,2), (0,1,3), (0,2,3), (1,2,3)$), setting $M := X \cup \{d_x : x \in X\}$ (where every clause vertex $c$ has $|N(c) \cap M| = 3$) makes $\phi_{\text{aae}}$ evaluate to **`True`** under direct $\forall c \forall y \exists x$ evaluation (whereas the valid $\phi_{\text{aea}}$ evaluates to `False`).
- **Why `verify.py` missed it:** `verify.py` L2066–2090 (`check_exact1_hitting`) encodes exact-1 hitting directly as CNF clauses without ever evaluating $\phi_{\text{aae}}$'s actual $\forall c \forall y \exists x$ prefix.
- **Required fix:**
  1. Replace the broken $\phi_{\text{aae}}$ in `PROOF.md` §5.6 with a genuinely valid $E_1 aae$ sentence and bipartite $\mathsf{FO}$-reduction (for instance, Independent Dominating Set on bipartite graphs — or any other valid $\exists M \forall x \forall y \exists z$ $\mathsf{NP}$-complete problem on bipartite graphs — with complete soundness/completeness proof).
  2. In `verify.py` Suite 6, verify the new $E_1 aae$ sentence on YES and NO bipartite instances using a direct $\forall x \forall y \exists z$ semantic evaluator (not an assumed CNF paraphrase!).

---

### BLOCKING DEFECT 2 — Theorem 3, Bucket C3 (`PROOF.md` L196): $E_{00} = A \times B$ Claim Is False as Written (Live Counterexample Reproduced) & Untested in `verify.py`
`PROOF.md` L196 asserts:
> *"If $E_{00} = A \times B$: $L_0$ interacts only with $T_{10}$ (inducing purely unary constraints on $T_{10}$ after resolving $L_0$'s unary choices) and $R_0$ interacts only with $T_{01}$ (inducing purely unary constraints on $T_{01}$), reducing to `Check1` on $(T_{01}, T_{10})$ ($\mathsf{L}$)."*

- **Why this is false:** When $E_{00} = A \times B$ (e.g., $E_{00} = \emptyset$, or $E_{00} = \{(0, 0)\}$ with vertices of $L_0, R_0$ lacking $E_{00}$-edges) and $E_{01} \in \{\mathrm{EQ}, \mathrm{NEQ}\}$ or $E_{02} \in \{\mathrm{EQ}, \mathrm{NEQ}\}$ — which occurs in **24,744** Bucket C3 tuples (including Ferrers tuples such as $(E_{00}, E_{01}, E_{02}, E_{12}, N_{12}) = (\emptyset, \mathrm{EQ}, \mathrm{EQ}, \mathrm{IMP}, \mathrm{RIMP})$) — eliminating a free vertex $l \in L_0$ adjacent to $w_0, w_1 \in T_{10}$ induces the **binary equality constraint** $M(w_0) = M(w_1)$ (feasible set $\{(0, 0), (1, 1)\}$, **not** a unary Cartesian product!) on $T_{10}$, and symmetrically free vertices of $R_0$ induce binary equality constraints inside $T_{01}$. Thus the instance does **not** reduce to `Check1` with purely unary constraints on $(T_{01}, T_{10})$.
- **Why `verify.py` missed it:** `verify.py` L708–712 (`c3_coupled`) filters `not is_unary_prod(E00) and is_unary_prod(E01) and E01`, silently skipping all `is_unary_prod(E00)` Bucket C3 tuples (as well as `E01 == EMPTY`).
- **Required fix:**
  1. Replace the false claim at `PROOF.md` L196 with a complete, rigorous $\mathsf{L}$-algorithm for the chain $R_0 \xleftrightarrow{E_{01}} T_{01} \xleftrightarrow{(E_{12}, N_{12})} T_{10} \xleftrightarrow{E_{02}} L_0$ (after imposing the $\mathsf{FO}$ unary pins from $E_{00} = A \times B$):
     - Any $E_{01}$ (resp. $E_{02}$) that is unary or of size $3$ collapses $R_0$ (resp. $L_0$) to pure unary pins on $T_{01}$ (resp. $T_{10}$) by assigning free vertices of $R_0$ (resp. $L_0$) to the safe value.
     - Otherwise $E_{01} \in \{\mathrm{EQ}, \mathrm{NEQ}\}$ (and/or $E_{02} \in \{\mathrm{EQ}, \mathrm{NEQ}\}$), giving signed $2$-SAT components on $(R_0, T_{01})$ and $(L_0, T_{10})$; then handle all 5 Helper Lemma 3.1 classes of $(E_{12}, N_{12})$ explicitly (signed $2$-SAT $\to \mathsf{SL}$; safe-value on $T_{10}$ or $T_{01}$ $\to$ connected components forced to the non-safe value impose unary pins while unforced components take the safe value monolithically; $T_{01}$-forcing / $T_{10}$-forcing $\to$ branch on monochromatic vs. mixed pair fixing the opposite block; Ferrers $\to$ Bucket C5's $O(n)$ degree-cut algorithm leaving signed $2$-SAT).
  2. Extend `verify.py` Suite 3 to test the `is_unary_prod(E00)` coupled Bucket C3 tuples (covering all non-trivial $(E_{01}, E_{02}, E_{12}, N_{12})$ classes, including `EQ`/`NEQ` coupled with safe-value, forcing, and Ferrers, and `E01 == EMPTY`) against exact Tarjan 2-SAT.

---

### BLOCKING DEFECT 3 — Theorem 4, Triple 6 (`PROOF.md` L288): Asymmetric $G[Z] = K_{a, b}$ Proof Gap
`PROOF.md` L288 states for $G[Z] = K_{a, b}$:
> *"...all degree-$\ge 3$ vertices are forced into $Z$, and if $|Z \cap W| \ge 3$ then no degree-$\le 2$ vertex in $U$ can enter $Z$ (fixing $Z \cap U$); otherwise guess $|Z \cap W| \le 2$ and $|Z \cap U| \le 2$, leaving only paths/cycles of degree $\le 2$ (finite-state checkable in $\mathsf{L}$)."*

- **Exact gaps:**
  1. **Asymmetric case skipped:** The dichotomy *"if $|Z \cap W| \ge 3$ ...; otherwise guess $|Z \cap W| \le 2$ and $|Z \cap U| \le 2$"* omits the asymmetric regime $|Z \cap W| \ge 3$ with $|Z \cap U| \in \{1, 2\}$ (and symmetrically $|Z \cap U| \ge 3$ with $|Z \cap W| \in \{1, 2\}$). There, fixing $Z \cap U = \{u \in U : \deg(u) \ge 3\}$ does **not** fix $Z \cap W$: degree-$\le 2$ vertices in $W$ adjacent to all of $Z \cap U$ can still belong to either $Z$ or $M$.
  2. **Spurious conclusion on the small-small branch:** When both $|Z \cap U| \le 2$ and $|Z \cap W| \le 2$, guessing $Z \cap U$ and $Z \cap W$ already fixes **all** of $Z$ and $M = V \setminus Z$ directly in $\mathsf{FO}$ (no paths/cycles remain).
- **Required fix:** Split $G[Z] = K_{a, b}$ cleanly into:
  - $|Z \cap U| \ge 3, |Z \cap W| \ge 3$: $Z = \{v \in V : \deg(v) \ge 3\}$ is uniquely fixed in $\mathsf{FO}$.
  - $|Z \cap U| \le 2, |Z \cap W| \le 2$: guess $Z \cap U$ and $Z \cap W$ ($O(n^4)$), fixing all of $Z$ and $M$ directly in $\mathsf{FO}$.
  - Asymmetric (w.l.o.g. $|Z \cap W| \ge 3$, $|Z \cap U| \in \{1, 2\}$): $Z \cap U = \{u \in U : \deg(u) \ge 3\}$ is uniquely fixed.
    - If $|Z \cap U| = 2$ ($\{u_1, u_2\}$): every common neighbor $w \in N(u_1) \cap N(u_2)$ is forced into $Z$ (else $u_1 - w - u_2$ is a forbidden $1{:}00$ $P_3$), and non-common neighbors cannot enter $Z$, uniquely fixing $Z \cap W = N(u_1) \cap N(u_2)$ in $\mathsf{FO}$.
    - If $|Z \cap U| = 1$ ($\{u_1\}$): $M \cap U = U \setminus \{u_1\}$ is fixed (every $u \in M \cap U$ must have $\deg_G(u) \le 2$), $W \setminus N(u_1) \subseteq M$, $W_{\ge 3} \subseteq Z$, and every remaining undecided $w \in N(u_1)$ has $\deg_G(w) \le 2$, hence degree $\le 1$ in $G - u_1$; thus $G - u_1$ decomposes into components of size $\le 3$ (around undecided vertices), decidable (with any extra $\forall x \forall y \forall z$ rules, including `00;1` / `11;0`) in $\mathsf{FO}$/$\mathsf{L}$ via bounded counts capped at $3$.
  - Also briefly verify/note how extra forbidden $K_2 + K_1$ patterns (specifically `11;0`, the only one not already subsumed by Triples 1–4) are handled in the $G[Z]$-edgeless branch of Triple 6.

---

### BLOCKING DEFECT 4 — Bibliography & Section Citation Hygiene
1. **Uncited Reference `[6]` (`PROOF.md` L509):** Feder–Hell–Klein–Motwani (2003), *List Partitions*, *SIDMA* **16**(3):449–478 is listed in §7 References but **never cited** anywhere in lines 1–508 of `PROOF.md`. Either cite it explicitly (e.g., in §2 Theorem 2 Step 2 where matrix partitions are introduced) or remove the orphaned entry.
2. **Wrong section number (`PROOF.md` L6 & `TARGET.md` L17):** Change `Section 7 (Conclusion)` to **`Section 4 (Conclusion)`** (confirmed in both `arXiv:1412.6396v1` `main.tex` L1986 and *STACS 2015* VoR p. 714).

### Minor Polish Items (Recommended While Fixing Above)
- `PROOF.md` L505 Ref `[2]`: include the published subtitle *": Charting the Tractability Frontier"* (*J. ACM* **51**(2):312–362, matching Tantau 2015 Ref [11]).
- `PROOF.md` L297 (Theorem 4, Triple 8, `11;0` no $1$-$1$ edge): clarify *"so degree-$\ge 2$ vertices have $M = 0$ and max degree $\le 1$"* $\to$ *"so $V_{\ge 2} \subseteq Z$ and $G[V_{\ge 2}]$ has max degree $\le 1$"*.
- `PROOF.md` L399 (Theorem 7, Step 4) & L480 (Theorem 11(2)): explicitly state that each Positive 1-in-3 SAT clause has 3 distinct variables (matching Theorem 9 L431).

---

## 3. Verified-Sound Components (Already Checked Line-by-Line in Round 1)

For efficiency on Round 2 re-audit, the following sections were audited line-by-line and verified sound:
- **Lemma 1 (Prefix Lattice Exhaustiveness):** Verified all minimal/maximal borders across $\mathsf{FO}, \mathsf{L}, \mathsf{NL}, \mathsf{NP}$ (and `verify.py` Suite 1 up to length 8).
- **Theorem 2 ($E^* aa = \mathsf{FO}$):** Twin-quotient + Ramsey bound ($r \le 2(2^m) + 1$) + finite-obstruction proof handles the fourth matrix entry $\emptyset$ cleanly without circularity; Feder–Hell–Shklarsky (2014) Theorem 4.1 citation verified on `arXiv:1306.1967v2`.
- **Theorem 3 Part A (`not-UFA` via $E_1 e aa$):** Unconditional $C_4$-subdivision reduction and anti-cheat proof verified sound.
- **Theorem 3 Part B (except Bucket C3 $E_{00} = A \times B$):** Helper Lemma 3.1 (all 256 pairs, incl. $S_1^{\min}$ Ferrers $M|_A$-preserving family), Case 1 (same shore), Case 2 Bucket C1, Bucket C2, Bucket C3 ($E_{01} = A \times B$ / $E_{02} = A \times B$ incl. Depth-1 Monotonicity), Bucket C4 (all 4 subcases, noting `FULL` + size-3 falls in C1 by pigeonhole), and Bucket C5 (16 Ferrers + signed 2-SAT tuples) verified sound.
- **Theorem 4 Part A ($\phi_{\text{P3-L}}$) & Part B (except Triple 6 $G[Z]=K_{a,b}$):** Cases 1–2 and Triples 1–5, 7–8 (including Frobenius $3 + g(3,4) + 1 = 9$ / $R_L$ for $L \ge 11$ and Triple-4 $(K_{a,b}, K_{c,d})$ complement-component argument) verified sound.
- **Theorem 5 ($E_1 eee aa = \mathsf{NL}$):** $\phi_{\text{NL}}$ and $G(D, s, t)$ anti-cheat uniqueness of $(z_1, z_2, z_3)$ verified sound.
- **Theorems 6–10 ($E_1 E_1 e aa$, $E_2 e aa$, $E_1 e aaa$, $E_1 E_1 aaa$, $E_2 aaa$, $E_1 aaaa$, $E_1 eae$):** All reductions, bipartiteness, and anti-cheat uniqueness proofs verified sound.
- **Theorem 11(1) ($E_1 aee$) & Theorem 11(2) ($E_1 aea$ only):** Verified sound.
- **`verify.py` Execution:** `.venv/bin/python -B -W error -u targets/tantau-1412.6396-eso-prefix-bipartite/verify.py` exited `0`, `AST_BAD: []`, zero floats/divisions, Suites 1–6 passed (with the two test-coverage omissions logged in Blocking Defects 1 & 2 above).
