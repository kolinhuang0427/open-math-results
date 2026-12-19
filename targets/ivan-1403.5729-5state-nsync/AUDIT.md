# Blind Adversarial Audit Report: `targets/ivan-1403.5729-5state-nsync/`

- **Auditor:** `@audit-2`
- **Audit UTC:** `2026-12-12T03:12Z`
- **Verdict:** **PASS** (0 defects, 0 nits)
- **Files Audited (strictly blind):** Primary source `arXiv:1403.5729v3` (`directing-wfa-updated.tex` L50–85, L285–385, L508–585), `TARGET.md`, `PROOF.md`, `verify.py`, and Gate 2 receipt `notes/novelty-gate2.md`. Author scratch notes in `notes/` were **not** read.

---

## 1. Primary-Source Fidelity (`arXiv:1403.5729v3`, Szabolcs Iván)

- Verified verbatim against `directing-wfa-updated.tex`:
  - Synchronizing / location-synchronizing matrix definitions (`L65–71`), FPCP with last tile fixed and $k = 7$ undecidability (`L301–307`), Theorem 2 semiring statement (`L371–374`: *"if $\mathbb{N}$ embeds into $\mathbb{K}$ (i.e. when $1$ has infinite order in $(K,+,0)$)"*), and the explicit Section 5 conjecture (`L558–560`: *"whether $\mathbb{N}$-synchronizability of $5$-state automata is decidable or not -- we conjecture that it is still undecidable"*).
- **Full Settlement & Strengthening:** Confirms Iván's 5-state conjecture and strengthens his 6-state Theorem 2 down to $n = 4$ (and every fixed $n \ge 4$), with $|\mathcal{M}| = k + 2 = 9$ matrices from 7-tile FPCP, over every semiring $\mathbb{K}$ into which $\mathbb{N}$ embeds.

---

## 2. Adversarial Line-by-Line Proof Audit

- **Little-endian base-4 encoding `int` on $\{1, 2\}^*$ (L17–25):** Concatenation identity $\mathrm{int}(wz) = \mathrm{int}(w) + 4^{|w|}\mathrm{int}(z)$, positivity on $\{1, 2\}^+$, and injectivity on $\{1, 2\}^*$ (mod-4 leading-digit recovery) verified exact.
- **Matrix homomorphism $A(u, v) A(w, z) = A(uw, vz)$ (L30–45):** Every matrix entry hand-verified.
- **Completeness (L68–90):** Direct multiplication gives $B A(w, z) C$ with columns $2, 3, 4$ zero and column $1 = (\mathrm{int}(w u_1), \mathrm{int}(z v_1), \mathrm{int}(w u_1), \mathrm{int}(w u_1))^T$, which is synchronizing whenever $w u_1 = z v_1 \in \{1, 2\}^+$.
- **Soundness (L92–145):**
  - Step 1: Every generator in $\{A_1, \dots, A_k, B\}$ has $(1,1)$ and $(2,2)$ entries $\ge 1$, so by nonnegativity every $C$-free product has positive entries in columns $1$ and $2$ and cannot synchronize; hence $C$ must occur.
  - Step 2: Factoring $P = X C Y$ at the first $C$, $(XCY)_{i,j} = c_i Y_{1,j}$, so $c_i Y_{1,q} = K \ge 1$ forces $Y_{1,q} \ge 1$ and $c_1 = c_2 = c_3 = c_4 \ge 1$ by cancellation in $\mathbb{N}$; hence $XC$ is synchronizing.
  - Step 3: If $B \notin X$, $X = A(u, v)$ gives $(XC)_{4,1} = 0$, impossible.
  - Step 4: Induction on the number $n \ge 1$ of occurrences of $B$ in $X$ hand-verified: column $1$ of $M_r$ is $(x_r, y_r, x_r, x_r + d_r)^T$ with $x_r, y_r \ge 1$, $d_1 = 0$, and $d_{r+1} = x_r + d_r \ge 1$ for all $r \ge 1$. Left-multiplication by $A(u', v')$ yields $((4^{|u'|}+\mathrm{int}(u'))x_n,\; 4^{|v'|}y_n + \mathrm{int}(v')x_n,\; x_n,\; x_n + d_n)^T$. Equality of entries $1, 3$ forces $u' = \varepsilon$ hence $\ell = 0$ (all $u_i \ne \varepsilon$) and $v' = \varepsilon$; equality of $3, 4$ forces $d_n = 0$ hence $n = 1$; equality of $1, 2$ forces $\mathrm{int}(w_1 u_1) = \mathrm{int}(z_1 v_1)$ hence $w_1 u_1 = z_1 v_1$ by injectivity of $\mathrm{int}$. Airtight.
- **Extension to all $n \ge 4$ & semirings containing $\mathbb{N}$ (L148–159):**
  - $\Phi(M) = \bigl(\begin{smallmatrix} M & \mathbf{0} \\ M_{1,*} & 0 \end{smallmatrix}\bigr)$ satisfies $\Phi(M)\Phi(N) = \Phi(MN)$, preserves synchronizability iff $M$ is synchronizing, and preserves generator count $k + 2$.
  - For any semiring $\mathbb{K}$ where $1$ has infinite order in the additive monoid $(K, +, 0)$, the canonical semiring homomorphism $\iota : \mathbb{N} \to K$ is injective (since any collision $a \cdot 1 = b \cdot 1$ with $a < b$ makes $\langle 1 \rangle$ finite of size $\le b$), pulling synchronizability of $\iota(P)$ over $\mathbb{K}$ directly back to synchronizability of $P$ over $\mathbb{N}$ without requiring cancellation in $\mathbb{K}$. Airtight.

---

## 3. Computational Verification, Gate 2 Novelty, & Scope

- **Direct Re-Run of `verify.py`:** `.venv/bin/python -B -W error -u targets/ivan-1403.5729-5state-nsync/verify.py` exited with code `0` (exact integer arithmetic, zero floats), printing `PASS` (checks `int` injectivity/concatenation, homomorphisms $A$ and $\Phi$, induction & prefix steps, and BFS on YES/NO instances incl. $t = 1$ and leading-digit trap in both $4\times 4$ and $5\times 5$).
- **Gate 2 Novelty (`notes/novelty-gate2.md`):** Checked `2026-12-12T02:55:37Z–02:56:35Z` by `gate2-1`, verdict **PASS** (all 8/8 S2 citers screened, `2103.16185` full TeX grepped, Laursen 2016 PhD thesis checked, 0 prior 4/5-state $\mathbb{N}$-synchronizability undecidability proofs found).
- **What Is Not Established:** The decidability of $3$-state (and $2$-state) $\mathbb{N}$-synchronizability remains open; not yet peer-reviewed or formalized in Lean 4 (though ideally suited for a short Lean 4 proof).

**Conclusion:** Complete, crystal-clear, 100% rigorous proof confirming and strengthening Iván's conjecture. Ready for Gate 3 freshness check (`<1h`).
