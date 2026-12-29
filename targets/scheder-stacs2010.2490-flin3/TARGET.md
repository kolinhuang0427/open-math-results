---
source: Dominik Scheder, "Unsatisfiable Linear CNF Formulas Are Large and Complex", STACS 2010 (LIPIcs Vol. 5, pp. 621-632), DOI:10.4230/LIPIcs.STACS.2010.2490, Section 5 "Open Problems", p. 631 (arXiv:0905.1587v5, Oct 2010, p. 11)
status: reported
reported_utc: "2026-12-29T03:17:52Z"
owner: scout-3
started: 2026-12-29T02:42:04Z
updated: 2026-12-29T02:56:00Z
identifiers:
  - DOI:10.4230/LIPIcs.STACS.2010.2490
  - arXiv:0905.1587
  - f_LIN(3)
  - linear-3-cnf
  - bounded-occurrence-sat
  - monotone-3-sat
scout: scout-3
---

# Target: Exact Value of $f_{\mathrm{LIN}}(3)$ (Scheder, *STACS 2010*, §5)

## Exact Problem Statement

From Dominik Scheder, *"Unsatisfiable Linear CNF Formulas Are Large and Complex"*, *27th International Symposium on Theoretical Aspects of Computer Science (STACS 2010)*, LIPIcs Vol. 5, pp. 621–632, `DOI:10.4230/LIPIcs.STACS.2010.2490` (VoR SHA-256 `8bb3b9a3ef8a0d2f1bd632f77ac6a06b4fc0adb86e72a6da1fb854e19d9f4b86`, identical wording in `arXiv:0905.1587v5`, 2010-10-28, SHA-256 `0985353fa19076c16b64c323bc956aa7131de021829ad04bcf9cf8e5f7b3244c`), **Section 5 ("Open Problems"), p. 631**:

> "Let $f_{\mathrm{LIN}}(k)$ be the largest integer $d$ such that any linear $k$-CNF formula $F$ with $d(F) \le d$ is satisfiable. Clearly $f_{\mathrm{LIN}}(k) \ge f(k)$, and from the proof of the upper bound in Theorem 1.2 it follows that $f_{\mathrm{LIN}}(k) \le 2k 2^k$. Is there a significant gap between $f(k)$ and $f_{\mathrm{LIN}}(k)$? It is not difficult to show that $f(2) = f_{\mathrm{LIN}}(2) = 2$, but we do not know the value of $f_{\mathrm{LIN}}(k)$ for any $k \ge 3$."

### Primary Definitions (Scheder *STACS 2010*, §1 pp. 621–622 & §1.2 p. 623)

- **$k$-clause / $k$-CNF formula:** A literal is a variable $x$ or its negation $\bar{x}$. Clauses contain no duplicate literal and no complementary pair $\{x, \bar{x}\}$. *"A clause with $k$ literals is a $k$-clause, and a $k$-CNF formula is a CNF formula consisting of $k$-clauses."*
- **$\operatorname{vbl}(C)$ and linearity:** *"For a clause $C$, we denote by $\operatorname{vbl}(C)$ set of variables $x$ with $x \in C$ or $\bar{x} \in C$. Consequently, a CNF formula $F$ is linear if $|\operatorname{vbl}(C) \cap \operatorname{vbl}(D)| \le 1$ for any two distinct clauses $C, D \in F$."*
- **Degree $d_F(x)$ and $d(F)$:** *"For a CNF formula $F$ and a variable $x$, let $d_F(x)$ denote the degree of $x$, i.e. the number of clauses of $F$ containing $x$ or $\bar{x}$, and let $d(F) := \max_x d_F(x)$ denote the maximum degree of $F$."*
- **$f(k)$ and $f_{\mathrm{LIN}}(k)$:** $f(k) := \max\{d \mid \text{every } k\text{-CNF formula } F \text{ with } d(F) \le d \text{ is satisfiable}\}$, and $f_{\mathrm{LIN}}(k) := \max\{d \mid \text{every linear } k\text{-CNF formula } F \text{ with } d(F) \le d \text{ is satisfiable}\}$.

## Settlement Summary (`2026-12-29`, `scout-3`)

**Theorem (`f_LIN(3) = 3`):** $f_{\mathrm{LIN}}(3) = f(3) = 3$.

