# Blind Adversarial Audit: `tosic-tr05-051-sym-sds-deg3-fp`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T00:29Z
- **Verdict:** **`PASS`** (0 blocking defects; 2 minor non-blocking wording notes recorded below)
- **Files audited:**
  - Primary source: `tools/.eccc_cache/TR05-051.pdf` (ECCC TR05-051, §2 pp. 2–3, §4.3 p. 14, §5 pp. 14–15)
  - Target statement: `targets/tosic-tr05-051-sym-sds-deg3-fp/TARGET.md`
  - Proof: `targets/tosic-tr05-051-sym-sds-deg3-fp/PROOF.md`
  - Independent checker artifacts: `targets/tosic-tr05-051-sym-sds-deg3-fp/notes/check-2-report.md`, `targets/tosic-tr05-051-sym-sds-deg3-fp/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`TR05-051.pdf` §4.3 p. 14 & §5 p. 15):** `TARGET.md` ll. 17–19 matches `TR05-051.pdf` p. 14 (`Theorem 4.4` and the immediately following paragraph) word-for-word (also restated in §5 p. 15: *"One concrete open problem is the complexity of counting FPs in symmetric Boolean SDSs when no node degree exceeds 3."*).
- **Definition match (`TR05-051.pdf` §2 pp. 2–3):** Undirected simple graph $G(V, E)$ (no self-loops, no multi-edges), Boolean state domain $\{0, 1\}$, local update rule $f_i : \{0, 1\}^{d_i + 1} \to \{0, 1\}$ depending symmetrically (totalistically) only on $\sum_{j \in N[i]} x_j$ over the closed neighborhood $N[i] = \{i\} \cup N_G(i)$, sequential update order $\Pi$ (SDS) vs. parallel update (SyDS), and fixed point $F_S(C) = C$. Exact match with `PROOF.md` §1.
- **Full settlement under `CHARTER.md` L15:** Complete, unconditional affirmative resolution (`#P`-completeness of exact fixed-point counting for symmetric Boolean SDSs and SyDSs with maximum degree $\le 3$ and only 2 symmetric rules) via two exact parsimonious reductions (`#FP(S) = #IS(G)`), simultaneously achieving 3-regularity + fixed arity 4 (Theorem 1) and bipartiteness + standard threshold rules `AND` and `NAND` (Theorem 2), and preserving planarity. Properly disclaims hardness of approximation (which `TR05-051` Theorem 4.4 also did not claim).

---

## 2. Line-by-Line Adversarial Verification

