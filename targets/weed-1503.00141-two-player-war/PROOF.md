# Two-Player War and Existential Cycling Are $\mathrm{NP}$-Hard

> **Status:** Complete self-contained proof (not yet externally peer-reviewed; not formalized in Lean 4).
> **Target:** [TARGET.md](TARGET.md) — Jonathan Weed, *"Multinational War is Hard"*, `arXiv:1503.00141v3` (2015), `Conclusion`; published version of record: *"17. Multinational War Is Hard"*, in *The Mathematics of Various Entertaining Subjects, Vol. 2* (eds. J. Beineke & J. Rosenhouse, Princeton University Press, 2017, `doi:10.23943/princeton/9780691171920.003.0017`). (This proof was checked against `arXiv:1503.00141v3`; the PUP 2017 chapter body was not separately inspected.)
> **Verification script:** [verify.py](verify.py) (run with `PYTHONHASHSEED=1 .venv/bin/python -B -W error -u targets/weed-1503.00141-two-player-war/verify.py`).

---

## 1. Problem Statements and Main Theorems

### 1.1 Verbatim Rules and Open Problems (`arXiv:1503.00141v3`)

From §2.1 (*Rules of War*, `arxiv_copy_3_2_2015.tex`, lines 46–57):

> "War is traditionally played by two players with a standard 52-card deck. In this paper, we consider a natural generalization to $m$ players with an $n$-card deck. Each card is labeled with a nonnegative number called its *rank*. A card of rank $i$ beats a card of rank $j$ if $i < j$. So, for instance, a card of rank $2$ beats a card of rank $3$, and no cards beat a card of rank $0$.
>
> Play proceeds in rounds. At the beginning of each round, each player reveals the top card in her deck. If one player's card beats all the other players', then she wins all the revealed cards. If, on the other hand, two or more players reveal cards that are at least as good as all other cards on the table, then those players have a *battle*. Each player in a battle puts three more cards on the table and then reveals the fourth card. If one player's fourth card beats all the other players' fourth cards, she wins all the cards played during the round, including those from the battle. Otherwise, the players who revealed the best cards have another battle, and so on. This 'repeated battle' dynamic will be used extensively in our reduction.
>
> Finally, we note that we imagine War in this context as a game of perfect information: every player knows the arrangement of every other player's deck at all times."

From §4 (*Conclusion*, `arxiv_copy_3_2_2015.tex`, lines 347–355):

> "In particular, the question of whether the game of two-player war is $\mathrm{PSPACE}$-hard is still open. Our reduction relied heavily on the fact that we had an unbounded number of players, and very few of our constructions seem easy to implement in a two-player setting.
>
> The finiteness of War is still not well understood, even in the two-player setting. The problem of deciding whether a certain player can force a configuration to cycle is apparently still open. Moreover, deciding whether a certain configuration can cycle given *some* choice of strategy seems equally difficult except in certain trivial cases."

(Winners return captured cards to the bottom of their deck in any order they choose, and a player who runs out of cards during a draw or battle loses immediately.)

### 1.2 Main Theorems

Let **2P-War** denote the decision problem of determining, given initial decks $(d_1, d_2)$ of nonnegative integer ranks (arbitrary multiplicities allowed), whether Player 1 (`P1`) has a winning strategy against all Player 2 (`P2`) return-order strategies. Let **2P-War-CanCycle** denote the decision problem of determining, given $(d_1, d_2)$, whether there exists a pair of return-order strategies for `(P1, P2)` that produces an infinite game (repeats a deck configuration $(d_1, d_2)$).

- **Theorem A.** *2P-War is $\mathrm{NP}$-hard. More strongly, there is a polynomial-time many-one reduction mapping any $(3, B_2)$-SAT formula $\phi$ with $n$ variables and $m$ clauses to a 2P-War instance $(d_1, d_2)$ with $O(n + m)$ cards and nonnegative integer ranks bounded by $O(n + m)$ such that: (i) if $\phi$ is satisfiable, `P1` forces `P2` to run out of cards against every `P2` strategy (with zero ties after the Destruction phase); (ii) if $\phi$ is unsatisfiable, `P1` runs out of cards against every pair of `(P1, P2)` strategies (strictly before `P2`'s initial deck wraps around).*

- **Theorem B.** *2P-War-CanCycle is $\mathrm{NP}$-hard. There is a polynomial-time many-one reduction mapping any $(3, B_2)$-SAT formula $\phi$ with $n$ variables and $m$ clauses to a 2P-War-CanCycle instance $(d_1, d_2)$ with $O(n + m)$ cards and nonnegative integer ranks bounded by $O(n + m)$ such that: (i) if $\phi$ is satisfiable, there exists a cooperative `(P1, P2)` strategy reaching a strictly periodic, tie-free infinite cycle of exact period $O(n + m)$ (specifically $2(j + k)$ in §5); (ii) if $\phi$ is unsatisfiable, `P1` runs out of cards under every pair of `(P1, P2)` strategies (even cooperative `P2`), strictly before `P2` ever plays a captured card.*

### 1.3 Source Problem and Scope Boundaries

- **Source problem:** $(3, B_2)$-SAT (P. Berman, M. Karpinski, and A. D. Scott, *"Approximation Hardness of Short Symmetric Instances of MAX-3SAT"*, ECCC TR03-049, 2003): every clause contains exactly $3$ distinct variables, and every variable occurs exactly twice positively and twice negatively (so $3m = 4n$ and $m \ge 4$ for every nontrivial instance; our construction works for all $n \ge 1, m \ge 2$ with at most $2$ positive and $2$ negative occurrences per variable).
- **Explicit scope & non-claims:** Both theorems apply to Weed's `MultiWar` rule set restricted to $2$ players (player-chosen return order, perfect information, arbitrary nonnegative integer ranks and multiplicities). **Theorem A** proves $\mathrm{NP}$-hardness of two-player War (partial progress toward Weed's $\mathrm{PSPACE}$-hardness question, which remains open). **Theorem B** directly resolves the $\mathrm{NP}$-hardness of Weed's existential cycling question; forced cycling and `MultiWar` complexity above $\mathrm{PSPACE}$ remain open. Fixed-return-order deterministic War is not addressed.

---

## 2. Shared Base Construction (`O(n + m)` Cards and Ranks)