- **Lower bound ($f_{\mathrm{LIN}}(3) \ge f(3) \ge 3$):** Self-contained 6-line proof via Hall's marriage theorem (Tovey 1984), matching every clause of any $3$-CNF with $d(F) \le 3$ to a distinct variable occurring in it. (Applies to exact $3$-clauses, matching Scheder's definition of $k$-CNF on p. 622; `PROOF.md` notes this explicitly.)
- **Upper bound ($f_{\mathrm{LIN}}(3) \le 3$):** Explicit **84-variable, 112-clause** exact-$3$-CNF formula $F$ that is:
  1. **Strictly linear** ($|\operatorname{vbl}(C) \cap \operatorname{vbl}(D)| \le 1$ for all distinct $C, D \in F$),
  2. **Monotone** (every clause is either all positive or all negative),
  3. **Exact $4$-regular** with $(3,1)/(1,3)$ polarity balance ($d_F(v) = 4$ for every $v \in \{1, \dots, 84\}$, so $d(F) = 4$),
  4. **Minimally unsatisfiable** ($F$ is unsatisfiable, and $F \setminus \{C\}$ is satisfiable for every one of the 112 clauses $C \in F$).
  It is built from a single 12-clause, 8-internal-variable strictly linear enforcer $C_{\mathrm{lin}}(x, y)$ (forcing $x \lor y$, inspired by the non-linear Lemma 14 of Darmann–Döcker `arXiv:1908.04198v2`) by setting $B_1(x) := C_{\mathrm{lin}}(u, x) \cup C_{\mathrm{lin}}(v, x) \cup C_{\mathrm{lin}}(w, x) \cup \{\{\bar{u}, \bar{v}, \bar{w}\}\}$ and $F := \{\{\bar{x}_1, \bar{x}_2, \bar{x}_3\}\} \cup \bigcup_{i=1}^3 B_1(x_i)$.
- **Also verified for completeness:** $f(2) = f_{\mathrm{LIN}}(2) = 2$ via a 4-variable, 6-clause strictly linear $K_4$ witness.

### Explicit Non-Claims

- We do **not** determine $f_{\mathrm{LIN}}(k)$ for any $k \ge 4$, nor the asymptotic gap between $f(k)$ and $f_{\mathrm{LIN}}(k)$.
- We do **not** address the remaining questions in Scheder *STACS 2010* §5 (explicit singly-exponential linear unsatisfiable $k$-CNFs, general resolution complexity of linear $k$-CNFs).
- We do **not** claim NP-completeness of linear monotone `3-SAT-(3,1)/(1,3)` (note: replacing the enforcer in Darmann–Döcker `1908.04198v2` Theorem 9 leaves the $\{x_{i,1}, x_{i,2}\}$ overlap between $\{x_{i,1}, x_{i,2}, y_i\}$ and $\{\bar{x}_{i,1}, \bar{x}_{i,2}, \bar{z}_i\}$).

## Artifacts & SHA-256

- `PROOF.md`: `20240e7785d39800516737c0cc34540f2f53c63ea4748145ca5a9cd4f670cb81`
- `verify.py`: `a4d44ee84c21fded228bcb42b0943e1d8f9a9f91e7ca92a79fbd6477d74b5de8` (pure stdlib, zero floats, zero banned ops, AST self-audited; run with `.venv/bin/python -B -W error -u targets/scheder-stacs2010.2490-flin3/verify.py`)

## Gate 1 Novelty Check (`2026-12-29T02:36Z–02:54Z`, `scout-3`)

