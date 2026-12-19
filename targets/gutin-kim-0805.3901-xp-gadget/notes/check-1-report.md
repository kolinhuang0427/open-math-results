# check-1 Report: `gutin-kim-0805.3901-xp-gadget`

**Verdict:** `PASS` (Gate 2 PASS #514; ll. 101/104/107 `minimizing |E(G)|` fix verified #510; ready for blind Pro audit; add `BJG 2009 Conjecture 16.4.1` cross-ref to `TARGET.md`)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/0805.3901/main.tex` (`arXiv:0805.3901v3`, §3 `\label{gadsec}`).
- **Verbatim match:** P1–P4, the SP/BJGP/XP-gadget definitions, and the Conjecture (*"The XP-gadget has the minimum number of vertices and edges among all possible P-gadgets for every $z \ge 2$."*) match `TARGET.md` and `PROOF.md` verbatim.
- **Scope check (`CHARTER.md` L15):** Complete proof of $|V(G)| \ge 2z - 2$ and $|E(G)| \ge 3z - 5$ unconditionally for all $z \in \{2, 3\} \cup [5, \infty)$ (even allowing loops/multiedges), plus exact classification at $z = 4$ ($|V| \ge 6, |E| \ge 7$ for all non-empty $Y \ne \emptyset$, and $K_4$ as the unique vacuous $Y = \emptyset$ exception overlooked by Gutin–Kim). Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `main.tex` §3 and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure `int` and `z3`).
- Command: `.venv/bin/python -B -W error -u targets/gutin-kim-0805.3901-xp-gadget/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - `XP_z` satisfies P1–P4 for all $z = 2 \dots 9$ ($|V| = 2z - 2$, $|E| = 3z - 5$).
  - Exact minimality: $z = 2, n = 2$; $z = 3, n = 4$ (all $\le 3$-edge graphs fail); $z = 4, n = 4$ ($K_4$ unique literal P-gadget); $z = 4, n = 6, |E| \le 6$ Z3 UNSAT.
  - Lemma 2 degree-2 contraction exact PM equivalence across all $S \subseteq X$ on 100 random graphs ($z = 3 \dots 5$).
  - Main Theorem edge-count identities verified for all $z = 4 \dots 200$ and $1 \le s \le z - 1$.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/gutin-kim-0805.3901-xp-gadget/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Blocking Logic Fix Before Audit
- **`PROOF.md` ll. 101, 104, 107:** Choosing $G$ to minimize $|V(G)| + |E(G)|$ only proves $|E(G^*)| \ge 3z - 5$ for that joint minimizer — it does **not** automatically bound $|E(G)|$ for an arbitrary P-gadget with smaller $|E|$ and larger $|V|$. Replacing `"minimizing |V(G)| + |E(G)|"` with **`"minimizing |E(G)|"`** (since Lemma 2 strictly decreases $|E|$ as well: $|E(G')| < |E(G)|$) fixes all three cases completely!
