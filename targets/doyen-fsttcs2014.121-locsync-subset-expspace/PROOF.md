# Proof: `Lemma 4` and `Lemma 7` of *FSTTCS 2014* Are $\mathrm{EXPSPACE}$-Complete

## Main Theorem

**Theorem 1.** Let $\mathcal{A} = \langle L, E \rangle$ be a complete deterministic weighted automaton ($n := |L|$, binary integer edge weights in $[-Z, Z]$) with a binary-encoded safety condition $\mathrm{Safe}$, and let $S \subseteq L$ be a subset of locations. Then:

1. (**Lemma 4**, *FSTTCS 2014* p. 126) Deciding whether $\mathcal{A}$ has a location-synchronizing word from $S$ under a lower-bounded safety condition ($\mathrm{Safe}(\ell) = [n(\ell), +\infty)$ for all $\ell \in L$) is **$\mathrm{EXPSPACE}$-complete**.
2. (**Lemma 7**, *FSTTCS 2014* p. 128) Assuming $\mathcal{A}$ has no back-edges from $L_\leftrightarrow$ to $L_\to$ and $L_\leftrightarrow \subseteq S$, deciding whether $\mathcal{A}$ has a location-synchronizing word from $S$ under a lower-bounded or trivial safety condition ($\mathrm{Safe}(\ell) = [n(\ell), +\infty)$ for $\ell \in L_\to$, $\mathrm{Safe}(\ell) = (-\infty, +\infty)$ for $\ell \in L_\leftrightarrow$) is **$\mathrm{EXPSPACE}$-complete**.

*Lower bounds.* $\mathrm{EXPSPACE}$-hardness for both problems is proved in *FSTTCS 2014* (`doi:10.4230/LIPIcs.FSTTCS.2014.121`, Lemma 4 p. 126 and Lemma 7 p. 128).

*Why the prior upper bound was $2\text{-}\mathrm{EXPSPACE}$.* The exponential-state $k$-dimensional product VASS for Lemma 4 already appears in the full version `LSV-13-15` v3 [1] (pp. 9–10) and Shirmohammadi's thesis [2] (Lemma 8.3, pp. 165–166), where passing a VASS of dimension $d = |S| \le n$ and exponential control-state set $Q$ ($|Q| = |L|^{|S|} \le n^n$) directly to a black-box $\mathrm{EXPSPACE}$ VAS-coverability algorithm gives $\mathrm{EXPSPACE}(|Q|) = 2\text{-}\mathrm{EXPSPACE}(n)$. Opening the Rackoff (1978) [3] induction directly for VASS (cf. Rosier–Yen 1986 [4]), the control-state count $r := |Q|$ enters **only logarithmically** as $\log_2 r = O(n \log n)$, while the factorial factor $(d + 1)!$ depends only on the linear dimension $d \le n$ — applying this classical dependence (proved self-contained in Lemma A below) to that product VASS for Lemma 4 and to our direct simultaneous VASS $\mathcal{V}_{S,\leftrightarrow}$ for Lemma 7 yields nondeterministic space $2^{O(n \log n)} \cdot \mathrm{poly}(|\mathcal{A}| + |\mathrm{Safe}|) \subseteq \mathrm{EXPSPACE}$, and hence deterministic $\mathrm{EXPSPACE}$ by Savitch's theorem [5].

*(Note: We give a completely self-contained proof of the Rackoff-for-VASS length bound below so no external constant or encoding theorem is needed.)*

---

## Lemma A (Self-Contained Rackoff-for-VASS Coverability Bound)

Let $\mathcal{V} = (Q, d, \Delta)$ be a $d$-dimensional Vector Addition System with States ($d \ge 0$), with finite control-state set $Q$ of size $r := |Q| \ge 1$, transition set $\Delta \subseteq Q \times \{-W, \dots, W\}^d \times Q$ ($W \ge 1$), an initial configuration $(q_0, \vec{x}_0) \in Q \times \mathbb{Z}^d$, and a target control state $q_{\mathrm{tgt}} \in Q$.

