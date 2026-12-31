# Strictly Blind Adversarial Pro Audit — `lill-2407.01071-wmc-apt-kernel` (`WMC-APT`)

- **Auditor:** `audit-2` (original blind audit conducted on Part I of `crowston-fsttcs2013.43-apt-nonhereditary-kernel/notes/pro-attempt-audit-5-20261230.md`; unrelated Part II Theorem D/E sections omitted here and scoped to sibling target `crowston-fsttcs2013.43-apt-nonhereditary-kernel`)
- **Date:** `2026-12-30`
- **Verdict:** **`PASS`** (zero mathematical gaps; all 5 minor 1-line polish nits listed in §3 have been applied in `PROOF.md`)
- **Primary Sources Verified Directly:**
  - `arXiv:2407.01071v1` (Lill, Petrova & Weber, *IPEC 2024* / *Algorithmica* **87**:983–1007, 2025: `main.tex:87–90, 143–145, 423`)
  - `arXiv:1310.2928v1` (`LIPIcs.FSTTCS.2013.43` full version: `lambdakernel.tex:306–312`)
  - Etscheid & Mnich (*Algorithmica* **80**(9):2574–2615, 2018, `doi:10.1007/s00453-017-0388-z`, §6 p. 2613)
- **Verifier & Independent Probe:**
  - `verify.py` (`.venv/bin/python -B -W error -u targets/lill-2407.01071-wmc-apt-kernel/verify.py`): exits `0`, `AST_ZERO_FLOAT_OK`.
  - `notes/audit2_probe.py`: exits `0`, pure stdlib, zero floats.

## 1. Primary-Source, Scope & Prior-Art Audit

- `2407.01071v1` (`main.tex:87–90, 143–145, 423`): confirms `WMC-APT` is posed on positive integer-weighted simple graphs $w : E \to \mathbb{N}$ (= loopless multigraphs), `Lemma 1` (`lem:reduce`) runs in $O(n + 4k \cdot m)$ [and $\le |V|$ iterations $\implies O(|V|\cdot|E|)$ operations independent of $\log k$] returning either YES or $S$ with $|S| \le 12k$ and $G - S$ a uniform-clique-forest, and §5 (`main.tex:423`) explicitly states that no polynomial kernel is known for Max-Cut on multigraphs or positive integer-weighted graphs.
- `1310.2928v1` (`lambdakernel.tex:306–312`): confirms the weighted `APT(\Pi)` question (Max-Cut flagship case).
- Positive integer weights $w : E \to \mathbb{Z}_{\ge 1}$ is the exact canonical setting (arbitrary $\mathbb{R}_{>0}$ weights without a lower bound defeat FPT/kernelization by scaling). Disconnected inputs (allowed in `2407.01071v1` Thm. 3) are handled identically by applying Rule W1 across all blocks of all connected components. General weighted `APT(\Pi)` beyond Max-Cut is explicitly excluded as open.
- Prior-art spot-check (2018–2026) confirms Lill–Petrova–Weber (*Algorithmica* **87**:983–1007, 2025) is the latest advance on multigraph/weighted Max-Cut above Poljak–Turzík, with kernelization explicitly open; Etscheid–Mnich (2018) settled the unweighted $O(k)$ kernel and left positive integer edge-weighted Max-Cut / `APT(\Pi)` open.

## 2. Line-by-Line Verification of Theorems A–C, Lemmas 1.1–1.6, and Props 1.7–1.8

