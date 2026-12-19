# All `8` Remaining $\mathsf{S}$-Without-$\mathsf{U}$ Affine LTL Fragments over $\mathcal{L}$ Are $\mathsf{PSPACE}$-Complete

## Main Theorem

Let $\mathcal{L} := [\{\oplus, 1\}]$ be the clone of all affine Boolean functions, and consider LTL satisfiability $\mathrm{SAT}(M, B)$ as defined in Bauland, Schneider, Schnoor, Schnoor, and Vollmer (*The Complexity of Generalized Satisfiability for Linear Temporal Logic*, `ECCC TR06-153`, 2006; *FoSSaCS* 2007, `doi:10.1007/978-3-540-71389-0_5`; *LMCS* **5**(1):1, 2009, `doi:10.2168/LMCS-5(1:1)2009`; `arXiv:0812.4848v3`): a structure is $S = (s, V, \xi)$ with $s = (s_t)_{t \in \mathbb{N}}$, $\xi : \{s_t : t \in \mathbb{N}\} \to 2^V$, and $\varphi \in \mathrm{SAT}(M, B)$ iff there exist $S$ and $k \in \mathbb{N}$ such that $(S, s_k) \models \varphi$. Recall the non-strict (reflexive) semantics of `Since`:
$$(S, s_t) \models \alpha \mathbin{\mathsf{S}} \beta \iff \exists r \in \{0, \dots, t\}:\; (S, s_r) \models \beta \;\land\; \forall q \in (r, t]:\; (S, s_q) \models \alpha.$$
Our earlier **Report `#158`** (`targets/bauland-0812.4848-ltl-sat-affine/`) proved exact completeness for `26/60` open affine cells (`6` $\mathsf{NP}$-complete pure-future cells and `16` $\mathsf{PSPACE}$-complete $\mathsf{U}$-containing cells over $\mathcal{L}$, plus `4` $\mathsf{NP}$-complete cells over $\mathcal{L}_0$), leaving **`8` cells of the $\mathcal{L}$-row open**: all $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{S}\}$ with $\mathsf{S} \in M$.

**Theorem 1.** *For every finite set of Boolean functions $B$ with $[B] = \mathcal{L}$ and every $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$ with $\mathsf{S} \in M$ (in particular all **`8` previously open $\mathsf{S}$-without-$\mathsf{U}$ subsets**: $\{\mathsf{S}\}, \{\mathsf{S}, \mathsf{X}\}, \{\mathsf{S}, \mathsf{F}\}, \{\mathsf{S}, \mathsf{G}\}, \{\mathsf{S}, \mathsf{F}, \mathsf{X}\}, \{\mathsf{S}, \mathsf{G}, \mathsf{X}\}, \{\mathsf{S}, \mathsf{F}, \mathsf{G}\}, \{\mathsf{S}, \mathsf{F}, \mathsf{G}, \mathsf{X}\}$), $\mathrm{SAT}(M, B)$ is **$\mathsf{PSPACE}$-complete**.*

Combined with Report `#158` (and the known $\mathsf{P}$ results for $M \in \{\emptyset, \{\mathsf{X}\}\}$), this completes **100% (`30/30` cells) of the $\mathcal{L}$-row** of Table 3 in `arXiv:0812.4848v3`!

*(Upper bound: $\mathrm{SAT}(M, B) \in \mathsf{PSPACE}$ is Lemma 3.1(1) of `arXiv:0812.4848v3`. It suffices to prove $\mathsf{PSPACE}$-hardness for the minimal fragment $M = \{\mathsf{S}\}$ over any finite $B$ with $[B] = \mathcal{L}$.)*

---

## Step 1: Finite-Horizon Min-Time Engine in $\mathcal{L}(\{\mathsf{S}\}, \{\oplus, 1\})$

Write $\mathsf{P}\alpha := 1 \mathbin{\mathsf{S}} \alpha$ (so $(S, s_t) \models \mathsf{P}\alpha \iff \exists r \in \{0, \dots, t\},\; \alpha(r) = 1$). Fix any structure $S$ and any evaluation index $k \in \mathbb{N}$. Call a formula $A$ **suffix-monotone on $[0, k]$** if there exists a (unique) index $R_A \in \{-1, 0, \dots, k\}$ such that
$$\forall t \in \{0, \dots, k\}:\quad A(t) = 1 \iff k - t \le R_A \iff t \ge k - R_A.$$
Equivalently, setting $t_A := k - R_A \in \{0, \dots, k, k + 1\}$ (with $R_A = -1 \iff A \equiv 0$ on $[0, k]$, and for $A = \mathsf{P}a$ we have **$t_A = \min\{t \in [0, k] : a(t) = 1\}$** whenever $A \not\equiv 0$ on $[0, k]$, because $\mathsf{P}a(t) = 1 \iff t \ge \min\{r \le k : a(r) = 1\}$!), the map $t \mapsto k - t$ identifies $\mathsf{P}$ on $[0, k]$ with finite-horizon $\mathsf{F}$ on $[0, k]$.