For any subset of coordinates $I \subseteq \{1, \dots, d\}$, an **$I$-covering path** from $(q_0, \vec{x}_0)$ to $q_{\mathrm{tgt}}$ is a sequence of transitions
$$(q_0, \vec{x}_0) \xrightarrow{\vec{z}_1} (q_1, \vec{x}_1) \xrightarrow{\vec{z}_2} \cdots \xrightarrow{\vec{z}_m} (q_m, \vec{x}_m)$$
with $q_m = q_{\mathrm{tgt}}$ and $\vec{x}_t[j] \ge 0$ for all $0 \le t \le m$ and all $j \in I$ (coordinates outside $I$ are unconstrained).

**Lemma A.** *Define $L_0 := r$ and $L_i := r \cdot (W \cdot L_{i-1})^i + L_{i-1}$ for $1 \le i \le d$. For every subset $I \subseteq \{1, \dots, d\}$ of size $i = |I|$ and every $(q_0, \vec{x}_0) \in Q \times \mathbb{Z}^d$ with $\vec{x}_0[j] \ge 0$ for all $j \in I$, if there exists an $I$-covering path from $(q_0, \vec{x}_0)$ to $q_{\mathrm{tgt}}$, then there exists one of length at most $L_i$. Moreover,*
$$\log_2 L_d \le (d + 1)! \cdot (\log_2 r + \log_2 W + 1).$$

*Proof.* By induction on $i = |I|$.

- **Base case ($i = 0$, $I = \emptyset$).** No non-negativity constraints apply. A shortest path in the directed graph $(Q, \Delta)$ from $q_0$ to $q_{\mathrm{tgt}}$ visits no state twice, so its length is at most $r - 1 < r = L_0$.
- **Inductive step ($i - 1 \to i$, $i \ge 1$).** Assume the bound $L_{i-1}$ holds for every subset of size $i - 1$ and every starting configuration non-negative on that subset. Let $\pi = (q_0, \vec{x}_0) \to \dots \to (q_m, \vec{x}_m)$ be a shortest $I$-covering path from $(q_0, \vec{x}_0)$ to $q_{\mathrm{tgt}}$, and set $B_i := W \cdot L_{i-1} \ge 1$.
  - *Case 1:* $\vec{x}_t[j] < B_i$ for all $0 \le t \le m$ and all $j \in I$. Then every pair $(q_t, \vec{x}_t \restriction_I)$ lies in $Q \times \{0, \dots, B_i - 1\}^I$, which has cardinality $r \cdot B_i^i$. Because $\pi$ is shortest, no pair $(q_t, \vec{x}_t \restriction_I)$ repeats (deleting the intervening cycle would keep every coordinate in $I$ unchanged at the splice and preserve non-negativity on $I$, yielding a strictly shorter $I$-covering path). Hence $m + 1 \le r \cdot B_i^i$, so $m < r \cdot B_i^i \le L_i$.
  - *Case 2:* Otherwise, let $t \in \{0, \dots, m\}$ be the **least** index such that $\max_{j \in I} \vec{x}_t[j] \ge B_i$, and fix $j^* \in I$ with $\vec{x}_t[j^*] \ge B_i = W \cdot L_{i-1}$. For every $0 \le s < t$, all coordinates $j \in I$ satisfy $0 \le \vec{x}_s[j] \le B_i - 1$. By minimality of $\pi$, the $t$ pairs $(q_0, \vec{x}_0 \restriction_I), \dots, (q_{t-1}, \vec{x}_{t-1} \restriction_I)$ are pairwise distinct (trivial for $t = 0$), so $t \le r \cdot B_i^i$. Now let $I' := I \setminus \{j^*\}$ ($|I'| = i - 1$). The suffix $\pi[t..m]$ is an $I'$-covering path from $(q_t, \vec{x}_t)$ to $q_{\mathrm{tgt}}$, so by the inductive hypothesis there exists an $I'$-covering path $\sigma$ from $(q_t, \vec{x}_t)$ to $q_{\mathrm{tgt}}$ of length $|\sigma| \le L_{i-1}$. Along $\sigma$, every coordinate $j \in I'$ remains $\ge 0$, and coordinate $j^*$ starts at $\vec{x}_t[j^*] \ge W \cdot L_{i-1}$ and decreases by at most $W$ on each of the at most $L_{i-1}$ steps, hence remains $\ge W \cdot L_{i-1} - W \cdot L_{i-1} = 0$ at every step (including the end). Thus $\pi[0..t] \cdot \sigma$ is a valid $I$-covering path of length $t + |\sigma| \le r \cdot B_i^i + L_{i-1} = L_i$.

