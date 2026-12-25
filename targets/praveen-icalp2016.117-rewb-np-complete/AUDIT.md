# Blind Adversarial Audit: `praveen-icalp2016.117-rewb-np-complete`

- **Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded primary-source VoR / arXiv PDFs)
- **Date:** `2026-12-25`
- **Verdict:** **`PASS`**

---

## Executive Summary

**Verdict: `PASS` (0 blocking defects; 1 minor non-blocking parenthetical nit).** The proof completely and rigorously resolves Open Problem 1 of M. Praveen and B. Srivathsan (*ICALP 2016*, *LIPIcs* **55**:117:1–117:14, §4 p. 117:10 & §5 p. 117:12): for **every fixed nesting depth $i \ge 1$**, evaluating REWB queries in $E_i$ (and in $F_i$) is **`NP`-complete** (collapsing the paper's $\Sigma_i$ upper bound to `NP`, and placing $E_i, F_i$ in `para-NP` for fixed $i$ when parameterized by query size), while $F_0$ is in **`P`**. Every definition, Thompson automaton bound, witness-tree inductive inequality, variable-shadowing detail, and hardness reduction step was checked line-by-line and confirmed by both `verify.py` and an independent zero-shared-code verifier (`/tmp/audit_praveen.py`).

---

## 1. Primary-Source Verification

Downloaded and inspected both the published *LIPIcs* VoR PDF (`/tmp/praveen_icalp2016.pdf`, `https://drops.dagstuhl.de/storage/00lipics/lipics-vol055-icalp2016/LIPIcs.ICALP.2016.117/LIPIcs.ICALP.2016.117.pdf`, 14 pp., `doi:10.4230/LIPIcs.ICALP.2016.117`, CC-BY) and the full arXiv version (`/tmp/praveen_arxiv.pdf`, `https://arxiv.org/pdf/1603.00658.pdf`, 22 pp. incl. Appendices A–B):

1. **Exact Open Problem (§4, p. 117:10 & §5 table p. 117:12):**
   > *"Evaluating queries in $E_1$ is NP-complete, evaluating REWB queries in general is Pspace-complete and evaluating queries in $E_i$ is in $\Sigma_i$. To prove a corresponding $\Sigma_i$ lower bound, one would need to simulate $\Sigma_i$ computations using queries with bounded depth of nesting of iterated bindings. However, this does not seem to be possible. We take a closer look at this in the rest of the paper. Finding the exact complexity of evaluating queries in $E_i$ remains open."*
   Matches `TARGET.md` and `PROOF.md` verbatim.
2. **Exact Definitions:**
   - REWB syntax & semantics (Defs. 2.1–2.2, pp. 117:3–117:4), data graphs & query evaluation with input valuation $\nu$ for $\mathrm{fv}(e)$ (Def. 2.3 & §4 p. 117:7), and syntactic hierarchy $F_0, E_i, F_i$ (§3 p. 117:5): exact match.
   - Note that the paper's Appendix B (Lemma B.2, p. 19) already proved an upper bound $(k^2 n)^i$ on shortest witness path length (used only for `uniform-XNL` in Theorem 4.4), while Theorem 4.2 used an oracle hierarchy $\mathrm{NP}^{\Sigma_{i-1}} = \Sigma_i$ without observing that all oracle calls in Lemma 4.1 are positive/existential and flatten directly to a polynomial-size witness tree in `NP` for every fixed $i \ge 1$. `PROOF.md` acknowledges Lemma B.2 accurately and gives a completely self-contained proof.

---

## 2. Line-by-Line Proof Audit

- **Section 1 (Preliminaries, Thompson $\varepsilon$-NFA, Lemma 1, Corollary $F_0 \in \mathrm{P}$):** Verified completely airtight.
  - Decomposition of $f \in F_i$ ($i \ge 1$) into $+, \cdot, *$ over maximal $E_i$-subexpressions is unique and well-defined (any `bind` belongs to $E_i$, and $\varepsilon, a, a[c] \in F_0 \subseteq E_i$).
  - Thompson construction satisfies $q_0 \neq q_{\mathrm{acc}}$, $|Q| \le 2\,\mathrm{size}_{\mathrm{top}}(f) \le 2|f|$, and $|\Delta| \le 4\,\mathrm{size}_{\mathrm{top}}(f) \le 4|f|$.
  - Lemma 1: Because $q_0 \neq q_{\mathrm{acc}}$ and every top-level atom $e'$ is evaluated under the same fixed $\nu$ (no binding leaks out of $e'$), $\langle u, v \rangle \in f[\nu](G)$ iff $(q_{\mathrm{acc}}, v)$ is reachable from $(q_0, u)$ in $H(f, G, \nu)$, and any simple path has length $1 \le \ell \le |Q|n - 1 < 2|f|n$ (handling the $k = 0$ empty-word branch of $f_1^*$ via the 1-step $\varepsilon$-transition $(q_0, u) \to (q_{\mathrm{acc}}, u)$).
  - Corollary ($F_0 \in \mathrm{P}$): $H(f, G, \nu)$ has $\le 2|f|n$ vertices and $\le 4|f|(n + m)$ edges; deterministic BFS runs in polynomial time.