Define:
$$L_{\mathsf{S}}(A, B) \;:=\; A \oplus \mathsf{P}\bigl(B \oplus \mathsf{P}(A \oplus B)\bigr), \qquad \mathrm{STAMP}_{\mathsf{S}}(Y, z) \;:=\; Y \oplus \mathsf{P}(z) \oplus \mathsf{P}(Y \oplus z).$$

**Lemma 1 (Exact strict-order comparator).** *For any two suffix-monotone formulas $A, B$ on $[0, k]$, $L_{\mathsf{S}}(A, B)$ is suffix-monotone on $[0, k]$ and equals $A$ if $R_A < R_B$, and $0$ if $R_A \ge R_B$. In particular, $L_{\mathsf{S}}(A, B)(k) = 1 \iff 0 \le R_A < R_B \le k$ (equivalently, $0 \le t_B < t_A \le k$).*

*Proof.* Change coordinates $r := k - t \in \{0, \dots, k\}$, so $A(r) = \mathbf{1}_{r \le R_A}$ and $B(r) = \mathbf{1}_{r \le R_B}$, and $\mathsf{P}\beta(r) = \bigvee_{r' = r}^k \beta(r')$.
- If $R_A = R_B$: $A \oplus B \equiv 0$, $\mathsf{P}(A \oplus B) \equiv 0$, $\mathsf{P}B = B = A$, so $L_{\mathsf{S}}(A, B) = A \oplus A \equiv 0$.
- If $R_A < R_B$: $(A \oplus B)(r) = \mathbf{1}_{R_A < r \le R_B}$, which equals $1$ at $R_B$ and $0$ for all $r \in (R_B, k]$. Thus $\mathsf{P}(A \oplus B) = B$, so $B \oplus \mathsf{P}(A \oplus B) \equiv 0$, giving $L_{\mathsf{S}}(A, B) = A$.
- If $R_A > R_B$: symmetrically $\mathsf{P}(A \oplus B) = A$, so $B \oplus \mathsf{P}(A \oplus B) = A \oplus B$, $\mathsf{P}(A \oplus B) = A$, giving $L_{\mathsf{S}}(A, B) = A \oplus A \equiv 0$.

At $t = k$ ($r = 0$), $A(k) = 1 \iff R_A \ge 0$, so $L_{\mathsf{S}}(A, B)(k) = 1 \iff 0 \le R_A < R_B \le k$. $\square$

**Lemma 2 (Triple-ordering formula).** *For any formulas $b, p_{\mathrm{acc}}, p_{\mathrm{start}}$ on $S$, set*
$$Y(b) \;:=\; L_{\mathsf{S}}\bigl(\mathsf{P}b,\; L_{\mathsf{S}}(\mathsf{P}p_{\mathrm{acc}},\, \mathsf{P}p_{\mathrm{start}})\bigr).$$
*Then $Y(b)$ is suffix-monotone on $[0, k]$; it equals $\mathsf{P}b$ if $0 \le R_{\mathsf{P}b} < R_{\mathsf{P}p_{\mathrm{acc}}} < R_{\mathsf{P}p_{\mathrm{start}}} \le k$ (equivalently, $0 \le \min_k p_{\mathrm{start}} < \min_k p_{\mathrm{acc}} < \min_k b \le k$, with all three sets nonempty in $[0, k]$), and equals $0$ identically on $[0, k]$ otherwise.*

*Proof.* Apply Lemma 1 to $(\mathsf{P}p_{\mathrm{acc}}, \mathsf{P}p_{\mathrm{start}})$ and then to $(\mathsf{P}b, L_{\mathsf{S}}(\mathsf{P}p_{\mathrm{acc}}, \mathsf{P}p_{\mathrm{start}}))$. Note that if $\mathsf{P}b \equiv 0$ ($R = -1$), the output is also $0$. $\square$

**Lemma 3 (Timestamping).** *On $[0, k]$:*
1. *(Soundness)* *If $Y \equiv 0$ on $[0, k]$, then $\mathrm{STAMP}_{\mathsf{S}}(Y, z) \equiv 0$ and $\mathsf{P}(\mathrm{STAMP}_{\mathsf{S}}(Y, z)) \equiv 0$ on $[0, k]$.*
2. *(Completeness)* *If $Y$ is suffix-monotone on $[0, k]$ with $R_Y \ge j$ (for some integer $j \in \{1, \dots, k\}$) and $z(t) = \mathbf{1}_{t = k - (j - 1)}$, then $\mathsf{P}(\mathrm{STAMP}_{\mathsf{S}}(Y, z))(t) = \mathbf{1}_{k - t \le j - 1}$ (i.e., exact death time $j - 1$ in the $r = k - t$ coordinate).*