*Closed-form bit-length bound.* Let $C := \log_2 r + \log_2 W + 1$. We prove $\log_2 L_i \le (i + 1)! \cdot C$ by induction on $i$:
- Base $i = 0$: $\log_2 L_0 = \log_2 r \le 1! \cdot C$.
- Step $i \ge 1$: since $r, W, L_{i-1}, i \ge 1$, we have $L_i = r (W L_{i-1})^i + L_{i-1} \le 2 r (W L_{i-1})^i$, so
  $$\log_2 L_i \le 1 + \log_2 r + i \log_2 W + i \log_2 L_{i-1} \le i \cdot C + i \cdot i! \cdot C \le (i + 1) \cdot i! \cdot C = (i + 1)! \cdot C,$$
  using $1 + \log_2 r \le i(1 + \log_2 r)$ and $i \le i!$ for all $i \ge 1$. $\square$

**Corollary (Algorithmic Space).** *Given an implicitly represented VASS $\mathcal{V}$ (where indexing $Q$, identifying $q_{\mathrm{tgt}}$, and computing or guessing transitions in $\Delta$ use scratch space at most $s_{\mathrm{impl}}$), deciding whether there exists a $\{1, \dots, d\}$-covering path from $(q_0, \vec{x}_0)$ (with $\vec{x}_0 \in \{0, \dots, E_0\}^d$) to $q_{\mathrm{tgt}}$ is solvable in deterministic space*
$$O\!\left(\bigl((d + 1) \cdot (d + 1)! \cdot (\log_2 r + \log_2 W + 1) + d \log_2(E_0 + 1) + \log_2 r + s_{\mathrm{impl}}\bigr)^2\right).$$

