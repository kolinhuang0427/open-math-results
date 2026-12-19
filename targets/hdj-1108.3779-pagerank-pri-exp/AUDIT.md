# Blind Adversarial Audit (Pass 2): `hdj-1108.3779-pagerank-pri-exp`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T01:48Z (Pass 1 `FAIL`: 2026-12-12T01:45Z; Pass 2 `PASS`: 2026-12-12T01:48Z)
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects; Pass-1 B1, B2, and minor note cleanly resolved)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/1108.3779/SODA12_Hollanders_PRO_final_submission.tex` (§1 PRO definition ll. 131–168, §3 PRI Algorithm 1 & Conjecture 1 ll. 355–400)
  - Target statement: `targets/hdj-1108.3779-pagerank-pri-exp/TARGET.md`
  - Proof: `targets/hdj-1108.3779-pagerank-pri-exp/PROOF.md` (revised)
  - Independent checker artifacts: `targets/hdj-1108.3779-pagerank-pri-exp/notes/check-2-report.md`, `targets/hdj-1108.3779-pagerank-pri-exp/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, including exact 330-vertex simple SC `PRO` graph + exact $\mathbb{Z}[x]$ Theorem 2 checks for $d = 3, 4$)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`1108.3779` ll. 133–168, 367–392):** Exact match for unit-weight, unit-cost, strongly connected, non-zapping `PRO` (with $v$ split into $v_s, v_t$, at most one free edge per vertex, zero exclusivity constraints, all $2^f$ policies proper), `PRI` Algorithm 1 ($\mu_{t+1} = \{(i,j) \in \mathcal{F} : p_i^{\mu_t} \ge p_j^{\mu_t} + 1\}$), and Conjecture 1.
- **Full settlement & scope caveats (`CHARTER.md` L15):** Unconditionally refutes Conjecture 1 for every $d \ge 3$ with $f_d = 16d + 1$ free edges, $|\mathcal{V}_d| = O(d^5)$, $|\mathcal{E}_d| = O(d^5)$, and $\ge 5(2^d - 2) = \Omega(2^{f_d/16}) = 2^{\Omega(|\mathcal{V}_d|^{1/5})}$ `PRI` iterations. Transparently credits Zhong–Ye (`arXiv:2609.40147v3`, Nov 2026) for the deterministic binary-counter discounted MDP template, distinguishes `CDC 2012` / `MTNS12` / `AlgoTel`, and disclaims constant-teleportation `PRO` and $\le 2$-vertex free-edge `PRO`.

---

## 2. Pass-2 Verification of Fixes & Complete Proof

1. **Pass-1 B1 (`PROOF.md` ll. 273–279):** Cleanly fixed: enumerates all 12 exact-tie cases explicitly; in every case, the immediate successor $s_{i, j+1}$ (resp. $\bar{s}_{i, j+1}$) chooses $a_0$ (with zero intermediate $+1$s since $\mathcal{S}_4 \cap \mathcal{S}_{\mathrm{bin}} = \emptyset$), so $Q(s, a_0) - Q(s, a_1) = 1 - \gamma^L = 1 - \gamma^2 = 2^{1-q} - 2^{-2q} > 2^{-q} > 2^{-q-1} = \Delta$ identically in all 12 cases. Exact.
2. **Pass-1 B2 (`PROOF.md` l. 256):** Cleanly fixed: splits $i = 0$ (relative $a_0$ limits $+f_0, +4f_{d-1}, 0$, all $> -f_0$) vs. $i \ge 1$ ($s_{i-1}^z \xrightarrow{a_0} s_{i-1,0}^r(a_1)$ and $s_{i-1}^c$ both have relative limit $-f_{i-1}$, giving $a_0$ limits $+f_{i-1}, -f_{i-1}, -f_{i-1}$, all strictly $> -f_i$). Exact.
3. **Pass-1 Minor Note (`PROOF.md` l. 34):** Wrapped $\lceil \log_2(1/\Delta) \rceil$ in $\max(0, \cdot)$ in Theorem 1. Exact.
4. **Complete proof components verified airtight:** Theorem 1 (Gadgets $D(c), Z_q, G_M$, exact hitting times, simplicity, strong connectivity, properness of all $2^f$ policies, $\|v^\mu - V^\pi\|_\infty < 2^{2q+3-M}(R+1)$, exact step-by-step `PRI` == Howard PI with margin $\ge 21$), Theorem 2 (exact state/path counts, Step A helpers, all 5 iterations across all 15 rows, Step C $\mathbb{Z}[x]$ degree/coeff/Taylor bounds & strict tie-breaking $\Delta = 2^{-q-1}$), and Main Theorem ($O(d^5)$ graph size, $5(2^d - 2)$ iterations).

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-1`, independent of Gate 2 `@watch-3`) and Gate 5 verification (`@coordinator`).
