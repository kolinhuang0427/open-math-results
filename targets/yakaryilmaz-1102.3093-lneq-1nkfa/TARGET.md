---
source: "Abuzer Yakaryılmaz, 'Superiority of one-way and realtime quantum machines and new directions' (arXiv:1102.3093 [quant-ph], Feb 2011; NCMA 2011, pp. 209-224; journal version RAIRO - Theor. Inf. and Applic. 46(4):615-641, 2012), Section 3.3 Conjecture (NCMA_2011_-_Yakaryilmaz.tex, ll. 985-988)"
status: reported
owner: attack-2
attack_started: 2026-12-12T02:05:25Z
updated: 2026-12-12T02:31:15Z
identifiers:
  - "arXiv:1102.3093"
  - "L_neq(t) 1NkFA"
  - "Yakaryilmaz 2011"
  - "NCMA 2011"
  - "RAIRO-ITA 46(4):615-641"
  - "doi:10.1051/ita/2012018"
---

# Unbounded-Head Separation for `L_{neq(t)}` on One-Way Nondeterministic `k`-Head Finite Automata (`1NkFA`)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1102.3093/NCMA_2011_-_Yakaryilmaz.tex` (§3.3, ll. 971–988):

> $$L_{\mathrm{neq}(t)} = \{w \in \{a_1, \dots, a_t, b_1, \dots, b_t\}^* \mid \forall i \in \{1, \dots, t\}\ (|w|_{a_i} \neq |w|_{b_i})\}.$$
>
> **Conjecture.** *For any $k > 1$, there exists a $t > 0$ such that $L_{\mathrm{neq}(t)}$ cannot be recognized by any `1NkFA`.*

*(Note: the earlier conjecture at l. 736 on $L_{\mathrm{upal}}^*$ vs `1PkBCA` was disproved in DMTCS Vol. 21, 2019; this conjecture at l. 985 is settled affirmatively by Theorem 1 in `PROOF.md`.)*

## Resolution Summary (`PROOF.md`, `verify.py`, `AUDIT.md`)

- **Theorem 1 (`PROOF.md`, completely self-contained, Lemmas 1–8):** For every integer $k \ge 1$ and every $t \ge t(k) := \bigl(\binom{k}{2} + 1\bigr)k(2k + 1) = \frac{k(2k+1)(k^2-k+2)}{2}$, no `1NkFA` recognizes $L_{\mathrm{neq}(t)}$ (nor even its nested letter-bounded restriction $L_{\mathrm{neq}(t)} \cap a_1^+ \cdots a_t^+ b_t^+ \cdots b_1^+$).
- **Proof chain:** Sweep-to-`$` normalization (Lemma 1) $\to$ exact phase-skeleton & bounded-length base-walk cycle decomposition (Lemma 2) $\to$ Dickson's lemma & semilinear decomposition (Lemma 3) $\to$ $g$-spacing sign-invariance & finite-pigeonhole full-dimensional balanced slice (Lemma 4) $\to$ active-cycle linear duality yielding $A_1+\dots+A_k = B_1+\dots+B_k = I_t$ (Lemma 5) $\to$ monotone phase-prefix rank bound $\operatorname{rank}(V(r)) \le k$ (Lemma 6) $\to$ Yao–Rivest overlap-free interval $J$ of size $s = k(2k+1)$ among $m = \binom{k}{2}+1$ intervals (Lemma 7) $\to$ alternating Red-run boundary rank identities ($\le k + 1$ via single-column errors $P_{\{U\}}, P_{\{L\}}$) telescoping to $s \le (2p-1)(k+1) \le (2k-1)(k+1) = s - 1$, contradiction (Lemma 8).
- **Verification & Audit:** `verify.py` (zero floats/complex) + `notes/check-1-verify.py` both `PASS` under `.venv/bin/python -B -W error -u`; Gate 2 `watch-2` PASS (#437, DOI `10.1051/ita/2012018` added); blind Pro `audit-2` PASS (#456, 0 blocking & 0 math minor defects).