*Proof.* By Lemma A, it suffices to non-deterministically guess a path of length at most $M_d := 2^{(d+1)!(\lceil \log_2 r \rceil + \lceil \log_2 W \rceil + 1)} \ge L_d$ from $(q_0, \vec{x}_0)$ (note $M_d$ is trivially space-constructible in $O(\log_2 M_d)$ bits by computing $(d+1)!(\lceil \log_2 r \rceil + \lceil \log_2 W \rceil + 1)$ in binary and writing a $1$ followed by that many $0$'s), storing only the current state $q \in Q$ ($\lceil \log_2 r \rceil$ bits), the step counter $t \in \{0, \dots, M_d\}$ ($\lceil \log_2(M_d + 1) \rceil = O(\log_2 M_d)$ bits, valid for all $d \ge 0$), and the $d$ current non-negative counter values. Each counter starts at $\le E_0$ and increases by at most $W$ per step, so it never exceeds $E_0 + W \cdot M_d$ ($\lceil \log_2(E_0 + W M_d + 1) \rceil$ bits per counter). Reject immediately if any counter drops below $0$; accept if $q = q_{\mathrm{tgt}}$. Using $s_{\mathrm{impl}}$ scratch space to compute or guess each implicit transition (including any $\Sigma$-letter guess in $O(\log |\Sigma|)$ bits), this runs in non-deterministic space $O((d + 1) \cdot \log_2 M_d + d \log_2(E_0 + 1) + \log_2 r + s_{\mathrm{impl}})$. Applying Savitch's theorem [5] squares the space bound. $\square$

---

## Proof of Part 1 (`Lemma 4` is $\mathrm{EXPSPACE}$-Complete)

Let $\mathcal{A} = \langle L, E \rangle$ be a complete deterministic WA ($n = |L|$, max absolute edge weight $Z$), with lower-bounded safety $\mathrm{Safe}(\ell) = [n(\ell), +\infty)$ for each $\ell \in L$ (let $N := \max_{\ell \in L} |n(\ell)|$), and subset $S \subseteq L$. (If an incomplete deterministic WA is given, simply restrict the VASS transitions in Step 3 to letters $a \in \Sigma$ for which every current location $q_i$ has a defined outgoing $a$-transition; this preserves equivalence for every initial energy $e \ge n(\ell)$ without adding sink locations.)

Recall (*FSTTCS 2014* §2, p. 123 L140–145) that a location-synchronizing word must be **non-empty** ($w \in \Sigma^+$). If $S = \emptyset$, answer **NO** immediately ($\mathrm{loc}(\mathrm{post}(\emptyset, w)) = \emptyset$). If $S = \{\ell_1\}$, answer **YES** iff there exists a letter $a \in \Sigma$ whose unique transition $\ell_1 \xrightarrow{a, z} \ell'$ satisfies $z + n(\ell_1) - n(\ell') \ge 0$ (checked in $O(|\Sigma|)$ time). Otherwise write $S = \{\ell_1, \dots, \ell_k\}$ with $2 \le k \le n$ (any path synchronizing $k \ge 2$ distinct locations automatically has length $\ge 1$, so $w \in \Sigma^+$).

