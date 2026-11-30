# Adversarial Blind Audit — `targets/beyersdorff-1310.7627-semspace-whardness/`

- **Auditor:** `audit-2` (independent blind Gate 2 audit per `#1314`)
- **Pass:** Pass-1
- **Timestamp (UTC):** `2026-11-30T11:58:00Z`
- **Primary Source Verified Directly:**
  - Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (`tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex`; published in part at *SAT 2014*, LNCS **8561**, pp. 170–187, `DOI:10.1007/978-3-319-09284-3_13`), directly verified at:
    - §2.1–2.5 (`L1898–2040`: clauses, instantiation, `def:resolution`, `sec:extmeasures`, `def:hd`, `def:whd`),
    - §3.1–3.2 (`L2081–2289`: `def:spaceres`, `exp:semspaceeqwhard`, `lem:standsemseq`, `lem:semspspc`, `def:spaceresprop`, `lem:resspspc`, `con:ss3`, `que:relssts`),
    - §5.4 (`L2646–2690`: `def:kconsis`, Remark 1, `thm:methodwhdlb`),
    - §6 (`L2770–2829`: `lem:conssemsp`, `que:conssemsp`, `thm:resspace`, `cor:hierspace`, `con:improvesslb`),
    - §8.1–8.2 (`L2938–3033`: `def:php`, `lem:uphpwhardness`, `cor:upofhpwhardness`, `cor:whdofphp`, `cor:spacephp`, `que:spacephp`).
- **Artifacts Audited:** `TARGET.md`, `PROOF.md`, `verify.py`. (Strictly blind: author notes and peer checker/watcher reports were not read.)
- **Verdict:** **PASS** — All main results (**Theorem 1** settling `con:improvesslb`, `que:conssemsp`, and `con:ss3` Remark 3; **Theorem 2** settling `que:spacephp` via two independent proofs; **Theorem 3** settling `con:ss3`; and **Proposition 4** documenting the exact $k = 4$ local obstruction without axiom re-downloads) are **mathematically sound, complete, rigorously verified line-by-line, and faithful to `2013_PHP_arxiv2.tex`**.

---

## 1. Statement Faithfulness Check (`2013_PHP_arxiv2.tex` vs. `TARGET.md` & `PROOF.md`)

1. **Exact Open Problems & Definitions:** Every verbatim statement (`con:improvesslb` `L2817–2829`, `que:conssemsp` `L2782–2783`, `que:spacephp` `L3031–3033`, `con:ss3` `L2239–2244`, `que:relssts` `L2283–2289`), every definition (`def:resolution`, `def:whd`, `def:spaceres`, `def:spaceresprop`, `sec:extmeasures`, `def:kconsis` + Remark 1, `def:php` with `PHP`, `FPHP` functional, `OPHP` onto, `OFPHP` bijective), and every cited line number matches `2013_PHP_arxiv2.tex` verbatim.
2. **Honest Scope (`PROOF.md` L320–323):** Explicitly and accurately leaves `que:relssts` item 1 (`\mathrm{rs}(F) = \mathrm{ss}(F)`?) open for $k \ge 4$, accurately notes that Theorem 1 proves `con:improvesslb` via $k$-consistency (`con:improvesslb` Remark 1, `L2820`) rather than a direct syntactic translation (`Remark 3(c)`), and excludes separate questions (`que:polytss`, `que:whd2ss`, `con:relwidwhd`, etc.).
3. **Non-blocking editorial note (section numbering only):** All LaTeX labels and line numbers in `TARGET.md` and `PROOF.md` are exact; a few human-readable `§` section numbers are shifted relative to `2013_PHP_arxiv2.tex` (actual sections in `2013_PHP_arxiv2.tex`: `def:spaceres`/`def:spaceresprop`/`con:ss3` are in **§3.1–3.2** rather than `§6.1–6.2`, `que:conssemsp`/`con:improvesslb` are in **§6** rather than `§7`, and `def:php`/`que:spacephp` are in **§8.1–8.2** rather than `§9.1–9.2`). Zero mathematical impact; noted for `RESULTS.md` citation accuracy.

---

## 2. Adversarial Line-by-Line Audit of Theorem 1 (`con:improvesslb` & `que:conssemsp`)

1. **Definition 3.1 & Precision Note (`PROOF.md` L51–61) — SOUND:**
   - Verified `L2647` vs. Remark 1 (`L2651–2660`): confirmed that the downward-closed set $\mathcal{P}_0$ (`L2685`) fails `L2647` verbatim on $F = A_3 \cup \{\{4\}\}$ at $k = 2$, $\varphi = \emptyset, v = 4, \varepsilon = 0$, while satisfying Remark 1 (Definition 3.1(a)–(d)); verified the exact equivalence between `L2647` and Definition 3.1 via downward closure $\leftrightarrow$ taking inclusion-maximal elements (valid because $\mathrm{var}(\mathcal{P}) \subseteq \mathrm{var}(F)$ is finite).