*Proof.* (1) $0 \oplus \mathsf{P}z \oplus \mathsf{P}z \equiv 0$. (2) In coordinate $r := k - t \in \{0, \dots, k\}$: $Y(r) = \mathbf{1}_{r \le R_Y}$ with $R_Y \ge j$ and $z(r) = \mathbf{1}_{r = j - 1}$.
- For $r \le j - 1$: $Y(r) = 1$, $\mathsf{P}z(r) = 1$, and at $r' = j \in (r, k]$ we have $Y(j) = 1$ and $z(j) = 0$, so $\mathsf{P}(Y \oplus z)(r) = 1$. Sum $= 1 \oplus 1 \oplus 1 = 1$.
- For $j \le r \le R_Y$: $Y(r) = 1$, $\mathsf{P}z(r) = 0$, and $(Y \oplus z)(r) = 1$, so $\mathsf{P}(Y \oplus z)(r) = 1$. Sum $= 1 \oplus 0 \oplus 1 = 0$.
- For $r > R_Y$: $Y(r) = \mathsf{P}z(r) = \mathsf{P}(Y \oplus z)(r) = 0$. Sum $= 0$. $\square$

**Lemma 4 (Polynomial-size strict-chain tree).** *For $l \ge 0$ and suffix-monotone $W_1, \dots, W_{2^l}$ on $[0, k]$, define $T_0(W_1) := W_1$ and $T_l(W_1, \dots, W_{2^l}) := L_{\mathsf{S}}(T_{l-1}(W_1, \dots, W_{2^{l-1}}), T_{l-1}(W_{2^{l-1}+1}, \dots, W_{2^l}))$. Then:*
1. *(Soundness)* *$T_l(W_1, \dots, W_{2^l})(k) = 1 \implies W_\ell(k) = 1$ for every $\ell \in \{1, \dots, 2^l\}$.*
2. *(Completeness)* *$0 \le R_{W_1} < R_{W_2} < \dots < R_{W_{2^l}} \le k \implies T_l(W_1, \dots, W_{2^l}) = W_1$ (hence value $1$ at $t = k$).*
3. *(Size)* *If $\mathrm{size}(W_\ell) \le C$ for all $\ell$, then $\mathrm{size}(T_l) \le (C + 3) \cdot 4^l$.*

*Proof.* Identical induction on $l$ using Lemma 1 (with $\mathrm{size}(L_{\mathsf{S}}(A, B)) = 2\,\mathrm{size}(A) + 2\,\mathrm{size}(B) + 7$, since $L_{\mathsf{S}}$ uses $3$ $\oplus$-nodes and $2$ $\mathsf{P}\alpha = 1 \mathbin{\mathsf{S}} \alpha$ wrappers of $2$ symbols each; hence $s_l \le 4 s_{l-1} + 7$ gives $s_l \le 4^l C + 7 \cdot (4^l - 1)/3 < (C + 3) \cdot 4^l$). $\square$

**Corollary 1 (Window-invariant compiler).** *Given any list of formulas $b_1, \dots, b_r$ ($r \ge 1$), fresh variables $p_{\mathrm{start}}, p_{\mathrm{acc}}, z_1, \dots, z_r, d_{r+1}, \dots, d_K$ where $K = 2^l + 1 \ge r$ ($l \ge 0$, so $2^l < 2r$ for $r \ge 2$, and $K = 2$ for $r = 1$), define $S_j := \mathsf{P}(\mathrm{STAMP}_{\mathsf{S}}(Y(b_j), z_j))$ for $1 \le j \le r$, $S_j := \mathsf{P}d_j$ for $r < j \le K$, and $P_j := L_{\mathsf{S}}(S_j, S_{j+1})$ for $1 \le j \le 2^l$. Set $\Phi := T_l(P_1, \dots, P_{2^l})$. Then:*
1. *(Size)* *$\mathrm{size}(\Phi) = O\bigl(r^2 \cdot \max_j \mathrm{size}(b_j)\bigr)$ (deterministic polytime / logspace).*
2. *(Soundness)* *If $(S, s_k) \models \Phi$, then $p_{\mathrm{start}}, p_{\mathrm{acc}}, b_1, \dots, b_r$ are all nonempty on $[0, k]$ and satisfy*
   $$\forall j \in \{1, \dots, r\}:\quad 0 \;\le\; t_{\mathrm{start}} \;<\; t_{\mathrm{acc}} \;<\; \min\{t \le k : b_j(t) = 1\} \;\le\; k,$$
   *where $t_{\mathrm{start}} := \min\{t \le k : p_{\mathrm{start}}(t) = 1\}$ and $t_{\mathrm{acc}} := \min\{t \le k : p_{\mathrm{acc}}(t) = 1\}$. In particular, $b_j(t) = 0$ for **all** $j \in \{1, \dots, r\}$ and **all** $t \in [0, t_{\mathrm{acc}}]$.*