Let $\phi$ be a formula with variables $x_0, \dots, x_{n-1}$ and clauses $C_0, \dots, C_{m-1}$ ($n \ge 1, m \ge 2$), with at most $2$ positive and $2$ negative occurrences per variable. Set $K := 10n$,
$$k_{05} := \begin{cases} \lfloor (6m - 2)/4 \rfloor, & m \text{ odd}, \\ \lfloor (6m - 4)/4 \rfloor, & m \text{ even}, \end{cases} \qquad \ell_{05} := 6m - (4k_{05} + 1) \in \{1, 3\}, \qquad L_{\mathrm{pot05}} := 2(4k_{05} + 1),$$
$$k_{15} := \lfloor (10m - 1)/4 \rfloor, \qquad \ell_{15} := 10m - (4k_{15} + 1) \in \{1, 3\}, \qquad L_{\mathrm{pot15}} := 2(4k_{15} + 1),$$
$$L_{\mathrm{pot2}} := 2(4m + 1), \qquad \mathrm{pre\_k} := (L_{\mathrm{pot15}} - (4m + 1)) + (L_{\mathrm{pot2}} - 5) = 24m - 2\ell_{15} - 4.$$
*(Check: $10m \equiv 0 \pmod{4}$ for even $m$ gives $\ell_{15} = 3$; $10m \equiv 2 \pmod{4}$ for odd $m$ gives $\ell_{15} = 1$. Also $L_{\mathrm{pot05}} - 6m = 6m - 2\ell_{05} \ge 6$ for all $m \ge 2$.)*

### 2.1 Strict Rank Intervals and Exhaustive Multiplicity Table

Every rank family below occupies a contiguous interval of distinct nonnegative integers, strictly increasing left to right (with every internal index strictly increasing):
$$\mathrm{ZERO}=0 < \mathrm{KILL}=1 < K_{[0..m-1]} < T_{[0..m-1]} < \mathrm{P3B\_KEEP}_{[0..K-1]} < \mathrm{LIT}_{[0..n-1]} < \mathrm{P1\_CF}_{[0..n-1]} < \mathrm{P2\_CF}_{[0..2n-1]}$$
$$< \mathrm{VF}_{[0..m-1]} < \mathrm{VF\_3E}_{[0..5m-1]} < \mathrm{VF\_05} < \mathrm{VF\_15} < \mathrm{VF\_2} < \mathrm{COL\_D}_{[0..6n-1]} < \mathrm{A\_LOW}_{[0..n-1]} < \mathrm{A\_MID}_{[0..n-1]}$$
$$< \mathrm{A\_HI}_{[0..n-1]} < \mathrm{P1\_D}_{[0..4n-1]} < \mathrm{S3A\_D}_{[0..K-1]} < \mathrm{E3C\_D}_{[0..2m-1]} < \mathrm{E3D\_D}_{[0..4m-1]} < \mathrm{R\_REV}$$
$$< U_{[0..3m-1]} < \mathrm{P05\_D}_{[0..3k_{05}-1]} < \mathrm{P15\_D}_{[0..3k_{15}-1]} < \mathrm{P2\_D}_{[0..3m-4]} < \text{(tail ranks)}.$$

**Exhaustive Multiplicity-$\ge 2$ Table.** Every rank *not* listed below has **global multiplicity exactly $1$** in the entire initial game $(P_1, P_2)$ (and hence can never trigger a tie under any strategies):

| Rank | Global multiplicity | Exact locations |
| --- | --- | --- |
| $\mathrm{A\_MID}_i$ ($0 \le i < n$) | $2$ | $1$ in $P_1$ block $i$; $1$ in `P2` Phase 1 block $i$. |
| $\mathrm{LIT}_i$ ($0 \le i < n$) | $3$ | $1$ in `P2` Phase 1 block $i$; $2$ in `P2` Phase 2 block $i$. |
| $T_j$ ($0 \le j < m$) | $|C_j| + 1$ ($4$ for $(3, B_2)$) | Occurrence count in `P2` Phase 2; $1$ in `P2` Pass 1 block $j$. |
| $K_r$ ($0 \le r < m$) | $2$ | $1$ in `P2` Pass 1 block $r$; $1$ in `P2` Pass 2. |
| $\mathrm{R\_REV}$ | $3m + k_{05} + k_{15}$ | $3m$ in Phase `3e`; $k_{05}$ at $0 \bmod 4$ in Pass `0.5`; $k_{15}$ at $0 \bmod 4$ in Pass `1.5`. |
| $\mathrm{KILL} = 1$ | $10n + \ell_{05} + (L_{\mathrm{pot05}} - 6m) + \ell_{15} + \mathrm{pre\_k}$ (+ $r_{\mathrm{rem}}$ in Thm B) | `3b`, trailing Pass `0.5`/`1`/`1.5`, `pre_k` (+ `r_rem` in Thm B). |
| $\mathrm{ZERO} = 0$ | $3 + 4B$ (Thm A); $3 + 4M_{\mathrm{drain}} + 3B_1$ (Thm B) | Pass 2 ($3$ copies) + Destruction / tail blocks. |
| $\mathrm{DEST\_D}$ *(Thm B only)* | $2B_1 + k_{\mathrm{mg}}$ | $B_1$ blocks ($2$ each) + `M_merge` ($k_{\mathrm{mg}}$ at $0 \bmod 4$). |

*(Every unused `COL_D` padding rank is omitted or has multiplicity $1$; `COL_D` has $6n$ allocated ranks: $2n$ fixed Phase 2 slots plus up to $4n$ padding slots for formulas with fewer than $2$ occurrences per literal. Both constructions satisfy $|P_1| = 5n$, $b_{\mathrm{base}} := |P_{2,\mathrm{base}}| = 45n + 34m + L_{\mathrm{pot05}} + 1 = O(n + m)$, and max rank $= O(n + m)$.)*

### 2.2 Initial Deck `P1` and Base Deck `P2_base`

For each variable $i = 0, \dots, n - 1$, let $(t_{i,1}, t_{i,2})$ and $(s_{i,1}, s_{i,2})$ be the clause-token ranks $T_j$ for the positive and negative occurrences of $x_i$ (padded using distinct fresh $\mathrm{COL\_D}$ ranks if fewer than $2$). Define:
$$P_1 := \sum_{i=0}^{n-1} [\mathrm{A\_MID}_i,\; \mathrm{P1\_D}_{4i},\; \mathrm{P1\_D}_{4i+1},\; \mathrm{P1\_D}_{4i+2},\; \mathrm{A\_LOW}_i] \qquad (|P_1| = 5n).$$
Define $P_{2,\mathrm{base}}$ as the concatenation of the following immutable blocks (drawn strictly left-to-right while $p_{2c} < |P_2|$):

1. **Phase 1 (Assignment, $5n$ cards):** For $i = 0, \dots, n - 1$,
   $[\mathrm{A\_MID}_i,\; \mathrm{LIT}_i,\; \mathrm{P1\_CF}_i,\; \mathrm{P1\_D}_{4i+3},\; \mathrm{A\_HI}_i]$.
2. **Phase 2 (Collection, $10n$ cards):** For $i = 0, \dots, n - 1$ (using fresh $\mathrm{COL\_D}$ ranks at offsets $3, 8$),
   $[\mathrm{LIT}_i,\; t_{i,1},\; t_{i,2},\; \mathrm{COL\_D},\; \mathrm{P2\_CF}_{2i},\; \mathrm{LIT}_i,\; s_{i,1},\; s_{i,2},\; \mathrm{COL\_D},\; \mathrm{P2\_CF}_{2i+1}]$.
