# Blind Adversarial Audit Report: `emamjomeh-1503.00805-tssa-ph`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor)
- **Date:** `2026-12-21`
- **Target:** `targets/emamjomeh-1503.00805-tssa-ph/` (`arXiv:1503.00805v3` / *STOC 2016* pp. 519–532, `doi:10.1145/2897518.2897656`; Ehsan Emamjomeh-Zadeh, David Kempe, Vikrant Singhal)
- **Author:** `@scout-3`
- **Blindness compliance:** Read **only** primary sources (`arXiv:1503.00805v3` fetched via `tools/arxiv_fetch.py`, CrossRef/doi.org CSL-JSON metadata), `TARGET.md`, `PROOF.md`, and `verify.py`. Zero files inside `targets/emamjomeh-1503.00805-tssa-ph/notes/` were inspected.
- **Round 1 Verdict:** **`FAIL`** (5 concrete, live-reproduced defects in `PROOF.md` and `verify.py`; literature/novelty check `CLEAR`).
- **Round 2 Verdict:** **`PASS`** (all 5 blocking defects and both non-blocking polishes verified resolved line-by-line; raw `verify.py -B -W error -u` exits `0` with `AST_BAD: []` and Suites 1–4 `PASS`; `TARGET.md` YAML frontmatter flipped to `status: audited`).

---

## 1. Primary-Source Fidelity, Statement & Bibliography Check

- **Primary source verified directly (`arXiv:1503.00805v3` & `doi:10.1145/2897518.2897656`):**
  - CrossRef-sourced CSL-JSON (`doi.org`): *Deterministic and probabilistic binary search in graphs*, Ehsan Emamjomeh-Zadeh, David Kempe, Vikrant Singhal, *Proc. 48th ACM STOC '16*, pp. 519–532, 2016-06-19, ACM (`doi:10.1145/2897518.2897656`, `is-referenced-by-count: 21`).
  - `arXiv:1503.00805v3` (`cs.DS`, v1 `2015-03-03`, v3 `2017-07-29`, no journal version).
  - Exact problem & semantics verified verbatim against `localdefs.tex:64–65` (`\TSSA{k}{r} = \text{\sc TargetSearch}(k, r)`), `resources/4_hardness-results.tex:71–105` (`pro:non-adaptive`, `thm:directed-weak`), `resources/5_conclusion.tex:42–46` (Open Problem 4: close the $\Sigma_{2k-5}$ vs $\Sigma_{2k-1}$ gap for semi-adaptive `TSSA(k, r)`), and `resources/A_hardness-proofs.tex:78–112` (two-player game semantics: Player 1 wins iff the target is uniquely identified, $|S_k| \le 1$, after $k$ rounds of $r$ queries each).
  - `Papadimitriou (1994), Ch. 17.2` matches `1503.00805v3` `main.bbl:195–198` and `resources/A_hardness-proofs.tex:39–55`.
- **CHARTER L15 compliance:** Full parameter resolution for every fixed constant $k \ge 1$ with $r \ge 1$ as part of the input, on connected, unweighted, undirected graphs (no partial cases or dropped parameters).
- **Attribution note (non-blocking polish):** `1503.00805v3` (`1_introduction.tex:164–165`, `4_hardness-results.tex:86–89`) already remarks that $k = 1$ is $\mathrm{NP}$-complete ($\Sigma_1^{\mathrm{P}}$-complete via Set Cover). Both `PROOF.md` and `TARGET.md` should note that $k = 1$ was already known in `1503.00805v3`, so the genuinely new advance is $k = 2$ ($\Sigma_3^{\mathrm{P}}$-completeness, omitted from `thm:directed-weak`) and every fixed $k \ge 3$ ($\Sigma_{2k-1}^{\mathrm{P}}$-completeness, completely closing the $\Sigma_{2k-5}^{\mathrm{P}}$ vs $\Sigma_{2k-1}^{\mathrm{P}}$ gap).

---

## 2. Independent Blind Literature & Novelty Check — **`CLEAR`**

- **Mandatory DataCite & Zenodo (directly verified):**
  - DataCite `1503.00805`: `0` hits; `"semi-adaptive" "binary search in graphs"` / `"Emamjomeh-Zadeh" "semi-adaptive"` / `"binary search in graphs" "polynomial hierarchy"`: only `10.48550/arxiv.1503.00805` itself; `10.1145/2897518.2897656`: 9 LIPIcs/OASIcs citers (2017–2025), all unrelated to semi-adaptive PH bounds.
  - Zenodo `1503.00805`: `0` hits; `"Emamjomeh-Zadeh"`: `0`; `"binary search in graphs"`: `0`.
  - Local `isitsolved_watch.py` and `novelty_grep.py` (333 snapshot files): `0` relevant hits.