2. **Lemma 3.2 ($\mathrm{whd}(F) > k \implies \mathcal{P}_0$ is $k$-consistent, `L63–79`) — SOUND:**
   - Checked $k = 0$ (vacuous (d)(ii)), non-tautological resolvent check ($E \cap \overline{C_{1-\varepsilon}} = \{\ell_{v,\varepsilon}\}$ since all other literals are falsified by $\varphi$), size bound $|E| \le 1 + n(\psi) \le k$ so $E \diamond_v C_{1-\varepsilon} \in F^{(k)}$, and contradiction with $\varphi \in \mathcal{P}_0$.
3. **Lemma 3.3 (No Complete Semantic $(k+1)$-Sequence Under $k$-Consistency, `L80–136`) — SOUND:**
   - Checked normalization (`L85–95`): truncation at first UNSAT $p_0 \ge 2$, iterative deletion of no-op axiom downloads and merging of consecutive inferences terminates with $F_1 = \top$, $F_1, \dots, F_{q-1} \in \mathcal{SAT}$, $F_q \in \mathcal{USAT}$, strict downloads, no consecutive inferences, and final step $F_{q-1} \to F_q$ necessarily a strict download so $c(F_{q-1}) \le k$.
   - Checked edge case $k = 0$, extraneous variables outside $\mathrm{var}(F)$ (the elementary fact `L102` and Crucial Claim `L125–126` hold for arbitrary non-tautological clauses even with variables outside $\mathrm{var}(F)$), and strong induction indices (Cases 1–3 only ever invoke the IH at $t - 1$ or $t - 2$ with clause-count $\le k$, and in Case 3 $c(F_{t-1}) = k + 1 \ge 1 \implies t \ge 3$ and $F_{t-2} \to F_{t-1}$ is a strict download with $c(F_{t-2}) = k$).
   - Verified the **Crucial Claim (`L125–126`)**: for any unassigned literal $x^* \in C$ and any $D \in \mathcal{U}$, assuming $x^* \notin D$ lets $\hat{\varphi} \cup \{x^* \mapsto 1\}$ extend (by setting remaining literals of non-tautological $D$ to $0$) to a total model of $F_{t-2} \cup \{C\} = F_{t-1}$ falsifying $D$, contradiction. Hence $x^* \in D$ for all $D \in \mathcal{U}$, while $|\mathcal{S}| \le k - 1 < k$ yields $\psi \subseteq \hat{\varphi}$ with $n(\psi) < k$ and $\psi * \mathcal{S} = \top$, so Definition 3.1(d)(ii) at maximal $\hat{\varphi}$ gives $\varphi_t = \psi \cup \{x^* \mapsto 1\} \in \mathcal{P}$ (using both $\varepsilon \in \{0, 1\}$!) satisfying $F_t$.
   - Verified final contradiction at $t = q - 1$ (`L135`).
4. **Theorem 1(1)–(3) (`L137–148`) — SOUND:** Checked $\mathrm{whd}(F) = 0$ base case, extension to $F = \top$ and satisfiable $F \in \mathcal{CLS}$ under `sec:extmeasures`, and $\mathrm{ss}(F) = 3 \implies \mathrm{whd}(F) = 2$ via `lem:semspspc`.

---

## 3. Adversarial Line-by-Line Audit of Theorem 2 (`que:spacephp`)