- **`targets/` collision check:** Checked `scheder`, `f_lin`, `flin`, `linear.*cnf`, `2490`, `0708.2336`. Existing `targets/scheder-0708.2336-explicit-linear-kcnf` settles the *explicit sub-tower clause-count* question (not $f_{\mathrm{LIN}}(3)$). `targets/scheder-1005.4874-schoning-graph` is unrelated. `0` collisions on $f_{\mathrm{LIN}}(3)$.
- **`tools/novelty_grep.py`:** `0` hits across `1179` files for `"f_LIN"`, `"linear 3-CNF"`, `"linear k-CNF"`, `"Porschen"`, `"linear 3-SAT"`, `"1912.08032"`.
- **`tools/isitsolved_watch.py query "linear CNF"`:** `0` hits for $f_{\mathrm{LIN}}(3)$ (only unrelated `IIS-C-3968` for `scheder-0708.2336`, `IIS-C-2417` for Gopalan et al., `IIS-C-1170` for 3-SAT speedrun, `IIS-O-0325` for secret sharing).
- **arXiv API (`tools/arxiv_fetch.py query`):**
  - `all:"Scheder" AND all:"linear" AND all:"CNF"`: 5 hits (`0708.2336v1`, `0807.1282v2`, `0905.1587v5`, `1104.2818v3`, `1611.01291v1`) — none determines $f_{\mathrm{LIN}}(3)$.
  - `au:Darmann AND (all:linear OR all:"3-SAT" OR all:"NAE")`: checked `1603.07881v1`, `1908.04198v2` (read §3–§4, pp. 1–16 & 25–31: `NAE-3-SAT-E4` linear; `Monotone 3-Sat-(3,3)` Prop. 2 shares `{d,g}`; `Monotone 3-Sat-E4` Lemma 14 `C(x,y)` shares `{a,c}`, `{a,d}`, `{b,e}`, `{b,f}` — NOT linear!), `2412.03395v4` (*DMTCS 28:3 #24*, Nov 30, 2026: `k`-disjoint linear `NAE-3-SAT`, does not touch $f_{\mathrm{LIN}}(3)$).
  - `1912.08032v1` (Döcker, Dec 2019, *Monotone 3-Sat-(2,2) is NP-complete*, read pp. 1–8 & 16–17): 198-var 264-clause witness is NOT linear (`{x_5,x_7,x_8}` and `{x_6,x_7,x_8}` share `{x_7,x_8}`).
  - `1006.3030v1` (Chandrasekaran–Goyal–Haeupler 2010, *Satisfiability thresholds for k-CNF formula with bounded variable intersections*, read pp. 1–3): asymptotic clause-degree threshold $\tilde{\Theta}(2^k)$, does not determine $f_{\mathrm{LIN}}(3)$.
  - `("linear" AND "3-SAT" AND ("4" OR "four" OR "E4")) OR ("Monotone 3-Sat" AND "linear")`: 17 hits; none solves $f_{\mathrm{LIN}}(3)$.
  - `au:Kullmann AND all:linear AND all:CNF` (3 hits), `au:Szeider AND all:linear AND all:CNF` (2 hits): unrelated.
- **OpenAlex / Crossref / Semantic Scholar / OCv2:**
  - `OA W2962941898` (*STACS 2010.2490*): `cbc=7` (filter query hit `Rate limit exceeded` — residual for G2!).
  - `CR 10.4230/LIPIcs.STACS.2010.2490`: returned empty/non-JSON (residual for G2).
  - `OCv2 doi:10.4230/LIPIcs.STACS.2010.2490`: `0` citers.
  - `S2 ARXIV:0905.1587` & `ARXIV:0708.2336`: `429` (residual for G2).
  - `S2 ARXIV:0807.1282`: `1` citer (`1006.3030`, inspected above).
  - `S2 ARXIV:1908.04198`: `13` citers (all titles inspected — notable: `1912.08032` inspected above, journal version `On simplified NP-complete variants of Monotone 3-Sat` 2021 — residual for G2 to check VoR in case linearity was added).
- **GitHub / Zenodo / Web:**
  - GitHub `"linear 3-CNF"`: `0` repos.
  - Zenodo `"linear 3-CNF" OR "f_LIN"`: `10` hits, all unrelated noise.
  - `search_web`: 7 queries covering `f_LIN(3)`, `f_lin(3)`, `linear 3-CNF degree 4`, `Porschen Speckenmeyer Zhao 2009`, `linear (3,4)-SAT`, `Monotone 3-Sat-4 linear`, `linear 3-uniform hypergraph not 2-colorable max degree 4` — `0` hits claiming $f_{\mathrm{LIN}}(3)$ (note: `"Linear 3-SAT (LSAT)"` in motion-planning papers uses a *different* definition where every clause intersects at most 1 other clause, unrelated).
- **Gate 1 Residuals (for Gate 2):** `OA W2962941898` 7 citers (`429`), `S2 0905.1587` / `0708.2336` (`429`), `Porschen–Speckenmeyer–Zhao` *DAM* 2009 VoR (paywalled), `Darmann–Döcker` *2021* journal VoR of `1908.04198`, `Hexagon` HTML API check.