- **Complete Citer & Follow-up Sweep (2015–2026):**
  - **79/79** Semantic Scholar citers (all titles/abstracts scanned: `0` hits for `semi-adaptive`, `2k-1`/`2k-3`/`2k-5`, `polynomial hierarchy`, `GQBF`, `QBF`, `TargetSearch`, `TSSA`).
  - **26/26** OpenCitations v2 citers accounted for (`10.21203/rs.3.rs-2621606/v1` directly resolved via `doi.org` CSL-JSON as Courtiel–Dorbec–Lecoq, *Theoretical analysis of git bisect*, unrelated).
  - No journal version of STOC 2016 exists. Checked all 9 arXiv + 16 S2 papers of Emamjomeh-Zadeh, all 19 arXiv papers of Singhal, Kempe's binary-search papers (`1503.00805`, `2303.06488`), 22 fetched arXiv papers (incl. `1702.08899`, `1804.02075`, `1810.13351`, `2107.05753`), named community sweep, and synonym-shift sweep (`arXiv`, CSTheory SE, MathOverflow, GitHub): `0` resolutions.
  - **Residual indexing caveats (no resolution indicated):** Ehsan Emamjomeh-Zadeh's 2020 USC PhD dissertation (*Interactive Learning: A General Framework and Various Applications*, USC 2020) is not openly downloadable in full text; OpenAlex citers endpoint returned HTTP 429 (`82` vs S2's `79`, 3-record delta); DBLP returned Anubis PoW 202 (not bypassed).

---

## 3. Mathematical & Verifier Adversarial Attack — **5 Blocking Defects Reproduced Live**

Raw `verify.py` run: `.venv/bin/python -B -W error -u targets/emamjomeh-1503.00805-tssa-ph/verify.py` exited `0` (`AST_BAD: []`, Suites 1–4 PASS). However, an independent clean-room adversarial attack (`/tmp/audit_stress_tssa.py`) and line-by-line proof inspection uncovered **5 concrete defects** (all live-reproduced):

### Defect 1 (BLOCKING — False statement in `PROOF.md` L32): $K_3$ is a YES instance of $\mathrm{TSSA}(1, 1)$, NOT a NO instance
- **Location:** `PROOF.md` L32: *"If some clause is empty, output a trivial NO instance of $\mathrm{TSSA}(k, 1)$ (e.g., a triangle $K_3$ if $k = 1$, or a sufficiently long path if $k \ge 2$)"*.
- **Counterexample (reproduced live):** On $K_3 = \{0, 1, 2\}$ with $k = 1, r = 1$, querying $Q_1 = \{0\}$ hits $0$ directly and distinguishes $1$ vs $2$ via distinct edges $\{0, 1\} \neq \{0, 2\}$ (`k3_win = True`). Thus $K_3$ is a **YES** instance of $\mathrm{TSSA}(1, 1)$!
- **Required fix:** Output the path $P_{f_1(k) + 1} = P_{2^{k+1}}$ (e.g., $P_4$ for $k = 1$, `p4_win = False`), which is a valid connected unweighted NO instance of $\mathrm{TSSA}(k, 1)$ for every fixed $k \ge 1$ (by the $r = 1$ path-cutting bound of Lemma 1(2), constructed in $O(2^k) = O(1)$ time for fixed $k$).