3. *(Completeness)* *Conversely, if a trace $S$ and indices $0 \le t_{\mathrm{start}} < t_{\mathrm{acc}} < k$ satisfy $p_{\mathrm{start}}(t_{\mathrm{start}}) = p_{\mathrm{acc}}(t_{\mathrm{acc}}) = 1$ with $p_{\mathrm{start}}(t) = 0$ on $[0, t_{\mathrm{start}})$, $p_{\mathrm{acc}}(t) = 0$ on $[0, t_{\mathrm{acc}})$, and for every $j \in \{1, \dots, r\}$ we have $b_j(t) = 0$ on $[0, t_{\mathrm{acc}}]$ and $t_{b_j} := \min\{t \le k : b_j(t) = 1\} \in (t_{\mathrm{acc}}, k - r]$ (with $k \ge K - 1$), then setting $z_j(t) := \mathbf{1}_{t = k - (j-1)}$ ($j \le r$) and $d_j(t) := \mathbf{1}_{t = k - (j-1)}$ ($r < j \le K$) yields $(S, s_k) \models \Phi$.*

*Proof.* Direct combination of Lemmas 1–4 (note $R_{Y(b_j)} = k - t_{b_j} \ge r \ge j$ for all $1 \le j \le r$, giving $R_{S_j} = j - 1$ for all $1 \le j \le K$ and $0 = R_{P_1} < \dots < 2^l - 1 = R_{P_{2^l}} < k$). $\square$

---

## Step 2: Deterministic Polynomial-Space Turing Machine Reduction in $\mathcal{L}(\{\mathsf{S}\}, \{\oplus, 1\})$

Define three basic bad-event formulas (using only $\mathsf{S}, \oplus, 1$; each equals $0$ when satisfied and $1$ when violated):
1. **Phase gating:** $\mathrm{gate\_bad}(c, W) := 1 \oplus ((1 \oplus W) \mathbin{\mathsf{S}} (1 \oplus c))$.
   - If $c(t) = 0$, then $(1 \oplus c)(t) = 1$, so $\mathrm{gate\_bad}(c, W)(t) = 0$.
   - If $c(t) = 1$ and $W(t) = 1$, then $(1 \oplus W)(t) = (1 \oplus c)(t) = 0$, so $\mathrm{gate\_bad}(c, W)(t) = 1$.
   - Conversely, if $c(t) = 1$ and $W = 0$ throughout the maximal contiguous $c = 1$ block containing $t$ AND a $c = 0$ tick precedes that block, then $\mathrm{gate\_bad}(c, W)(t) = 0$.
2. **Backward cyclic clock:** $\mathrm{cyc\_bad}(c_r, c_{r-1}) := c_r \oplus c_{r-1} \oplus ((c_r \oplus c_{r-1}) \mathbin{\mathsf{S}} c_{r-1})$ (indices mod $4$).
   - Assuming one-hot $(c_0, c_1, c_2, c_3)$: if $c_r(t) = 0$ (whether $c_{r-1}(t) = 0$ or $1$), $\mathrm{cyc\_bad}(t) = 0$.
   - If $c_r(t) = 1$, then $\mathrm{cyc\_bad}(t) = 0 \iff ((c_r \oplus c_{r-1}) \mathbin{\mathsf{S}} c_{r-1})(t) = 1$, i.e., moving left from $t$ the clock stays at $c_r$ until hitting a $c_{r-1}$ tick!
3. **Plateau constancy:** $\mathrm{plat\_bad}(P, w) := P \oplus (w \mathbin{\mathsf{S}} (1 \oplus P)) \oplus ((1 \oplus w) \mathbin{\mathsf{S}} (1 \oplus P))$.
   - If $P(t) = 0$, both $\mathsf{S}$-terms are $1$, giving $0$.
   - If $P(t) = 1$, $\mathrm{plat\_bad}(t) = 0$ iff walking left from $t$ we hit a $P = 0$ tick and $w$ stays constant (either all $1$ or all $0$) on the entire $P = 1$ block up to $t$!

