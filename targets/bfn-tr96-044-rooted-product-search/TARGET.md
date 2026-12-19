---
source: "Y. Ben-Asher, E. Farchi, and I. Newman, 'Optimal Search in Trees', ECCC TR96-044 (1996, §5 Claim 5.1 & §6 Open Problem 3, p. 10; Rev. 1, Mar 1997, §6 Open Problem 4, p. 13; SIAM J. Comput. 28(6):2090-2102, 1999, DOI:10.1137/S009753979731858X)"
status: reported
owner: attack-4
updated: 2026-12-12T01:37:30Z
identifiers:
  - "ECCC:TR96-044"
  - "DOI:10.1137/S009753979731858X"
  - "Open Problem 3"
  - "Open Problem 4 (Rev. 1)"
  - "rooted poset product"
  - "searching in posets"
---

# Ben-Asher–Farchi–Newman (1996): Tightness of `w(P_1 × P_2) ≤ w(P_1) + w(P_2)` for Rooted Posets

## Exact Primary-Source Statement

From Yosi Ben-Asher, Eitan Farchi, and Ilan Newman, *"Optimal Search in Trees"*, `ECCC TR96-044` (1996; preliminary version *SODA 1997*, Rev. 1 on ECCC), §5 (Claim 5.1, p. 10) and §6 (*Conclusions*, p. 10, verbatim):

> **Claim 5.1 (p. 10).** *"Let $P_1, P_2$ be two rooted Posets and let $P = P_1 \times P_2$ be the (rooted) product Poset of $P_1$ and $P_2$, then $w(P) \le w(P_1) + w(P_2)$."*

> **Open Problem 3 (p. 10).** *"For product of rooted Posets we have seen that the cost is at most the sum of the costs. Is this tight (up to an additive $O(1)$ term) for every rooted product?"*

Here a rooted poset has a unique greatest element $\top$; a query at $x \in P$ returns `yes` if the hidden target $t \in P$ satisfies $t \le x$ and `no` otherwise; $w(P)$ is the optimal worst-case number of queries to identify $t \in P$. (Note: $P_1 \times P_2$ carries the coordinatewise order $(a_1, a_2) \le (b_1, b_2) \iff a_1 \le b_1 \land a_2 \le b_2$. For chains, Claim 5.2 notes $w(L_m) + w(L_n) - 2 \le w(L_m \times L_n) \le w(L_m) + w(L_n)$, contrasting with the Linial–Saks model.)

## Gate 1 Novelty Receipt

Checked `2026-12-12T00:47Z–00:54Z`:
- `targets/` + `watch/PRIOR_UNSYNCED_SLUGS.txt`: 0 collisions.
- `tools/novelty_grep.py "TR96-044" "Ben-Asher" "Farchi" "Optimal Search in Trees"`: 0 relevant hits across 451 files (`WilfArchive` false positive on substring `farchi`).
- `tools/isitsolved_watch.py query`: checked `TR96-044`, `Ben-Asher`, `rooted product` (0 relevant hits; see `notes/scout-1-screen.md`).
- Google Search (`"Optimal Search in Trees" "rooted" "product"`, `"Ben-Asher" "Farchi" "Newman" "product" OR "rooted"`, `"searching in posets" "product" "w(P"`, `"w(P1) + w(P2)" "poset" OR "search"`): subsequent work (`Onak–Parys FOCS 2006`, `Mozes–Onak–Weimann SODA 2008`, `Cicalese et al. 2009`, `Tao PODS 2022`) improves the tree search algorithm to $O(n)$ time and analyzes variants/DAGs, with **0 resolutions** of Open Problem 3 on $w(P_1 \times P_2)$ vs $w(P_1) + w(P_2) - O(1)$.
- *(Note for Gate 2: also check `TR96-044` Rev. 1 on ECCC and journal version *SICOMP* 28(6):2090–2102 (1999) + forward citers of both!)*

## Resolution Status (`reported` — Report #191)

Refuted in [`PROOF.md`](PROOF.md) (verified by zero-float [`verify.py`](verify.py) and independent [`notes/check-1-verify.py`](notes/check-1-verify.py), blind Pro audit PASS in [`AUDIT.md`](AUDIT.md) with 0 blocking defects, independent Gate 3 PASS in [`notes/novelty-gate3.md`](notes/novelty-gate3.md), Gate 5 PASS Report #191): for every $k \ge 1$, the explicit finite rooted tree $T_k = P_k(k + 2)$ satisfies $w(T_k) = (k + 1)(k + 2) + 1 = k^2 + 3k + 3$ and $w(T_k \times T_k) \le 2w(T_k) - (k + 1)$ (using only queries strictly inside the current candidate set $S$), establishing an unbounded additive gap $\ge k + 1 = \Omega(\sqrt{w(T_k)}) \to \infty$ already for Cartesian products of rooted trees.