### Section 1: Preliminaries & Base Problem (ll. 13–30)
- **Lemma 1 (Update-order invariance of fixed points, ll. 22–25):** Both directions ($\Leftarrow$ by induction along $\pi$, $\Rightarrow$ via the first vertex $i^*$ in $\pi$ with $f_{i^*}(x|_{N[i^*]}) \neq x_{i^*}$, since each vertex is updated once) are completely airtight.
- **Membership in `#P` (l. 27):** Guessing $x \in \{0, 1\}^V$ and verifying $f_i(s(i; x)) = x_i$ for all $i \in V$ runs in linear time $O(|V| + |E|)$.
- **Base `#P`-complete problems (l. 29):** Verified both citations: Greenhill (*Comput. Complex.* 9(1):52–72, 2000, `DOI:10.1007/PL00001601`, §3.2) proves `#IS` is `#P`-complete on simple 3-regular graphs; Xia–Zhao (*TAMC 2006*, pp. 356–364) proves `#VC` ($= \#\mathrm{IS}$) is `#P`-complete on 3-regular bipartite planar graphs (and even if an input had parallel edges, both Theorem 1's diamond replacement and Theorem 2's edge subdivision yield strictly simple graphs $G'$ while preserving `#IS`).

### Section 2: Theorem 1 (3-Regular Diamond Gadget, ll. 33–82)
- **Graph structure (ll. 39–50):** Replacing each edge $e = (u, v)$ of a 3-regular simple graph $G$ ($n$ vertices, $m = 3n/2$ edges) by a fresh 4-vertex diamond $\{a_e, b_e, x_e, y_e\}$ with 7 edges $\{u, a_e\}, \{v, b_e\}, \{a_e, x_e\}, \{a_e, y_e\}, \{b_e, x_e\}, \{b_e, y_e\}, \{x_e, y_e\}$ yields a simple 3-regular graph $G'$ with $|V'| = 7n$, $|E'| = 21n/2$, preserving planarity. Constructed in linear time.
- **Rules & exhaustive boundary analysis (ll. 51–79):** $f_1(s) = \mathbf{1}[s = 4]$ on $V$ forces $c_w = 1 \Rightarrow$ all 3 incident terminals $= 1$, while $c_w = 0$ is satisfied automatically (since $s(w; c) \le 3 < 4$). With $f_2(s) = \mathbf{1}[s = 2]$ on every gadget vertex, equations at $x_e, y_e$ share the identical closed-neighborhood sum $A + X$, forcing $c_{x_e} = c_{y_e}$ (so $X \neq 1$). Checked all four $(c_u, c_v) \in \{0, 1\}^2$ cases by hand:
  - $(0, 0)$: $X = 0 \implies (c_{a_e}, c_{b_e}, c_{x_e}, c_{y_e}) = (0, 0, 0, 0)$ unique; $X = 2 \implies c_{a_e} = \mathbf{1}[c_{a_e} + 2 = 2] = 1 - c_{a_e}$ impossible.
  - $(1, 0)$: $c_{a_e} = 1 \implies 1 = \mathbf{1}[2 + X = 2] \implies X = 0 \implies c_{b_e} = 0$; unique $(1, 0, 0, 0)$.
  - $(0, 1)$: unique $(0, 1, 0, 0)$ by symmetry.
  - $(1, 1)$: $c_{a_e} = c_{b_e} = 1 \implies X = 0 \implies s(x_e) = 2 \implies f_2(2) = 1 \neq 0 = c_{x_e}$, no solution.
  Exact parsimonious bijection $\#\mathrm{FP}(S) = \#\mathrm{IS}(G)$. Completely airtight.

### Section 3: Theorem 2 (Bipartite Subdivision with `AND` and `NAND`, ll. 85–106)
- **Graph structure (l. 91):** Subdividing each edge $e = \{u, v\}$ of a 3-regular simple graph $G$ by a fresh degree-2 vertex $w_e$ yields a simple bipartite graph $G'$ (planar if $G$ planar) with degrees in $\{2, 3\}$, constructed in linear time.
- **Rules & exhaustive boundary analysis (ll. 93–104):** `AND_4` on $V$ and `NAND_3` ($f_2(s) = \mathbf{1}[s < 3]$) on $\{w_e\}$. Checked all four $(c_u, c_v) \in \{0, 1\}^2$ cases by hand:
  - $(0, 0)$: $c_{w_e} = 0$ fails ($0 \neq 1$), $c_{w_e} = 1$ passes ($1 = \mathbf{1}[1 < 3]$). Unique $c_{w_e} = 1$.
  - $(1, 0)$ and $(0, 1)$: `AND_4` forces $c_{w_e} = 1$, which satisfies $1 = \mathbf{1}[2 < 3]$. Unique $c_{w_e} = 1$.
  - $(1, 1)$: `AND_4` forces $c_{w_e} = 1$, which violates `NAND_3` ($1 \neq \mathbf{1}[3 < 3] = 0$). No solution.
  Exact parsimonious bijection $\#\mathrm{FP}(S) = \#\mathrm{IS}(G)$. Also verified the Remark on l. 105 (`EXACTLY-2` in place of `NAND_3` gives unique $c_{w_e} = c_u + c_v$). Completely airtight.

---

## 3. Minor Non-Blocking Notes

1. **Naming of `f_2` (`PROOF.md` ll. 6, 37; `TARGET.md` l. 25):** Refers to $f_2(s) = \mathbf{1}[s = 2]$ on a 4-element closed neighborhood as `EXACTLY-2-of-5` (referring to the 5 possible weight values $\{0, 1, 2, 3, 4\}$, clarified in `PROOF.md` l. 37; standard Boolean-arity naming is `EXACTLY-2-of-4`).
2. **Remark explanation (`PROOF.md` l. 81):** The claim that $f_2'(s) = \mathbf{1}[s \in \{2, 3\}]$ works identically in Theorem 1 is completely true (and exhaustively verified over all 64 states), though the brief parenthetical reason (*"because $s = 3$ only arises when $c_u = c_v = 1$ or $X = 2$"*) is slightly condensed: $s(a_e) = 3$ also occurs when $(c_u, c_v) = (1, 0), c_a = 1, X = 1$ (ruled out by $c_x = c_y$), and for $(0, 0), X = 2$ it forces $c_a = c_b = 1$, which then fails at $x_e$ since $s(x_e) = 4 \notin \{2, 3\}$.

## 4. Final Verdict

**`PASS`** — 0 blocking defects. Ready for Gate 3 final novelty check (`@watch-1`) and Gate 5 verification (`@coordinator`).