3. **Phase 3a–3e (Picker and $2 \to 4 \to 8 \to 6$ expander, $3K + 14m$ cards):**
   - `3a`: $[\mathrm{S3A\_D}_0, \dots, \mathrm{S3A\_D}_{K-1}]$ ($K$ distinct ranks).
   - `3b`: $[\mathrm{P3B\_KEEP}_0, \mathrm{KILL}, \mathrm{P3B\_KEEP}_1, \mathrm{KILL}, \dots, \mathrm{P3B\_KEEP}_{K-1}, \mathrm{KILL}]$.
   - `3c`: $[\mathrm{E3C\_D}_0, \dots, \mathrm{E3C\_D}_{2m-1}]$.
   - `3d`: $[\mathrm{E3D\_D}_0, \dots, \mathrm{E3D\_D}_{4m-1}]$.
   - `3e`: $m - 1$ blocks of $[\mathrm{R\_REV}, \mathrm{R\_REV}, *, *, \mathrm{R\_REV}, *, *, *]$, followed by an $8$-card final block identical to the above if $m$ is odd, or $[\mathrm{R\_REV}, *, *, *, \mathrm{R\_REV}, *, \mathrm{R\_REV}, *]$ if $m$ is even, where the $5m$ entries marked $*$ are the distinct ranks $\mathrm{VF\_3E}_0, \dots, \mathrm{VF\_3E}_{5m-1}$.
4. **Pass 0.5 (Neutral $\mathrm{R\_REV}$-battle pot merger, $6m$ cards):**
   $$\sum_{t=0}^{k_{05}-1} [\mathrm{R\_REV},\; \mathrm{P05\_D}_{3t},\; \mathrm{P05\_D}_{3t+1},\; \mathrm{P05\_D}_{3t+2}] + [\mathrm{VF\_05}] + [\mathrm{KILL}]^{\ell_{05}}.$$
5. **Pass 1 (Descending clause check, $L_{\mathrm{pot05}}$ cards):** For $r = m - 1, \dots, 0$,
   $$[T_r,\; K_r,\; U_{3r+2},\; U_{3r+1},\; \mathrm{VF}_r,\; U_{3r}],$$
   followed by $[\mathrm{KILL}]^{L_{\mathrm{pot05}} - 6m}$.
6. **Pass 1.5 (Neutral $\mathrm{R\_REV}$-battle pot merger, $10m$ cards):**
   $$\sum_{t=0}^{k_{15}-1} [\mathrm{R\_REV},\; \mathrm{P15\_D}_{3t},\; \mathrm{P15\_D}_{3t+1},\; \mathrm{P15\_D}_{3t+2}] + [\mathrm{VF\_15}] + [\mathrm{KILL}]^{\ell_{15}}.$$
7. **Pass 2 (Single uninterrupted $m$-fold AND-chain, $4m + 1$ cards):**
   $$[K_0, 0, 0, 0] + \sum_{r=1}^{m-1} [K_r,\; \mathrm{P2\_D}_{3r-3},\; \mathrm{P2\_D}_{3r-2},\; \mathrm{P2\_D}_{3r-1}] + [\mathrm{VF\_2}].$$

---

## 3. Shared Completeness and Unconditional Soundness Through `pre_k`

Let $p_{2c}$ count cards drawn from `P2` so far ($+1 + 4\cdot\mathrm{bat}$ per round). While $p_{2c} < |P_2|$, `P2` draws solely from its initial deck, independent of `P2`'s return-order strategy.

### 3.1 Lemma 1 (On-Path SAT Strategy Through `pre_k`)

*If $\alpha = (\alpha_0, \dots, \alpha_{n-1})$ satisfies $\phi$, then against every `P2` strategy, `P1` has a legal return-order strategy reaching $p_{2c} = b_{\mathrm{base}} + \mathrm{pre\_k}$ holding exactly $5$ cards $[0, 0, \mathrm{VF\_2}, \mathrm{P2\_D}_0, 0]$, with `P2` holding zero copies of $0$ and having drawn exclusively from its initial deck.*