Now let $L \in \mathsf{PSPACE}$ be decided by a deterministic Turing machine $M = (Q, \{0, 1\}, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ ($q_0 \ne q_{\mathrm{acc}}$ WLOG) in space $S = S(n) = \mathrm{poly}(n)$ on input $x \in \{0, 1\}^n$ (padding tape to length $S$, clamping head inside $\{0, \dots, S - 1\}$, making $q_{\mathrm{acc}}, q_{\mathrm{rej}}$ absorbing). Represent a configuration by `cur` signals: tape $\mathrm{tape}_0, \dots, \mathrm{tape}_{S-1}$, binary state bits $s_0, \dots, s_{q_{\mathrm{bits}}-1}$ ($q_{\mathrm{bits}} = \lceil \log_2 |Q| \rceil$), and one-hot head $\mathrm{head}_0, \dots, \mathrm{head}_{S-1}$; and mirror them in `buf` signals (`buf_tape`, `buf_s`, `buf_head`). Add 4 clock variables $c_0, c_1, c_2, c_3$, boundary flags $p_{\mathrm{start}}, p_{\mathrm{acc}}$, and one sentinel variable $\mathrm{sent}$.

Build a polynomial-size layered combinational circuit computing the next configuration $\mathrm{next\_cur}(\mathrm{cur})$ using `XOR`, `1`, and $O(|Q| + S)$ `AND` gates $g_m = u_m \land v_m$ (ordered topologically; each $u_m, v_m$ is either a `cur` literal or an XOR of earlier gate/cur variables, and each $g_m$ has its own auxiliary variable $a_m$):
- State-equality indicators $\mathrm{is}_q$ ($q \in Q$) via binary `AND`-trees of size $q_{\mathrm{bits}}$;
- Read symbol $\mathrm{sym} := \bigoplus_{i=0}^{S-1} (\mathrm{head}_i \land \mathrm{tape}_i)$;
- Transition triggers $\mathrm{fire}_{q, \sigma} := \mathrm{is}_q \land (\mathrm{sym} \oplus (1 \oplus \sigma))$ for every non-halting $(q, \sigma) \in (Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}) \times \{0, 1\}$ (for halting states, self-loop);
- Next state, head, and tape bits as `XOR`s of $\mathrm{fire}_{q, \sigma}$ (plus self-loop terms for $q_{\mathrm{acc}}, q_{\mathrm{rej}}$; all $\mathrm{is}_q$ and $\mathrm{fire}_{q, \sigma}$ are mutually exclusive!).

Collect the following raw bad-event list $\mathcal{B}^{\mathrm{raw}}$ ($r - 1 = O(|Q| + S)$ formulas, each of size $O(|Q| + S)$ — note *no* step counter is needed!):
1. **One-hot clock:** $1 \oplus c_0 \oplus c_1 \oplus c_2 \oplus c_3$, and $\mathrm{gate\_bad}(c_i, c_j)$ for all $0 \le i < j \le 3$.
2. **Cyclic clock:** $\mathrm{cyc\_bad}(c_r, c_{(r-1)\bmod 4})$ for $r \in \{0, 1, 2, 3\}$.
3. **Plateau constancy:** $\mathrm{plat\_bad}(1 \oplus c_2, w)$ for every `cur` signal and every `AND`-gate output $g_m$; and $\mathrm{plat\_bad}(1 \oplus c_0, w)$ for every `buf` signal.
4. **Stutter-invariant `S`-`AND` gates (at $c_1$):** For every gate $g_m = u_m \land v_m$ with auxiliary variable $a_m$:
   $$\mathrm{gate\_bad}(c_0, a_m \oplus u_m), \qquad \mathrm{gate\_bad}(c_1, a_m \oplus v_m), \qquad \mathrm{gate\_bad}(c_1, g_m \oplus (a_m \mathbin{\mathsf{S}} c_3)).$$
   *(Correctness: on any $c_3^+ c_0^+ c_1^+$ plateau inside $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$ — guaranteed to start at a $c_3$ tick inside $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$ because $c_3(t_{\mathrm{start}}) = 1$! — $u_m, v_m, g_m$ are constant across $c_3, c_0, c_1$, $a_m = u_m$ throughout $c_0^+$, and $a_m = v_m$ throughout $c_1^+$. At every tick $t$ in $c_1^+$, $(a_m \mathbin{\mathsf{S}} c_3)(t)$ ignores $a_m$ at the witnessing $c_3$ tick and checks that $a_m = 1$ on every tick in $c_0^+ c_1^+$ strictly after the last $c_3$ up to $t$, which equals $u_m \land v_m$ exactly! Both $c_0^+$ and $c_1^+$ are nonempty by item 2!)*
5. **Transition update (at $c_1$):** $\mathrm{gate\_bad}(c_1, \mathrm{buf}_i \oplus \mathrm{next\_cur}_i)$ for every config bit $i$.
6. **Buffer copy (at $c_3$):** $\mathrm{gate\_bad}(c_3, \mathrm{cur}_i \oplus \mathrm{buf}_i)$ for every config bit $i$.
7. **Boundary pinning:** $\mathrm{gate\_bad}(p_{\mathrm{start}}, 1 \oplus c_3)$ and $\mathrm{gate\_bad}(p_{\mathrm{start}}, \mathrm{cur}_i \oplus \mathrm{init}_i(x))$ for every config bit $i$ (where $\mathrm{init}(x) = (q_0, x\,0^{S-n}, e_0)$); and $\mathrm{gate\_bad}(p_{\mathrm{acc}}, 1 \oplus c_3)$ and $\mathrm{gate\_bad}(p_{\mathrm{acc}}, s_b \oplus q_{\mathrm{acc}, b})$ for every state bit $b < q_{\mathrm{bits}}$.

