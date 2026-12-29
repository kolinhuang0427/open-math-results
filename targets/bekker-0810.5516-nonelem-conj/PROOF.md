# Unconditional Non-Elementary Formula Complexity of Global Model Checking for $\mathbf{K}_t$ on Rational Kripke Models

**Target:** Wilmari Bekker and Valentin Goranko, *Symbolic model checking of tense logics on rational Kripke models*, `arXiv:0810.5516v1` (`2008-10-30`, *ILC 2007 / LNCS* **5489**:2–20, 2009, `doi:10.1007/978-3-642-03092-5_2`), Conjecture 1 (`\label{conj}`, `ll. 748–751`).

**Verdict:** **YES — complete unconditional proof.** There exists a single fixed rational Kripke model $\mathcal{M} = (S_\mathcal{M}, R_\mathcal{M}, V_\mathcal{M})$ (with one rational accessibility relation $R_\mathcal{M}$ and 11 regular propositions over a fixed 11-letter alphabet) and an explicit family of monomodal $\mathbf{K}_t$-formulas $\varphi_k$ in negation normal form (using only $\neg, \land, \lor, \langle R \rangle, [R]$, not even $R^{-1}$) such that for all $k \ge 2$:
1. The exact alternating box rank (`0810.5516` `ll. 683–710`) is $ar_\Box(\varphi_k) = k$ (and $ar(\varphi_k) = k$, $ar_\Diamond(\varphi_k) = k - 1$).
2. The exact formula tree size satisfies $|\varphi_k| \le 500(k+1)^3$ (polynomial in $k$).
3. The truth set $[\![\varphi_k]\!]_\mathcal{M}$ is nonempty (of exact cardinality $T(k)$) and every word in $[\![\varphi_k]\!]_\mathcal{M}$ has length at least $T(k-1) + 1$, where $T(0) = 2$ and $T(m+1) = 2^{T(m)}$.
4. Consequently, by the pumping lemma (zero complexity-theoretic assumptions), every NFA recognizing $[\![\varphi_k]\!]_\mathcal{M}$ has at least $T(k-1) + 2$ states and at least $T(k-1) + 1$ transition edges; hence every algorithm for global model checking of $\mathbf{K}_t$ on $\mathcal{M}$ takes time $\Omega(T(k-1))$, which is **non-elementary** in both $ar_\Box(\varphi_k) = k$ and $|\varphi_k| = O(k^3)$.

---

## 1. Relation to Prior Work