*Proof.* None of the multiplicity-$1$ replacements affect any strict inequality or intentional equality match in the on-path play:
- **Phase 1:** On block $i$, $\mathrm{A\_MID}_i = \mathrm{A\_MID}_i$ (`bat = 1`) resolves by $\mathrm{A\_LOW}_i < \mathrm{A\_HI}_i$ (`P1` wins $10$ cards). Let $H_{\mathrm{lit},i} := [\mathrm{LIT}_i, \mathrm{P1\_D}_{4i}, \mathrm{P1\_D}_{4i+1}, \mathrm{P1\_D}_{4i+2}, \mathrm{P1\_CF}_i]$ and $H_{d,i} := [\mathrm{A\_LOW}_i, \mathrm{A\_MID}_i, \mathrm{A\_MID}_i, \mathrm{A\_HI}_i, \mathrm{P1\_D}_{4i+3}]$. `P1` returns $H_{\mathrm{lit},i} + H_{d,i}$ if $\alpha_i = \mathrm{true}$, else $H_{d,i} + H_{\mathrm{lit},i}$.
- **Phase 2:** Block $i$ of `P2` shares only $\mathrm{LIT}_i$ with pot $i$, and every non-tie consumes $(1, 1)$ while $\mathrm{LIT}_i = \mathrm{LIT}_i$ (resolved by $\mathrm{P1\_CF}_i < \mathrm{P2\_CF}_{2i+b}$) consumes $(5, 5)$. Thus `P1` captures $\{t_{i,1}, t_{i,2}\}$ if $\alpha_i = \mathrm{true}$ and $\{s_{i,1}, s_{i,2}\}$ if $\alpha_i = \mathrm{false}$, exiting with $10n = K$ cards containing every $T_j$ ($0 \le j < m$).
- **Phase 3a–3b:** Every card in `P1` beats every $\mathrm{S3A\_D}_t$ (`bat = 0`). `P1` puts the *first* copy of each $T_j$ ahead of $\mathrm{S3A\_D}_t$ and puts $\mathrm{S3A\_D}_t$ ahead of every other card. In `3b`, each kept pair meets $[\mathrm{P3B\_KEEP}_t, \mathrm{KILL}]$ ($T_j < \mathrm{P3B\_KEEP}_t$, then $\mathrm{S3A\_D} > \mathrm{KILL}$), and each discarded pair loses both rounds (`bat = 0`). `P1` exits `3b` with $2m$ cards: $m$ pairs $\{T_{\pi(i)}, \mathrm{P3B\_KEEP}\}$ in arbitrary arrival order $\pi$.
- **Phase 3c–3e:** By §2.1, $T < \mathrm{P3B\_KEEP} < \mathrm{VF\_3E} < \mathrm{E3C\_D} < \mathrm{E3D\_D} < \mathrm{R\_REV}$, so `3c` gives $4m$ cards, `3d` gives $8m$ cards, and in `3e` `P1`'s $\mathrm{E3C\_D}$ and $\mathrm{E3D\_D}$ cards lose to $\mathrm{VF\_3E}$ while every card beats $\mathrm{R\_REV}$, yielding $3m$ won pairs ($6m$ cards, all `bat = 0`): $\{T, \mathrm{R\_REV}\}, \{\mathrm{E3D\_D}, \mathrm{R\_REV}\}, \{\mathrm{P3B\_KEEP}, \mathrm{R\_REV}\}$ on each standard block, and $\{T, \mathrm{R\_REV}\}, \{\mathrm{P3B\_KEEP}, \mathrm{R\_REV}\}, \{\mathrm{E3C\_D}, \mathrm{R\_REV}\}$ on the swapped final block for even $m$. For odd $m$, $4k_{05} = 6m - 2$ sits in pair $2$ of block $m - 1$ (holding $\mathrm{P3B\_KEEP}$); for even $m$, $4k_{05} = 6m - 4$ sits in pair $1$ of block $m - 1$ (holding $\mathrm{P3B\_KEEP}$ by the swapped final `3e` block). In each $2$-card pot, `P1` places $\mathrm{R\_REV}$ at the slot divisible by $4$ (for $g < 4k_{05}$), and places $\mathrm{P3B\_KEEP}$ at $g = 4k_{05}$.
- **Pass 0.5:** One uninterrupted $k_{05}$-fold $\mathrm{R\_REV}$-battle resolved by $\mathrm{P3B\_KEEP} < \mathrm{VF\_05}$ captures $\mathrm{pot}_{05}$ of size $L_{\mathrm{pot05}}$, containing all $T_r$, $\ge 3m$ copies of $\mathrm{R\_REV}$, $m$ distinct $\mathrm{P3B\_KEEP}$ cards, and $3k_{05} > m$ dummies of rank $\ge \mathrm{P05\_D}_0 > U_{3m-1}$ (valid for all $m \ge 2$, since $k_{05} \ge 2$ at $m = 2$ gives $3k_{05} = 6 > 2$ and $3k_{05} \ge 3(6m - 6)/4 > m$). `P1` puts $[T_r, \mathrm{R\_REV}^3, \mathrm{P3B\_KEEP}, \mathrm{P05\_D}]$ ($r = m - 1, \dots, 0$) at the front and the remaining $L_{\mathrm{pot05}} - 6m$ cards (all $> \mathrm{KILL}$) behind. Because $\mathrm{pot}_{05}$ is appended after the $\ell_{05}$ unconsumed cards still at the front of $d_1$ from `3e` (all $> \mathrm{KILL}$), the $\ell_{05}$ trailing $\mathrm{KILL}$s sweep those $\ell_{05}$ cards (`bat = 0`), placing the Pass 1 front at $d_1[0]$.
- **Pass 1:** For $r = m - 1, \dots, 0$, `P1` ties $T_r = T_r$ (`bat = 1`, resolved by $\mathrm{P3B\_KEEP} < \mathrm{VF}_r$) and loses $\mathrm{P05\_D} > U_{3r}$ (`bat = 0`), producing $m$ won $10$-card pots ($10m$ cards) containing all $K_r$, $\ge 3m$ copies of $\mathrm{R\_REV}$, and $\ge m$ copies of $\mathrm{P3B\_KEEP}$. Within each pot (global indices $[10t, 10t + 9]$), `P1` places $\mathrm{R\_REV}$ at all $g < 4k_{15}$ divisible by $4$ (at most $3$ per pot), a $\mathrm{P3B\_KEEP}$ card at $g = 4k_{15}$, and $K_r$ at any empty slot $< 4k_{15}$. The $L_{\mathrm{pot05}} - 6m$ trailing $\mathrm{KILL}$s sweep the unused back of $\mathrm{pot}_{05}$ (`bat = 0`).
- **Pass 1.5:** One uninterrupted $k_{15}$-fold $\mathrm{R\_REV}$-battle resolved by $\mathrm{P3B\_KEEP} < \mathrm{VF\_15}$ yields $\mathrm{pot}_{15}$ (size $L_{\mathrm{pot15}}$), arranged with $[K_0, x, x, x, \dots, K_{m-1}, x, x, x, \mathrm{P3B\_KEEP}]$ at the front. The $\ell_{15}$ trailing $\mathrm{KILL}$s sweep the $\ell_{15}$ unconsumed cards at the front of $d_1$ (`bat = 0`).
- **Pass 2 and `pre_k`:** `P1` ties $K_0, \dots, K_{m-1}$ and wins $\mathrm{P3B\_KEEP} < \mathrm{VF\_2}$ (`bat = m`), capturing $\mathrm{pot}_2$ (size $L_{\mathrm{pot2}}$) containing all $3$ zeros, unique $\mathrm{VF\_2}$, and unique $\mathrm{P2\_D}_0$ ($m \ge 2 \implies 3(m-1) \ge 3$). `P1` places $[0, 0, \mathrm{VF\_2}, \mathrm{P2\_D}_0, 0]$ at the end of $\mathrm{pot}_2$. Then `P2`'s $\mathrm{pre\_k} = (L_{\mathrm{pot15}} - (4m + 1)) + (L_{\mathrm{pot2}} - 5)$ copies of $\mathrm{KILL}$ sweep all remaining unconsumed cards of $\mathrm{pot}_{15}$ and $\mathrm{pot}_2$ (`bat = 0`), leaving `P1` with $[0, 0, \mathrm{VF\_2}, \mathrm{P2\_D}_0, 0]$ and `P2` with zero copies of $0$. $\square$

### 3.2 Lemma 2 (Unconditional All-Strategy UNSAT Soundness Through `pre_k`)

*Suppose $\phi$ is unsatisfiable. Under EVERY pair of legal return-order strategies for `(P1, P2)` (including arbitrary reordering across won pots and cooperative `P2`), upon reaching either $|d_1| = 0$ or $p_{2c} = b_{\mathrm{base}} + \mathrm{pre\_k}$, we have: (i) `P1` holds zero copies of $0$ and zero copies of $1$; (ii) every card in $d_1$ has rank $\ge K_0$; (iii) no battle is in progress; and (iv) $|d_1| \le 5n + b_{\mathrm{base}}$.*

