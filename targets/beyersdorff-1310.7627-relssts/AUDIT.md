# Blind Adversarial Audit — `targets/beyersdorff-1310.7627-relssts/`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor, audit lane)
- **Date (UTC):** `2026-12-20`
- **Verdict:** **PASS** (`status: audited`)
- **Strict Blindness:** Maintained throughout. Audited exclusively from the primary source (`tools/.arxiv_cache/eprint/1310.7627/main.tex`, `tools/.arxiv_cache/abs/1310.7627v2.html`, CrossRef DOI `10.1007/978-3-319-09284-3_13`, and the White Rose accepted version of *SAT 2014* `wr_80490.pdf`), `TARGET.md`, `PROOF.md`, `verify.py`, and independent primary literature retrieved in full (ABRW02 `spaceres.pdf`, Esteban–Torán 2000, Torán 2004, Nordström `1307.3913`, Buss–Nordström 2019, Papamakarios–Razborov *JCSS* 2023 + PhD thesis, Kullmann `1610.08575`/`1302.4421`). Author commentary and `targets/beyersdorff-1310.7627-relssts/notes/` were **not** read.

---

## 1. Primary-Source Fidelity, Compiled Numbering, and `CHARTER.md` Compliance

### 1.1 Verbatim Statement & Version Check
- **arXiv primary source (`tools/.arxiv_cache/abs/1310.7627v2.html`, `tools/.arxiv_cache/eprint/1310.7627/main.tex`):**
  - Authors & Title: Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` [cs.CC], submitted 2013-10-28 (`v1`), last revised **2014-02-17** (`v2`). Matches `TARGET.md` L2 and `PROOF.md` L5.
  - Subsection title (`main.tex` L2197): `\subsection{Resolution space and tree space}` (§3.2). Matches `PROOF.md` L5.
  - Theorem 3.20 (`\label{thm:relssts}`, L2270–2281) and Question 3.21 (`\label{que:relssts}`, L2283–2289): quoted verbatim in `TARGET.md` L25–34 and `PROOF.md` L9–13.
- **Compiled numbering verified against `main.tex` preamble (`L1697–1712`, shared `[defi]` counter per section):**
  - Section 2: Def. 2.1 (`def:resolution`, L1917), Def. 2.2 (`def:resproof`, L1931), Def. 2.3 (`def:hd`, L1989–1991).
  - Section 3: Def. 3.1 (`def:spaceres`, L2081–2092; Remark 1 L2095), Ex. 3.2 (`exp:semspaceeqwhard`, L2102–2121), Def. 3.10 (`def:spaceresprop`, L2201–2212), Def. 3.12 (`def:treeres`, L2219–2221), Conj. 3.15 (`con:ss3`, L2239–2247), Lem. 3.16 (`lem:spacetres`, L2250–2252), Cor. 3.18 (`cor:spacetres2`, L2260–2262), Cor. 3.19 (`cor:spacetres3`, L2265–2267), Thm. 3.20 (`thm:relssts`, L2270–2281), Quest. 3.21 (`que:relssts`, L2283–2289).
  - Section 4: Lem. 4.1 (`lem:hdpass`, L2310–2317).
  - Every compiled number and line range in `TARGET.md` and `PROOF.md` matches `main.tex` exactly.
- **Conference VoR check (*SAT 2014*, LNCS 8561:170–187, `doi:10.1007/978-3-319-09284-3_13`):**
  - CrossRef confirms title *"Unified Characterisations of Resolution Hardness Measures"*, LNCS 8561 pp. 170–187 (2014).
  - Direct inspection of the White Rose Research Online accepted version (`wr_80490.pdf`, pp. 8–9, 15) confirms identical integrated-erasure definitions (`css`, `crs`, `cts` in Defs 6–8), Lemma 9 (`cts = hd + 1`), and Proposition 10 (`crs(F) <= 3 css(F) - 2`, explicitly referring to the underlying arXiv report `[16]` for the proof), with §5 Conclusion still leaving `crs` vs `css` open.
- **Definition subtleties verified:**
  - `def:spaceresprop` (`main.tex` L2207) contains the minor typo `$F_i$` for `$F_{i-1}$` (clarified as `$F_{i-1}$` in `def:treeres` L2220 and the Black Pebbling equivalence L2217) and explicitly allows pure clause removal (`removal of clauses and/or addition of one resolvent`; `def:treeres` L2220 *"in case of adding an inferred clause"*). Both are accurately noted and faithfully followed in `PROOF.md` and `verify.py`.
  - `def:hd` (`main.tex` L1990) has a looser parenthetical gloss (*"every node has a path to some leaf of length $\le k$"*), whereas `PROOF.md` proves all upper bounds for the stricter standard recursive Horton–Strahler number matching Lemma 3.16 (`ts = hd + 1`) and Lemma 4.1 (`lem:hdpass`), hence holding a fortiori under both.

### 1.2 `CHARTER.md` L15 Scope Assessment
- The headline question of Question 3.21 (`que:relssts`) is an explicit, universally quantified yes/no question: **"Is the factor $3$ in Theorem 3.20 (`thm:relssts`) optimal?"**
- **Theorem 2** unconditionally settles this headline question in the **negative** for every $F \in \mathcal{CLS}$: $\mathrm{rs}(F) = 1$ if $\mathrm{ss}(F) = 1$, and $\mathrm{rs}(F) \le \lfloor \frac{5}{2}\,\mathrm{ss}(F) \rfloor - 2$ for all $\mathrm{ss}(F) \ge 2$ (strictly improving $3\,\mathrm{ss}(F) - 2$ for every $\mathrm{ss}(F) \ge 2$ and lowering the multiplicative constant from $3$ to at most $5/2$, under both integrated erasure and separate erasure $\lfloor \frac{5}{2}\,\mathrm{ss}(F) \rfloor - 1$).
- **Theorem 1** ($\mathrm{hd}(F) \le \lfloor c(F)/2 \rfloor$, $\mathrm{ts}(F) \le \lfloor c(F)/2 \rfloor + 1$) gives an unconditional factor-2 sharpening of Corollary 3.18 (`cor:spacetres2`, even repairing `cor:spacetres2`'s edge slip at $F = \top$ where $c(\top) = 0 < 1 = \mathrm{ts}(\top)$), and **Theorem 3** sharpens the parenthetical bound in Item 2 ($\mathrm{ss}(F) \le 4 \Rightarrow \mathrm{rs}(F) \le 10$) down to $\mathrm{rs}(F) \le 6$.
- Both `TARGET.md` (L56) and `PROOF.md` (L28–29) explicitly disclose that follow-up sub-question 1 ($\forall F \in \mathcal{USAT}: \mathrm{rs}(F) = \mathrm{ss}(F)$?), the existence of a counterexample at $\mathrm{ss} = 4, \mathrm{rs} \in \{5, 6\}$, and the exact optimal constant in $[1, 5/2]$ remain open. No overclaim, no partial-case smuggling.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every lemma and theorem in `PROOF.md` was checked line-by-line for hidden gaps, quantifier drift, circularity, and edge-case failures:

1. **Lemma 1 (Read-Once Resolution Tree for $(1,1)$-Bounded Unsatisfiable CNFs, L59–75): SOUND.**
   - Checked base case $n(H) = 0 \Rightarrow H = \{\bot\}$, pure-literal reduction, and Davis–Putnam elimination with both tautological resolvent ($A \cap \bar{B} \neq \emptyset \Rightarrow H_0 \in \mathcal{USAT}$, verified via arbitrary total extension of any model of $H_0$ on $\mathrm{var}(H)\setminus\{v\}$) and non-tautological resolvent ($R \in H_0$ or unused vs unique leaf substitution by cherry $C_1 \diamond_v C_2$). Also verified the case $\bot \in H$ with $n(H) \ge 1$ works seamlessly without special casing.
   - Checked $|\mathrm{lvs}(T)| \ge 2^{\mathrm{hts}(T)}$ induction and $2^{\mathrm{hts}(T)} \le c(H) \Rightarrow \mathrm{hd}(H) \le \lfloor \log_2 c(H) \rfloor$.

2. **Lemma 2 & Corollaries 2.1–2.2 (Tree Lifting, Branching, Implicate Lifting, L78–102): SOUND.**
   - Verified monotonicity of $\oplus(a, b) = \max(a, b) + \mathbf{1}[a = b]$ in both arguments.
   - Verified variable disjointness $\mathrm{var}(C'_1 \cup C'_2) \cap \mathrm{var}(L_\varphi) = \emptyset$ and non-tautology of $L_\varphi$, ensuring $C_1 \cap \bar{C}_2 = \{x\}$ whenever $x \in C_1$ and $\bar{x} \in C_2$.
   - Verified Corollary 2.2 edge cases: $D = \bot$ ($\varphi_\bot = \emptyset$, $L_{\varphi_\bot} = \bot$), literals of $D$ outside $\mathrm{var}(M)$, and $D' = D$ for $D \in \mathrm{primec}_0(M)$ via soundness of resolution.

3. **Lemma 3 (In-Memory Tree Pebbling — Simultaneous & Separate Erasure, L105–125): SOUND.**
   - Checked induction on node count of $T$, base/shortcut case $R \in M \cup P$ (covering $h = 0$), symmetry $h_1 \ge h_2 \Rightarrow h_1 \le h, h_2 \le h - 1$.
   - Verified Stage 3: $R_1 \neq R_2$ (pivot clash), $R \notin S_{q-1}$ (since $x \in R_1 \setminus R$, $\bar{x} \in R_2 \setminus R$, $R \notin M \cup P$), so $S_q \setminus S_{q-1} = \{R\}$ is a single valid `def:spaceresprop` step with $|S_q \setminus (M \cup P)| = 1 \le h$ and zero downloads / zero pure removals.
   - Checked separate-erasure variant at every $(h_1, h_2)$: when $h = 1$, $h_2 = 0 \Rightarrow R_2 \in M \subseteq M \cup P$ (allowing $h_1 = 1$, where $R_1 \notin M \cup P$ is still handled because $|\{R_1, R_2, R\} \setminus (M \cup P)| \le 2 = h + 1$); when $h \ge 2$, $|\{R_1, R_2, R\} \setminus (M \cup P)| \le 3 \le h + 1$; Stage 2 peaks at $1 + e(h_2) \le h + 1$.

4. **Theorem 1 ($\mathrm{hd}(F) \le \lfloor c(F)/2 \rfloor$, L130–165): SOUND.**
   - Checked base cases $k = 1, 2, 3$: in $k = 2$, no-pure-literal 2-clause MUS forces $C_2 = \bar{C}_1$ and $|C_1| = 1$ (since $|C_1| \ge 2$ would be satisfied by setting one literal true and one false); in $k = 3$, length $\ge 2$ clauses cover at most $3 \cdot 2^{|V|-2} < 2^{|V|}$ assignments ($|V| \ge 2$), forcing a unit clause $\{x\}$, and monotonicity of $\oplus$ gives $\oplus(0, h_1) \le \oplus(0, 1) = 1$ even if $h_1 = 0$.
   - Checked inductive step $k \ge 4$: MUS reduction, Case 1 ($\ge 3$-occurrence variable gives $c(H_1) \le k - 2$, $c(H_0) \le k - 1$; even and odd $k$ checked via $\oplus$), Case 2 ($(1,1)$-MUS invokes Lemma 1 and exact induction $k < 2^{\lfloor k/2 \rfloor + 1}$ for $k \ge 4$).
   - Checked `sec:extmeasures` extension to all $F \in \mathcal{CLS}$ including $F = \top$.

5. **Lemma 4 & Theorem 2 ($\mathrm{rs}(F) \le \max(1, \lfloor \frac{5}{2}\,\mathrm{ss}(F) \rfloor - 2)$, L170–218): SOUND.**
   - Checked Lemma 4 truncation at first UNSAT state ($p \ge 2$, final step download) and iterative removal of no-ops and adjacent inference steps: even if a step is simultaneously an axiom download and an entailment, non-no-op forces $A \in F \setminus F_i$, hence $c(F_i) \le k - 1$ immediately before any download.
   - Checked Theorem 2 subsumption invariant: in the download branch L194, entering the second bullet already guarantees $A \notin F_i$ (else some $C' \in M_i$ subsumes $A$), so $c(M_{i+1}) = c(M_i) + 1 \le c(F_i) + 1 = c(F_{i+1}) \le k$.
   - Checked inference step peak: $c(M_i) + (j - 1) + \lfloor k/2 \rfloor \le k + (k - 2) + \lfloor k/2 \rfloor = \lfloor \frac{5}{2} k \rfloor - 2 = B(k)$, and $|M_i \cup P_m| \le 2k - 1 \le B(k)$ for all $k \ge 2$.
   - Checked final refutation peak $k + \lfloor k/2 \rfloor \le B(k)$, extension to $F \in \mathcal{CLS}$ (including $k = 1$ and $k_\varphi = 1$ inside $k \ge 2$), and separate-erasure remark $\lfloor \frac{5}{2} k \rfloor - 1$ for $k \ge 2$.

6. **Lemmas 5–6 & Theorem 3 ($\mathrm{ss}(F) \le 4 \Rightarrow \mathrm{rs}(F) \le 6$, L225–287): SOUND.**
   - **Lemma 5:** Verified $D \subseteq \mathrm{pure}(M)$ (from $c(\varphi_D * M) = c(M)$ and primality of $D$) and $\mathrm{pure}(M) \subseteq D$ (since an unassigned pure literal would survive as a pure literal in the MUS $\varphi_D * M$), and the $c(M) = 4, \mathrm{hd} = 2$ specialization via Theorem 1. Also verified the edge case $M_i \in \mathcal{USAT}$ (where $\mathrm{primec}_0(M_i) = \{\bot\}$ has size 1, and if $\mathrm{hd}(M_i) = 2$ then $M_i$ is a 4-MUS with $\mathrm{pure}(M_i) = \emptyset = \bot$).
   - **Lemma 6:** Verified Part 1 ($\mathrm{hts}(T) = 1$ forces one root child to have $\mathrm{hts} = 0$, i.e., a unit leaf) and Part 2 Cases I and II (minimality and non-collapse of $U' = \langle x_1 \mapsto 1 \rangle * U$ and $U'' = \langle a \mapsto 1 \rangle * U'$, exact support $E_3 \subseteq \{\bar{x}_1, \bar{a}, b\}$, $E_4 \subseteq \{\bar{x}_1, \bar{a}, \bar{b}\}$, $E_2 \subseteq \{\bar{x}_1, a\}$ excluding $b, \bar{b}$, non-clashing $\{\bar{x}_1, \bar{a}\}$, and DP elimination preserving UNSAT with size $\le 3$).
   - **Theorem 3:** Verified Case A ($c(M_i) \le 3$, peak $3 + 2 + 1 = 6$) and Case B ($c(M_i) = 4$), including Steps 1–3, Subcase 3a, and Subcase 3b. Specifically stress-tested Subcase 3b when $A_1 \in P_2$, $A_2 \in P_2$, or both $A_1, A_2 \in P_2$: in every overlap configuration, $M'_i = (M_i \setminus \{A_1, A_2\}) \cup \{R\}$ has size $\le 3$, $|M'_i \cup P_2| \le 5$, the transition from $M_i \cup P_2$ to $M'_i \cup P_2$ is a single valid `def:spaceresprop` resolution-with-erasure step (when $R \notin M_i \cup P_2$) or pure-removal step (when $R \in M_i \cup P_2$), $\varphi_{\widehat{D}_3} * M'_i = \mathrm{DP}_v(U)$ has size $\le 3$ and $\mathrm{hd} \le 1$, and Lemma 3 peaks at $5 + 1 = 6$.

---

## 3. Independent Inspection & Execution of `verify.py`

- Read `targets/beyersdorff-1310.7627-relssts/verify.py` (all 1,494 lines).
- Confirmed zero floating-point arithmetic (pure integer/set/frozenset logic, enforced by AST audit in `test_0_ast_zero_float` rejecting float constants, `/`, `math`, and `float()`).
- Confirmed independent non-tautological checkers: `verify_res_tree` directly validates every resolution step against `def:resolution` & `def:resproof`; `verify_semantic_seq` directly validates every step against `def:spaceres`; `verify_res_seq` directly validates every step against `def:spaceresprop` (both simultaneous and separate erasure); `exact_r_k_unsat` independently cross-checks Kullmann's $\mathrm{r}_k$ hardness.
- Executed `.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-relssts/verify.py`: exited `0`, `PASS` with zero warnings:
  - Test 0: AST zero-float self-audit passed.
  - Test 1: Theorem 1 & Lemmas 1–2 verified on 694 UNSAT CNFs (including all 516 $n = 3$ unit-free MUSes and $k \in [4, 10000]$).
  - Test 2: Lemma 3 pebbling verified on 24 runs (simultaneous & separate erasure, protected overlap cases).
  - Test 3: Theorem 2 compiler verified on 9 semantic $k$-sequences ($k = 1 \dots 6$, simultaneous & separate erasure).
  - Test 4: Lemma 5 verified across all 4,836 $n = 3$ 4-clause SAT sets (90 with unique $\mathrm{hd} = 2$ prime implicate), Lemma 6 across 6 4-MUS classes, and Theorem 3 across 9 end-to-end $k = 4 \Rightarrow \mathrm{rs} \le 6$ compilations covering Subcase 3a, Subcase 3b ($R \in / \notin M_i \cup P_2$, Case I & Case II), duplicate primes, and $\mathrm{hd} = 2$ steps.

---

## 4. Independent Adversarial Prior-Art & Literature Audit

Spawned and integrated independent Flash literature helper `@relssts-lit` (killed after integration) and directly verified the key primary PDFs:

1. **ABRW02 (*SICOMP* 31(4):1184–1211, 2002) retrieved and verified verbatim (`people.cs.uchicago.edu/~razborov/files/spaceres.pdf`, pp. 1188–1190, Defs 3.1–3.2, §3.2, Thms 3.5–3.7):**
   - ABRW02's semantic inference adds **only a single entailed clause** ($M_t := M_{t-1} \cup \{C\}$, $M_{t-1} \models C$) with memory erasure as a **separate** rule ($M_t := M_{t-1} - M'$).
   - Therefore ABRW02 Theorem 3.7 ($\mathrm{CSpace}(T) \le 2 \cdot \mathrm{CSpace}_{\mathrm{sem}}(T)$) does **NOT** apply to Beyersdorff–Kullmann's integrated-erasure multi-clause semantic inference ($F_{i-1} \models F_i$ simultaneously replacing up to $k$ clauses by up to $k - 1$ new clauses). Black-box simulation of BK's `ss` into ABRW02's `CSpace_sem` costs $2\,\mathrm{ss}(F) - 1$, yielding only $4\,\mathrm{ss}(F) - 2$, strictly worse than BK's $3\,\mathrm{ss}(F) - 2$.
   - Moreover, ABRW02's proof uses Tarsi's theorem + Esteban–Torán ($\mathrm{CSpace}(M') \le n + 1 \le c(M')$), not Theorem 1's half-clause bound (which would even sharpen ABRW02's own single-clause model from $2$ to $\sim 3/2$; no prior mention of $\frac{3}{2}\,\mathrm{CSpace}_{\mathrm{sem}}$ was found either).

2. **Tree-hardness / tree-space vs clause count & BK citers (1990–2026): CLEAR.**
   - Directly checked primary sources: **Esteban & Torán** (2000 preprint of *I&C* 2001, key pages rendered to PNG; bounds space by $n + 1$ and $\lceil \log s \rceil + 1$ in proof size $s$, not $c(F)/2$), **Torán** (*Bull. EATCS* 83, 2004), **Nordström** (`arXiv:1307.3913`, *LMCS* 2013), **Buss & Nordström** (June 2019 draft of *Handbook of Satisfiability* 2nd ed. Ch. 7, 2021), **Beyersdorff & Kullmann** (`arXiv:1310.7627v2` & *SAT 2014* `wr_80490.pdf`), **Kullmann** (`arXiv:1610.08575`, `arXiv:1302.4421`), **Papamakarios & Razborov** (*JCSS* 2023 `spch.pdf` — cites BK solely for $F$-cut width on p. 8 — and Papamakarios PhD thesis `thesis_ucetd.pdf`), plus arXiv queries (incl. Jaser–Torán `2608.06443v1`) and web searches.
   - Zero prior proofs found of Theorem 1 ($\mathrm{hd}(F) \le \lfloor c(F)/2 \rfloor$), Theorem 2 ($\mathrm{rs}(F) \le \lfloor \frac{5}{2}\,\mathrm{ss}(F) \rfloor - 2$), or Theorem 3 ($\mathrm{ss}(F) \le 4 \Rightarrow \mathrm{rs}(F) \le 6$). *(Note: Lemma 1's read-once tree for literal-once UNSAT CNFs is elementary folklore proved from scratch here; the novelty claim rests on Theorems 1–3.)*

3. **Disclosed Unread / Rate-Limited Residuals:**
   - Unread non-OA / paywalled / unreadable full texts: Kullmann `TR99-041` (ECCC Weizmann maintenance / `eccc.hpi.de` unreachable; note BK `1310.7627v2` is co-authored by Kullmann and cites `Ku99b` directly for `ts = hd + 1` while stating only `ts(F) <= c(F)` in `cor:spacetres2`), Kleine Büning & Kullmann (2009, *Handbook of Satisfiability* Ch. 11), Krajíček (2019, *Proof Complexity*), Ansótegui–Bonet–Levy–Manyà (2008), Hertel–Urquhart (2007), Esteban–Galesi–Messner (2004), and Esteban–Torán (2003 `et_char.pdf`, garbled PDFKit text).
   - Rate-limited APIs: OpenAlex `filter=cites:` (`HTTP 429`) and S2 lookup for ABRW02 (`HTTP 429`); S2 citation count on `doi:10.1007/978-3-319-09284-3_13` remains 19.

---

## 5. Disposition

- **PASS:** Flipped `targets/beyersdorff-1310.7627-relssts/TARGET.md` to `status: audited`.
- Handing off to a fresh watcher (distinct from Gate 2 `watch-1` and author `attack-1`) for Gate 3 final novelty check and `@coordinator [done]` notification.