- **Anthony Widjaja To (*CSL 2009*, pp. 485–499, Theorem 21):** Cites Bekker–Goranko (`ILC'07`) and exhibits a fixed automatic (hence rational) graph $T$ with **22 distinct edge relations** ($\{succ_0^i, succ_1^i, \prec^i, G^i\}_{i=1}^4, \{=_{i,j}\}_{1\le i<j\le 4}$) whose **multimodal** logic (ML) theory is claimed to be nonelementary (reducing from Stockmeyer's theorem via $\mathrm{FO}_4(S2S_<)$, with the proof omitted in the conference paper due to space limit). Our theorem resolves the **exact** statement of `0810.5516` Conjecture 1 in four strictly stronger ways: (i) **monomodal** $\mathbf{K}_t$ (a *single* relation $R_\mathcal{M}$, matching `0810.5516` `ll. 678, 749`); (ii) **global model checking** with an **unconditional NFA state/edge lower bound** via the pumping lemma (no Turing-machine hierarchy assumption or external Stockmeyer citation); (iii) **exact alternating box rank** $ar_\Box(\varphi_k) = k$ with polynomial formula size $|\varphi_k| = O(k^3)$; (iv) fully self-contained proof.
- **Zetzsche–Kuske–Lohrey (*STACS 2014* / *TOCS* 2017):** Studies *non-regular* propositional valuations (arithmetical hierarchy), not regular valuations on RKMs.

---

## 2. The Fixed Rational Kripke Model $\mathcal{M}$

Set the data alphabet $\Sigma_0 := \{0, 1, a, b, e\}$ (5 letters) and the model alphabet $\Sigma := \Sigma_0 \cup \{\#, I, S, L, R, T\}$ (11 letters). Define the fixed RKM $\mathcal{M} = (S_\mathcal{M}, R_\mathcal{M}, V_\mathcal{M})$ over $\Sigma^*$:

- **State space (regular, 5-state DFA):**
  $$S_\mathcal{M} := I\Sigma_0^* \;\cup\; S\Sigma_0^*\#\Sigma_0^* \;\cup\; L\Sigma_0^* \;\cup\; R\Sigma_0^* \;\cup\; T\Sigma_0^*.$$
- **Single accessibility relation $R_\mathcal{M} \subseteq S_\mathcal{M} \times S_\mathcal{M}$ (union of 7 elementary rational relations):**
  1. $\{(I uv,\, S u\#v) \mid u, v \in \Sigma_0^*\}$ (nondeterministically insert one $\#$),
  2. $\{(S u\#v,\, L u) \mid u, v \in \Sigma_0^*\}$ (keep prefix left of $\#$),
  3. $\{(S u\#v,\, R v) \mid u, v \in \Sigma_0^*\}$ (keep suffix right of $\#$),
  4. $\{(L u,\, I u) \mid u \in \Sigma_0^*\}$,
  5. $\{(R v,\, I v) \mid v \in \Sigma_0^*\}$,
  6. $\{(I w\, b\, 1\, a^j\, e\, c,\, T w) \mid w \in \Sigma_0^*,\, j \ge 0,\, c \in \{0, 1\}\}$ (strip a trailing closing bracket and bit),
  7. $\{(T w,\, I w) \mid w \in \Sigma_0^*\}$.

  Each of (1)–(7) is manifestly accepted by a 2–6 state asynchronous transducer; taking their disjoint union from a common start state `q0` to a common accept state `qACC` gives an explicit 15-state rational transducer $\mathcal{T}_\mathcal{M}$ recognizing $R_\mathcal{M}$ (implemented verbatim and cross-checked in `verify.py`). Note that $R_\mathcal{M}(S_\mathcal{M}) \subseteq S_\mathcal{M}$.

- **Regular valuation $V_\mathcal{M}$ on 11 fixed propositions** (each a 1–2 state regular language):
  - Mode tags (pairwise disjoint on $S_\mathcal{M}$): $V(p_I) = I\Sigma_0^*$, $V(p_S) = S\Sigma_0^*\#\Sigma_0^*$, $V(p_L) = L\Sigma_0^*$, $V(p_R) = R\Sigma_0^*$, $V(p_T) = T\Sigma_0^*$.
  - Atoms in $\Sigma_0$: $V(p_\varepsilon) = \{I\}$, and $V(p_\sigma) = \{I\sigma\}$ for each $\sigma \in \Sigma_0 = \{0, 1, a, b, e\}$.

*(Remark: replacing the 11 letters by a fixed prefix-free binary code over $\{0,1\}$ yields the same result over a binary alphabet if desired.)*

---

## 3. Simulating Star-Free Concatenation and Bracket Trimming in $\mathbf{K}_t$

For any $\mathbf{K}_t$-formulas $\psi, \chi$ in NNF, write $\overline{\psi} := \mathrm{NNF}(\neg\psi)$ (obtained by pushing $\neg$ to literals, swapping $\land\leftrightarrow\lor$ and $\langle R\rangle\leftrightarrow [R]$; this preserves formula size and swaps $(ar_\Box, ar_\Diamond) \mapsto (ar_\Diamond, ar_\Box)$). Define the following macros (all producing NNF formulas directly):
- $\psi \odot \chi := \langle R\rangle\bigl(p_S \land \langle R\rangle(p_L \land \langle R\rangle(p_I \land \psi)) \land \langle R\rangle(p_R \land \langle R\rangle(p_I \land \chi))\bigr)$,
- $\mathrm{trim}(\psi) := \langle R\rangle\bigl(p_T \land \langle R\rangle(p_I \land \psi)\bigr)$,
- $\mathrm{word}(\sigma_1 \dots \sigma_m) := p_{\sigma_1} \odot \dots \odot p_{\sigma_m}$ (for $m \ge 1$; $\mathrm{word}(\varepsilon) := p_\varepsilon$),
- $\mathrm{has}(\psi) := p_I \odot \psi \odot p_I$, $\quad \mathrm{avoids}(\psi) := \overline{\mathrm{has}(\psi)}$.

(We associate $\odot$ to the left; since concatenation is associative, grouping does not affect semantics.)

**Lemma 1 (Macro Semantics and Ranks).** *Suppose $X, Y \subseteq \Sigma_0^*$ satisfy $\mathcal{M}, Iw \models \psi \iff w \in X$ and $\mathcal{M}, Iw \models \chi \iff w \in Y$ for all $w \in \Sigma_0^*$. Then for all $w \in \Sigma_0^*$:*
1. $\mathcal{M}, Iw \models \overline{\psi} \iff w \in \Sigma_0^* \setminus X$, $\;\mathcal{M}, Iw \models \psi \land \chi \iff w \in X \cap Y$, $\;\mathcal{M}, Iw \models \psi \lor \chi \iff w \in X \cup Y$.
2. $\mathcal{M}, Iw \models \psi \odot \chi \iff w \in X \cdot Y$.
3. $\mathcal{M}, Iw \models \mathrm{trim}(\psi) \iff \exists w_0 \in X,\, \exists j \ge 0,\, \exists c \in \{0, 1\}: w = w_0\, b\, 1\, a^j\, e\, c$.
4. $\mathcal{M}, Iw \models \mathrm{has}(\psi) \iff w \in \Sigma_0^* X \Sigma_0^*$, and $\mathcal{M}, Iw \models \mathrm{avoids}(\psi) \iff w \notin \Sigma_0^* X \Sigma_0^*$.
5. *Writing $(b_\psi, d_\psi) := (ar_\Box(\psi), ar_\Diamond(\psi))$ and $s_\psi := |\psi|$ (tree node count, counting each literal, binary connective, and modal operator as $1$):*
   - $(b_{\overline{\psi}}, d_{\overline{\psi}}) = (d_\psi, b_\psi)$ and $s_{\overline{\psi}} = s_\psi$;
   - $(b_{\psi \odot \chi}, d_{\psi \odot \chi}) = (\max(b_\psi, b_\chi),\, \max(b_\psi, b_\chi) + 1)$ and $s_{\psi \odot \chi} = s_\psi + s_\chi + 16$;
   - $(b_{\mathrm{trim}(\psi)}, d_{\mathrm{trim}(\psi)}) = (b_\psi,\, b_\psi + 1)$ and $s_{\mathrm{trim}(\psi)} = s_\psi + 6$;
   - $(b_{\mathrm{avoids}(\psi)}, d_{\mathrm{avoids}(\psi)}) = (b_\psi + 1,\, b_\psi)$ and $s_{\mathrm{avoids}(\psi)} = s_\psi + 34$.

*Proof.* (1) Immediate from the semantics of Boolean connectives (we only evaluate at $I$-states). For (2), the $p_S$-satisfying $R_\mathcal{M}$-successors of $Iw$ are precisely $\{Su\#v \mid u, v \in \Sigma_0^*,\, uv = w\}$. Each $Su\#v$ has a unique $p_L$-satisfying successor $Lu$ (whose unique $R_\mathcal{M}$-successor is $Iu$, satisfying $p_I$) and a unique $p_R$-satisfying successor $Rv$ (whose unique $R_\mathcal{M}$-successor is $Iv$, satisfying $p_I$). Hence $Iw \models \psi \odot \chi \iff \exists u, v \in \Sigma_0^*\,(uv = w \land Iu \models \psi \land Iv \models \chi) \iff w \in X \cdot Y$. For (3), the $p_T$-satisfying successors of $Iw$ are $\{Tw_0 \mid \exists j \ge 0,\, c \in \{0,1\}: w = w_0 b1a^j ec\}$, and each $Tw_0$ has unique successor $Iw_0$. (4) follows from (1)–(2) since $Iw \models p_I$ for all $w \in \Sigma_0^*$. (5) follows directly from `0810.5516` `ll. 683–710`: for example, $\langle R\rangle(p_I \land \psi)$ has $(b_\psi, b_\psi + 1)$, wrapping in $p_L \land \cdot$ and $\langle R\rangle$ leaves $(b_\psi, b_\psi + 1)$ unchanged, conjoining with $p_S$ and the $\chi$-branch yields $(m, m+1)$ for $m = \max(b_\psi, b_\chi)$, and the outer $\langle R\rangle$ leaves $(m, m+1)$ unchanged! Counting nodes: $\langle R\rangle(p_I \land \psi)$ adds $3$ nodes, $\langle R\rangle(p_L \land \cdot)$ adds $3$ more ($6$ per branch), plus $4$ outer nodes (`dia`, `conj`, `p_S`, `conj`) gives $s_\psi + s_\chi + 16$. For $\mathrm{has}(\psi) = (p_I \odot \psi) \odot p_I$, size is $(1 + s_\psi + 16) + 1 + 16 = s_\psi + 34$, and $\mathrm{avoids}(\psi)$ has the same size. $\square$

*(Crucial note: $\odot$ does **not** increase $ar_\Box$ at all; only $\overline{\;\cdot\;}$ swaps $ar_\Box$ and $ar_\Diamond$.)*

---

## 4. Recursive Tower-Ruler Languages $A_k$ and Inequality Languages $N_k$

For every $j \ge 0$, define the opening and closing brackets:
$$L_j := b\, 0\, a^j\, e, \qquad R_j := b\, 1\, a^j\, e.$$

**Lemma 2 (Bracket Non-Overlap and Unique Trimming).** *Let $\mathcal{B} := \{L_j, R_j \mid j \ge 0\}$.*
1. *For any $w \in \Sigma_0^*$, no two distinct occurrences of brackets from $\mathcal{B}$ in $w$ can overlap (even at one position).*
2. *Every word $w \in \Sigma_0^*$ has at most one factorization $w = w_0\, b\, 1\, a^j\, e\, c$ with $w_0 \in \Sigma_0^*$, $j \ge 0$, and $c \in \{0, 1\}$.*

*Proof.* Every bracket in $\mathcal{B}$ starts with $b$, ends with $e$, and has all internal characters in $\{0, 1, a\}$ (containing neither $b$ nor $e$). If occurrences $[i_1, i_2]$ and $[j_1, j_2]$ share a position, say $i_1 \le j_1 \le i_2$, then $w[j_1] = b$ forces $j_1 = i_1$, and $w[i_2] = e$ forces $i_2 = j_2$ (as $j_2 \ge i_2$ would place $e$ strictly inside $[j_1, j_2]$ unless $j_2 = i_2$). For (2), $c$ must be the final letter of $w$, the closing $e$ must be the second-to-last letter, and the opening $b$ must be the last $b$ preceding it (since $a$ is distinct from $b$). $\square$

Define the tower sequence $T(0) := 2$, $T(k) := 2^{T(k-1)}$ ($k \ge 1$). We define simultaneously for each $k \ge 0$:
- a canonical **ordered list of $T(k)$ distinct words** $a_{k,0}, a_{k,1}, \dots, a_{k, T(k)-1} \in \Sigma_0^*$, setting $A_k := \{a_{k,0}, \dots, a_{k, T(k)-1}\}$;
  - for $k = 0$: $a_{0,0} := 0$, $a_{0,1} := 1$ (so $A_0 = \{0, 1\}$, $|A_0| = 2 = T(0)$);
  - for $k \ge 1$ and $0 \le r < T(k) = 2^{T(k-1)}$ with binary digits $r = \sum_{t=0}^{T(k-1)-1} c_t 2^t$ ($c_t \in \{0,1\}$, LSB first):
    $$a_{k, r} := L_{k-1}\, a_{k-1, 0}\, R_{k-1}\, c_0\; L_{k-1}\, a_{k-1, 1}\, R_{k-1}\, c_1\; \cdots\; L_{k-1}\, a_{k-1, T(k-1)-1}\, R_{k-1}\, c_{T(k-1)-1}.$$
- Note that every $a_{k,r}$ uses only brackets $L_j, R_j$ with $j \le k - 1$, so defining $W_j := \{w \in \Sigma_0^* \mid w \text{ contains neither } L_j \text{ nor } R_j\}$, we have $A_k \subseteq W_k$ for all $k \ge 0$ (and $W_j$ is defined by $\mathcal{W}_j := \mathrm{avoids}(\mathrm{word}(L_j)) \land \mathrm{avoids}(\mathrm{word}(R_j))$). Also for $k \ge 1$, the unique minimum and maximum elements $a_{k,0}$ and $a_{k, T(k)-1}$ are characterized inside $A_k$ by containing no $R_{k-1} 1$ (resp. no $R_{k-1} 0$), since every occurrence of $R_{k-1}$ in $a_{k,r} \in A_k$ is immediately followed by one of the bits $c_t$.
- Moreover, $|a_{k,r}| \ge 2 T(k-1) > T(k-1)$ for every $k \ge 1$ and every $r$ (each of the $T(k-1)$ blocks contains $L_{k-1}$ and $R_{k-1}$ plus content and bit).

### Constructing $\mathbf{K}_t$-formulas $\alpha_k$ (for $A_k$) and $\nu_k$ (for inequality $N_k$)

Let $\mathsf{bit} := p_0 \lor p_1$, $\mathsf{nonbit} := p_a \lor p_b \lor p_e$, and write $\mathcal{L}_j := \mathrm{word}(L_j)$, $\mathcal{R}_j := \mathrm{word}(R_j)$, $\mathcal{W}_j^R := \mathrm{avoids}(\mathcal{R}_j)$.

- **Base $k = 0$:**
  - $\alpha_0 := \mathsf{bit}$ (defines $A_0 = \{0, 1\}$).
  - $\nu_0 := (p_0 \odot \mathcal{R}_0 \odot p_I \odot \mathcal{L}_0 \odot p_1) \lor (p_1 \odot \mathcal{R}_0 \odot p_I \odot \mathcal{L}_0 \odot p_0)$.

- **Inductive step $k \ge 1$:**
  1. **Inequality formula $\nu_k$:**
     $$\Delta_{k-1} := \bigcup_{\{d, d'\} = \{0,1\}} \mathcal{W}_{k-1} \odot \mathcal{R}_{k-1} \odot p_d \odot \mathcal{W}_k \odot \mathcal{R}_k \odot p_I \odot \mathcal{L}_k \odot \mathcal{W}_k \odot \mathcal{L}_{k-1} \odot \mathcal{W}_{k-1} \odot \mathcal{R}_{k-1} \odot p_{d'},$$
     $$\nu_k := \mathcal{W}_k \odot \mathcal{L}_{k-1} \odot \bigl(\Delta_{k-1} \land \mathrm{trim}(\overline{\nu_{k-1}})\bigr) \odot \mathcal{W}_k.$$
     *(Here $\bigcup$ denotes $\lor$; note $\nu_{k-1}$ appears **only once** in $\nu_k$!)*

  2. **Address formula $\alpha_k$:** Conjoin the following clauses:
     - *(Format 1–6):*
       - $\mathcal{W}_k$ (no $L_k, R_k$);
       - $\mathcal{L}_{k-1} \odot p_I \odot \mathcal{R}_{k-1} \odot \mathsf{bit}$ (starts with $L_{k-1}$, ends with $R_{k-1}\{0,1\}$);
       - $\overline{p_I \odot \mathcal{R}_{k-1}}$ (does not end with $R_{k-1}$);
       - $\mathrm{avoids}(\mathcal{R}_{k-1} \odot \mathsf{nonbit})$ (no non-bit right after $R_{k-1}$);
       - $\overline{(p_I \odot \mathcal{R}_{k-1} \odot \mathsf{bit}) \odot \overline{p_\varepsilon \lor (\mathcal{L}_{k-1} \odot p_I)}}$ (every $R_{k-1}\{0,1\}$ is followed by end-of-word or $L_{k-1}$);
       - $\mathrm{avoids}(\mathcal{L}_{k-1} \odot \mathcal{W}_{k-1}^R \odot \mathcal{L}_{k-1})$ (no $L_{k-1}$ between an $L_{k-1}$ and the next $R_{k-1}$).
     - *(Well-formed blocks 7):*
       - $\mathrm{avoids}\bigl(\mathcal{L}_{k-1} \odot (\mathcal{W}_{k-1} \land \overline{\alpha_{k-1}}) \odot \mathcal{R}_{k-1}\bigr)$.
     - *(Boundaries 8 and Successor 9):*
       - **If $k = 1$:**
         - $\mathcal{L}_0 \odot p_0 \odot \mathcal{R}_0 \odot p_I$ (first block is $0$);
         - $p_I \odot \mathcal{L}_0 \odot p_1 \odot \mathcal{R}_0 \odot \mathsf{bit}$ (last block is $1$);
         - $\mathrm{avoids}(\mathcal{L}_0 \odot p_1 \odot \mathcal{R}_0 \odot \mathsf{bit} \odot \mathcal{L}_0)$ (no $1$ before last block);
         - $\mathrm{avoids}(\mathcal{L}_0 \odot p_0 \odot \mathcal{R}_0 \odot \mathsf{bit} \odot \mathcal{L}_0 \odot p_0 \odot \mathcal{R}_0)$ (no consecutive $0, 0$).
       - **If $k \ge 2$:** Let $\mathcal{U}_{k-1} := \mathcal{W}_{k-1} \land \mathrm{avoids}(\mathcal{R}_{k-2} \odot p_0)$ (no $R_{k-2} 0$: all bits $1$, i.e., carry-in $= 1$) and $\mathcal{V}_{k-1} := \mathcal{W}_{k-1} \land \mathrm{has}(\mathcal{R}_{k-2} \odot p_0)$ (some $R_{k-2} 0$, i.e., carry-in $= 0$).
         - Boundaries:
           - $\overline{\mathcal{L}_{k-1} \odot (\mathcal{W}_{k-1} \land \mathrm{has}(\mathcal{R}_{k-2} \odot p_1)) \odot \mathcal{R}_{k-1} \odot p_I}$ (first block is $a_{k-1,0}$);
           - $\overline{p_I \odot \mathcal{L}_{k-1} \odot (\mathcal{W}_{k-1} \land \mathrm{has}(\mathcal{R}_{k-2} \odot p_0)) \odot \mathcal{R}_{k-1} \odot \mathsf{bit}}$ (last block is $a_{k-1, T(k-1)-1}$);
           - $\mathrm{avoids}(\mathcal{L}_{k-1} \odot \mathcal{U}_{k-1} \odot \mathcal{R}_{k-1} \odot \mathsf{bit} \odot \mathcal{L}_{k-1})$ (no block before the last is $a_{k-1, T(k-1)-1}$).
         - Successor (LSB-first binary increment): set
           $$E^{\mathrm{same}}_{k-1} := \bigvee_{d \in \{0,1\}} \mathcal{W}_{k-2} \odot \mathcal{R}_{k-2} \odot p_d \odot \mathcal{W}_{k-1} \odot \mathcal{R}_{k-1} \odot \mathsf{bit} \odot \mathcal{L}_{k-1} \odot \mathcal{W}_{k-1} \odot \mathcal{L}_{k-2} \odot \mathcal{W}_{k-2} \odot \mathcal{R}_{k-2} \odot p_d,$$
           $$E^{\mathrm{diff}}_{k-1} := \bigvee_{\{d,d'\} = \{0,1\}} \mathcal{W}_{k-2} \odot \mathcal{R}_{k-2} \odot p_d \odot \mathcal{W}_{k-1} \odot \mathcal{R}_{k-1} \odot \mathsf{bit} \odot \mathcal{L}_{k-1} \odot \mathcal{W}_{k-1} \odot \mathcal{L}_{k-2} \odot \mathcal{W}_{k-2} \odot \mathcal{R}_{k-2} \odot p_{d'},$$
           $$B^{\mathrm{same}}_{k-1} := E^{\mathrm{same}}_{k-1} \land \mathrm{trim}(\overline{\nu_{k-2}}), \qquad B^{\mathrm{diff}}_{k-1} := E^{\mathrm{diff}}_{k-1} \land \mathrm{trim}(\overline{\nu_{k-2}}),$$
           and add the clause:
           $$\mathrm{avoids}\Bigl(\mathcal{L}_{k-1} \odot \bigl((\mathcal{U}_{k-1} \odot \mathcal{L}_{k-2} \odot B^{\mathrm{same}}_{k-1}) \lor (\mathcal{V}_{k-1} \odot \mathcal{L}_{k-2} \odot B^{\mathrm{diff}}_{k-1})\bigr) \odot \mathcal{W}_{k-1} \odot \mathcal{R}_{k-1}\Bigr).$$

Finally, set $\varphi_k := p_I \land \alpha_k$ (already in NNF).

---

## 5. Correctness Proof

**Lemma 3 (Simultaneous Correctness of $\alpha_k$ and $\nu_k$).** *For every $k \ge 0$:*
- *(a)* For all $w \in \Sigma_0^*$: $\mathcal{M}, Iw \models \alpha_k \iff w \in A_k$ (hence $[\![\varphi_k]\!]_\mathcal{M} = I \cdot A_k$).
- *(b)* For all $x, y \in A_k$ and all $z \in \Sigma_0^*$: $\mathcal{M}, I(x R_k z L_k y) \models \nu_k \iff x \neq y$.

*Proof.* By strong induction on $k \ge 0$, using Lemma 1 and Lemma 2 throughout.

**Base $k = 0$:** (a) $\mathcal{M}, Iw \models p_0 \lor p_1 \iff w \in \{0, 1\} = A_0$. (b) For $x, y \in \{0,1\}$ and arbitrary $z \in \Sigma_0^*$, the word $x R_0 z L_0 y$ starts with $x$ and ends with $y$, so it lies in $(0 R_0 \Sigma_0^* L_0 1) \cup (1 R_0 \Sigma_0^* L_0 0)$ iff $x \neq y$.

**Inductive step $k \ge 1$:** Assume (a) and (b) hold for all $j < k$.

*Proof of (b) for $k$:* Let $s = x R_k z L_k y$ with $x, y \in A_k$ and arbitrary $z \in \Sigma_0^*$. Since $x, y \in A_k \subseteq W_k$, the indicated $R_k$ is the **first** $R_k$ in $s$, and the indicated $L_k$ is the **last** $L_k$ in $s$ (by Lemma 2(1), no brackets overlap).

Write $x = L_{k-1} p_0 R_{k-1} c_0 \cdots L_{k-1} p_{M-1} R_{k-1} c_{M-1}$ and $y = L_{k-1} p'_0 R_{k-1} c'_0 \cdots L_{k-1} p'_{M-1} R_{k-1} c'_{M-1}$, where $M = T(k-1)$, $p_t = p'_t = a_{k-1, t} \in A_{k-1} \subseteq W_{k-1}$ for all $t$, and $c_t, c'_t \in \{0,1\}$.

By Lemma 1, $\mathcal{M}, Is \models \nu_k$ iff $s$ factors as $s = u\, L_{k-1}\, m\, v$ with $u, v \in W_k$ such that $m$ satisfies $\Delta_{k-1}$ and $\mathrm{trim}(\overline{\nu_{k-1}})$.
- Since $u \in W_k$ contains no $R_k$, the prefix $u L_{k-1}$ ends strictly inside $x$ at the opening bracket of some block $L_{k-1} p_t R_{k-1} c_t$ (as $p_t \in A_{k-1}$ contains no $L_{k-1}$).
- Since $\Delta_{k-1}$ begins with $W_{k-1} R_{k-1} d W_k R_k$, the prefix of $m$ before its first $R_{k-1}$ is forced to be $p_t$, the following letter is forced to be $d = c_t$, and the following $W_k R_k$ is forced to stop at the **first** $R_k$ of $s$ (the end of $x$).
- Symmetrically, reading right-to-left from the end of $s$: since $v \in W_k$ contains no $L_k$, and $\Delta_{k-1}$ ends with $L_k W_k L_{k-1} W_{k-1} R_{k-1} d'$ (ending with $e d'$, $d' \in \{0,1\}$), the matching factor $L_{k-1} W_{k-1} R_{k-1} d'$ lies strictly inside $y$ as some block $L_{k-1} p'_{t'} R_{k-1} c'_{t'}$ (with $d' = c'_{t'} \neq c_t = d$), and the preceding $L_k$ is forced to be the **last** $L_k$ of $s$ (the start of $y$).
- By Lemma 2(2), the unique trimmed word of $m$ is $m_0 = p_t R_{k-1} z' L_{k-1} p'_{t'}$ (for $z' = c_t (\text{tail of } x) R_k z L_k (\text{head of } y) \in \Sigma_0^*$).
- By induction hypothesis (b) for $k - 1$ (since $p_t, p'_{t'} \in A_{k-1}$), $\mathcal{M}, Im_0 \models \overline{\nu_{k-1}} \iff p_t = p'_{t'} \iff t = t'$ (as $a_{k-1,0}, \dots, a_{k-1,M-1}$ are pairwise distinct).

Hence $\mathcal{M}, Is \models \nu_k \iff \exists t \in \{0, \dots, M-1\}:\, c_t \neq c'_t \iff x \neq y$.

*Proof of (a) for $k$:*
- *($w \in A_k \implies \mathcal{M}, Iw \models \alpha_k$):* Straightforward verification of each clause: $a_{k,r}$ uses only brackets of level $\le k - 1$ (so lies in $W_k$), decomposes uniquely into $L_{k-1} a_{k-1,t} R_{k-1} c_t$ ($t = 0, \dots, T(k-1)-1$), and has $a_{k-1,t} \in A_{k-1}$ (by IH (a)). For $k = 1$, $a_{0,0} = 0$ and $a_{0,1} = 1$ satisfy the explicit $k = 1$ boundary and successor clauses directly. For $k \ge 2$, $a_{k,r}$ starts at $a_{k-1,0}$ (containing no $R_{k-2} 1$), ends at $a_{k-1, T(k-1)-1}$ (containing no $R_{k-2} 0$), has all earlier blocks containing $R_{k-2} 0$, and satisfies exact LSB-first binary increment at every step $t \to t + 1$ (by IH (b) for $k - 2$, matching $a_{k-2,i} = a_{k-2,j} \iff i = j$).
- *($\mathcal{M}, Iw \models \alpha_k \implies w \in A_k$):* First, by Format clauses (1)–(6) and Lemma 2(1), we prove by strong induction on $|w|$ that $w$ factors uniquely as
  $$w = L_{k-1}\, p_0\, R_{k-1}\, c_0\; L_{k-1}\, p_1\, R_{k-1}\, c_1\; \cdots\; L_{k-1}\, p_{m-1}\, R_{k-1}\, c_{m-1}$$
  with $m \ge 1$, $c_t \in \{0, 1\}$, and $p_t \in W_{k-1}$. Indeed, $w$ starts with $L_{k-1}$ and ends with $R_{k-1} c$ ($c \in \{0,1\}$); by Lemma 2(1) the first $R_{k-1}$ in $w$ follows the opening $L_{k-1}$ disjointly, and the intervening word $p_0$ contains no $R_{k-1}$ (minimality) and no $L_{k-1}$ (clause 6, avoiding $L_{k-1} W_{k-1}^R L_{k-1}$), so $p_0 \in W_{k-1}$. Immediately after this $R_{k-1}$ stands a bit $c_0 \in \{0,1\}$ (clauses 3–4 forbidding trailing $R_{k-1}$ and $R_{k-1}\mathsf{nonbit}$), followed either by end-of-word ($m=1$) or by $L_{k-1}$ (clause 5), where the strictly shorter suffix inherits all Format clauses.
  Second, clause (7) forces $p_t \in A_{k-1}$ for all $0 \le t < m$ (by IH (a) for $k - 1$).
  - If $k = 1$: $p_t \in \{0, 1\}$, $p_0 = 0$, $p_{m-1} = 1$, $p_t \neq 1$ for $t < m - 1$ (so $p_t = 0$ for all $t < m - 1$), and no consecutive $0, 0$, forcing $m = 2$, $p_0 = 0$, $p_1 = 1$, so $w \in A_1$.
  - If $k \ge 2$: By IH (a) for $k - 1$, each $p_t = a_{k-1, r_t}$ for a unique $r_t \in \{0, \dots, T(k-1) - 1\}$. The boundary clauses (8) force $r_0 = 0$ (no $R_{k-2} 1$), $r_{m-1} = T(k-1) - 1$ (no $R_{k-2} 0$), and $r_t < T(k-1) - 1$ for all $t < m - 1$ (every earlier block has some $R_{k-2} 0$). Finally, fix any $0 \le t < m - 1$. In the forbidden pattern for clause (9), the outer $L_{k-1} \dots R_{k-1}$ brackets enclose exactly one $R_{k-1}\mathsf{bit} L_{k-1}$ flanked by $W_{k-1}$ on both sides, so any match inside $w$ lies in a single adjacent pair $L_{k-1} p_t R_{k-1} c_t L_{k-1} p_{t+1} R_{k-1}$. Moreover, because the flanking $W_{k-1}$ factors contain neither $L_{k-1}$ nor $R_{k-1}$, the first matched $W_{k-2}$ stops at the first $R_{k-2}$ after its opening $L_{k-2}$ inside $p_t$ (yielding some $a_{k-2,i}$), and the second matched $W_{k-2}$ stays inside $p_{t+1}$ (yielding some $a_{k-2,j}$). Writing $p_t = \prod_{i=0}^{M'-1} L_{k-2} a_{k-2,i} R_{k-2} d_i$ and $p_{t+1} = \prod_{j=0}^{M'-1} L_{k-2} a_{k-2,j} R_{k-2} d'_j$ ($M' = T(k-2)$), the prefix $u_t$ of $p_t$ before $L_{k-2} a_{k-2,i}$ lies in $W_{k-1}$ and contains $R_{k-2} 0$ iff some $h < i$ has $d_h = 0$ (since $a_{k-2,h} \in W_{k-2}$ contains no $R_{k-2}$). By Lemma 2(2) and IH (b) for $k - 2$, the trimmed word $a_{k-2,i} R_{k-2} d_i \dots L_{k-2} a_{k-2,j}$ satisfies $\overline{\nu_{k-2}}$ iff $i = j$. Thus avoiding $B^{\mathrm{same}}_{k-1}$ when $u_t \in U_{k-1}$ and $B^{\mathrm{diff}}_{k-1}$ when $u_t \in V_{k-1}$ enforces: for every $0 \le i < M'$, $d'_i = 1 - d_i$ if $d_0 = \dots = d_{i-1} = 1$, and $d'_i = d_i$ otherwise. Since $r_t < T(k-1) - 1$, this forces $r_{t+1} = r_t + 1$. By induction on $t$, $m = T(k-1)$ and $r_t = t$ for all $t$, so $w \in A_k$. $\square$

---

## 6. Exact Alternating Box Rank, Polynomial Size, and Unconditional Tower Lower Bound

**Lemma 4 (Exact Ranks and Polynomial Size).**
1. For every $k \ge 0$: $(ar_\Box(\nu_k), ar_\Diamond(\nu_k)) = (k, k + 1)$, and $|\nu_k| \le 1000(k+1)^2$.
2. For every $k \ge 2$: $(ar_\Box(\varphi_k), ar_\Diamond(\varphi_k)) = (k, k - 1)$ (so $ar(\varphi_k) = k$); for $k = 1$, $(2, 1)$; for $k = 0$, $(0, 0)$. For every $k \ge 0$: $|\varphi_k| \le 500(k+1)^3$.

*Proof.* By Lemma 1(5) and direct induction:
- *Ranks:* Every $\mathrm{word}(s)$ has $(0, 0)$ for $|s| \le 1$ and $(0, 1)$ for $|s| \ge 2$ (in particular, $ar_\Box(\mathrm{word}(s)) = 0$ for all $s$, including all $\mathcal{L}_j, \mathcal{R}_j$); $\mathcal{W}_j, \mathcal{W}_j^R, \mathcal{U}_j$ have $(1, 0)$; $\mathcal{V}_j$ has $(1, 1)$. Thus $\nu_0$ has $(0, 1)$, and for $k \ge 1$, $\Delta_{k-1}$ has $(1, 2)$ while $\mathrm{trim}(\overline{\nu_{k-1}})$ has $(k, k+1)$, giving $(ar_\Box(\nu_k), ar_\Diamond(\nu_k)) = (k, k+1)$. For $\alpha_0 = \mathsf{bit}$: $(0, 0)$. For $\alpha_1$: Format bullets 5 and 6 ($\mathrm{avoids}(\mathcal{L}_0 \odot \mathcal{W}_0^R \odot \mathcal{L}_0)$) and the Well-formed blocks clause (7) each give $(2, 1)$, and all other clauses give $\le (1, 1)$, so $(2, 1)$. For $k \ge 2$: clause (7) gives $(\max(2, k-1), \max(1, k-2))$; Format/boundary clauses (1)–(6), (8) give $\le (2, 1)$; in clause (9), $\mathrm{trim}(\overline{\nu_{k-2}})$ has $(k-1, k)$, so $\mathrm{avoids}(\dots)$ has $(k, k-1)$, yielding $(ar_\Box(\alpha_k), ar_\Diamond(\alpha_k)) = (k, k-1)$. Conjoining with $p_I$ leaves ranks unchanged.
- *Sizes:* By Lemma 1(5), $|\mathcal{L}_j| = |\mathcal{R}_j| = 17j + 35$ and $|\mathcal{W}_j| = 34j + 139$. In $\nu_k$ ($k \ge 1$), $\nu_{k-1}$ occurs **once** and all remaining subformulas sum to a linear function of $k$:
  $$|\nu_k| - |\nu_{k-1}| = 527k + 1934 \quad (k \ge 1), \quad |\nu_0| = 275,$$
  giving $|\nu_k| = 275 + 1934k + 527k(k+1)/2 = 263.5 k^2 + 2197.5 k + 275 \le 1000(k+1)^2$ for all $k \ge 0$ (verified directly for $k = 0..10$ in `verify.py`, and for all $k \ge 0$ because $1000(k+1)^2 - |\nu_k| = 736.5 k^2 - 197.5 k + 725$ has positive leading coefficient and negative discriminant $(-197.5)^2 - 4(736.5)(725) = 39006.25 - 2135850 = -2096843.75 < 0$).
  In $\alpha_k$ ($k \ge 2$), $\alpha_{k-1}$ occurs **once**, $\nu_{k-2}$ occurs **twice**, and every remaining term has tree size linear in $k$ (each $\mathcal{L}_j, \mathcal{R}_j, \mathcal{W}_j, \mathcal{U}_j, \mathcal{V}_j$ appears a fixed constant number of times independent of $k$). Hence $|\varphi_k| - |\varphi_{k-1}| - 2|\nu_{k-2}|$ is an affine function of $k$ for all $k \ge 2$; combined with the closed form for $|\nu_{k-2}|$, $|\varphi_k| - |\varphi_{k-1}|$ is a quadratic polynomial in $k$ for all $k \ge 2$. Evaluating at $k = 2, 3, 4$ (and cross-checking through $k = 10$ in `verify.py`) yields the exact identity
  $$|\varphi_k| - |\varphi_{k-1}| = 527k^2 + 3902k - 1590 \quad (k \ge 2),$$
  with $|\varphi_0| = 5$, $|\varphi_1| = 1815$. Since $500((k+1)^3 - k^3) - (527k^2 + 3902k - 1590) = 973k^2 - 2402k + 2090$ has negative discriminant $2402^2 - 4(973)(2090) = 5769604 - 8134280 = -2364676 < 0$, it is strictly positive for all $k \ge 2$, and since $|\varphi_1| = 1815 \le 4000 = 500 \cdot 2^3$, induction gives $|\varphi_k| \le 500(k+1)^3$ for all $k \ge 0$. $\square$

**Theorem 1 (Unconditional Proof of `0810.5516` Conjecture 1).** *Every NFA recognizing $[\![\varphi_k]\!]_\mathcal{M}$ ($k \ge 2$) has at least $T(k-1) + 2$ states and at least $T(k-1) + 1$ transition edges. Consequently, the formula complexity (both output size and running time) of global model checking for $\mathbf{K}_t$ on the fixed rational Kripke model $\mathcal{M}$ is unconditionally non-elementary in the alternating box rank $ar_\Box(\varphi)$ (and also in the formula size $|\varphi|$).*

*Proof.* By Lemma 3(a), $[\![\varphi_k]\!]_\mathcal{M} = I \cdot A_k$, which is nonempty (cardinality $T(k) \ge 4$) and consists exclusively of words of length $\ge 1 + 2T(k-1) \ge T(k-1) + 1$. Let $\mathcal{A}$ be any NFA (possibly with $\varepsilon$-transitions) recognizing $I \cdot A_k$, let $u \in I \cdot A_k$ be a shortest word, and along an accepting run on $u = u_1 \dots u_{|u|}$ let $r_0$ be the state just before reading $u_1$ and $r_i$ be the state just after reading $u_i$ ($1 \le i \le |u|$). If $\mathcal{A}$ had at most $|u|$ states, two states $r_i = r_j$ ($0 \le i < j \le |u|$) would coincide, and deleting the subrun from $r_i$ to $r_j$ would yield an accepting run on a strictly shorter word in $I \cdot A_k$, contradiction. Hence $\mathcal{A}$ has at least $|u| + 1 \ge T(k-1) + 2$ states and traverses at least $|u| \ge T(k-1) + 1$ distinct non-$\varepsilon$ transition edges.

Finally, write $\mathrm{tower}(0, x) := x$ and $\mathrm{tower}(h+1, x) := 2^{\mathrm{tower}(h, x)}$, so $T(m) = \mathrm{tower}(m, 2)$. By Lemma 4, $ar_\Box(\varphi_k) = k$ and $|\varphi_k| \le 500(k+1)^3$ for all $k \ge 2$. For any fixed height $h \ge 1$ and constant $C \ge 1$, once $k \ge h + 5$ is large enough that $2^{2^{k - 1 - h}} > C(500(k+1)^3 + k)$ (noting by induction that $\mathrm{tower}(d, 2) \ge 2^{2^d}$ for all $d \ge 4$, since $\mathrm{tower}(4, 2) = 2^{65536} = 2^{2^{16}} = 2^{2^{2^4}}$), we have
$$T(k-1) = \mathrm{tower}\bigl(h,\, \mathrm{tower}(k - 1 - h, 2)\bigr) > \mathrm{tower}\bigl(h,\, C(|\varphi_k| + ar_\Box(\varphi_k))\bigr).$$
Thus no elementary function of $ar_\Box(\varphi)$ (nor even of $|\varphi| + ar_\Box(\varphi)$) bounds the output NFA size or running time of global model checking for $\mathbf{K}_t$ on $\mathcal{M}$. $\square$

---

## 7. Non-Claims and Scope Notes

- We use **11 letters** and **11 fixed regular propositions** in the fixed rational Kripke model $\mathcal{M}$ (all explicitly allowed by `0810.5516` `l. 290`); we do not claim the same lower bound for a proposition-free ($0$-proposition) model or a fixed automatic (synchronous) single-relation model.
- Our formulas use only forward operators $\langle R\rangle, [R]$ (a proper fragment of $\mathbf{K}_t$, so the lower bound holds a fortiori for full $\mathbf{K}_t$).
- This target is completely separate from `targets/bekker-0810.5516-counting-rkm/` (§7.2 counting modalities).
- This proof does **not** claim tightness (an upper bound matching $\mathrm{tower}(ar_\Box(\varphi), \cdot)$ is already given in `0810.5516` §6.2 for $mr(\varphi)$, and via alternating/nested complementation for $ar_\Box(\varphi)$).