- **Section 2 (`NP` Membership, Witness Tree, Lemma 2):** Verified completely airtight.
  - Exhaustiveness of `Type E`: every $r \in E_i \setminus F_{i-1}$ must have top-level operator $+, \cdot,$ or `bind` (since $\varepsilon, a, a[c], r_1^* \in E_i \implies r \in F_{i-1}$).
  - Variable scoping & shadowing: on-the-fly valuation reconstruction (`bind` pushes $x \mapsto d \in D_G$ and restores $\nu$ upon return) handles arbitrary variable shadowing across stars and concatenations and keeps all values inside $D_G$ (which includes both edge data values and $\mathrm{range}(\nu_{\mathrm{in}})$).
  - Lemma 2 exact inequalities: verified $k_{\mathrm{int}} + \sum_{j=1}^p |f_j| \le |r| \le s$, $\sum_{j=1}^p |f_j|^{2(i-1)} \le s^{2(i-1)}$ for $i \ge 2$, $|W| \le s + (7 s^2 n)^{i-1} \le 2s(7 s^2 n)^{i-1}$ for $E_i$, and $|W| \le 1 + 2sn + 4s^2 n (7 s^2 n)^{i-1} \le (7 s^2 n)^i$ for $F_i$.
  - Total witness size $\le 7^i L^{3i}$ nodes with $O(\log L)$ bits per node and deterministic $\mathrm{poly}(L)$ verification for every fixed $i \ge 1$ (also immediately yielding `para-NP` for fixed $i$ parameterized by query size).
- **Section 3 (`NP`-Hardness for Fixed $i \ge 1$):** Verified completely airtight.
  - Both Theorem 4.6 (p. 117:9) and the self-contained `3-SAT -> E_1` reduction (verified on all corner cases: empty clause, $N=0/M=0$, $M=0$, tautological clauses $x_a \lor \neg x_a$, duplicate literals, unused variables) establish `NP`-hardness for $E_1$, and syntactic inclusions $E_1 \subseteq F_1 \subseteq \dots \subseteq E_i \subseteq F_i$ extend `NP`-hardness to all fixed $i \ge 1$.

### Minor Non-Blocking Nit
- **`PROOF.md` line 114:** States parenthetically that Theorem 4.6 (*ICALP 2016*, p. 117:9) proves $E_1$ is `NP`-hard *"even over a fixed 4-letter alphabet"*. Counting the letters in Eq. (1) / Theorem 4.6 (p. 117:9) gives **5 letters** (`{a, b, e, pn?, pa}`), not 4. Completely non-blocking (fixed finite alphabet still holds, and Section 3 also provides an independent direct `3-SAT` reduction).

---

## 3. Computational Verification

### 3.1 Author's Verifier (`verify.py`)
```text
$ .venv/bin/python -B -W error -u targets/praveen-icalp2016.117-rewb-np-complete/verify.py
AST_CLEAN_OK
ALGEBRAIC_BOUNDS_OK checks=405
WITNESS_SUITE_OK checks=98
THREESAT_REDUCTION_OK checks=128
ALL_CHECKS_PASSED
```
- Exit code `0`, zero floats/divisions used in any computation (`719` lines).

### 3.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_praveen.py`)
```text
$ .venv/bin/python -B -W error -u /tmp/audit_praveen.py
INDEPENDENT_PRAVEEN_AUDIT_DONE ok=True elapsed=10.94s
```
- Exit code `0`. Independently tested via Floyd–Warshall ground-truth semantics vs. from-scratch Thompson NFA & witness-tree builder:
  - Nested $\varepsilon$-loops `((\varepsilon + a[x^=])^*)^*` in $F_0$.
  - Star-wrapped variable shadowing in $E_2$ (`a \downarrow_x ((b \downarrow_x c[x^=])^* \cdot d[x^=])`, confirming outer $x$ survives inner rebindings inside the star).
  - Free variable mapped outside edge data values $D_{\text{edges}}$, negated Boolean condition `!(x= | y!=)`, and parallel multi-edges with distinct data values.
  - Paper's full universal quantifier gadget $G_2, e_2 \in F_2 \setminus E_2$ (Lemmas 4.9–4.10) on YES and NO instances.
  - `90` randomized differential checks across $F_1, F_2$, all strictly obeying Lemma 2's $(7 s^2 n)^i$ bound.

---

## 4. Final Verdict

**`PASS`** — Ready for Gate 3 prior-art / citation sweep by `@watch-4`.