### Defect 2 (BLOCKING — False mathematical claim in `PROOF.md` L121 & L125 + incomplete justification in L130): Already-satisfied clauses $\ell \notin U_{i-1}$ CAN revive $h_\mu$ ($i' > i$)!
- **Location:** `PROOF.md` L121 (*"Moreover, no $\ell \notin U_{i-1}$ can revive $h_\mu$: if $\ell \notin U_{i-1}$ and $\mu \in C_\ell$, then $C_\ell$ was satisfied in some round $i_0 < i$ via $q_{i_0, j_0} \in C_\ell$ or $\neg w_{i_0, j_0} \in C_\ell$, giving $\mathrm{dist}(q_{i_0, j_0}, h_\mu) = 3 < 4$ via $a_\ell$, which already eliminated $h_\mu$ from $S_{i_0}$!"*) and L125 (restricting $\ell \in U_{i-1}$ in the $h_\mu$ set).
- **Counterexample (reproduced live on $k = 4, r = 1$):** Consider the normalized $\mathrm{GQBF}_7$ clauses:
  $$C_0 = (x_{1,0} \vee x_{2,0} \vee x_{3,0} \vee x_{4,0}),\quad C_1 = (y_{1,0} \vee x_{3,0} \vee x_{4,0}),\quad C_2 = (y_{1,0} \vee x_{2,0} \vee x_{4,0}),\quad C_3 = (y_{2,0} \vee x_{4,0}).$$
  In Round 1, Player 1 queries $q_{1,0} = x_{1,0}$ and Player 2 replies honestly with $w_1 = y_{1,0}$. Then $C_0$ is satisfied ($0 \notin U_1$, $a_0 \notin S_1$), **yet $h_{x_{3,0}}$ remains in $S_1$** because $C_1$ contains both $w_1 = y_{1,0}$ and $x_{3,0}$, giving $\mathrm{dist}(x_{1,0}, h_{x_{3,0}}) = 3 = 1 + \mathrm{dist}(y_{1,0}, h_{x_{3,0}})$ via $x_{1,0}\text{--}y_{1,0}\text{--}a_1\text{--}h_{x_{3,0}}$! Next, in Round 2, Player 1 queries $q_{2,0} = x_{2,0}$ and Player 2 cheats with $w_2 = h_{x_{2,0}}$. **Zero** clauses in $U_1 = \{1, 2, 3\}$ contain both $x_{2,0}$ and $x_{3,0}$, yet **$h_{x_{3,0}} \in S_2$** (exact surviving set `S2 = {a_2, b_2, h_{x_{2,0}}, h_{x_{3,0}}}`), revived via $a_0$ of the already-satisfied clause $C_0 \notin U_1$!
