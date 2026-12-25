---
source: "arXiv:1510.05774v2 (QAPL 2016, EPTCS 227:1-14, doi:10.4204/EPTCS.227.1)"
vor_url: "https://arxiv.org/abs/1510.05774v2"
license: "CC-BY (Creative Commons Attribution License, printed on VoR p. 1)"
status: reported
owner: scout-4
updated: "2026-12-25T13:08Z"
identifiers:
  - "arXiv:1510.05774"
  - "doi:10.4204/EPTCS.227.1"
  - "OpenAlex:W1804150711"
---

# Complexity of average-bounded recharge games with existentially quantified capacity

## Verbatim Open Statement (VoR *EPTCS* **227**, Section 4.1, pp. 7 & 9–10)

**Problem 4** (Section 4.1, p. 7):

> Solving Average-bounded recharge games with existentially quantified capacity
> **Input**: Arena $\mathcal{A} = (V, V_0, V_1, E, v_I)$, $w \colon E \to -\mathbb{N} \cup \{\mathsf{R}\}$, and $t \in \mathbb{N}$.
> **Question**: Exists $\mathrm{cap} \in \mathbb{N}$ s.t. Player 0 wins $(\mathcal{A}, \mathrm{AvgRecharge}(w, \mathrm{cap}, t))$?

(Section 2 p. 3, Section 4 p. 7, and Figure 2 p. 9 define $-\mathbb{N} = \{0, -1, -2, \dots\}$, binary-encoded weights and threshold `t`, $\mathrm{EL}_{\mathrm{cap}}(v_0 \cdots v_n) = \mathrm{cap} + \mathrm{EL}(x)$ for the longest $\mathsf{R}$-free suffix $x$, $\mathrm{Recharge}(w, \mathrm{cap}) = \{\rho \in V^\omega \mid \forall n.\, \mathrm{EL}_{\mathrm{cap}}(\rho_0 \cdots \rho_n) \ge 0\}$, and $\mathrm{AvgRecharge}(w, \mathrm{cap}, t) = \{\rho \in V^\omega \mid \limsup_{n\to\infty} \frac{1}{n}\sum_{i=0}^{n-1} \mathrm{EL}_{\mathrm{cap}}(\rho_0 \cdots \rho_i) \le t\} \cap \mathrm{Recharge}(w, \mathrm{cap})$.)

**Theorem 3 (p. 9) and open problem (p. 10):**

> Theorem 3: Solving average-bounded recharge games with existentially quantified capacity and a given threshold is $\mathsf{EXPTIME}$-hard.
>
> However, it is an open problem whether these games can be solved in exponential time. The reduction to mean-payoff games presented above depends on the capacity being part of the input. This is related to the absence of good upper bounds on the necessary capacity to achieve a given threshold.

## Result Summary

**Exact Complexity: $\mathsf{EXPSPACE}$-complete** (hence **NO** to `EXPTIME` membership unless $\mathsf{EXPTIME} = \mathsf{EXPSPACE}$), plus **tight double-exponential capacity bounds** ($2^{2^n}$ lower bound vs. $C_{\mathrm{cycle}} + 2^{n^2 W}$ upper bound).