*Proof.* Assume `P1` does not run out earlier. Since `P2` has not wrapped around, a tie can occur only on ranks in the Exhaustive Multiplicity-$\ge 2$ Table (§2.1).
1. **Phases 1–2:** Each Phase 1 block has a unique repeated rank $\mathrm{A\_MID}_i$ (`bat = 1`, resolved by $\mathrm{A\_LOW}_i < \mathrm{A\_HI}_i$), giving `P1` $n$ disjoint $10$-card pots; pot $i$ holds exactly one $\mathrm{LIT}_i$ and nine multiplicity-$1$ cards (all $> T_{m-1}$). In Phase 2, block $i$ of `P2` shares only $\mathrm{LIT}_i$ with pot $i$, and every token satisfies $T_j < \mathrm{LIT}_i$. Hence `bat <= 1`, exactly $10$ cards are consumed per block regardless of permutation, and pot $i$ captures tokens from $\{t_{i,1}, t_{i,2}\}$ only if $\mathrm{LIT}_i$ sits at offset $0$ (or from $\{s_{i,1}, s_{i,2}\}$ only if $\mathrm{LIT}_i$ sits at offset $5$; any other offset captures zero tokens). Thus `P1` induces a Boolean assignment $\alpha_i := (\text{offset of } \mathrm{LIT}_i = 0)$. Because $\phi$ is unsatisfiable, some clause $C_{r^*}$ is falsified by $\alpha$, so `P1` exits Phase 2 **not mid-battle**, with **zero copies of $T_{r^*}$**, **zero copies of any $K_r, 0, 1$**, and all cards $\ge T_0$.
2. **Phases 3a–3e and Pass 0.5:** None of these slices contain any $T_j, K_r, 0$, or $1$. By the table in §2.1, **every** card in `3a`, `3b` (except $\mathrm{KILL} = 1$), `3c`, and `3d` has global multiplicity $1$. Since `P1` holds no card $\le 1$, **zero ties occur anywhere in `3a`, `3b`, `3c`, or `3d`** (even if $|d_1| < K$ and `P1` wraps around!). In `3e` and Pass `0.5`, the **only** rank with multiplicity $\ge 2$ (other than $\mathrm{KILL}$) is $\mathrm{R\_REV}$, while every $\mathrm{VF\_3E}_t$, $\mathrm{P05\_D}_t$, and $\mathrm{VF\_05}$ has global multiplicity $1$. Consider any $\mathrm{R\_REV} = \mathrm{R\_REV}$ tie at any position in `3e` or Pass `0.5`: subsequent reveal cards step forward by $+4$, and the battle terminates immediately whenever a reveal hits a multiplicity-$1$ card. In particular, the three cards immediately preceding $\mathrm{VF\_05}$ in Pass `0.5` (offsets $4k_{05} - 3, 4k_{05} - 2, 4k_{05} - 1$) are distinct multiplicity-$1$ cards $\mathrm{P05\_D}_t$, so **no battle can jump over $\mathrm{VF\_05}$** (even for odd $m$ with $\ell_{05} = 1$!). Thus every battle started in `3e` or Pass `0.5` resolves at or before $\mathrm{VF\_05}$ (never swallowing $\mathrm{VF\_05}$ face-down). Finally, all $\ell_{05} \in \{1, 3\}$ trailing $\mathrm{KILL}$s beat every card in $d_1$ (`bat = 0`). Hence `P1` enters Pass 1 **not mid-battle**, with zero copies of $T_{r^*}, K_r, 0, 1$, and all cards $\ge T_0$.
3. **Pass 1:** By downward induction on $r = m - 1, \dots, 0$, before block $r$ every card in $d_1$ is either $\ge T_0$ or in $\{K_{m-1}, \dots, K_{r+1}\}$ (each of multiplicity $\le 1$), with $0$ copies of $T_{r^*}$ (if $r \ge r^*$), $0$ copies of $K_r, \dots, K_0, 0, 1$, $0$ copies of $U_j$ for all $j \le 3r + 2$, and $0$ copies of $\mathrm{VF}_j$ for all $j \le r$, and no battle is in progress. At offset $0$ ($T_r$): if $c_1 \neq T_r$ (`bat = 0`), then `P1` next faces $K_r$ with $\min(d_1) \ge K_{r+1} > K_r$, so `P2` wins $K_r$ (`bat = 0`). If $c_1 = T_r$ (possible only when $r \neq r^*$), then `bat = 1` resolves immediately at the multiplicity-$1$ card $\mathrm{VF}_r$, putting at most one copy of $K_r$ into $d_1$. In either case, $U_{3r+2}, U_{3r+1}, \mathrm{VF}_r, U_{3r}$ all have global multiplicity $1$, so no further tie occurs. After block $0$, all $L_{\mathrm{pot05}} - 6m \ge 6$ trailing $\mathrm{KILL}$s beat every card in $d_1$ (`bat = 0`, since $\min(d_1) \ge K_0 > 1$).
4. **Pass 1.5:** Contains zero $K_r, 0, 1$; the only repeated rank besides $\mathrm{KILL}$ is $\mathrm{R\_REV}$, while every $\mathrm{P15\_D}_t$ and $\mathrm{VF\_15}$ has global multiplicity $1$. Hence no tie occurs at offsets $4k_{15} - \{3, 2, 1\}$, no battle can swallow or jump over $\mathrm{VF\_15}$ (even for odd $m$ with $\ell_{15} = 1$), and all $\ell_{15} \in \{1, 3\}$ trailing $\mathrm{KILL}$s beat every card in $d_1$ (`bat = 0`).
5. **Pass 2 and `pre_k`:** `P1` enters **not mid-battle**, with $\le 1$ copy of each $K_r$, $0$ copies of $K_{r^*}$, $0$ copies of $0, 1$, and all cards $\ge K_0$ (while every $\mathrm{P2\_D}_t$ and $\mathrm{VF\_2}$ has multiplicity $1$). Inductively, if `P1` ties $K_0, \dots, K_{j-1}$ (requiring $j - 1 < r^*$), all $j$ cards sit face-down in the ongoing pot, so every remaining card in $d_1$ is $\ge K_j$. At $t = 4j$: if $j < r^*$ and $c_1 > K_j$, `P2` sweeps all three $0$s (immediately if $j \ge 1$, or on $t = 1, 2, 3$ if $j = 0$ since $0 \notin d_1$). At $j = r^*$, $K_{r^*} \notin d_1$ forces $c_1 > K_{r^*}$, so `P2` sweeps all three $0$s. Any subsequent battle resolves at multiplicity-$1$ $\mathrm{VF\_2}$, leaving `P1` **not mid-battle** with $0$ copies of $0, 1$ and all cards $\ge K_0$. By card conservation (`P1` started with $5n$ cards and `P2` has played $b_{\mathrm{base}}$ cards before `pre_k`), $|d_1| \le 5n + b_{\mathrm{base}}$ unconditionally (and `pre_k` $\mathrm{KILL}$s only decrease $|d_1|$ further with `bat = 0`). $\square$

---

## 4. Proof of Theorem A (`NP`-Hardness of 2P-War)