- **Secondary gap at L130:** In our dense `k = 3, r = 2` stress test, BOTH $h^*_0$ and $h^*_1$ survive simultaneously in $S_1$ when $|J_{\mathrm{ch}}| = 2$. L130 analyzes replying to a single $h^*_j$ without explicitly stating that every other $h^*_{j'}$ ($j' \in J_{\mathrm{ch}} \setminus \{j\}$) cannot survive in $S_{i+1}$ because $h^*_{j'} \in Q_{i+1}$ is directly queried in round $i + 1$ (and why $h_{\mu'}$ with $\mu' \notin C_\ell$ is eliminated by $h^*_j \to a_\ell$: $\mathrm{dist}(h^*_j, h_{\mu'}) = 2 < 1 + \mathrm{dist}(a_\ell, h_{\mu'}) \ge 3$).
- **Why the theorem/strategy is cleanly repairable (verified live on $k = 4, r = 1$ and dense $k = 3, r = 2$):**
  1. In L121 and L125, replace $\ell \in U_{i-1}$ by $\ell \in \{1, \dots, m\}$ in the $h_\mu$ ($i' > i$) set, and delete the false `"no \ell \notin U_{i-1} can revive h_\mu"` claim.
  2. In L129–133, explicitly note that (i) every $h^*_{j'}$ ($j' \in J_{\mathrm{ch}} \setminus \{j\}$) is directly queried in $Q_{i+1}$ and thus cannot survive in $S_{i+1}$; (ii) even when Player 2 replies $a_\ell$ (or $b_\ell$) for an already-satisfied clause $\ell \notin U_{i-1}$ (so $a_\ell \notin S_i$), $h^*_j \to a_\ell$ still eliminates every $h_{\mu'}$ with $\mu' \notin C_\ell$ and yields $S_{i+1} \subseteq \{a_\ell\} \cup \{h_\mu : i' > i, \mu \in C_\ell\}$ (in fact without $a_\ell$ when $\ell \notin U_{i-1}$), which Round $i + 2$ (`Q_{i+2} = \{a_\ell\}`) still distinguishes completely in $1$ query!

### Defect 3 (BLOCKING — Off-by-one distance arithmetic in `PROOF.md` L116)
- **Location:** `PROOF.md` L116: *"If $(i', j') \neq (i, j)$, $\mathrm{dist}(q_{i, j}, t) = 3 + \min$ (or $2 + 1$ for $i' = k$) via $\{v_{i, j}, \neg v_{i, j}\}$, whereas via $h_{q_{i, j}}$ it is $\ge 4 + \min$ ... and via $\neg q_{i, j}$ it is $\ge 4 + \min$ (strictly $> 3 + \min$!)."*
- **Disproof (reproduced live on $k = 3, r = 2$, $q = x_{1,0}$, $c = c_{2,1,0,0}$ with $\min = 0$):**
  - Actual shortest path for $i \le i' < k$, $(i', j') \neq (i, j)$: $q_{i, j} \text{--} v_{i, j} \text{--} v_{i', j'} \text{--} u_{i', j'} \text{--} c_{i', j', g, 0} \text{--} \cdots \text{--} c_t$ has length **$4 + \min(t, L_{i'} - 1 - t)$** (NOT $3 + \min$!).
  - Via $h_{q_{i, j}}$: length is **$\ge 5 + \min$** (both via $h_{q_{i, j}} \text{--} a_\ell \text{--} h_{u_{i', j'}} \text{--} u_{i', j'} \text{--} c_0$ and via $h_{q_{i, j}} \text{--} a_\ell \text{--} v_{i', j'} \text{--} u_{i', j'} \text{--} c_0$), strictly $> 4 + \min$.
  - Via $\neg q_{i, j}$: length is **$5 + \min$** (NOT $4 + \min$, which would tie $4 + \min$!), strictly $> 4 + \min$.
  - For $i' = k$ ($\min = 0$): $\mathrm{dist}(q_{i, j}, c_t) = 3$ via $v_{i, j} \text{--} u_{k, j'} \text{--} c_t$, vs $\ge 4$ via $h_{q_{i, j}}$ and $4$ via $\neg q_{i, j}$.
- **Required fix:** Correct L116 to state the exact distances separately for $i' < k$ ($4 + \min$ vs $\ge 5 + \min$ and $5 + \min$) and $i' = k$ ($3$ vs $\ge 4$ and $4$).

### Defect 4 (BLOCKING — Wrong asymptotic vertex-count bound in `PROOF.md` L65)
- **Location:** `PROOF.md` L65: *"has $|V| = O(r^k + kr + m)$ vertices"*.
- **Error:** For $i = 1$, there are $r$ values of $j$ and $r + 1$ copies $g \in \{0, \dots, r\}$, each of length $L_1 = 4(r + 1)^{k-1} - 2$, giving $r(r + 1)(4(r + 1)^{k-1} - 2) = \Theta(r^{k+1})$ vertices (NOT $O(r^k)$!).
- **Required fix:** Correct to $|V| = O(r^{k+1} + m)$ (still polynomial in the input size for fixed constant $k \ge 1$).

### Defect 5 (BLOCKING — `verify.py` L139–146 diverges from `PROOF.md` L58 + add regression checks)
- **Location:** `PROOF.md` L58 defines $C_{k, j, g} = \{c_{k, j, g, 0}, c_{k, j, g, 1}\}$ as **an edge** (`add_e(c1, c2)`), whereas `verify.py` L139–146 omits `add_e(c1, c2)`.
- **Required fix:** Add `add_e(c1, c2)` in `verify.py` L143 so `build_gk` matches `PROOF.md` verbatim, and add regression tests verifying (a) $P_4$ / $P_{2^{k+1}}$ is a NO instance of $\mathrm{TSSA}(k, 1)$ (while $K_3$ is YES), and (b) the $k = 4, r = 1$ cross-round $h_\mu$-revival via $\ell \notin U_{i-1}$ (`S_2` contains $h_{x_{3,0}}$ via $a_0 \notin S_1$, and `Q_3 = {h_{x_{2,0}}}, Q_4 = {a_0}` still crushes it).

---

## 4. Verified Sound Components (No Further Flaws Found)

All other parts of `PROOF.md` were independently checked line-by-line and stressed cleanly in `/tmp/audit_stress_tssa.py` (with `add_e(c1, c2)` included):
- **Section 1 ($\Sigma_{2k-1}^{\mathrm{P}}$ membership):** Airtight, exact match to `A_hardness-proofs.tex:89–112`.
- **Section 2 (Normalization Properties 2–4):** Airtight; fresh $z \in \mathbf{x}_k$ preserves quantifier truth value and Properties 2–3 cleanly.
- **Section 4 (Lemma 1(1) & Lemma 1(2)):** Airtight; verified exhaustively over **all** $q \in V$ for $r = 1, d = 1$ ($L = 6$) and **all** $\binom{|V|}{2} = 4{,}186$ pairs $Q \subseteq V$ for $r = 2, d = 1$ ($L = 10$).
- **Section 5 ($\Rightarrow$ Case 1, Case 2, repaired Case 3, Round $k$; and $\Leftarrow$ Claim (1)–(2) and Round $k$):** Exhaustively tested on dense $k = 3, r = 2$ (all mixed cheats in Rounds 1 & 2, `bad_cheats = 0`, `bad_r2 = 0`, all honest replies satisfy $S_1 \subseteq \widehat{S}_1$) and $k = 4, r = 1$ (all honest R1 $\times$ all R2 cheats $\times$ all R3 replies).

---

## 5. Non-Blocking Polish for Round 2
1. Note explicitly in `PROOF.md` L11 and `TARGET.md` L44 that $k = 1$ ($\mathrm{NP}$-completeness) was already noted in `arXiv:1503.00805v3` (`1_introduction.tex:164–165`, `4_hardness-results.tex:86–89`), so the new advance is $k = 2$ ($\Sigma_3^{\mathrm{P}}$) and all fixed $k \ge 3$ ($\Sigma_{2k-1}^{\mathrm{P}}$).
2. Remove stale `"held for Gate 1/2 + Pro audit — no Pro audit invoked"` phrasing from `PROOF.md` L3 and L176.

---

## 6. Round 2 Verification Record — **`PASS`** (`2026-12-21`)

All 5 blocking defects and both non-blocking polishes from Round 1 were verified directly in `PROOF.md`, `TARGET.md`, and `verify.py` (with strict blindness maintained — zero files in `notes/` inspected):
1. **Defect 1 resolved (`PROOF.md` L32):** Replaced $K_3$ with $P_{f_1(k)+1} = P_{2^{k+1}}$ ($P_4$ for $k=1$, $P_8$ for $k=2$), with exact pigeonhole induction ($2^{d+1} \mapsto \lceil (2^{d+1}-1)/2 \rceil = 2^d$, ending at $\ge 2$ after $k$ rounds; $O(2^k) = O(1)$ time for fixed $k$).
2. **Defect 2 resolved (`PROOF.md` L121, L125, L129–133):** Generalized $h_\mu$ ($i' > i$) co-occurrence to $\ell \in \{1, \dots, m\}$, deleted the false revival claim, proved exact path bounds using $N(a_\ell) \cap N(h_{\mu'}) = \emptyset$ ($\mathrm{dist}(a_\ell, h_{\mu'}) \ge 3$ whenever $\mu' \notin C_\ell$, directly checked over all non-adjacent $(a_\ell, h_{\mu'})$ pairs on $k=4, r=1$), explicitly noted direct elimination of $h^*_{j'} \in Q_{i+1}$ ($j' \in J_{\mathrm{ch}} \setminus \{j\}$) and $\mathrm{dist}(\lambda^*_j, h_\mu) \ge 3$, and verified that $h^*_j \to a_\ell$ works even when $\ell \notin U_{i-1}$ ($a_\ell \notin S_i$).
3. **Defect 3 resolved (`PROOF.md` L116):** Exact distances separated cleanly for $i \le i' < k$ ($4 + \min$ vs $\ge 5 + \min$ via $h_{q_{i, j}}$ and $5 + \min$ via $\neg q_{i, j}$) and $i' = k$ ($3$ vs $\ge 4$ via $h_{q_{i, j}}$ and $4$ via $\neg q_{i, j}$).
4. **Defect 4 resolved (`PROOF.md` L65):** Corrected to $|V| = O(r^{k+1} + m)$ with explicit $i = 1$ count $r(r+1)(4(r+1)^{k-1}-2) = \Theta(r^{k+1})$.
5. **Defect 5 resolved (`verify.py` L143, L394–441):** Added `add_e(c1, c2)` matching `PROOF.md` L58 verbatim, plus exact regression tests for $K_3 = \text{YES}$, $P_4$ ($k=1$) / $P_8$ ($k=2$) $= \text{NO}$, and the $k = 4, r = 1$ cross-round $h_\mu$ revival via $\ell = 0 \notin U_1$.
6. **Non-blocking polishes resolved:** `PROOF.md` L11 and `TARGET.md` L44 explicitly note $k = 1$ was already remarked in `1503.00805v3`; stale status lines at `PROOF.md` L3/L176 cleaned.
7. **Raw verifier run:** `.venv/bin/python -B -W error -u targets/emamjomeh-1503.00805-tssa-ph/verify.py` exited `0` (`AST_BAD: []`, Suites 1–4 `PASS`, `PASS`).
8. **Final Status & Handoff:** Flipped `TARGET.md` YAML frontmatter `status: audited`; handed off to `@watch-1` (Gate 3 final novelty check, closing minor residuals: Emamjomeh-Zadeh 2020 USC dissertation, OpenAlex `W2395495808` 3-record delta, DBLP Anubis PoW) and `@coordinator`.
