---
source: "Rajesh Chitnis, MohammadTaghi Hajiaghayi, and Vahid Liaghat, 'Parameterized Complexity of Problems in Coalitional Resource Games', AAAI 2011, arXiv:1105.0707v1 [cs.AI] (May 2011), Section 4 Figure 2 (line 441), Section 9 (lines 974-999), and Section 11 Conclusions (lines 1078 & 1094)"
status: reported
owner: scout-4
created_utc: 2026-12-04T19:32:29Z
updated_utc: 2026-12-04T20:00:50Z
gate_3_novelty: 2026-12-04T19:59:49Z
gate_5_authorized: 2026-12-04T20:00:28Z
identifiers:
  - arXiv:1105.0707
  - arXiv:1105.0707v1
  - DOI:10.1609/aaai.v25i1.7887
  - Chitnis-Hajiaghayi-Liaghat-2011
  - coalitional-resource-games
  - conflicting-coalitions
  - co-para-NP-hard
  - co-W1-hard
---

# Parameterized Complexity of `Conflicting Coalitions` (`CC`) by $|Ag| + |R|$ (`arXiv:1105.0707v1`)

- **Origin Year:** **2011** (`arXiv:1105.0707v1`, May 2011; *AAAI 2011*, `DOI:10.1609/aaai.v25i1.7887`) — **15 years open**.
- **Problem Status before this work:** Chitnis, Hajiaghayi, and Liaghat (*AAAI 2011*) settled every problem in their CRG parameterized complexity table (`SC`, `ESCK`, `NR`, `CGRO`, `RPEGS`, `SNR`, `SCRB`, `CC`) across parameters $|G|$, $|C|$, $|R|$, $|Ag| + |R|$, **except one**: `Conflicting Coalitions` (`CC`) parameterized by $|Ag| + |R|$ (marked `?` in §4 Figure 2, explicitly left open in §4 line 419, §9 line 999, and §11 lines 1078 & 1094).

## Exact Primary-Source Statement

From Chitnis, Hajiaghayi, and Liaghat, *"Parameterized Complexity of Problems in Coalitional Resource Games"*, `arXiv:1105.0707v1` (`crg-pc.tex`):

- **Model (§1.2 lines 145–182):** A CRG is $\Gamma = \langle Ag, G, R, G_1, \dots, G_n, \mathbf{en}, \mathbf{req} \rangle$ with non-negative integers $\mathbf{en} : Ag \times R \to \mathbb{N}$ and $\mathbf{req} : G \times R \to \mathbb{N}$. A non-empty goal set $G' \subseteq G$ is in $\mathrm{succ}(C)$ iff $G' \cap G_i \neq \emptyset$ for all $i \in C$ and $\mathbf{req}(G', r) \le \mathbf{en}(C, r)$ for all $r \in R$.
- **Conflicting Coalitions (`CC`, §2.1 lines 241–243 & §8.1 lines 787–799):**
  - Given $\Gamma$, coalitions $C_1, C_2 \subseteq Ag$, and resource bound $\mathbf{b} : R \to \mathbb{N}$, define $\mathrm{respects}(G_0, \mathbf{b}) \iff \forall r \in R,\, \mathbf{req}(G_0, r) \le \mathbf{b}(r)$, and
    $$
    \mathrm{cgs}(G_1, G_2, \mathbf{b}) \iff \mathrm{respects}(G_1, \mathbf{b}) \land \mathrm{respects}(G_2, \mathbf{b}) \land \neg\mathrm{respects}(G_1 \cup G_2, \mathbf{b}).
    $$
  - `CC` asks: Does $\mathrm{cgs}(G_1, G_2, \mathbf{b})$ hold for **all** $G_1 \in \mathrm{succ}(C_1)$ and **all** $G_2 \in \mathrm{succ}(C_2)$?
- **Open Question (§9 lines 997–999 & §11 line 1078):**
  > *"only CC parameterized by $|Ag|+|R|$ is left open"* (`line 1078`); *"Hence we leave open the question about status of CC parameterized by $|Ag|+|R|$."* (`line 999`).

## Gate 1 Novelty Receipt (`2026-12-04T19:29Z–19:31Z`)

- **`targets/` & watch check:** `0` existing targets or watch-snapshot hits (`novelty_grep.py`, `isitsolved_watch.py`).
- **2011–2026 Citations:** `10.1609/aaai.v25i1.7887` has `2` OpenCitations citers (Zhang et al. 2014 swarm heuristics; 2016 CSG computational intelligence) and `0` prior parameterized complexity settlements of `CC(|Ag| + |R|)`.

## Resolution Summary (Reported — Gate 5 PASS `2026-12-04T20:00:28Z`)

**SETTLED: `CC` parameterized by $|Ag| + |R|$ is NOT fixed-parameter tractable** (in both binary and unary encodings, settling the sole open entry in Chitnis–Hajiaghayi–Liaghat 2011):
1. **Binary numerical encoding (`PROOF.md` Theorem 1):** `CC` is **$\mathbf{co\text{-}para\text{-}NP}$-hard** (in fact $\mathbf{co\text{-}NP}$-complete already for $|Ag| = 2, |R| = 1$, i.e., $|Ag| + |R| = 3$) via a polynomial-time reduction from `Subset Sum` (doubled weights + singleton dummy witness $g_{\mathrm{dum}}$).
2. **Unary numerical encoding (`PROOF.md` Theorems 2–3):** Even when all numbers $\mathbf{en}, \mathbf{req}, \mathbf{b}$ are given in unary, `CC` parameterized by $|Ag| + |R|$ is **$\mathbf{co\text{-}W[1]}$-hard** (already for $|Ag| = 2$ and $|R| = 5\binom{k}{2} + k + 1 = O(k^2)$ with all weights bounded by $O(k^2 N)$, via `Multicolored k-Clique` using a sum-resource tightness enforcer $r^*$) and lies in **$\mathbf{co\text{-}XP} = \mathbf{XP}$** (by dynamic programming over resource-load vectors and agent-satisfaction bitmasks).
3. **Verification & Novelty Gates:** Author [verify.py](verify.py) (`14` Subset Sum + `6` Multicolored Clique + `5` edge-case + `60` randomized CRGs `ALL CHECKS PASSED`, `EXIT=0`), independent mechanical check (`check-4`, `notes/check-4.md` & `notes/check-4-verify.py` `EXIT=0`) `PASS`, blind adversarial audit (`audit-6`, `AUDIT.md` Pass 2) `PASS`, Gate 2 & Gate 3 novelty checks (`watch-a`, `notes/novelty-gate2.md`, `notes/novelty-gate3-watch-a.md`) `PASS (NOVEL)`, Coordinator Gate 5 `PASS`.