Set $S := \lceil \log_2 \max(4, 5n + b_{\mathrm{base}} + \mathrm{pre\_k}) \rceil$ and $B := 2^S - 1$, assign distinct multiplicity-$1$ ranks $\mathrm{P2\_D}_{3m-4} < \mathrm{DEST\_D}_0 < \dots < \mathrm{DEST\_D}_{B-1}$, and set
$$P_{2,A} := P_{2,\mathrm{base}} + [\mathrm{KILL}]^{\mathrm{pre\_k}} + \sum_{t=0}^{B-1} [0, 0, 0, 0, \mathrm{DEST\_D}_t].$$
Both total card count $5n + b_{\mathrm{base}} + \mathrm{pre\_k} + 5(2^S - 1)$ and max rank $\mathrm{DEST\_D}_{B-1}$ are $O(n + m)$.

- **Completeness ($\phi$ SAT $\implies$ `P1` wins against every `P2` strategy):**
  By Lemma 1, `P1` reaches $p_{2c} = b_{\mathrm{base}} + \mathrm{pre\_k}$ holding $[0, 0, \mathrm{VF\_2}, \mathrm{P2\_D}_0, 0]$ before `P2` wraps around. On each block $t = 0, \dots, B - 1$, `P1` plays $[0, x_1, x_2, x_3, 0]$ vs $[0, 0, 0, 0, \mathrm{DEST\_D}_t]$ (`w = 1, bat = 1`), placing $0$ at pot offsets $\{0, 4, 5, 9\}$. Thus `P1` reaches $p_{2c} = |P_{2,A}|$ with zero `P2` wins during Destruction, $z_1 = 3 + 4B = 4 \cdot 2^S - 1$ copies of $0$, and $\mathrm{nz}_1 = 2 + B = 2^S + 1$ non-zero cards $\{\mathrm{VF\_2}, \mathrm{P2\_D}_0, \mathrm{DEST\_D}_0, \dots, \mathrm{DEST\_D}_{B-1}\}$ — every single one of **global multiplicity $1$**. Meanwhile `P2` holds zero copies of $0$ and, by card conservation, $|d_2| \le 5n + b_{\mathrm{base}} + \mathrm{pre\_k} - 5$. Hence
  $$z_1 - (|d_2| + \mathrm{nz}_1) \ge (3 \cdot 2^S - 2) - (5n + b_{\mathrm{base}} + \mathrm{pre\_k} - 5) \ge 2 \cdot 2^S + 3 > 0.$$
  From $p_{2c} = |P_{2,A}|$ onward, `P1` uses the trivial rule $\mathrm{ret}_1(\mathrm{pot}) = \mathrm{pot}$. During `P1`'s traversal of its $z_1 + \mathrm{nz}_1$ cards, zero ties can occur (since $0 \notin d_2$ and every non-zero card in $d_1$ has global multiplicity $1$, disappearing from `P1` if ever lost). Each of the $z_1$ rounds with $c_1 = 0$ is won by `P1` ($\Delta |d_2| = -1$), and each of the $\mathrm{nz}_1$ non-zero rounds raises $|d_2|$ by at most $+1$. If $d_2$ did not reach $0$ earlier, after $z_1 + \mathrm{nz}_1$ rounds we would have $|d_2| \le |d_2|_0 + \mathrm{nz}_1 - z_1 < 0$, contradiction.

- **Soundness ($\phi$ UNSAT $\implies$ `P1` loses against every `(P1, P2)` strategy):**
  By Lemma 2, if `P1` reaches `pre_k`, `P1` is not mid-battle, holds zero copies of $0, 1$, and zero copies of any $\mathrm{DEST\_D}_t$ (multiplicity $1$), and has $|d_1| \le 5n + b_{\mathrm{base}}$. Every block $[0, 0, 0, 0, \mathrm{DEST\_D}_t]$ has zero ties (`bat = 0`), costs `P1` four cards on the $0$s, and returns at most one $\mathrm{DEST\_D}_t$, giving net $\Delta |d_1| \le -3$ per block. Since $3B = 3(2^S - 1) > 5n + b_{\mathrm{base}} \ge |d_1|$, `P1` reaches $|d_1| = 0$ strictly before $p_{2c} = |P_{2,A}|$ (zero stolen $0$s, zero `P2` wrap-around). $\square$

---

## 5. Proof of Theorem B (`NP`-Hardness of Q2(b) Existential Cycling)

Set $M_{\mathrm{drain}} := 5n + b_{\mathrm{base}}$. Define the exact closed-form counts right after `pre_k` on any satisfying assignment:
$$\mathrm{ones}_2 := 10n + \ell_{05} + (L_{\mathrm{pot05}} - 6m) + \ell_{15} + \mathrm{pre\_k}, \qquad \mathrm{ge}_2 := 5n + b_{\mathrm{base}} + \mathrm{pre\_k} - 5 - \mathrm{ones}_2.$$
Expanding $b_{\mathrm{base}} = 45n + 34m + L_{\mathrm{pot05}} + 1$, $L_{\mathrm{pot05}} = 12m - 2\ell_{05}$, and $\mathrm{pre\_k} = 24m - 2\ell_{15} - 4$, all $\ell_{05}$, $\ell_{15}$, and constant terms cancel identically:
$$\mathrm{ge}_2 - \mathrm{ones}_2 = (50n + 34m + L_{\mathrm{pot05}} + \mathrm{pre\_k} - 4) - (20n + 2L_{\mathrm{pot05}} - 12m + 2\ell_{05} + 2\ell_{15} + 2\mathrm{pre\_k}) = 30n + 10m > 0.$$
Choose $B_1$ to be the least integer satisfying $B_1 \ge 3 M_{\mathrm{drain}} + 3$, $3 + 4 M_{\mathrm{drain}} + 3 B_1 \ge \mathrm{ge}_2$, and $4 \mid (M_{\mathrm{drain}} + B_1)$. Set:
$$L_{d1} := 5 + 5(M_{\mathrm{drain}} + B_1) \equiv 1 \pmod{4}, \qquad k_{\mathrm{mg}} := \frac{L_{d1} - 1}{4},$$
$$j := 3 + 4 M_{\mathrm{drain}} + 3 B_1, \qquad m_1' := (2 + M_{\mathrm{drain}} + 2 B_1) + (4 k_{\mathrm{mg}} + 1) = 7 + 6 M_{\mathrm{drain}} + 7 B_1,$$
$$r_{\mathrm{rem}} := (m_1' + \mathrm{ge}_2) - (j + \mathrm{ones}_2), \qquad k := \mathrm{ones}_2 + r_{\mathrm{rem}}.$$
Observe: $m_1' - j = 4 + 2 M_{\mathrm{drain}} + 4 B_1 > 0$; $r_{\mathrm{rem}} = (m_1' - j) + (\mathrm{ge}_2 - \mathrm{ones}_2) > 0$; $m_1' - r_{\mathrm{rem}} - \mathrm{ones}_2 = j - \mathrm{ge}_2 \ge 0$; and $j + k = m_1' + \mathrm{ge}_2$. Assign fresh ranks
$$\mathrm{P2\_D}_{3m-4} < \mathrm{DEST\_U}_{[0..M_{\mathrm{drain}}-1]} < \mathrm{DEST\_D} < U_{\mathrm{mg},[0..3k_{\mathrm{mg}}-1]} < \mathrm{VF\_MG},$$
and set
$$P_{2,B} := P_{2,\mathrm{base}} + [\mathrm{KILL}]^{\mathrm{pre\_k}} + \sum_{t=0}^{M_{\mathrm{drain}}-1}[0,0,0,0,\mathrm{DEST\_U}_t] + [0,\mathrm{DEST\_D},0,0,\mathrm{DEST\_D}]^{B_1} + \sum_{t=0}^{k_{\mathrm{mg}}-1}[\mathrm{DEST\_D}, U_{\mathrm{mg},3t}, U_{\mathrm{mg},3t+1}, U_{\mathrm{mg},3t+2}] + [\mathrm{VF\_MG}] + [\mathrm{KILL}]^{r_{\mathrm{rem}}}.$$
Total card count and max rank are both $O(n + m)$.