1. **Theorem 1 ($\mathsf{EXPSPACE}$ upper bound & capacity upper bound):** Let $n = |V|$ and $W = \max(\{0\} \cup \{|w(e)| : w(e) \neq \mathsf{R}\})$. For $W = 0$, $C = 0$ always wins. For $W \ge 1$, set $C_{\mathrm{cycle}} = t + W(nt(t+1) + 1)$.
   - *No-Large-$\mathsf{R}$-Cycle Lemma:* Whenever $C > C_{\mathrm{cycle}}$, no reachable simple cycle under a positional winning strategy in the expanded mean-payoff game $\mathcal{G}_C$ contains an $\mathsf{R}$-edge.
   - *Case 1 ($0 \le C \le C_{\mathrm{cycle}}$):* Decided in $\mathsf{EXPTIME} \subseteq \mathsf{EXPSPACE}$ by iterating over all $C \le C_{\mathrm{cycle}}$ using the paper's pseudo-polynomial reduction to mean-payoff games (Zwick & Paterson, 1996).
   - *Case 2 ($C > C_{\mathrm{cycle}}$):* Player 0 wins iff there exists a chain $\emptyset = R_{-1} \subseteq R_0 \subseteq \dots \subseteq R_{n-1} \subseteq V$ with $v_I \in R_{n-1}$ and $R_k \subseteq W_{R_{k-1}}(C)$ for all $0 \le k < n$, where $W_R(e)$ is the winning set of the $\mathsf{R}$-free game $\mathcal{G}^{\mathrm{nr}}_{C, R}$ starting at energy $e$. For $e \le t$, $W_R(e)$ is a safety game on $n(t+1)+2$ vertices; for $e > t$, $W_R(e)$ is computed deterministically from $(W_R(e-W), \dots, W_R(e-1))$ via an $(n+2)$-vertex $\mathrm{Attr}_0$ computation. Enumerating all $(n+1)^n$ chains and advancing the $n^2 W$-bit sliding window up to $C_{\mathrm{cycle}} + 2^{n^2 W}$ puts Problem 4 in **deterministic $\mathsf{EXPSPACE}$**, and yields the capacity upper bound $C \le C_{\mathrm{cycle}} + 2^{n^2 W}$.
2. **Theorem 2 ($\mathsf{EXPSPACE}$-hardness & unconditional double-exponential capacity lower bound):** Log-space reduction from acceptance of a deterministic $2^n$-space Turing machine $M$ on input $x \in \{0, 1\}^n$ to Problem 4 with fixed threshold $t = 0$ and a single $\mathsf{R}$-edge $(v_I, v_{\mathrm{accept}})$. Binary gadgets of size $O(n)$ and weights in $\{-(2^n+1), \dots, 0\}$ encode `lt`, `ge`, `range`, `bit`, `eq`, `mod_0`, `mod_mid`, `mod_last`, and the row-0 input tape, so $v_{\mathrm{cell}, c} \in W(kS + i)$ ($S = 2^n$) holds iff cell $i$ holds symbol $c$ at step $k$ of $M(x)$. Simulating a $(2^n-2)$-bit binary counter on $S = 2^n$ cells unconditionally yields arenas of size $O(n)$ with binary weights $\le 2^n + 1$ whose minimal winning capacity satisfies $C_{\min} \ge 2^n \cdot 2^{2^n - 2}$.

**Non-claims:** Unconditional separation $\mathsf{EXPTIME} \neq \mathsf{EXPSPACE}$ is open and is not claimed; upper bounds in average-energy games (Section 6, p. 12) and polynomial-time decidability of recharge games without average bound (Section 4.1, p. 9) are separate questions not targeted here.

## Step-0 Novelty Receipt (`2026-12-22T20:33Z–20:36Z`)

- Local `targets/*/TARGET.md` grep & `tools/novelty_grep.py 1510.05774`: `0` hits across `432` files.
- `tools/isitsolved_watch.py query --no-fail`: `1510.05774`, `Laursen`, `recharge games` -> `{}`; `Zimmermann` -> 1 unrelated (`theo-zimmermann`); `average-energy` -> unrelated physics/spectral hits; `Larsen`/`average-bounded`/`existscap` checked below.
- `CrossRef`: `10.4204/eptcs.227.1` (*QAPL 2016*, cites: `5`).
- `OCv2` (`10.4204/eptcs.227.1`, `5/5` citers verified via CrossRef): `eptcs.312.1` (QAPL survey 2020), `10.1109/tc.2018.2822697` (hardware real-power), `978-3-030-53291-8_22` (Consumption MDPs, CAV 2020), `978-3-662-54458-7_11` / `arXiv:1610.07858` (Bouyer et al. *FoSSaCS 2017* — only mentions positive weights as recharges in the introduction), `s00236-016-0274-1` (average-energy games journal 2016). None resolves Problem 4.
- `DataCite`: `4` hits (only `1509.07205`, `1510.05774`, `1512.08106`, `1610.07858`). `HAL`: `3` hits (all average-energy games). `Zenodo`: `0`. `Figshare`: `0`. `GitHub`: `0` relevant hits. `OpenAlex`: single work `W1804150711` (`OA filter=cites:` daily `429` until `~2026-12-23T04:40Z`). `search_web` (`3` targeted queries): `0` prior `EXPSPACE` or capacity-bound resolutions for Problem 4.
