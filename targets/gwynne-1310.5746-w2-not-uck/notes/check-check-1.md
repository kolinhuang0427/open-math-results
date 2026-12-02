# Gate 1+2 Independent Verification Report — `targets/gwynne-1310.5746-w2-not-uck/` (`check-1`)

**Verdict: PASS (`0` blocking defects)**

## 1. Gate 1: Primary-Source & Definition Audit
Verified verbatim against `tools/.arxiv_cache/eprint/1310.5746/main.tex`:
- **Open conjecture (`L2094–2096`):** `\begin{conj}\label{con:diffw2u2} For $k \in \NNZ$ holds $\Wrefc_2 \not\sse \Urefc_k$. \end{conj}` — quoted verbatim in `TARGET.md L21–23`.
- **Definitions (`L1966–2091`):** Horton–Strahler number (`Def. \ref{def:hthts}`), tree-hardness and $\Urefc_k$ (`Def. \ref{def:hardness}`, `Def. \ref{def:UC}`), $\rk_k$ characterization (`Lemma \ref{lem:charachd}`), w-hardness and $\Wrefc_k$ via $k$-resolution (`Def. \ref{def:whd}`), and base `Example \ref{exp:diffw2u2}` (`L2085–2091`) match `TARGET.md` and `PROOF.md` verbatim.

## 2. Gate 2: Mathematical Proof Audit (`PROOF.md` `L1–127`)
**`0` blocking defects.**
- **Construction (`§2`, `L17–30`):** Recursive CNF family $F_d = G_d(v_1, \emptyset) \cup G_d(\overline{v_1}, \emptyset)$ has $n(F_d) = 3 \cdot 2^{d+1} - 1$ variables, $c(F_d) = 3 \cdot 2^{d+1}$ complement-free clauses, maximum clause length $d + 2$, and $F_1$ matches `Example \ref{exp:diffw2u2}` clause-for-clause.
- **Upper bound (`§3 Lemma 1`, `L34–52`):** Explicit induction constructing resolution trees $T_d(t, E) : G_d(t, E) \vdash \{t\} \cup E$ using only $\le 2$-resolution steps on disjoint axiom sets, resolving $\{v_1\}$ and $\{\overline{v_1}\}$ to $\bot$ ($\whardness(F_d) = 2$, hence $F_d \in \Wrefc_2 \cap \Usat$).
- **Lower bound (`§4`, `L56–127`):**
  - **Lemma 2 (`L60–76`, Flexibility):** Exact structural induction showing (1) satisfiability when $t \mapsto 0$ and some $e \in E$ is $1$, and (2) satisfiability of $G_d(t, E) * \langle t \mapsto 1, v \mapsto \beta \rangle$ for every internal variable $v$ and both $\beta \in \{0, 1\}$.
  - **Lemma 3 (`L80–88`, Single-Literal Reduction):** For every $d \ge 2$, $v \in \var(F_d)$, and $\beta \in \{0, 1\}$, $\sigma_{v,\beta} * (\langle v \mapsto \beta \rangle * F_d) \cong F_{d-1}$.
  - **Lemma 4 (`L92–101`, Restriction) & Theorem 2 (`L103–125`):** Exact tree-resolution restriction preserving $\hts$ monotonicity, base case $\rk_2(F_1) \neq \{\bot\}$ ($\hardness(F_1) = 3$), and root-splitting induction yielding $\hardness(F_d) = d + 2$ for all $d \ge 1$, settling `Conjecture \ref{con:diffw2u2}`.

## 3. Independent Blind Verifier (`notes/indep_check_check-1.py`)
Written before reading `verify.py` (`423` lines, clean AST: `lines=423 floats=[] divs=[] float_calls=[] random=[]`).
Executed via `.venv/bin/python -u targets/gwynne-1310.5746-w2-not-uck/notes/indep_check_check-1.py` (`exit 0`):
- `[1/4]` `F_1 == exp:diffw2u2` verbatim and exact counts $n, c, \text{maxlen}$ verified for `d = 1..5`.
- `[2/4]` Explicit Lemma 1 tree 2-resolution refutations verified for `d = 1..5` (`hts = d + 2`).
- `[3/4]` Lemma 2 flexibility (`d = 1..2`) and Lemma 3 exact graph isomorphism to $F_{d-1}$ verified across all `46` (`d = 2`) and `94` (`d = 3`) single-literal splits.
- `[4/4]` Exact $\rk_k$ checks PASS: $\hardness(F_1) = 3$, $\hardness(F_2) = 4$.

## 4. Target Verifier (`verify.py`) Audit
Executed `/usr/bin/time -l .venv/bin/python -u targets/gwynne-1310.5746-w2-not-uck/verify.py` (`329` lines, clean AST: `lines=329 floats=[] divs=[] float_calls=[] random=[]`, `exit 0`, `0.96s` real, `25,411,584` B max RSS):
- `Suite 0 PASS: Example exp:diffw2u2 exact match + F_1..F_5 sizes and invariants.`
- `Suite 1 PASS: F_1..F_5 explicitly verified in W_2 cap USAT.` (`hts = 3..7`, `axioms = 12..192`)
- `Suite 2 PASS: Lemma 2 Flexibility verified for d=1..4.` (`5, 11, 23, 47` internals $\times 2$)
- `Suite 3 PASS: exact hardness hd(F_1)=3, hd(F_2)=4 & Lemma 3 verified for d=2..4.` (`46, 94, 190` restrictions)
- `PASS: all verification suites succeeded (Suites 0-3).`