**Prefix + sentinel masking:** Define
$$\mathcal{B} \;:=\; \{\mathrm{sent}\} \;\cup\; \bigl\{\mathrm{gate\_bad}(\mathsf{P}p_{\mathrm{start}},\, b) \oplus \mathrm{sent} \;:\; b \in \mathcal{B}^{\mathrm{raw}}\bigr\}$$
(size $r := 1 + |\mathcal{B}^{\mathrm{raw}}| = O(|Q| + S)$), and output $\Phi_x \in \mathcal{L}(\{\mathsf{S}\}, \{\oplus, 1\})$ from Corollary 1 applied to $\mathcal{B}$. Its size is $O(r^2 \cdot (|Q| + S)) = \mathrm{poly}(n)$.

### Correctness ($x \in L \iff \Phi_x \in \mathrm{SAT}(\{\mathsf{S}\}, \{\oplus, 1\})$)

- **($\Leftarrow$ Soundness):** Suppose $(S, s_k) \models \Phi_x$. By Corollary 1(2), there exist $0 \le t_{\mathrm{start}} < t_{\mathrm{acc}} < \min_k \mathrm{sent} \le k$ with $\mathrm{sent}(t) = 0$ on $[0, t_{\mathrm{acc}}]$, $p_{\mathrm{start}}(t_{\mathrm{start}}) = 1$, $p_{\mathrm{acc}}(t_{\mathrm{acc}}) = 1$, and $\mathrm{gate\_bad}(\mathsf{P}p_{\mathrm{start}}, b)(t) = 0$ for every $b \in \mathcal{B}^{\mathrm{raw}}$ and every $t \in [0, t_{\mathrm{acc}}]$. Since $\mathsf{P}p_{\mathrm{start}}(t) = 1$ for every $t \in [t_{\mathrm{start}}, t_{\mathrm{acc}}]$, we immediately obtain **$b(t) = 0$ for every $b \in \mathcal{B}^{\mathrm{raw}}$ and every $t \in [t_{\mathrm{start}}, t_{\mathrm{acc}}]$**!
  - By item 7, at $t_{\mathrm{start}}$ we have $c_3(t_{\mathrm{start}}) = 1$ and $\mathrm{cur}(t_{\mathrm{start}}) = \mathrm{init}(x)$; at $t_{\mathrm{acc}}$ we have $c_3(t_{\mathrm{acc}}) = 1$ and $q(t_{\mathrm{acc}}) = q_{\mathrm{acc}}$.
  - By items 1–2, moving forward from $t_{\mathrm{start}}$ to $t_{\mathrm{acc}}$, the clock visits phases strictly in cyclic order $c_3^+ \to c_0^+ \to c_1^+ \to c_2^+ \to c_3^+ \to \dots \to c_3^+$ (cannot jump or skip a phase, because every $c_r$ tick can only be preceded by $c_r$ or $c_{r-1}$!). Note there is at least one full macro-cycle because $q_0 \ne q_{\mathrm{acc}}$ and `cur` is constant throughout the initial $c_3^+ c_0^+ c_1^+$ block (item 3).
  - By induction over each complete macro-cycle $c_3^{(m)+} c_0^{(m)+} c_1^{(m)+} c_2^{(m)+} c_3^{(m+1)+}$ lying inside $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$: `cur` and all gate outputs $g_m$ remain constant on $c_3^{(m)+} c_0^{(m)+} c_1^{(m)+}$ (item 3); by item 4, every gate computes $g_m = u_m \land v_m$ exactly (every $c_0^{(m)}$ and $c_1^{(m)}$ tick lies in $(t_{\mathrm{start}}, t_{\mathrm{acc}})$!); by item 5, `buf` holds $\delta(\mathrm{cur}^{(m)})$ at $c_1^{(m)+}$; by item 3, `buf` stays constant on $c_1^{(m)+} c_2^{(m)+} c_3^{(m+1)+}$; and by item 6, $\mathrm{cur}^{(m+1)} = \mathrm{buf} = \delta(\mathrm{cur}^{(m)})$ at $c_3^{(m+1)+}$!
  - Since $\mathrm{cur}^{(0)} = \mathrm{init}(x)$ and $q^{(T)} = q_{\mathrm{acc}}$ (for the finite number $T \ge 1$ of macro-cycles between $t_{\mathrm{start}}$ and $t_{\mathrm{acc}}$), $M$ accepts $x$!