- **Lemma 1.1 (DFS-Tree Cut Bound):** Verified watertight. Each star $S_j$ in $F_{\mathrm{even}}$ (and $F_{\mathrm{odd}}$) is induced because siblings in a DFS-tree cannot be adjacent in an undirected graph; independent uniform coin flips per star cut $F_{\mathrm{even}}$ with probability $1$ and all other edges with probability $\frac{1}{2}$.
- **Theorem A ($2$-Connected Heavy-DFS Spread):** Verified watertight. The layer-cake formula $w(D) - \mathrm{mst}(G, w) = \int_{w_{\min}}^{w_{\max}} (c(D_{\le \tau}) - c(G_{\le \tau}))\, d\tau$ is exact. Both Case 1 ($i = 0$) and Case 2 ($i \ge 1$) hold under arbitrary tie-breaking (independently stress-tested across 1,200 random tie-breaking runs in `notes/audit2_probe.py`).
- **Lemma 1.2 (Induced $P_3$ with Connected Complement):** Verified watertight across all edge cases ($Z_i = K_2$, $vu_i \notin E(H)$, $|V(Z_i)| \ge 3$, uniqueness of block-cut separator $y \in V(Z_1) \cup V(Z_2)$, and outer $|V(G)| \in \{4, 5\}$).
- **Lemma 1.3 & Theorem B (Non-Odd-Clique Excess):** Verified watertight. Random Hamiltonian path + random balanced cut yield $\mathrm{ex}_w(K_{2s}) \ge \frac{w_{\min}}{4}$ (holds also for $s = 1$); balancing against Theorem A gives $\frac{W}{8}$ on even cliques and $\frac{W}{12}$ on all $2$-connected non-cliques via Lemma 1.2. Sharpness $\frac{W}{8}$ on the weighted diamond $(1, 1, 1, 1, 2)$ verified.
- **Lemma 1.4 & Rule W1:** Verified watertight. Block additivity gives $\mathrm{ex}_w(G) = \sum_i \mathrm{ex}_w(B_i)$; every surviving block is $2$-connected ($|V| \ge 3$), not a uniform odd clique, and satisfies $4\,\mathrm{ex}_w(B_i) \in \mathbb{Z}_{\ge 1}$, so $\mathrm{ex}_w(B_i) \ge \frac{1}{4}$.
- **Rule W2 & Lemma 1.5:** Verified watertight across all three regimes $m_{\mathrm{ext}} < c$, $m_{\mathrm{ext}} = c$, and $m_{\mathrm{ext}} > c$, for both odd and even $|V(C)| \ge 3$, including non-$2$-connected $B'$ and degree-$\ge 3$ cut vertices $u_1, u_2$ (48 exact checks in `notes/audit2_probe.py`).
- **Rule W3 & Lemma 1.6:** Verified watertight. Layer-cake proof of $\mathrm{mst}(B) - \mathrm{mst}(B') = 2c$ holds unconditionally whenever every $w^*(s) \in \{0\} \cup [c, \infty)$ (negative control in `notes/audit2_probe.py` confirms $w^*(s) < c$ breaks it). Concave parabola symmetry $x^*(p - 2) = x^*(p) - 1$ guarantees exact drop at threshold $|X_0| = \max(3, |V(C) \setminus X_0| + \lceil W_S/c \rceil + 2)$.
- **Proposition 1.7 (Type B Block Kernelization):** Verified watertight. Balanced shift-invariance holds for all balanced cuts of $K_{2s+1}$; every constant checks out down to $k = \frac{1}{2}$ ($k = \frac{1}{4}$ already handled by W1c); Step 4 strictly forces optimal cuts of both $(B^*, w)$ and $(B^*, w^*)$ to be balanced, giving $w_{\max}^*(B^*) \le \Delta_{\mathrm{sum}} + 4k = O(k^5)$.
- **Section 1.5, Proposition 1.8 & Theorem C:** Verified watertight. Lill–Petrova–Weber `Lemma 1` terminates in $\le |V(B)|$ rule applications ($O(|V(B)|\cdot|E(B)|)$ operations) giving $|S| \le 12k$. Every case in Prop 1.8 Step 1 checks out ($|\mathcal{B}_{\mathrm{spec}}| \le 3456 k^3 + 96 k^2$), Step 2 gives $|\mathcal{B}| = O(k^4)$ and $|Q| \le |\mathcal{B}| = O(k^4)$, and Step 3 gives $|V(B)| = O(k^8)$. Theorem C's priority loop terminates in $\le |V(G)| + |E(G)|$ restarts, reassembles at shared cut vertex $v_0$ with $|V(G^*)| = O(k^9)$ and $w_{\max}^* = O(k^5)$, and pads $k' = \lfloor k' \rfloor + j/4$ ($j \in \{1, 2, 3\}$) with $4 - j$ pendant weight-$1$ edges to obtain integer $k^* = \lceil k' \rceil \le k$.

## 3. Minor 1-Line Polish Nits — All Applied in `PROOF.md`

1. §1.1 / Theorem C: added disconnected-input sentence + explicit $r = 0, k' > 0$ NO-instance branch ($G^* = K_1$ before integer-$k^*$ padding).
2. Prop 1.7 statement: updated Step 1 runtime wording to $O(|V(B)|^3 \log w_{\max})$ (noting incremental edge-pair maintenance for $O(|V(B)|^2 \log(|V(B)|\cdot w_{\max}))$).
3. Prop 1.7 Steps 2 & 3: added explicit $r_0 \ge 1$ and $r_1 \ge 1$ edge-case notes.
4. Prop 1.8 Step 2: added explicit $\mathcal{B}_{\ge 3} := \{C \in \mathcal{B} : |V(C) \cap Q| \ge 3\}$ and $V(B - S) \neq \emptyset$ guard.
5. Prop 1.8 Step 3: added "(or directly if $V(B) = Z'$)" and $r_1 \ge 1$ in the $0 < w^*(s, C) < c$ subcase.

## 4. Independent Stress-Test Summary (`notes/audit2_probe.py`)

- Randomized heavy-first DFS tie-breaking: 1,200 checks across 6 structured $2$-connected graphs (`PASS`).
- Adversarial Theorem B ratio search near $w_0 / W = 2/3$: 315 instances (`PASS`).
- Rule W2 on non-$2$-connected $B'$ with cut vertices and explicit $m_{\mathrm{ext}} = c$: 48 exact checks (`PASS`).
- Rule W3 at exact boundary with non-divisible $W_S/c$ + $w^*(s) < c$ negative control (`PASS`).
- Type B weight-shift on $K_3, K_5, K_7$ from $W = 10^{15}$ and integer-$k^*$ pendant-edge padding (`PASS`).
