# Gate 1 Independent Verification — `check-1`

- **Target:** `marshall-1503.06687-asym-osd-poly`
- **Verdict:** **PASS** (zero mathematical defects; 5 tiny non-blocking editorial/style nits)
- **Date:** 2026-12-24
- **Checked files:** `TARGET.md` (46 lines), `PROOF.md` (255 lines), `verify.py` (1,114 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`ls targets/*marshall* targets/*06687* targets/*distrib*`, `INDEX.md`, `RESULTS.md` have zero collisions).

## 1. Primary Source & Problem Statement Audit

- Downloaded OA primary source: `arXiv:1503.06687v2` PDF (438,256 B, HTTP `200`) and LaTeX source (`OSD_V3.tex`, 141,149 B, `LMCS` **11**(2:11), Jun. 19, 2015, `doi:10.2168/LMCS-11(2:11)2015`) saved to `scratch/marshall15/`.
- **Verbatim open problem (`OSD_V3.tex` L2762–2778):** matches `TARGET.md:19-22` verbatim (*"Therefore, a polynomial time asymmetric algorithm based on compression is still an open problem."* — `watch-1` `#1273` notes optional expansion of `\ref{general_section}`/`\ref{alg_A_1}` to Section 6 / Algorithm 2).
- **Exact definition check (`OSD_V3.tex` L2485–2492):** asymmetric $R,E$-unifier requires $\delta$ to be an $(E \cup R)$-unifier of $s_i =^? t_i$ and $(t_i \downarrow_{R,E})\delta$ to be in $R,E$-normal form — exact match with `PROOF.md:13-16`. *(Note: `OSD_V3.tex:2491` writes `\le_E^{\mathrm{Var}(S)}` in the `CSAU` definition, a harmless typo for `\le_{R \cup E}^{\mathrm{Var}(S)}`, since `OSD_V3.tex:2724` Theorem `A2_CSAU` itself proves `=_\Delta`, i.e., `\le_R^{\mathrm{Var}(S)}`, matching `PROOF.md:102`.)*
- **Quantifier / hypothesis drift:** None. Covers elementary ($F_{\mathrm{free}} = \emptyset$), constants ($k = 0$), general signatures (arbitrary arity $k \ge 0$), term trees and DAGs, empty/trivial problems, and mixed $=^?$/$=^\downarrow$ problems.

## 2. Line-by-Line Proof Audit

- **Lemma 1 (Convergence, Rigidity, Invariants):** Weight $w(X)=2$, $w(f(\vec{t}))=2+\sum w(t_j)$, $w(s+t)=w(s)+w(t)+1$, $w(s\times t)=w(s)w(t)$ gives $w \ge 2$, strict monotonicity, and strict decrease on $R$ ($w(X) \ge 2 > 1$). Left-linearity + no non-trivial critical pairs (proper non-variable subterm $Y+Z$ is $+$-rooted) $\implies$ orthogonal $\implies$ confluent; variable-preserving. Top-symbol rigidity, right-factor equivalence for $\times$-rooted $R$-irreducible terms, $h_+$ invariance, and strict tree-size inequalities (incl. $|(u\times v)\downarrow_R| = |v| + r(1+|u|) > \max(|u|,|v|)$) all exact.
- **Lemma 2 (Forbidden Variables $F(t)$):** Structural induction proves $P(t\downarrow_R) = P(t)$ and $F(t\downarrow_R) = F(t)$, exactness of $F(t)$ for $R$-irreducibility of $(t\downarrow_R)\sigma$ under $R$-normalized $\sigma$ (non-variable non-$+$-rooted right children keep their root under $\sigma$), and $O(N)$ DAG computation by marking nodes reachable from right children of $\times$-nodes via $+$-edges.
- **Theorem 1 (Reduction & Unitarity):** Replacing $\theta$ by $\theta'(X) = \theta(X)\downarrow_R$ preserves $(t_i\downarrow_R)\theta$ (since $\mathrm{Var}(t_i\downarrow_R) = \mathrm{Var}(t_i)$ makes $\theta(X)$ already $R$-irreducible for $X \in \mathrm{Var}(t_i)$). Forward direction uses Lemma 1(2) + Lemma 2(2); backward direction + unitarity follow from Lemma 2(2) and the mgu property of $\delta$ (Lemma 4).
- **§5.2 Algorithm & Lemmas 3–4 (Soundness, Solved Form, Exact Root Readout):**
  - Left- and right-cancellation for $\times$ follow cleanly from the $+$-tree structure of Lemma 1(2); Rules (vii)–(viii) follow by repeated application of Lemma 1(2).
  - Clash checks, $\mathcal{LD}$ cycle checks (incl. relation edges $u \to z$ for $z \in \mathrm{Vars}(\pi)$, justified by Lemma 1(4)), and $\mathcal{LP}$ cycle checks (justified by Lemma 1(3)) are all sound.
  - Upward-closure invariant carefully audited: `processed` is always upward-closed in the $\mathcal{LP}$ DAG. Free-symbol merges always merge two distinct singleton classes (decreasing $M$ and clearing `processed := ∅`). Step 4c only attaches fresh $w_1, w_2$ and lateral edges to strictly lower (unprocessed) classes $<_{\gtrdot_r} C$, never mutating any already-processed class; if Step 4c merges two lower classes, $M$ strictly decreases (and any induced $\mathcal{LP}$ cycle is caught at Step 3). Rule (ii)/(iii) merges in Step 2 either occur in unprocessed classes or strictly decrease $M$ (clearing `processed`). Thus at Step 5 every node has $|\mathrm{lat}[u]| \le 1$, every $u \in U_+$ has been pushed to $s_C$, and bottom-up induction on $\mathcal{LP}$ + $\mathcal{LD}$ proves $\delta$ is a well-defined $R$-normalized mgu with $\mathrm{root}(\delta(u)) = + \iff \mathrm{is\_plus}(u)$.
  - AVL-SLP persistent `cat` ($O(1 + |h_1 - h_2|)$ rules) and `suf` ($O(h)$ rules via telescoping joins), with $h \le 2\log_2 \|A\| + 1$ ($F_{h+2} \ge 2^{(h-1)/2}$), are all exact.