1. **Proof 1 (via Theorem 1, `L166–169`) — SOUND:** Directly verified `lem:uphpwhardness` (`L2994–3011`), `cor:upofhpwhardness`, `cor:whdofphp`, `cor:spacephp`, and the tree-hardness upper bound $\mathrm{hd}(\mathrm{PHP}^m_k) \le k$ (so $\mathrm{ts}(F) = k + 1$) across all $m > k \ge 0$ and all four families `PHP/FPHP/OPHP/OFPHP`.
2. **Proof 2 (Independent Full-Matching Semantic Invariant for $\mathrm{OFPHP}^m_k$, `L171–190`) — SOUND:**
   - Verified monotonicity $\mathrm{ss}(\mathrm{OFPHP}^m_k) \le \mathrm{ss}(F)$, $k = 0$ base case ($\bot \in F^{\ge 1}$), extraneous-variable restriction to $0$ (`L176`), full-matching satisfaction of $F_{\le 1} \cup F^{\le 1} \cup F_{\ge 1}$, extendability $|[m] \setminus I_t| = m - |I_t| > k - |I_t| = |[k] \setminus \mathrm{im}(\alpha_t)|$ whenever $|I_t| \le k < m$, download step (`L183`), and inference extraction (`L184–187`) for both positive literals $p_{i,j}$ and negative literals $\bar{p}_{i,j}$ (using surjectivity of $\beta$ to pick $i' = \beta^{-1}(j) \neq i$ and injectivity of every $\gamma \supseteq \alpha_t$ to force $\gamma(i) \neq j$).

---

## 4. Adversarial Line-by-Line Audit of Theorem 3 (`con:ss3`) & Proposition 4

1. **Lemma 5.1 ($\le 3$-Clause MUS Classification, `L195–205`) — SOUND:** Verified counting bound ($3 \cdot 2^{n-2} < 2^n$), unit reduction to $2$-clause MUS, and 2-step resolution refutation in space $\le 3$.
2. **Lemma 5.2 (3-Clause Prime Implicate Structure Lemma, `L207–231`) — SOUND:**
   - Verified minimality of $G_0 \implies H = \varphi_D * G_0 \in \mathcal{MUSAT}$ with $c(H) = |G_0|$ and zero clauses of $G_0$ satisfied by $\varphi_D$.
   - Verified all three support sizes $s(D) \in \{1, 2, 3\}$: exact resolution derivation for $s(D) = 2$; exact clash set $K(G) = \{u, v\}$ ($|K(G)| = 2$), valid read-once derivation $R = C_a \diamond_v C_b \notin G$ and $D = R \diamond_u C_c = \{\ell \in C_1 \cup C_2 \cup C_3 : \mathrm{var}(\ell) \notin K(G)\} \notin G \cup \{R\}$, and uniqueness of the $s(D) = 3$ prime implicate.
   - Independently stress-tested on `1,484` deterministic pseudo-random `n = 5` SAT 3-clause sets (`177` with support-3 prime implicates): zero counterexamples.
3. **Theorem 3 (`L232–294`) — SOUND:**
   - **Step 1 `(R1)–(R4)` normalization:** Checked every corner case of `(R3)` (including $j = 1$, $F_j \cap F_t = \top$ for $j \ge 2$, and exact identity $(F_j \cap F_t) \cup ((A \cap F_t) \setminus (F_j \cap F_t)) = F_t$), strict length decrease & finite termination of the `(R1)–(R4)` loop, automatic stripping of extraneous variables in `(R4)`, and all four output invariants (in particular $c(F_i) \in \{1, 2\}$ and $F_i \not\subseteq F_{i-1}$ at every inference). Independently implemented and tested `(R1)–(R4)` on an 18-state un-normalized sequence with extraneous variables, non-prime implicates, consecutive inferences, redundant downloads, and pure-subset inferences (converged cleanly in 3 passes with all invariants satisfied).
   - **Step 2 (`L257–285`):** Verified exhaustiveness and strict `def:spaceresprop` step validity ($M' \setminus M = \{R\}$ with $R \notin M$, zero pure deletions, $|M'| \le 3$, $\le 3$ resolution steps per inference, and $\le 3\times$ overall length overhead) across $c(G) = 2$ and all six $c(G) = 3$ cases (`(2,)`, `(3,)`, `(1,2)`, `(1,3)`, `(2,2)`, `(2,3)` including both `{r,s} = {a,b}` and `{r,s} = {a,c}` with $D_1 \notin \{C_a, D_2, C_c\}$).
   - **Step 3 (`L286–290`) & Part (2) (`L293`):** Verified strict final refutation of $F_m \in \mathcal{USAT}$ (noting $\{\bar{\ell}_u\} \notin F_m$ for 3-clause MUS) and exact extension $\mathrm{ss}(F) = 3 \iff \mathrm{rs}(F) = 3$ to all $F \in \mathcal{CLS}$.
4. **Proposition 4 (`L295–307`) — SOUND:** Verified $G \in \mathcal{SAT}$, $H \subseteq \mathrm{primec}_0(G)$, and the explicit 5-step re-download sequence (`L305`) by hand; independently ran a full simultaneous-multi-deletion + binary-resolution BFS confirming unreachability of $H$ from $G$ in resolution space $\le 4$ without re-downloads (`2,360` reachable states) and reachability when any single $C_r \in G$ ($r \in \{1, 2, 3, 4\}$) is re-downloadable (`1,872 / 1,888 / 1,886 / 1,856` states).

---

## 5. Re-Executed Verification (`verify.py`)

- Executed `.venv/bin/python -u targets/beyersdorff-1310.7627-semspace-whardness/verify.py`: exited `0`, Suites 1–6 `PASS` (`82,160` $n = 4$ triples / `229,784` strict res-3 transitions, `2,360` Prop 4 BFS states).
- Independent AST audit confirmed `{'floats': [], 'float_calls': [], 'truedivs': [], 'imports': ['ast', 'collections', 'itertools', 'pathlib']}`.
- Directly inspected all 1,112 lines of `verify.py` (including mathematical exactness of `has_semspace_le`, `check_branch_hd`, `simulate_step_res3`, `verify_strict_res_step`, and `bfs_res4`): genuine, non-tautological verification throughout.
