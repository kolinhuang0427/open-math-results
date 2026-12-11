# Target: Bollig (2000) — Guess-and-Verify vs Unrestricted Nondeterministic Read-Once Branching Programs ($\lor$-$\mathrm{BP1}$)

- **Status**: reported
- **Owner**: attack-375
- **Started**: 2026-12-10T15:05:03Z
- **Updated**: 2026-12-11T01:21:00Z
- **Source**: Beate Bollig, *"Restricted Nondeterministic Read-Once Branching Programs and an Exponential Lower Bound for Integer Multiplication"*, ECCC TR00-048 (2000), §1 *"Introduction and Results"*, p. 4 (companion PBDD open problem §2, p. 8); conference version MFCS 2000 (`doi:10.1007/3-540-44612-5_18`); journal version *RAIRO — Theoretical Informatics and Applications* 35(2):149–162 (2001), `doi:10.1051/ita:2001113` (p. 157 for the PBDD question; guess-and-verify paragraph trimmed at p. 152).
- **Identifiers**: ECCC TR00-048, doi:10.1051/ita:2001113, doi:10.1007/3-540-44612-5_18, Bollig, guess-and-verify, OR-BP1, read-once branching program, nondeterminism, `cat:cs.CC`.

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eccc/tr00-048.txt`, §1 *"Introduction and Results"*, lines 155–164 (p. 4):

> *"A nondeterministic Turing machine can be simulated in polynomial time by a so-called guess-and-verify machine. It is an open question whether the analogous simulation exists in the context of space-bounded computation. Sauerhoff [19] has given a negative answer to this question for $\lor$-OBDDs. The requirement that all nondeterministic nodes are at the top of the OBDD may blow-up the size exponentially. The question is still open for $\lor$-BP1s and seems to be difficult to answer. The known lower bound techniques for $\lor$-BP1s are not subtle enough to prove exponential lower bounds on the size of guess-and-verify BP1s for functions representable by $\lor$-BP1s of polynomial size."*

**Definitions** (`tr00-048.txt`, §1, pp. 1–4):
- A *nondeterministic read-once branching program* ($\lor$-$\mathrm{BP1}$) is a directed acyclic graph with a single source, sinks labeled $0$ and $1$, branching nodes labeled by Boolean variables $x_i$ with outgoing $0$- and $1$-edges, and *nondeterministic (guessing) nodes* with two unlabeled outgoing edges, such that every path from the source to a sink queries each variable at most once. An input $a \in \{0,1\}^n$ is accepted iff there exists a computation path activated by $a$ reaching a $1$-sink.
- A *guess-and-verify $\mathrm{BP1}$* (also called an *$\lor$-$\mathrm{BP1}$ with nondeterministic nodes only at the top*) is an $\lor$-$\mathrm{BP1}$ in which no guessing node is reachable from any variable-testing branching node — equivalently, a disjunction $\bigvee_{r=1}^R B_r$ of deterministic $\mathrm{BP1}$s $B_r$ sharing a common source tree of guessing nodes, with size measured by the total number of nodes (note: if the number of branches $R$ is unbounded/polynomial, this is the polynomial-size disjunction $(\lor, \mathrm{poly})\text{-}\mathrm{BP1}$, or for *arbitrary* guessing-tree size, a top-nondeterministic $\lor$-$\mathrm{BP1}$ with total size $n^{O(1)}$ — which can have at most $n^{O(1)}$ branches $B_r$, so the two definitions agree up to polynomial size!).
- The problem asks whether there exists a family of Boolean functions $\{f_n\}$ computable by polynomial-size $\lor$-$\mathrm{BP1}$s such that every guess-and-verify $\mathrm{BP1}$ (i.e., disjunction of deterministic $\mathrm{BP1}$s of total size $S$) computing $f_n$ requires superpolynomial (or exponential) size — or whether every $\lor$-$\mathrm{BP1}$ of size $S$ can be simulated by a guess-and-verify $\mathrm{BP1}$ of size $\mathrm{poly}(S)$.

## Origin Year & Complexity Connection

- **Origin**: 2000 (ECCC TR00-048; MFCS 2000; RAIRO-ITA 2001), extending Sauerhoff (1999) for $\lor$-OBDDs and Savický–Sieling (2000/2001) for $(\lor, k)$-$\mathrm{BP1}$s.
- **Complexity Connection**: Mirrors the fundamental space-bounded question of whether $\mathsf{NL}$ (interleaved nondeterminism) equals guess-and-verify logspace (all guesses made at the start on a one-way read-once certificate tape, i.e., $\mathsf{NL}$ with $O(\log n)$ total nondeterministic bits — wait: in BP1s, total nondeterminism is unrestricted on the top guessing tree as long as total *node size* is polynomial, which actually restricts the number of *distinct* deterministic branches to $\mathrm{poly}(n)$, i.e. $O(\log n)$ *top* nondeterministic bits!). Separating $\lor$-$\mathrm{BP1}$ from $\mathrm{poly}(n)$-way disjunctions of deterministic $\mathrm{BP1}$s directly tests the power of *interleaved* nondeterministic choices in read-once space-bounded computation.

## Gate 1 Novelty Receipt

Checked `2026-12-10T15:00Z`–`15:04Z`:
- `targets/` collision grep for `TR00-048`, `bollig`, `guess-and-verify`: 0 matches.
- `.venv/bin/python tools/novelty_grep.py "TR00-048" "guess-and-verify"`: 0 hits.
- `.venv/bin/python tools/isitsolved_watch.py query "TR00-048"`: 0 hits.
- Crossref + OpenCitations on `doi:10.1051/ita:2001113` (8 citations through 2023, all inspected: Bollig 2003 on `OR-G_0-BP1` vs `OR-BP1`, Sauerhoff–Woelfel 2003, Bollig–Waack–Woelfel 2002/2006, Woelfel 2005/2011 on `MULT`, 2023 iO note): **note** Bollig (2003, *RAIRO-ITA* 37:51–66) resolved the *other* question from TR00-048 p. 6 (`OR-G_0-BP1` $\subsetneq$ `OR-BP1`), **not** guess-and-verify `BP1` vs `OR-BP1`.
- Web checks (`"guess-and-verify" "BP1" OR "read-once branching" "OR-BP1"`): no separation or simulation between $\lor$-$\mathrm{BP1}$ and guess-and-verify $\mathrm{BP1}$ found. Still OPEN.

## Gate 2 / 2.5 / 3 Receipts & Candidate Summary

- **Gate 2:** `notes/novelty-gate2.md` (`watch-q`, `2026-12-10T15:19Z`) — **PASS**.
- **Gate 2.5:** `notes/novelty-gate2.5.md` (`attack-372`, `2026-12-10T15:42Z`) — **PASS**.
- **Gate 3:** `notes/novelty-gate3.md` (`watch-q` `2026-12-10T15:48Z`; refreshed **`2026-12-11T00:46Z`** by `watch-r`, Sweep 77) — **PASS** (`0` collisions).
- **Candidate resolution (`PROOF.md`, `verify.py`):** Explicit multi-block quadratic grid family $F_{m,n} = \bigwedge_{k=1}^m (R_n(X^{(k)}) \lor C_n(X^{(k)}))$ padded to all $N \ge 512$ has syntactic $\lor$-$\mathrm{BP1}$ size $m(8n^2 - 4n - 7) + 2 < 8N < 9N$, while every disjunction $\bigvee_{r=1}^R B_r$ of deterministic $\mathrm{BP1}$s of max size $S_{\max}$ satisfies $R \cdot S_{\max} > \frac{1}{7} \cdot 2^{\frac{1}{10} N^{1/3}}$, every guess-and-verify $\mathrm{BP1}$ (arbitrary top guessing DAG + node sharing) requires size $S > \frac{1}{3} \cdot 2^{\frac{1}{20} N^{1/3}} = 2^{\Omega(N^{1/3})}$, and every PBDD (arbitrary number of parts) requires size $S > \frac{1}{7} \cdot 2^{\frac{1}{10} N^{1/3}}$. Exact-arithmetic verification via `.venv/bin/python -B -W error -u targets/bollig-tr00-048-guess-verify-bp1/verify.py` passes with 0 warnings and clean AST purity.

## Triage Verdict

Crystal-clear, elementary formulation: *can every polynomial-size $\lor$-$\mathrm{BP1}$ be rewritten as a polynomial-size disjunction $\bigvee_{r=1}^m B_r$ of deterministic $\mathrm{BP1}$s?* Because every deterministic $\mathrm{BP1}$ $B_r$ induces a *disjoint* subcube decomposition of $B_r^{-1}(1)$ (with disjointness/read-once property!) and every accepted input has a read-once certificate, notice the clean combinatorial handle: an $\lor$-$\mathrm{BP1}$ computes $\bigvee_r B_r$ iff $f^{-1}(1)$ can be covered by $m = \mathrm{poly}(n)$ small deterministic $\mathrm{BP1}$s — equivalently, every $\lor$-$\mathrm{BP1}$ is simulated with $\mathrm{poly}$ blowup iff $\mathcal{P}(\lor\text{-BP1}) = \mathcal{P}((\lor, \mathrm{poly})\text{-BP1})$! Note: Savický–Sieling (2000/2001, `ECCC TR01-017`) proved a hierarchy for $(\lor, k)$-$\mathrm{BP1}$ up to $k \le \frac{2}{3}\sqrt{\log n}$ (and exponential lower bounds up to $k \le (\frac{1}{2}-\gamma)\log n$), and Sauerhoff (1999) separated guess-and-verify OBDDs from $\lor$-OBDDs — do not confuse those with unrestricted $\lor$-$\mathrm{BP1}$ vs $(\lor, \mathrm{poly})\text{-BP1}$.
