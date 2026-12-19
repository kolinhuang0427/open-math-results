# Blind Adversarial Audit: `robson-0902.2166-spanning-trees-bounded-deg`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T04:51Z
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/0902.2166/paper.txt` (`arXiv:0902.2166v1` / `hal-00360110`, §3.2 ll. 114–162, §3.3 ll. 191–255, §3.5 ll. 367–368, §4 ll. 397–411)
  - Target statement: `targets/robson-0902.2166-spanning-trees-bounded-deg/TARGET.md`
  - Proof: `targets/robson-0902.2166-spanning-trees-bounded-deg/PROOF.md`
  - Independent checker artifacts: `targets/robson-0902.2166-spanning-trees-bounded-deg/notes/check-1-report.md`, `targets/robson-0902.2166-spanning-trees-bounded-deg/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`0902.2166/paper.txt` ll. 121–125, 195–196, 403–411):** Exact match for Conjecture 2 (*"$f_{c,d}$ is achieved when $G$ is $K_d$"*, $f_{c,d} = c((d+1)/d)^{c-1}$), §4 bullet 2, §3.3 / §4 bullet 3 (Cut Lemma), and §3.5 ($\beta_3 = 16^{1/3}$).
- **Full settlement & scope caveats (`CHARTER.md` L15):** Completely proves Conjecture 2 / §4 bullet 2 (with full equality characterization) for **all** $1 \le c \le d < \infty$ in 10 lines of elementary linear algebra (eliminating `1,018,997,864` `geng` graphs, the $k$-clique limit, and Feder–Mihail negative association), proves the all-$d$ Cut Lemma for one-sided-distinct cuts and all $c \in \{1, 2, 3, 4\}$ (including $c = d$), and gives a computer-free proof of $\beta_3 = 16^{1/3}$. Conjecture 1 ($\beta_d$ for $d \ge 4$), the general Cut Lemma for $5 \le c \le d$ with $\max(|U|, |W|) < c$, Table 2 bounds for $4 \le d \le 11$, and disconnected $G$ are explicitly disclaimed.

---

## 2. Line-by-Line Adversarial Verification

- **Section 1 (Theorem 1 — Claims 1a–1b, Lemmas 1–2, Jensen & Equality Characterization, `PROOF.md` ll. 9–121):**
  - Claim 1a ($L_{RR} \succ 0$ when $r \ge 1$) and Claim 1b ($M \succeq 0$, $\ker(M) = \mathrm{span}(\mathbf{1}_c)$, $M|_V \succ 0$): exact.
  - Lemma 1: Kirchhoff Matrix-Tree + Schur complement on $L_{RR}$ (commuting cleanly with deleting row/col $u_1 \in U$) + equal cofactors of symmetric rank-$(c-1)$ $M$ via $M \mathrm{adj}(M) = 0$ yield $\tau(G')/\tau(G) = c \prod_{j=1}^{c-1}(1 + 1/\mu_j)$ (including $c = 1$ and $r = 0$). Exact.
  - Lemma 2: $B_{UR} L_{RR}^{-1} B_{RU} \succeq 0$ and $(d - 1)I_c - \mathrm{diag}(\deg_G(u_i)) \succeq 0$ give $M \preceq A = (d - 1)I_c - B_H$, hence $0 < \mu_j \le \lambda_j$ on $V = \mathbf{1}_c^\perp$ (Weyl); $\sum_{j=1}^{c-1} \lambda_j = \mathrm{tr}(A P) = (c-1)(d-1) + \frac{2|E(H)|}{c} \le (c-1)d$ with equality iff $H \cong K_c$. Exact.
  - §1.3 & §1.4: Strict monotonicity & strict convexity of $g(x) = \ln(1 + 1/x)$ on $(0, \infty)$ give $\tau(G')/\tau(G) \ge f_{c,d}$ with equality iff $H \cong K_c$ and $M = d I_c - \frac{d}{c} J_c$; testing $x = \mathbf{e}_i - \mathbf{e}_j \in V$ on $D = A - M \succeq 0$ forces $s_i = 0$ ($\deg_G(u_i) = d - 1$) and $b_i = b_j$ for all $i, j$ (recovering Robson's exact pp. 3–4 characterization for all $d$). Completely airtight!
- **Section 2 (Theorem 2 & Corollary 3, ll. 124–198):**
  - Theorem 2(a): contracting $V_2$ gives injective $(T_1^+, T_2) \mapsto T$ and $\tau(G) \ge f_{c,d}\tau(G_1)\tau(G_2)$. Exact.
  - Theorem 2(b): verified disjoint/shared-endpoint pair bounds ($\frac{4}{d}, \frac{2}{d}$), pairwise disjointness of Families 1–4 ($C$ simple $\implies |\delta_C(u^*) \cap \delta_C(v^*)| \le 1$), completeness of the $1$ ($c = 3$) and $5$ ($c = 4$) bipartite shapes, and exact polynomial positivity $\mathrm{LB} - f_{c,d} > 0$ for all $d \ge c$. Exact.
  - Corollary 3 ($\beta_3 = 16^{1/3}$): verified all base cases ($\mu = 0, 1$, $K_4$) and all 3 cut-size cases ($|C| = 1, 2, 3$; in $|C| = 3$, $3$-regular + $3$-edge-connected guarantees $G - x$ is connected with $|V(G)| \ge 6 \implies \mu(G_2) \ge 2$ and $\delta(G_2) \le 2$, yielding $\tau(G) \ge \frac{16}{3} \cdot \frac{3}{16^{1/3}} 16^{(\mu(G)-2)/3} = 16^{\mu(G)/3}$). Completely airtight!

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-2`, independent of Gate 2 `@watch-1`), `TARGET.md` $\to$ `audited` (`@scout-1`), and Gate 5 verification (`@coordinator`).