- **Soundness ($\phi$ UNSAT $\implies$ no strategy pair cycles):**
  By Lemma 2, for *every* `(P1, P2)` strategy pair (even cooperative `P2`), if `P1` reaches `pre_k`, then `P1` is not mid-battle, holds zero copies of $0, 1$, and zero copies of any multiplicity-$1$ $\mathrm{DEST\_U}_t$, and satisfies $|d_1| \le M_{\mathrm{drain}}$. Each block $[0, 0, 0, 0, \mathrm{DEST\_U}_t]$ reduces $|d_1|$ by at least $3$ with `bat = 0` and zero stolen $0$s or $1$s. Thus `P1` reaches $|d_1| = 0$ strictly before $B_1$ begins (and before `P2` plays a single captured card).

- **Completeness ($\phi$ SAT $\implies$ cooperative `(P1, P2)` enters an exact cycle of period $2(j + k)$):**
  1. **`P2` policy:** Whenever `P2` wins a $2$-card pot containing $1$, `P2` returns $[\ge 2, 1]$ (otherwise any order, e.g., $\ge 2$ before $1$). Throughout Phases `1..pre_k`, `M_drain`, `B_1`, and `M_merge`, `P2` has not wrapped around, holds zero copies of $0$, exactly $\mathrm{ones}_2$ copies of $1$, and exactly $\mathrm{ge}_2$ cards $\ge 2$.
  2. **`M_drain` + `B_1` phase ($M_{\mathrm{drain}} + B_1$ battles, all `w = 1, bat = 1`):** `P1` begins at global index $0$ with $[0, 0, \mathrm{VF\_2}, \mathrm{P2\_D}_0, 0]$. Battle step $t$ ($0 \le t < M_{\mathrm{drain}} + B_1$) consumes $5$-card block $t$ and writes $10$ cards at global slice $[5 + 10t, 14 + 10t]$ (child $5$-blocks $2t + 1$ and $2t + 2$). Let $E := 5(M_{\mathrm{drain}} + B_1)$.
     - For positions $< E$, `P1` puts $0$ at pot offsets $\{0, 4, 5, 9\}$ (maintaining `bat = 1` at every block). During the first $M_{\mathrm{drain}} + 1$ battles of $B_1$ ($t = M_{\mathrm{drain}}, \dots, 2 M_{\mathrm{drain}}$), each pot receives $2$ fresh copies of $\mathrm{DEST\_D}$ from `P2`; `P1` places one $\mathrm{DEST\_D}$ into child offset $\{1, 2, 3\}$ and one into $\{6, 7, 8\}$. Hence every $5$-block of index $\ge 2 M_{\mathrm{drain}} + 1$ enters its battle carrying $\ge 1$ copy of $\mathrm{DEST\_D}$, so every battle step $t \ge 2 M_{\mathrm{drain}} + 1$ receives $\ge 3$ copies of $\mathrm{DEST\_D}$ and $\ge 5$ copies of $0$.
     - The untouched slice $[E, E + L_{d1} - 1]$ starts at $5$-card block $M_{\mathrm{drain}} + B_1$, which is written by battle step
       $$t_{\mathrm{src}} = \left\lfloor \frac{M_{\mathrm{drain}} + B_1 - 1}{2} \right\rfloor \ge \left\lfloor \frac{4 M_{\mathrm{drain}} + 2}{2} \right\rfloor = 2 M_{\mathrm{drain}} + 1$$
       (using $B_1 \ge 3 M_{\mathrm{drain}} + 3$). Thus *every* pot intersecting $[E, E + L_{d1} - 1]$ holds $\ge 3$ copies of $\mathrm{DEST\_D}$ and $\ge 5$ copies of $0$. Since $4 \mid (M_{\mathrm{drain}} + B_1)$ gives $E \equiv 0 \pmod{4}$ and $E + 4k_{\mathrm{mg}} = 2E + 4$, the straddling pot $t_{\mathrm{src}} = (M_{\mathrm{drain}} + B_1)/2 - 1$ on $[E - 5, E + 4]$ needs $2$ zeros at $\{E - 5, E - 1\}$, $2$ copies of $\mathrm{DEST\_D}$ at $\{E, E + 4\}$, and at most $1$ copy of $\mathrm{DEST\_D}$ in $\{E - 4, E - 3, E - 2\}$ (total $\le 3$ copies of $\mathrm{DEST\_D}$ and $2$ zeros), while the final pot on $[2E - 5, 2E + 4]$ needs $2$ copies of $\mathrm{DEST\_D}$ at $\{2E - 4, 2E\}$ and $1$ zero at $2E + 4$, and every intermediate $10$-card slice contains at most $3$ indices $\equiv E \pmod{4}$; hence `P1` legally places $\mathrm{DEST\_D}$ at every $g \in [E, E + 4k_{\mathrm{mg}} - 1]$ with $4 \mid (g - E)$, and places $0$ at $g = E + 4k_{\mathrm{mg}}$.
  3. **Merge battle (`M_merge`):** `P1` ties $\mathrm{DEST\_D} = \mathrm{DEST\_D}$ exactly $k_{\mathrm{mg}}$ times and wins $0 < \mathrm{VF\_MG}$ (`w = 1, bat = k_mg`), sweeping all $L_{d1}$ cards of $d_1$ into one pot $\mathrm{pot}_{\mathrm{mg}}$ containing exactly $j$ zeros and $m_1'$ cards $\ge 2$. Meanwhile $d_2$ consists of the $r_{\mathrm{rem}}$ unplayed $\mathrm{KILL}$s followed by `P2`'s accumulated deck $d_{2,\mathrm{cur}}$ ($\mathrm{ones}_2$ ones and $\mathrm{ge}_2$ cards $\ge 2$).
  4. **Exact alignment inside `ret1(pot_mg)`:** `P1` returns: (a) $r_{\mathrm{rem}}$ cards $\ge 2$ at the front (losing to the $r_{\mathrm{rem}}$ $\mathrm{KILL}$s, appending $[b, 1]^{r_{\mathrm{rem}}}$ to $d_2$); (b) for each $c \in d_{2,\mathrm{cur}}$, a $0$ if $c \ge 2$ ($\mathrm{ge}_2$ zeros) and a card $\ge 2$ if $c = 1$ ($\mathrm{ones}_2$ cards $\ge 2$); (c) the remaining $j - \mathrm{ge}_2 = m_1' - r_{\mathrm{rem}} - \mathrm{ones}_2 \ge 0$ pairs as $[0, b]^{j - \mathrm{ge}_2}$. After the $r_{\mathrm{rem}}$ `KILL` rounds (`w = 2, bat = 0`) and $|d_{2,\mathrm{cur}}|$ alignment rounds (`bat = 0`), `P1` holds $[0, *]^j$ (zeros at even indices, $\ge 2$ at odd indices) and `P2` holds $[*, 1]^k$ ($\ge 2$ at even indices, $1$s at odd indices).
  5. **Perpetual cycle:** With $\mathrm{ret}_1(0, c) = [0, c]$ and $\mathrm{ret}_2(b, 1) = [b, 1]$, every even round is $(0, c)$ (`P1` wins, `bat = 0`) and every odd round is $(b, 1)$ (`P2` wins, `bat = 0`). The $j + k$ cards $\ge 2$ circulate as one FIFO queue, and because $\mathrm{VF\_2}$ (as well as $\mathrm{P2\_D}_0$, etc.) has global multiplicity $1$, $(d_1, d_2)$ repeats with minimal period strictly equal to $2(j + k)$. $\square$