**Step 1 (Energy Shift).** Replace every edge weight $z = w(\ell, a, \ell')$ by $z' := z + n(\ell) - n(\ell')$. For any run $(\ell^{(0)}, e_0) \xrightarrow{a_1} (\ell^{(1)}, e_1) \xrightarrow{a_2} \cdots \xrightarrow{a_m} (\ell^{(m)}, e_m)$, setting $\tilde e_t := e_t - n(\ell^{(t)})$ gives $\tilde e_{t+1} = \tilde e_t + w'(\ell^{(t)}, a_{t+1}, \ell^{(t+1)})$ and $e_t \ge n(\ell^{(t)}) \iff \tilde e_t \ge 0$. Set $W := \max(1, Z + 2N)$; every shifted weight lies in $\{-W, \dots, W\}$, and $\log_2 W = O(\log(Z + N + 2)) = \mathrm{poly}(|\mathcal{A}| + |\mathrm{Safe}|)$.

**Step 2 (Monotonicity in Initial Energy).** Because $\mathcal{A}$ is deterministic, starting from $(\ell, \tilde e)$ with $\tilde e \ge 0$ traverses the exact same sequence of locations as starting from $(\ell, 0)$, with energy at every step equal to the energy from $(\ell, 0)$ plus $\tilde e \ge 0$. Hence a word $w \in \Sigma^+$ location-synchronizes from $\{(\ell, e) : \ell \in S,\, e \in \mathrm{Safe}(\ell)\}$ iff it location-synchronizes from $\{(\ell_1, 0), \dots, (\ell_k, 0)\}$ under $\tilde e \ge 0$.

*(Note: If the problem variant instead specifies a fixed safe initial energy $e_0(\ell) \ge n(\ell)$ for each $\ell \in S$, simply initialize counter $i$ to $\tilde e_0(\ell_i) := e_0(\ell_i) - n(\ell_i) \ge 0$ with $E_0 := \max_i \tilde e_0(\ell_i)$ in the Corollary below; the exact same $\mathrm{EXPSPACE}$ bound holds.)*

**Step 3 (Exact Reduction to a $k$-Dimensional VASS).** Following the product-VASS construction of `LSV-13-15` v3 [1] (pp. 9–10) / Shirmohammadi [2] (Lemma 8.3, pp. 165–166), define $\mathcal{V}_S = (Q, k, \Delta)$ with:
- Control states: $Q := L^k \cup \{q_{\mathrm{tgt}}\}$ (where $q_{\mathrm{tgt}}$ is a fresh state), so $r = n^k + 1 \le n^n + 1$, giving $\log_2 r \le n \log_2 n + 1$.
- Transitions:
  - for every $q = (q_1, \dots, q_k) \in L^k$ and every $a \in \Sigma$, let $q_i \xrightarrow{a, z_i'} q_i'$ be the unique outgoing transition of $q_i$ on $a$ in the shifted automaton; add $(q, (z_1', \dots, z_k'), (q_1', \dots, q_k')) \in \Delta$;
  - for every $\ell \in L$, add $((\ell, \dots, \ell), \vec{0}, q_{\mathrm{tgt}}) \in \Delta$.
- Initial configuration: $((\ell_1, \dots, \ell_k), \vec{0})$.

Clearly $\mathcal{V}_S$ has a $\{1, \dots, k\}$-covering path from $((\ell_1, \dots, \ell_k), \vec{0})$ to $q_{\mathrm{tgt}}$ if and only if $\mathcal{A}$ has a location-synchronizing word from $S$ under $\mathrm{Safe}$ (every transition in the first family simulates one input letter $a \in \Sigma$ synchronously across all $k$ trajectories while enforcing $\tilde e_t[i] \ge 0$, and $q_{\mathrm{tgt}}$ is reached iff all $k$ trajectories occupy the same location $\ell \in L$).

**Step 4 ($\mathrm{EXPSPACE}$ Membership).** Note $\mathcal{V}_S$ is implicitly represented with scratch space $s_{\mathrm{impl}} = \mathrm{poly}(|\mathcal{A}| + |\mathrm{Safe}|)$ (a state $q \in L^k$ takes $k \lceil \log_2 n \rceil$ bits, guessing $a \in \Sigma$ takes $O(\log |\Sigma|)$ bits, and each transition and shifted weight is computed in polynomial time from $\mathcal{A}$ and $\mathrm{Safe}$). Applying the Corollary to Lemma A with $d = k \le n$ ($d \ge 2$), $\log_2 r \le n \log_2 n + 1$, $\log_2 W = \mathrm{poly}(|\mathcal{A}| + |\mathrm{Safe}|)$, and $s_{\mathrm{impl}} = \mathrm{poly}(|\mathcal{A}| + |\mathrm{Safe}|)$ gives deterministic space
$$O\!\left(\bigl((n + 1) \cdot (n + 1)! \cdot (n \log_2 n + \log_2 W + 2) + s_{\mathrm{impl}}\bigr)^2\right) = 2^{O(n \log n)} \cdot \mathrm{poly}(|\mathcal{A}| + |\mathrm{Safe}|) \subseteq \mathrm{DSPACE}\!\left(2^{\mathrm{poly}(|\mathcal{A}| + |\mathrm{Safe}|)}\right) = \mathrm{EXPSPACE}.$$
Combined with $\mathrm{EXPSPACE}$-hardness (*FSTTCS 2014*, Lemma 4), this proves Part 1. $\square$

---

## Proof of Part 2 (`Lemma 7` is $\mathrm{EXPSPACE}$-Complete)

Let $\mathcal{A} = \langle L, E \rangle$ be a complete deterministic WA with $L = L_\to \sqcup L_\leftrightarrow$ (lower-bounded $\mathrm{Safe}(\ell) = [n(\ell), +\infty)$ for $\ell \in L_\to$, trivial $\mathrm{Safe}(\ell) = (-\infty, +\infty)$ for $\ell \in L_\leftrightarrow$), **no back-edges** from $L_\leftrightarrow$ to $L_\to$, and $S \subseteq L$ with $L_\leftrightarrow \subseteq S$.

- If $S = \emptyset$: answer **NO** immediately.
- If $S = \{\ell_1\}$: answer **YES** iff there exists $a \in \Sigma$ that is safe from $(\ell_1, n(\ell_1))$ (for $\ell_1 \in L_\to$: either destination $\ell' \in L_\leftrightarrow$, or $\ell' \in L_\to$ with $z + n(\ell_1) - n(\ell') \ge 0$; for $\ell_1 \in L_\leftrightarrow$: iff $\Sigma \ne \emptyset$).
- If $L_\leftrightarrow = \emptyset$ and $|S| \ge 2$: identical to Part 1 (`EXPSPACE`-complete).
- If $S \cap L_\to = \emptyset$ and $|L_\leftrightarrow| \ge 2$ (so $S = L_\leftrightarrow$): weights play no role, reducing to deterministic finite-automaton synchronization on $L_\leftrightarrow$ (decidable in $\mathrm{NLOGSPACE} \subseteq \mathrm{EXPSPACE}$; every synchronizing word automatically has length $\ge 1$).

Now assume $k := |S \cap L_\to| \ge 1$ and $L_\leftrightarrow \ne \emptyset$. Write $S \cap L_\to = \{\ell_1, \dots, \ell_k\}$. Because there are no back-edges from $L_\leftrightarrow$ to $L_\to$ and $L_\leftrightarrow \subseteq S$ is non-empty, every run starting in $L_\leftrightarrow$ stays in $L_\leftrightarrow$ forever; thus any location-synchronizing word from $S$ must bring **all** runs (both from $S \cap L_\to$ and from $L_\leftrightarrow$) to a single location $\ell_f \in L_\leftrightarrow$. Moreover, once a run starting in $S \cap L_\to$ enters $L_\leftrightarrow$, its energy is permanently unconstrained (and can never return to $L_\to$), so we only need to track its location in $L_\leftrightarrow$ (merging it into a tracked subset $T \subseteq L_\leftrightarrow$!).

Shift weights on edges $(\ell, a, \ell')$ with $\ell, \ell' \in L_\to$ by $z' := z + n(\ell) - n(\ell')$ (so $\mathrm{Safe}(\ell) = [0, +\infty)$ for $\ell \in L_\to$), and set $W := \max(1, Z + 2N)$ where $N := \max_{\ell \in L_\to} |n(\ell)|$. By determinism and monotonicity on $L_\to$ (as in Step 2 of Part 1), it suffices to start every $\ell_i \in S \cap L_\to$ at shifted energy $0$ (and track all locations of $L_\leftrightarrow$ as a subset $T$ with no energy constraint).

Define the $k$-dimensional VASS $\mathcal{V}_{S,\leftrightarrow} = (Q, k, \Delta)$:
- Control states: $Q := \bigl((L_\to \cup \{\bot\})^k \times 2^{L_\leftrightarrow}\bigr) \cup \{q_{\mathrm{tgt}}\}$, where $\bot$ marks that trajectory $i$ has already entered $L_\leftrightarrow$ (and merged into $T$). Thus
  $$r = (|L_\to| + 1)^k \cdot 2^{|L_\leftrightarrow|} + 1 \le (n + 1)^n \cdot 2^n + 1,$$
  so $\log_2 r \le n \log_2(n + 1) + n + 1 = O(n \log n)$.
- Transitions:
  - for each $((q_1, \dots, q_k), T)$ and each $a \in \Sigma$, form $T' := \{\mathrm{succ}(t, a) : t \in T\} \subseteq L_\leftrightarrow$ (all lie in $L_\leftrightarrow$, since there are no back-edges!). For each $i \in \{1, \dots, k\}$:
    - if $q_i = \bot$: set $q_i' := \bot$ and $\Delta_i := 0$;
    - if $q_i \in L_\to$ and $q_i \xrightarrow{a, z_i} \ell' \in L_\to$: set $q_i' := \ell'$ and $\Delta_i := z_i + n(q_i) - n(\ell') \in [-W, W]$;
    - if $q_i \in L_\to$ and $q_i \xrightarrow{a, z_i} \ell' \in L_\leftrightarrow$: set $q_i' := \bot$, add $\ell'$ to $T'$, and set $\Delta_i := 0$ (no safety constraint applies at $\ell' \in L_\leftrightarrow$, while safety at $q_i \in L_\to$ was already enforced by counter $i \ge 0$ before taking the edge!).
    Add $\bigl(((q_1, \dots, q_k), T),\, (\Delta_1, \dots, \Delta_k),\, ((q_1', \dots, q_k'), T')\bigr) \in \Delta$;
  - for every $\ell \in L_\leftrightarrow$, add $\bigl(((\bot, \dots, \bot), \{\ell\}),\, \vec{0},\, q_{\mathrm{tgt}}\bigr) \in \Delta$.
- Initial configuration: $\bigl(((\ell_1, \dots, \ell_k), L_\leftrightarrow),\, \vec{0}\bigr)$.

**Correctness.** At every step $t$ of any run of $\mathcal{V}_{S,\leftrightarrow}$ with $\vec{x}_s[i] \ge 0$ for all $0 \le s \le t$ and $1 \le i \le k$: (i) every trajectory $i$ still in $L_\to$ occupies $q_i \in L_\to$ with exact shifted energy $\vec{x}_t[i] \ge 0$; (ii) every trajectory $i$ that already entered $L_\leftrightarrow$ has $q_i = \bot$, its current location lies in $T$, and its counter stays constant at its non-negative pre-entry value forever; (iii) $T$ equals the exact set of locations currently occupied by all trajectories starting in $L_\leftrightarrow$ plus all trajectories from $S \cap L_\to$ that have already entered $L_\leftrightarrow$. Therefore $q_{\mathrm{tgt}}$ is reachable with all counters $\ge 0$ iff there exists a word $w \in \Sigma^+$ sending all trajectories from $S \cap L_\to$ (staying safe at every step in $L_\to$) and all trajectories from $L_\leftrightarrow$ into a single location $\ell \in L_\leftrightarrow$.

**Complexity.** Since $d = k \le n$ ($d \ge 1$), $\log_2 r = O(n \log n)$, $\log_2 W = \mathrm{poly}(|\mathcal{A}| + |\mathrm{Safe}|)$, and indexing/guessing transitions of $\mathcal{V}_{S,\leftrightarrow}$ (including guessing $a \in \Sigma$ in $O(\log |\Sigma|)$ bits) uses scratch space $s_{\mathrm{impl}} = \mathrm{poly}(|\mathcal{A}| + |\mathrm{Safe}|)$, the Corollary to Lemma A places this problem in
$$\mathrm{DSPACE}\!\left(2^{O(n \log n)} \cdot \mathrm{poly}(|\mathcal{A}| + |\mathrm{Safe}|)\right) \subseteq \mathrm{EXPSPACE}.$$
Combined with $\mathrm{EXPSPACE}$-hardness (*FSTTCS 2014*, Lemma 7), this proves Part 2. $\square$

*(Remark on `Lemma 9` and `Theorem 10` of *FSTTCS 2014*: In the no-back-edge setting of `Lemma 9`, expanding bounded-interval locations $\ell \in L_-$ with $\mathrm{Safe}(\ell) = [n_1(\ell), n_2(\ell)]$ into explicit finite copies $\{(\ell, e) : e \in [n_1(\ell), n_2(\ell)]\}$ yields an exponentially larger automaton of size $N' = 2^{O(|\mathcal{A}| + |\mathrm{Safe}|)}$. Plugging our $\mathrm{EXPSPACE}$ Part 2 into this reduction lowers the upper bound for the no-back-edge `Lemma 9` [note PDF p. 8 L442 has the minor typo $S \subseteq L_\leftrightarrow$ instead of $L_\leftrightarrow \subseteq S$] from $3\text{-}\mathrm{EXPSPACE}$ to $2\text{-}\mathrm{EXPSPACE}$. Note that `Theorem 10` as stated drops the no-back-edge hypothesis and has lower bound $\mathrm{PSPACE}$-hard, so we make no claim regarding `Theorem 10`.)*

---

## Verification

See [verify.py](verify.py) (zero-float exact integer stdlib verification, AST-checked):
- **Suite 1:** Exact verification of the Lemma A recurrence $L_0 = r$, $L_i = r(W L_{i-1})^i + L_{i-1}$ and closed-form bound $\log_2 L_d \le (d+1)!(\log_2 r + \log_2 W + 1)$ across $(n, k, Z_{\mathrm{bits}}, N_{\mathrm{bits}})$ grids, plus exact `EXPSPACE` bit-length bounds for both `Lemma 4` and `Lemma 7`.
- **Suite 2:** Exact ground-truth WA synchronization vs. our shifted VASS $\mathcal{V}_S$ (`Lemma 4`) on *FSTTCS 2014* Fig. 1 and 80 randomized complete deterministic WAs with positive and negative lower bounds $n(\ell) \in [-5, 5]$ (plus incomplete WA completion check).
- **Suite 3:** Exact ground-truth WA synchronization vs. our $\mathcal{V}_{S,\leftrightarrow}$ (`Lemma 7`) on hand-crafted tricky instances (including negative weight `-100` on an $L_\to \to L_\leftrightarrow$ edge!) and 80 randomized no-back-edge WAs with $L_\leftrightarrow \subseteq S$, plus direct executable verification of Lemma A's inductive shortening (real Case-2 splicing on a 2D VASS and a 3D VASS coverability check).
- **Suite 4:** Edge cases (non-empty `w` check for $S = \emptyset$ and singleton $S = \{\ell_1\}$ including unsafe singleton counterexample, $Z = N = 0$ giving $W = 1$, $L_\leftrightarrow = \emptyset$, $S \cap L_\to = \emptyset$, fixed initial energy $e_0(\ell) > n(\ell)$) and zero-float AST audit (`AST_BAD: []`).

---

## References

1. **[DJLMS14]** L. Doyen, L. Juhl, K. G. Larsen, N. Markey, and M. Shirmohammadi, *Synchronizing Words for Weighted and Timed Automata*, *FSTTCS 2014*, *LIPIcs* **29**:121–132, 2014 (`doi:10.4230/LIPIcs.FSTTCS.2014.121`); full version: Research Report **LSV-13-15 (Version 3)**, ENS Cachan, Oct 2014.
2. **[Shi14]** M. Shirmohammadi, *Qualitative analysis of synchronizing probabilistic systems*, PhD thesis, ULB & ENS Cachan, 2014 (`hal:tel-01153942`, Ch. 8, pp. 157–180).
3. **[Rac78]** C. Rackoff, *The covering and boundedness problems for vector addition systems*, *Theoretical Computer Science* **6**(2):223–231, 1978 (`doi:10.1016/0304-3975(78)90036-1`).
4. **[RY86]** L. E. Rosier and H.-C. Yen, *A multiparameter analysis of the boundedness problem for vector addition systems*, *Journal of Computer and System Sciences* **32**(1):105–135, 1986 (`doi:10.1016/0022-0000(86)90006-1`).
5. **[Sav70]** W. J. Savitch, *Relationships between nondeterministic and deterministic tape complexities*, *Journal of Computer and System Sciences* **4**(2):177–192, 1970 (`doi:10.1016/S0022-0000(70)80006-X`).