- **($\Rightarrow$ Completeness):** Suppose $M$ accepts $x$ in $T_M \ge 1$ steps: $C^{(0)} \to C^{(1)} \to \dots \to C^{(T_M)}$ with $C^{(0)} = \mathrm{init}(x)$ and state of $C^{(T_M)}$ equal to $q_{\mathrm{acc}}$. Let $K = 2^l + 1 \ge r$ as in Corollary 1, let $t_{\mathrm{start}} := 3$, $t_{\mathrm{acc}} := 3 + 4 T_M$, and set $k := \max(t_{\mathrm{acc}} + 1 + r,\; K - 1)$ (so $k - (t_{\mathrm{acc}} + 1) \ge r$ and $k \ge K - 1$). Construct $S$ as follows:
  - **Prefix $t \in \{0, 1, 2\}$:** Set $(c_0, c_1, c_2) = (0, 1, 2)$ respectively; set `cur` and `buf` to $C^{(0)}$; set all gates $g_m$ to their circuit values on $C^{(0)}$ and $a_m$ to $u_m$ at $t = 0$, $v_m$ at $t = 1$, $0$ at $t = 2$; set $p_{\mathrm{start}} = p_{\mathrm{acc}} = \mathrm{sent} = 0$ on $[0, 2]$. Since $\mathsf{P}p_{\mathrm{start}}(t) = 0$ on $[0, 2]$, every formula in $\mathcal{B}$ equals $0$ on $[0, 2]$!
  - **Accepting run $t \in \{3, \dots, t_{\mathrm{acc}}\}$:** For each $m = 0, \dots, T_M - 1$, set the 4 ticks $3 + 4m + (0, 1, 2, 3)$ to phases $(c_3, c_0, c_1, c_2)$ respectively (so $3 + 4T_M = t_{\mathrm{acc}}$ has $c_3 = 1$!):
    - On $c_3, c_0, c_1$: set `cur` $= C^{(m)}$, `g_m` $=$ exact circuit value on $C^{(m)}$, `a_m` $= u_m$ at $c_0$ and $v_m$ at $c_1$ (and $0$ at $c_3, c_2$).
    - On $c_0$: set `buf` $= C^{(m)}$ (matching $c_3$ before it; $P_{\mathrm{buf}} = 1 \oplus c_0 = 0$ at $c_0$!).
    - On $c_1, c_2$ and next $c_3$: set `buf` $= C^{(m+1)}$.
    - Set $p_{\mathrm{start}}(t) = \mathbf{1}_{t = 3}$, $p_{\mathrm{acc}}(t) = \mathbf{1}_{t = t_{\mathrm{acc}}}$, $\mathrm{sent}(t) = 0$ on $[3, t_{\mathrm{acc}}]$.
    - Every $b \in \mathcal{B}^{\mathrm{raw}}$ equals $0$ on $[3, t_{\mathrm{acc}}]$ (with the prefix $\{0, 1, 2\}$ providing $c_0(0), c_1(1), c_2(2)$ for `t = 3`), and since $1 \oplus \mathsf{P}p_{\mathrm{start}}(2) = 1$, we have $\mathrm{gate\_bad}(\mathsf{P}p_{\mathrm{start}}, b)(t) = 0$ on $[3, t_{\mathrm{acc}}]$! Thus every formula in $\mathcal{B}$ equals $0$ on $[0, t_{\mathrm{acc}}]$!
  - **Sentinel tick $t = t_{\mathrm{acc}} + 1$ & frozen suffix $t \in \{t_{\mathrm{acc}} + 1, \dots, k\}$ (and forever for $t > k$):** Freeze $c_3(t) = 1$ (others $0$), `cur` $=$ `buf` $= C^{(T_M)}$, `g_m` $=$ exact circuit value on $C^{(T_M)}$, `a_m` $= 0$, $p_{\mathrm{start}}(t) = p_{\mathrm{acc}}(t) = 0$, and set $\mathrm{sent}(t) := \mathbf{1}_{t = t_{\mathrm{acc}} + 1}$.
    - At $t = t_{\mathrm{acc}} + 1$, every $b \in \mathcal{B}^{\mathrm{raw}}$ equals $0$ (check `c_3` frozen: item 1 one-hot; item 2 hits $c_2$ at $t_{\mathrm{acc}} - 1$; item 3 `cur`, `buf`, `g_m` stay constant at $C^{(T_M)}$ hitting $c_2$ at $t_{\mathrm{acc}} - 1$ and $c_0$ at $t_{\mathrm{acc}} - 3$; items 4–5 inactive since $c_0 = c_1 = 0$; item 6 `cur = buf = C^{(T_M)}`; item 7 inactive since $p_{\mathrm{start}} = p_{\mathrm{acc}} = 0$!), so $\mathrm{gate\_bad}(\mathsf{P}p_{\mathrm{start}}, b)(t_{\mathrm{acc}} + 1) = 0$, hence $(\mathrm{gate\_bad}(\mathsf{P}p_{\mathrm{start}}, b) \oplus \mathrm{sent})(t_{\mathrm{acc}} + 1) = 0 \oplus 1 = 1$, and $\mathrm{sent}(t_{\mathrm{acc}} + 1) = 1$!
  - Therefore $\min_k b_j = t_{\mathrm{acc}} + 1 \in (t_{\mathrm{acc}}, k - r]$ for **every** $j = 0, \dots, r - 1$. By Corollary 1(3), setting $z_j(t) = \mathbf{1}_{t = k - (j-1)}$ and $d_j(t) = \mathbf{1}_{t = k - (j-1)}$ yields $(S, s_k) \models \Phi_x$! $\square$