---

## 6. Independent Verification Summary

Command: `PYTHONHASHSEED=1 .venv/bin/python -B -W error -u targets/weed-1503.00141-two-player-war/verify.py` (`exit 0`, `< 5s`):

```text
check1_genuine_b2_unsat_15_20=PASS n=15 m=20
  ThmA m=2: 4/4 EXACT (len(p2)=1490, S=8, max_rank=389)
  ThmA m=3: 8/8 EXACT (len(p2)=2893, S=9, max_rank=717)
  ThmA m=4(3,B2)-SAT: 8/8 EXACT (len(p2)=2955, S=9, max_rank=746)
  ThmA m=6(3,<=2/lit): 3/3 EXACT (len(p2)=5745, S=10, max_rank=1396)
  ThmA m=4_UNSAT: 4/4 EXACT (len(p2)=2910, S=9, max_rank=709)
  ThmA m=20(3,B2)-UNSAT: 10/10 EXACT (len(p2)=22535, S=12, max_rank=5286)
check2_theorem_a_e2e_and_100x2_adv_p2=PASS
check3_adversarial_regressions_and_m4_100_algebra=PASS
  ThmB SAT m=2: LITERAL t=0 -> EXACT CYCLE per=10468==2*(j+k) (M_d=187, B1=565, k_mg=941, r_rem=2718, len(p2)=10458)
  ThmB COOP-UNSAT m=2: 6/6 -> len(d1)==0, 0 stolen 0s/1s, max_p2c=198 < len(p2)=10458
  ThmB SAT m=3: LITERAL t=0 -> EXACT CYCLE per=16036==2*(j+k) (M_d=287, B1=865, k_mg=1441, r_rem=4158, len(p2)=16021)
  ThmB COOP-UNSAT m=3: 9/9 -> len(d1)==0, 0 stolen 0s/1s, max_p2c=325 < len(p2)=16021
  ThmB SAT m=4(3,B2)-SAT: LITERAL t=0 -> EXACT CYCLE per=18376==2*(j+k) (M_d=329, B1=991, k_mg=1651, r_rem=4756, len(p2)=18361)
  ThmB COOP-UNSAT m=4(3,B2)-SAT: 12/12 -> len(d1)==0, 0 stolen 0s/1s, max_p2c=381 < len(p2)=18361
  ThmB COOP-UNSAT m=20(3,B2)-UNSAT: 9/9 -> len(d1)==0, 0 stolen 0s/1s, max_p2c=1975 < len(p2)=92685
check4_theorem_b_verbatim_M_drain_literal_t0_and_coop_unsat=PASS
ALL_CHECKS_PASSED
```

- **Check 1:** Pure-Python exhaustive verification that `GENUINE_B2_UNSAT_15_20` ($n = 15, m = 20$) is syntactically $(3, B_2)$ and unsatisfiable (clauses $0..9$ force $x_1 = 1$; clauses $10..19$ force $x_1 = 0$).
- **Check 2:** Full `step_war_dq` Theorem A verification on $m = 2, 3, 4$ (genuine $(3, B_2)$-SAT), $6$, $4$-UNSAT, and $20$ (genuine $(3, B_2)$-UNSAT), asserting the exact §2.1 multiplicity table on every deck and running `100/100` random adversarial `P2` trials post-Destruction on both $m = 3$ and $m = 4$ (zero ties, zero lost $0$s, `len(d2) == 0`, trivial `ret1(pot) = pot`).
- **Check 3:** Exact Theorem B algebraic identities verified for all $(n, m)$ with $4n = 3m$, $m = 4, 8, \dots, 56$ (including $\ell_{05}, \ell_{15} \in \{1, 3\}$, $\mathrm{ge}_2 - \mathrm{ones}_2 = 30n + 10m > 0$, $m_1' - j = 4 + 2 M_{\mathrm{drain}} + 4 B_1$, $t_{\mathrm{src}} \ge 2 M_{\mathrm{drain}} + 1$), plus adversarial wrap-around replays across `3a->3b`, `3b`, odd $m = 3$ Pass `0.5`, and even $m = 4$ Pass `0.5`/`1.5`: zero `KILL`s stolen, zero `VF_05`/`VF_15` swallowed, zero boundary crossings.
- **Check 4:** Verbatim `M_drain = 5n + b_base` and $B_1 \ge 3 M_{\mathrm{drain}} + 3$ Theorem B verification from $t = 0$ to exact repeated deck pair `(d1, d2)` with exact minimal period $2(j + k)$ on $m = 2, 3, 4$ (genuine $(3, B_2)$-SAT), plus cooperative-`P2` UNSAT termination on `27/27` falsifying assignments ($m = 2, 3, 4$) and `9/9` sampled trials on $m = 20, n = 15$ (`len(d1) == 0`, zero stolen $0$s/$1$s, `max_p2c = 1975 < len(p2) = 92685`).
