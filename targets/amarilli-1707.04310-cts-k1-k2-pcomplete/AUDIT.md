# Blind Adversarial Audit Report: `targets/amarilli-1707.04310-cts-k1-k2-pcomplete/`

- **Auditor:** `@audit-2`
- **Audit UTC:** `2026-12-12T03:17Z`
- **Verdict:** **PASS** (0 defects, 0 nits)
- **Files Audited (strictly blind):** Primary source `arXiv:1707.04310v3` (`mainres.tex` L1–125, `closureproof.tex` L50–85 & L180–198), `TARGET.md`, `PROOF.md`, `verify.py`, and Gate 2 receipt `notes/novelty-gate2.md`. Author scratch notes in `notes/` were **not** read.

---

## 1. Primary-Source Fidelity (`arXiv:1707.04310v3` / *ICALP 2018*, Amarilli–Paperman)

- Verified verbatim against `mainres.tex` and `closureproof.tex`:
  - `CTS[K]` definition (`mainres.tex` L12–35): finite $A$-DAG $G = (V, E, \ell)$ with $(u, v) \in E \implies \sigma^{-1}(u) < \sigma^{-1}(v)$, asking whether some topological sort achieves $K$.
  - `closureproof.tex` L63, L66–68, L190–191: $K_1 = (ab)^*(\varepsilon + bA^*)$, $K_2 = (ab)^*(\varepsilon + aaA^*)$, explicitly conjecturing $\mathrm{CTS}[K_1], \mathrm{CTS}[K_2] \in \mathbf{NL}$ (and confirming the parity typo at L71–72 claiming $a^{-1} K_1 b^{-1} = \overline{K_2}$, which fails on $w = b$).
  - `mainres.tex` L109–113 (`con:maincon`): Main Dichotomy Conjecture asserting $\mathrm{CTS}[K]$ (and $\mathrm{CSh}[K]$) is either in $\mathbf{NL}$ or $\mathbf{NP}$-complete for every regular language $K$.
- **Full Settlement:** Proves both $\mathrm{CTS}[K_1]$ and $\mathrm{CTS}[K_2]$ are $\mathbf{P}$-complete under $\le_L$ reductions, refuting the conjecture in `closureproof.tex` L63/L190–191 (unless $\mathbf{NL} = \mathbf{P}$) and the $\mathrm{CTS}$ half of `con:maincon` (unless $\mathbf{NL} = \mathbf{P}$ or $\mathbf{P} = \mathbf{NP}$). Explicitly discloses that the $\mathrm{CSh}$ half of `con:maincon` is unaffected (the reduction uses in-degree-$2$ vertices).

---

## 2. Adversarial Line-by-Line Proof Audit

- **Lemma 3 (Exact Logspace Equivalence $\mathrm{CTS}[K_1] \equiv_L \mathrm{CTS}[K_2]$, L19–45):**
  - All three word equivalences ($w \in K_1 \iff a \overline{w} b \in K_2$; even $|w| \implies w \in K_2 \iff a \overline{w} b \in K_1$; odd $|w| \implies w \in K_2 \iff a \overline{w} a \in K_1$) hand-verified in both directions, including $k = 0, 1$ boundary cases.
  - Framing gadget $\mathrm{frame}_{c,d}(G)$ verified in deterministic logspace ($|V| \bmod 2$ in $O(\log |V|)$ space), valid even at $V = \emptyset$ ($\varepsilon \in K_1 \cap K_2$ and $ab \in K_1 \cap K_2$).