---

## Step 3: Arbitrary Finite Bases $B$ with $[B] = \mathcal{L}$

**Lemma 5 (Read-once `XOR`, negation, and constant `1`).** *Let $B$ be any finite set of Boolean functions with $[B] = \mathcal{L}$. Then there exist constant-size $B$-formulas $U \equiv 1$ and $g(x, y) \equiv x \oplus y$ (possibly mentioning one fresh dummy variable $v$ appearing only inside constant subformulas) such that each of $x, y$ occurs **exactly once** in $g(x, y)$.*

*Proof.* Every $f \in B \subseteq \mathcal{L}$ has the form $f(x_1, \dots, x_d) = c_f \oplus \bigoplus_{i \in S_f} x_i$. Since $[B] = \mathcal{L}$, we have $B \not\subseteq \mathcal{R}_1$ (so $\exists f_0 \in B$ with $f_0(1, \dots, 1) = 0$), $B \not\subseteq \mathcal{R}_0$ (so $\exists f_1 \in B$ with $f_1(0, \dots, 0) = 1$), $B \not\subseteq \mathcal{D}$ (so $\exists f_e \in B$ with $|S_{f_e}|$ even), and $B \not\subseteq \mathcal{I} \cup \mathcal{N} \cup \mathcal{C}$ (so $\exists h \in B$ with $|S_h| \ge 2$).
- **Constant formulas $Z \equiv 0$, $U \equiv 1$:** If $c_{f_e} = 0$, set $Z := f_e(v, \dots, v) \equiv 0$ and $U := f_1(Z, \dots, Z) \equiv 1$. If $c_{f_e} = 1$, set $U := f_e(v, \dots, v) \equiv 1$ and $Z := f_0(U, \dots, U) \equiv 0$.
- **Read-once $g(x, y) \equiv x \oplus y$:** Pick distinct $p, q \in S_h$. Let $g_1(x, y)$ be $h$ with $x$ at $p$, $y$ at $q$, and $Z$ at all other coordinates ($g_1 \equiv c_h \oplus x \oplus y$). If $c_h = 0$, set $g := g_1$; if $c_h = 1$, set $g(x, y) := g_1(x, y)$ plugged into coordinate $p$ of $h$ with $Z$ at all other coordinates ($g \equiv 1 \oplus (1 \oplus x \oplus y) \equiv x \oplus y$). (Equivalently, $1 \oplus \alpha \equiv g(\alpha, U)$ is read-once in $\alpha$.) $\square$

Replacing every `1` in $\Phi_x$ by $U$ and every `⊕` by $g(\cdot, \cdot)$ (with a single fresh dummy variable $v$) yields a $\mathcal{L}(\{\mathsf{S}\}, B)$-formula of size $O_B(|\Phi_x|) = \mathrm{poly}(n)$ with identical semantics on every structure $S$ and index $k$. Hence `L` $\le_m^p \mathrm{SAT}(\{\mathsf{S}\}, B) \le_m^p \mathrm{SAT}(M, B)$ for every $M \ni \mathsf{S}$, completing the proof of Theorem 1! $\blacksquare$

---

## Verification

`verify.py` (exact `int` + `z3`, AST-checked zero floats/complex and zero true divisions, `.venv/bin/python -B -W error -u`) verifies:
1. Lemmas 1–3 (`L_S` on 49 pairs, `Y_j` on 343 triples, `STAMP_S` on all 64 `z` at `0` + all witness pairs).
2. Full end-to-end literal $\mathcal{L}(\{\mathsf{S}\}, \{\oplus, 1\})$ formula evaluation on explicit witness traces for accepting 1-step (`mode=0`) and 2-step (`mode=1`) DTMs, plus **4 negative controls per mode** (`sent=0`, `p_acc` at `q0`, corrupted transition `b1`, skipped clock phase `c0 → c2`) all failing to `0`.
3. Zero-cheat `Z3` UNSAT proof across ALL traces up to length `L = 14` for rejecting (`mode=2`) and infinite-looping (`mode=3`) DTMs (verifying no clock/plateau/gate/boundary loophole exists!).
4. `Z3` exact min-time soundness proof that `P(STAMP_S(Y_j, z_j))(k) = 1` strictly implies $0 \le \min_k p_{\mathrm{start}} < \min_k p_{\mathrm{acc}} < \min_k b_j \le k$ (even on arbitrary non-step Boolean inputs!).
5. `Z3` exact window-invariant soundness proof that `sent` + `gate_bad(P(p_start), br) ⊕ sent` strictly forces `br(t) = 0` for ALL `t ∈ [t_start, t_acc]`.
6. Exhaustive check of Lemma 5 (`g(x, y) = x ⊕ y` and `g(x, 1) = 1 ⊕ x`) across all affine functions of arity $\le 4$.
