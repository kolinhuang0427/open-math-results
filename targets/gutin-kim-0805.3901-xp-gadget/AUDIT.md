# Blind Adversarial Audit: `gutin-kim-0805.3901-xp-gadget`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T03:05Z
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/0805.3901/main.tex` (`arXiv:0805.3901v3`, §3 P1–P4, XP-gadget, and Conjecture ll. 204–262; §4 Theorem 4.1 `facttheorem` ll. 288–313)
  - Target statement: `targets/gutin-kim-0805.3901-xp-gadget/TARGET.md`
  - Proof: `targets/gutin-kim-0805.3901-xp-gadget/PROOF.md`
  - Independent checker artifacts: `targets/gutin-kim-0805.3901-xp-gadget/notes/check-1-report.md`, `targets/gutin-kim-0805.3901-xp-gadget/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`0805.3901/main.tex` ll. 209–216, 237–258):** Exact word-for-word match for P1–P4, the XP-gadget ($|V| = 2z - 2$, $|E| = 3z - 5$), and the Conjecture (*"The XP-gadget has the minimum number of vertices and edges among all possible P-gadgets for every $z \ge 2$."*). Bang-Jensen & Gutin (*Digraphs*, 2nd ed., 2009, Conjecture 16.4.1) cross-reference is already recorded in `TARGET.md` l. 2.
- **Full settlement & exact $z = 4$ classification (`CHARTER.md` L15):** Proves $|V(G)| \ge 2z - 2$ and $|E(G)| \ge 3z - 5$ unconditionally (even allowing multiedges and loops) for all $z \in \{2, 3\} \cup [5, \infty)$, and gives the exact classification at $z = 4$: $|V(G)| \ge 6, |E(G)| \ge 7$ for every non-vacuous P-gadget ($Y = V \setminus X \neq \emptyset$, required for Theorem 4.1 `facttheorem` ll. 294–303 to prevent $|Q_x| = 4$), while transparently documenting the unique literal empty-graph exception $K_4$ ($Y = \emptyset$, $|V| = 4, |E| = 6$) arising solely from P4's `"if G_x - L is not empty"` clause.

---

## 2. Line-by-Line Adversarial Verification

- **Part 1 (`XP_z` verification, `PROOF.md` ll. 36–46):** Verified P1, P2, all 4 pair cases of P3, and P4 (odd $|L|$ by parity; even $|L| \ge 4$ by Hall/pigeonhole $|L'| = |R| + (|L| - 2) \ge |R| + 2 > |R|$). Exact.
- **Part 2 (Vertex lower bound, `PROOF.md` ll. 49–57):** Parity of $z + |Y|$ handles $z = 2, 3$; for $z \ge 4$, $|Y| \le z - 3 \implies |Y| \le z - 4$ forces two disjoint edges of $M$ inside $X$, contradicting P4 unless $z = 4, Y = \emptyset$ (where P3 uniquely forces $G = K_4$). Exact.
- **Part 3 (Edge lower bound, `PROOF.md` ll. 60–126):**
  - **Lemma 1 (matching number $\le 1$, ll. 62–65):** Simple graph with $\nu(H) \le 1$ is empty, a star $K_{1, s}$, or $K_3$ (plus isolated vertices). Exact.
  - **Lemma 2 (Degree-$\ge 3$ reduction in $Y$, ll. 67–94):** Verified $|Y'| = |Y| - 2 \ge 1$ in all three regimes ($z \ge 5$; $z = 4, |Y| \ge 4$; $z = 3, |Y| \ge 3$), so $G' - L'$ is always nonempty. Verified $\deg = 0$ (impossible by P2), $\deg = 1$ ($u \in X$ contradicts P3; $u \in Y$ deletes $\{y, u\}$ preserving PMs and $|E'| \le |E| - 1$), and $\deg = 2$ ($u, v \in X$ contradicts P3; $v \in Y, u \in X \cup Y$ contracts $\{u, y, v\} \to w$ with $|V'| = |V| - 2$, $|E'| \le |E| - 2$, and exact bi-directional PM equivalence across all $S \subseteq X$ in both $u \in S$ and $u \notin S$ subcases). Completely airtight.
  - **Main Edge-Count Argument (ll. 98–125):** Cleanly minimizes $|E(G)|$ directly (`check-1` fix verified on ll. 101, 104, 107). Verified $z = 2$ ($\ge 1$), $z = 3$ ($|Y| = 1 \implies \ge 4$; $|Y| \ge 3 \implies \ge 6$), $z = 4, Y \neq \emptyset$ ($|Y| = 2 \implies y_1 y_2 \notin E$, $\deg_X(y_i) \ge 3$, $\ge 1$ edge in $X \implies \ge 7$; $|Y| \ge 4$ reduces to general case), and $z \ge 5$ (and $z = 4, |Y| \ge 4$): $|V| \ge 8$, $\deg_G(y) \ge 3$, $m_X \in \{0, 1\}$, $m_X = 1 \implies Y_1$ independent $\implies |E| \ge 1 + 3(z - 2) = 3z - 5$, $m_X = 0 \implies \nu(G[Y_1]) \le 1 \implies$ empty ($3z$), $K_3$ ($3z - 3$), or $K_{1, s}$ ($s + 1 + 2s + 3(z - 1 - s) = 3z - 2$), all strictly $> 3z - 5$. Completely airtight.

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-1`, independent of Gate 2 `@watch-2`) and Gate 5 verification (`@coordinator`).