- **Lemma 4 ($\mathbf{P}$-Membership, L48–66):**
  - Greedy algorithm for $\mathrm{CTS}[K_1]$ verified sound and complete: step 3 cannot arise when a valid suffix $\tau$ exists (first two vertices must form a profitable pair $(v', w')$); in step 2, moving a greedy profitable pair $(v, w)$ to the front preserves topological order and $K_1$-membership in both the post-win case ($\tau = \rho u \tau_1$) and pre-win case ($\tau = \rho v w' \tau_2$, both $w' = w$ and $w' \ne w$). Combined with Lemma 3, yields $\mathrm{CTS}[K_2] \in \mathbf{P}$.
- **Theorem 5 ($\mathrm{NAND\text{-}CVP} \le_L \mathrm{CTS}[K_1]$, L70–168):**
  - **Step 1 (Dual-rail circuit $C'$):** Every `NAND` gate $g = \neg(u \land v)$ yields $(g, F) = \mathrm{AND}((u,T),(v,T))$, $(g,\mathrm{mid}) = \mathrm{AND}((u,F))$, $(g,h) = \mathrm{AND}((u,T),(v,F))$, and $(g,T) = \mathrm{DOR}((g,\mathrm{mid}),(g,h))$, plus $\mathrm{fin} = \mathrm{AND}((o,T))$. Verified **(P1)** $\mathrm{val}(g,\mathrm{mid}) + \mathrm{val}(g,h) = 1 - \mathrm{val}(u)\mathrm{val}(v) \in \{0, 1\}$ (even when $u = v$, where $(u,T) \ne (u,F)$ and $\mathrm{val}(g,h) = 0$) and **(P2)** (no `DOR` feeds another `DOR` or $b_{\mathrm{win}}$).
  - **Step 2 (DAG $G$):** Exact size $9m - 6n + 4 \le 9m + 4$, max in-degree $\le 2$, explicit topological order proving acyclicity, and $O(\log m)$-space edge oracle verified.
  - **Step 3 (Completeness & Soundness):**
    - Partial map $\pi : T \to V_b$ verified injective **(W1)**, satisfying **(W2)** and **(W3)** exhaustively across all $b \in V_b \setminus \mathrm{im}(\pi)$.
    - **Completeness ($\mathrm{val}(o) = 1$):** Prefix $a_{p_1}, \pi(a_{p_1}), \dots, a_{p_r}, \pi(a_{p_r}), b_{\mathrm{win}}$ (with $p_r = \mathrm{fin}$) is downward-closed and extends to a topological sort in $(ab)^r b A^* \subseteq K_1$.
    - **Soundness ($\mathrm{val}(o) = 0$):** Prefix Claim ($D \cap F = \emptyset \implies D \cap V_b \subseteq \pi(D \cap V_a)$ with equality when $|D \cap V_b| = |D \cap V_a|$) verified airtight. Taking minimal $k$ triggering **(E1)** ($v_k \in F$) or **(E2)** ($k$ odd, $v_k \in V_b$): **(E2)** contradicts Prefix Claim on $D \cup \{v_k\}$; **(E1)** forces $k$ odd, $D \cap V_b = \pi(D \cap V_a)$, $k < N$, $v_{k+1} \in V_b \setminus D$, and eliminates all four possibilities for $v_k \in F$ ($s$, `0`-`IN`, `0`-`AND`, and `0`-`DOR` using **(P2)** and $a_{q_i} \in F \setminus \{a_p\}$). Completely airtight.

---

## 3. Computational Verification, Gate 2 Novelty, & Scope

- **Direct Re-Run of `verify.py`:** `.venv/bin/python -B -W error -u targets/amarilli-1707.04310-cts-k1-k2-pcomplete/verify.py` exited with code `0` (pure stdlib, zero floats), printing `PASS` (all 2,047 words of length $\le 10$ for Lemma 3 + L72 bug check, 1,000 random DAGs for Lemma 4 & frame reductions, edge cases $m=n$ and $u=v$, all 16/16 inputs on a deep circuit, and 2,000 random NAND circuits including 63 brute-force $K_1 + K_2$ checks).
- **Gate 2 Novelty (`notes/novelty-gate2.md`):** Checked `2026-12-12T03:00:28Z–03:02:35Z` by `gate2-1`, verdict **PASS** (checked `Toolbloxindex/solved-problems` `amarilli-paperman-constrained-shuffle-finite-star` which covers `con:fstar` for `CSh` only, Paperman's own problem webpage, S2 citers, local snapshots, and `isitsolved`; 0 collisions).
- **What Is Not Established:** Does not settle the $\mathrm{CSh}$ half of Conjecture `con:maincon` (whether $\mathrm{CSh}[K_1]$ or $\mathrm{CSh}[K_2]$ is in $\mathbf{NL}$ or $\mathbf{P}$-complete remains open), nor classify all regular languages for $\mathrm{CTS}$. Refutation of `con:maincon` is conditional on standard complexity separations ($\mathbf{NL} \ne \mathbf{P}$ and $\mathbf{P} \ne \mathbf{NP}$). Not yet peer-reviewed or formalized in Lean 4.

**Conclusion:** Complete, clean, self-contained $\mathbf{P}$-completeness proof for $\mathrm{CTS}[K_1]$ and $\mathrm{CTS}[K_2]$ refuting two explicit conjectures of Amarilli–Paperman (*ICALP 2018*). Ready for Gate 3 freshness check (`<1h`).