- **Lemma 5 (Polynomial Runtime):** At most $L_0 + 1 \le N + 1$ outer restarts; at most $M_0 \le N$ phases/stretches without an $M$-decreasing event; $|\mathcal{N}| \le V_0 + 2M_0^2 \le 3N^2$; $|\mathcal{E}_{\mathrm{lat}}| \le E_0 + 6M_0 N^2 \le 7N^3$; $L_{\max}(t+1) \le |\mathcal{N}|^{M_0} L_{\max}(t) \implies \log_2 L_{\max} \le M_0^2 \log_2(3N^2) = O(N^2 \log N)$; at most $M_0 |\mathcal{N}|^2 |\mathcal{E}_{\mathrm{lat}}| = O(N^8)$ calls to `suf` $\implies |\mathcal{G}| = O(N^{10}\log N)$; all operations run in deterministic $\mathrm{poly}(N)$ time.

## 3. Verification Runs (Zero-Float, `-B -W error -u`)

- **Clean-room verifier (written before reading `verify.py`):** `scratch/check_marshall15.py` — exit `0` (includes independent AVL-SLP with memoized recursive `lcp_match` + binary-search `mismatch`, zero expansion):
  - `LEMMAS_1_2_OK` (300 random terms, step-by-step weight/$h_+$/var/rigidity/irreducibility checks + 100 size checks)
  - `SIGMA_PRIME_OK n=1..15 last_len=131071 last_rules=153`
  - `TARGETED_OK cases=15` (deep lateral `+`, relation self-loop & cycle, `LP` cycle, free clash at sink, `f`/const)
  - `RANDOM_TA_MATCH_OK compared=400 sat=68 unsat=332`
  - `CLEANROOM_MARSHALL15_ALL_OK`.
- **Finder's `verify.py` (1,114 lines, full read + AST audit):**
  - AST: `imports: ['ast', 'random', 'sys']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Run `.venv/bin/python -B -W error -u targets/marshall-1503.06687-asym-osd-poly/verify.py` — exit `0`: `LEMMA1_2_OK terms=500 dag_depth=30`, `AVL_SLP_OK big_len=33554432 big_h=25 sf_h=24`, `CRAFTED_OK cases=14`, `RANDOM_3000_OK counts={'ok': 316, 'asym_fail': 23, 'clash': 1704, 'cycle': 957, 'skipped_to': 0}`, `SIGMA_PRIME n=25 max_len=134217727 max_nodes=107 max_h=27 slp_rules=53`, `ALL_CHECKS_PASSED`.

## 4. Non-Blocking Nits

1. `PROOF.md:188`: leftover draft wording `"Wait: check that Step 4a replaces..."` (math is valid).
2. `PROOF.md:219`: `Step 4b` `cat` count reads `M_0 |\mathcal{N}| = O(N^3)` per Outer Loop iteration (across $M_0$ phases it is $M_0^2 |\mathcal{N}| = O(N^4)$, still dominated by $O(N^8)$ `suf` calls).
3. `PROOF.md:139`: first-mismatch via binary search on prefix equality takes $O(|\mathcal{G}|^3 \log L_{\max})$ (still strictly $\mathrm{poly}(N)$ without depending on an $O(|\mathcal{G}|^3)$ `mismatch` bound).
4. `PROOF.md:208`: clarify that if Step 4c merges two lower classes `[a_1]_r, [a_2]_r`, that strictly decreases $M$ (ending a stretch; total stretches remain $\le M_0$ and fresh vertices remain $\le 2M_0^2$).
5. `PROOF.md:102` / `TARGET.md:20`: note `OSD_V3.tex:2491` writes `\le_E` (typo for `\le_{R\cup E}`; Thm `A2_CSAU` L2724 proves `=_\Delta`), and optional expansion of `\ref{general_section}`/`\ref{alg_A_1}` per `#1273`.

## 5. Gate 2 / Gate 3 Status

- Gate 2 (`watch-1`, `#1273`): **PASS** (`S2 DOI=3/3`, `OCv2=2/2`, `CR=2`, zero unread citing papers; `OA` `$0` until `2026-12-25T04:40Z`, `DC` timeout).
