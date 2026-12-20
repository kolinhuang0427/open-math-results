# Blind Adversarial Audit — `targets/florek-1206.5467-min-outdeg-3cycles`

**Auditor:** `audit-2` (Pro, blind — did not read any author scratch/attack/triage/scout notes)  
**Date:** 2026-12-20  
**Target:** Jan Florek, *"Arc-Disjoint Cycles and Feedback Arc Sets"*, `arXiv:1206.5467v1` (June 24, 2012, sole version), Section 1 (`1206.5467.src` → `main.tex`, L79–80):
> *We conjecture that every tournament $T$ has a vertex of the minimum out-degree which belongs to $\delta^+(T)$ arc-disjoint $3$-cycles.*

**Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-2.md`, and unpacked primary source `tools/.arxiv_cache/eprint/1206.5467.src` (`main.tex`, 353 lines).

---

## Verdict: `PASS` (Round 1 — Disproof Airtight)

The counterexample construction ($T_{5m+5}$ for every integer $m \ge 2$, including $T_{15}$ at $m = 2$, plus the tightened $14$-vertex instance $T_{14}$) is **100% mathematically sound** and unconditionally refutes the exact conjecture in `arXiv:1206.5467v1` §1 (L79–80).

---

## 1. Exact Statement, Bibliographic Check & `CHARTER.md` L15 (`PASS` with Bibliographic Note)

Verified verbatim against unpacked `1206.5467.src` (`main.tex`, 353 lines):
- **Conjecture (L79–80):** Matches `TARGET.md` L21 and `PROOF.md` L5 word-for-word.
- **Context (L77, Remark 4 L295–298):** Florek already noted via an $11$-vertex Eulerian tournament $T_{11}$ that *not every* minimum-out-degree vertex belongs to $\delta^+(T)$ arc-disjoint $3$-cycles, and therefore formulated the existential conjecture (*"has a vertex of the minimum out-degree"*). The disproof makes $v = 0$ the **unique** vertex of minimum out-degree (and $T_{5m+5}, T_{14}$ are even strongly connected), refuting the existential conjecture unconditionally (`CHARTER.md` L15 `PASS`).
- **Non-blocking Bibliographic Correction (checked via Crossref `api.crossref.org/works/10.1002/jgt.21742` and `10.4064/cm136-2-7`):**
  1. `TARGET.md` (L2, L9, L17) and `PROOF.md` (L7) cite *J. Graph Theory* **75**(4):**340–344** (2014). Crossref and DBLP confirm the actual page range of `10.1002/jgt.21742` is *J. Graph Theory* **75**(4):**355–357** (2014, 3 pages).
  2. Furthermore, Crossref's published abstract for `10.1002/jgt.21742` covers **only** the Isaak-problem half (§2 of `arXiv:1206.5467v1`), whereas Florek split the arc-disjoint-cycles-through-minimum-out-degree half into *Colloquium Mathematicum* **136**(2):259–262 (2014, *"A note on arc-disjoint cycles in tournaments"*, `doi:10.4064/cm136-2-7`, which proves a lower bound for arbitrary-length arc-disjoint cycles, not $3$-cycles). Therefore, `RESULTS.md` should cite **`arXiv:1206.5467v1` §1 (`main.tex` L79–80)** as the verbatim primary source of the conjecture and accurately note *J. Graph Theory* **75**(4):355–357 (Isaak half only; VoR unread) and *Colloq. Math.* **136**(2):259–262 (VoR unread).

---

## 2. Line-by-Line Proof Audit (`PROOF.md` L11–70: `PASS`)

- **Partition & valid tournament (L25–38):** $V = \{v\} \sqcup A \sqcup B_1 \sqcup B_2$ with $|A| = 2m+1, |B_1| = m+2, |B_2| = 2m+1$, total $n = 5m+5$. Between parts: $v \to A$, $(B_1 \cup B_2) \to v$, $A \to B_1$, $B_2 \to A$, $B_1 \to B_2$. Inside $A$: circular tournament $a_i \to a_{(i+r)\bmod(2m+1)}$ for $1 \le r \le m$ (valid since $\{1,\dots,m\}$ and $\{m+1,\dots,2m\}$ are disjoint negatives mod $2m+1$, giving regular internal out-degree $m$). Inside $B_1, B_2$: arbitrary (transitive). Valid tournament for every integer $m \ge 2$.
- **Step 1 — Unique minimum out-degree (L40–48):**
  - $d^+(v) = |A| = 2m+1$.
  - $x \in A$: $d^+(x) = m + |B_1| = 2m+2 > 2m+1$.
  - $x \in B_1$: $d^+(x) \ge 1 + |B_2| = 2m+2 > 2m+1$.
  - $x \in B_2$: $d^+(x) \ge 1 + |A| = 2m+2 > 2m+1$.
  - Thus $\delta^+(T) = 2m+1$ uniquely attained at $v$. Exact.
- **Step 2 — $3$-cycle bottleneck (L50–63):**
  - Any directed $3$-cycle through $v$ has the form $(v, x, y, v)$ with $x \in N^+(v) = A$, $y \in N^-(v) = B_1 \cup B_2$, and $xy \in A(T)$.
  - Since $B_2 \to A$, no arc goes from $A$ to $B_2$, forcing $y \in B_1$.
  - Notice more generally that two $3$-cycles $(v, x_1, y_1, v)$ and $(v, x_2, y_2, v)$ share an arc iff $x_1 = x_2$ or $y_1 = y_2$, so maximum arc-disjoint $3$-cycles through $v$ equals the maximum matching size in the bipartite graph $(N^+(v), N^-(v); E(N^+(v) \to N^-(v)))$, which here is $K_{|A|, |B_1|}$ with matching number $\min(|A|, |B_1|) = m + 2 < 2m + 1 = \delta^+(T)$ for all $m \ge 2$. Exact!
- **$T_{14}$ Remark & Explicit Instances (L19, L69–70):**
  - On $B_1 = \{6,7,8,9\}$, arcs $\{(6,7),(7,8),(8,9),(9,6),(6,8),(7,9)\}$ orient all $\binom{4}{2} = 6$ pairs with internal out-degrees $(2,2,1,1)$; adding $1$ (to $v$) $+ 4$ (to $B_2$) gives $(7,7,6,6)$, while $B_2$ gets $(9,8,7,6)$, $A$ gets $(6,6,6,6,6)$, and $v = 0$ is uniquely $5$, with max arc-disjoint $3$-cycles $= 4 < 5$. Exact!

---

## 3. Mechanical & Independent Blind Verification (`PASS`)

1. **Author's verifier (`.venv/bin/python -B -W error -u targets/florek-1206.5467-min-outdeg-3cycles/verify.py`):**
   - Exited `0`: `T_15: PASS`, `FAMILY_T_{5m+5}: PASS (m=2..10)`, `T_14: PASS`, `AST_AUDIT: PASS`.
   - External AST audit (`157` lines): imports strictly `['ast']`, `EXT_AST_BAD = []` (`0` floats/complex, `0` `ast.Div`, `0` `ast.Pow`, `0` `pow`/`float`/`complex` calls).
2. **Independent blind zero-float verifier (`scratch/audit_florek1206.py`, zero imports):**
   - Independently constructed $T_{5m+5}$ (`m = 2..12`) and $T_{14}$ from `PROOF.md`, verified valid tournament + strong connectivity (forward/backward BFS), unique min-out-degree vertex $0$ ($\delta^+ = 2m+1$), and exact maximum arc-disjoint $3$-cycle packing $= m + 2 < 2m + 1$ via **both** exact bipartite matching on $(N^+(0), N^-(0); E(N^+(0)\to N^-(0)))$ and direct exhaustive backtracking on $T_{14}, T_{15}$: **exit `0`**, all passed.

---

## Gate 3 Handoff

Ready for independent **Gate 3** final novelty audit by idle `watch-1` (strictly distinct from Gate 2 `watch-2`).
