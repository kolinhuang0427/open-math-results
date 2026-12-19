# Proof: Adding `SWAP` Never Decreases Gate Count (or `CNOT`-Bounded Cost) in `k+2` ROM-Based `CNT` Reversible Circuits

**Target:** `spmh-0207001-rom-k2-swap` (Shende–Prasad–Markov–Hayes, `arXiv:quant-ph/0207001v4`, 2002 / *IEEE Trans. CAD* 22(6):710–722, 2003, `01_clean.tex` L1734–1742)
**Status:** Complete, unconditional proof (zero gaps, exact algebraic argument).
**Verifier:** `verify.py` (promoted from `notes/verify_swap_elim.py`, exact zero-float Boolean truth-table verification) + `notes/check-2-verify.py` + `notes/prove_k3.cpp` (exhaustive `k=3` verification).

---

## Setting and Definitions

Let $k \ge 0$ and label the $k + 2$ wires by $x = (x_0, \dots, x_{k-1}) \in \{0, 1\}^k$ (read-only **ROM** wires, unchanged at every intermediate step) and $(a, b) \in \{0, 1\}^2$ (the two writable wires).

Write composition in **execution order** as $C_1 ; C_2$ (apply $C_1$ first, then $C_2$), or in functional order as $C_2 \circ C_1$. We use **functional order** ($C_2 \circ C_1$ applies $C_1$ first, then $C_2$) throughout.

Let $\mathcal{G}$ be any reversible gate library on $(x, a, b)$ satisfying:
1. **(ROM preservation)** Every gate $G \in \mathcal{G}$ fixes all $k$ ROM wires: $G(x, a, b) = (x, a', b')$.
2. **(Writable CNOTs present)** Both $C_{a\to b} : (x, a, b) \mapsto (x, a, b \oplus a)$ and $C_{b\to a} : (x, a, b) \mapsto (x, a \oplus b, b)$ belong to $\mathcal{G}$.
3. **(Swap symmetry)** Writing $S : (x, a, b) \mapsto (x, b, a)$ for the SWAP gate on the two writable wires, for every $G \in \mathcal{G}$ the conjugated gate $\bar{G} := S \circ G \circ S$ belongs to $\mathcal{G}$.
4. **(No hidden $b \to a$ coupling at $x = 0^k$)** For every gate $G \in \mathcal{G} \setminus \{C_{b\to a}\}$, the $a$-output of $G(0^k, a, b)$ does not depend on $b$, and is a bijection in $a$ (i.e., either $a$ or $a \oplus 1$).

*(Check: Every gate of the standard `CNT` library on $k+2$ ROM wires satisfies (1)–(4):
- $N(a) : (x, a, b) \mapsto (x, a\oplus 1, b)$ and $N(b) : (x, a, b) \mapsto (x, a, b\oplus 1)$ swap under $S$-conjugation; on $x=0^k$, $N(a)$ outputs $a\oplus 1$ and $N(b)$ outputs $a$.
- $C(x_i; a), C(x_i; b)$ swap under $S$-conjugation; on $x=0^k$ both are the identity (output $a$).
- $T(x_i, x_j; a), T(x_i, x_j; b)$ swap under $S$-conjugation; on $x=0^k$ both are the identity (output $a$).
- $T(x_i, a; b), T(x_i, b; a)$ swap under $S$-conjugation; on $x=0^k$ both are the identity (output $a$).
- $C_{a\to b}$ and $C_{b\to a}$ swap under $S$-conjugation; on $x=0^k$, $C_{a\to b}$ outputs $a$.
The restricted 1-ROM-control library `OPT T` (excluding $T(x_i, x_j; a/b)$) also satisfies (1)–(4), as does the generalized `MCT` library with arbitrarily many uncomplemented ROM controls per gate.)*

Notice $S$ is an involution ($S^2 = \mathrm{id}$), and condition (3) implies the commutation rule
$$S \circ G = \bar{G} \circ S \qquad \text{and} \qquad G \circ S = S \circ \bar{G} \qquad \forall G \in \mathcal{G}.$$
In particular, $\overline{C_{a\to b}} = C_{b\to a}$ and $\overline{C_{b\to a}} = C_{a\to b}$.

---

## Main Theorem

**Theorem (Elimination of `SWAP` in `k+2` ROM-based reversible circuits).**
Let $k \ge 0$ and let $\mathcal{G}$ satisfy (1)–(4). Let $w : \mathcal{G} \cup \{S\} \to \mathbb{R}_{\ge 0}$ be any additive gate cost satisfying $w(\bar{G}) = w(G)$ for all $G \in \mathcal{G}$ and $w(S) \ge w(C_{a\to b}) = w(C_{b\to a})$ (in particular, unit gate count $w \equiv 1$, or quantum CNOT cost where $w(S) = 3 w(C)$).

Let $C_{\mathrm{CNTS}}$ be any $(\mathcal{G} \cup \{S\})$-circuit on $k+2$ wires with $s \ge 0$ occurrences of $S$ that satisfies **any one** of the following specifications (for an arbitrary Boolean function $f : \{0, 1\}^k \to \{0, 1\}$, or more generally an arbitrary $h : \{0, 1\}^{k+1} \to \{0, 1\}$):
- **(A) Dirty ancilla, dirty target (Lemma 20 / `lem:Trava`):** $C_{\mathrm{CNTS}}(x, a, b) = (x, a, b \oplus h(x, a))$ for all $(x, a, b) \in \{0, 1\}^{k+2}$ (includes $\pi_f(x, a, b) = (x, a, b \oplus f(x))$).
- **(A$'$) Symmetric dirty ancilla:** $C_{\mathrm{CNTS}}(x, a, b) = (x, a \oplus h(x, b), b)$ for all $(x, a, b) \in \{0, 1\}^{k+2}$.
- **(B) Clean ancilla ($a = 0$), dirty target:** $C_{\mathrm{CNTS}}(x, 0, b) = (x, 0, b \oplus f(x))$ for all $(x, b) \in \{0, 1\}^{k+1}$.
- **(C) Dirty ancilla, clean target ($b = 0$):** $C_{\mathrm{CNTS}}(x, a, 0) = (x, a, f(x))$ for all $(x, a) \in \{0, 1\}^{k+1}$.
- **(D) Both clean ($a = b = 0$):** $C_{\mathrm{CNTS}}(x, 0, 0) = (x, 0, f(x))$ for all $x \in \{0, 1\}^k$.

Then there exists a pure $\mathcal{G}$-circuit $C'$ satisfying the **exact same specification** such that:
- $C'$ contains **zero** $S$ gates;
- If $s$ is even, $C'$ has the exact same counts of all non-$S$ gates (up to $a \leftrightarrow b$ relabeling) and total cost $w(C') = w(C_{\mathrm{CNTS}}) - s \cdot w(S) \le w(C_{\mathrm{CNTS}})$ (strictly fewer gates if $s \ge 2$).
- If $s$ is odd, then in cases (A), (A$'$), (B), (C), $C'$ has the exact same counts of all gates in $\mathcal{G} \setminus \{C_{a\to b}, C_{b\to a}\}$ (up to $a \leftrightarrow b$ relabeling), exactly one additional gate in $\{C_{a\to b}, C_{b\to a}\}$, zero $S$ gates, and total cost
  $$w(C') = w(C_{\mathrm{CNTS}}) - s \cdot w(S) + w(C_{a\to b}) \le w(C_{\mathrm{CNTS}})$$
  (strictly fewer gates if $s \ge 3$). In case (D), $w(C') = w(C_{\mathrm{CNTS}}) - s \cdot w(S) < w(C_{\mathrm{CNTS}})$.

In particular, adding `S` to `CNT` (or to the 1-ROM-control library `OPT T`, or to `MCT` with positive ROM controls) **never** decreases the optimal gate count for $k+2$ ROM-based synthesis for any $k \ge 0$ and any $f : \{0, 1\}^k \to \{0, 1\}$.

---

## Proof

**Step 1 (Push all `S` gates to the output).**
Using the exact commutation identity $G \circ S = S \circ \bar{G}$ repeatedly, move every $S$ gate in $C_{\mathrm{CNTS}}$ to the far left (output side). Because $G \mapsto \bar{G}$ maps $\mathcal{G}$ to $\mathcal{G}$ and preserves $w$, this yields
$$C_{\mathrm{CNTS}} = S^s \circ P,$$
where $P$ is a pure $\mathcal{G}$-circuit whose total cost is $w(P) = w(C_{\mathrm{CNTS}}) - s \cdot w(S)$ and whose gate count is $|P| = |C_{\mathrm{CNTS}}| - s$ (with the same multiset of non-$S$ gates up to $a \leftrightarrow b$ relabeling).

**Step 2 (Even $s$).**
Since $S^2 = \mathrm{id}$, if $s$ is even then $C_{\mathrm{CNTS}} = P$. Setting $C' := P$ finishes the proof.

**Step 3 (Odd $s$, case (D)).**
If $s$ is odd, then $C_{\mathrm{CNTS}} = S \circ P$. In case (D), for every $x \in \{0, 1\}^k$, $S(P(x, 0, 0)) = (x, 0, f(x))$, so $P(x, 0, 0) = (x, f(x), 0)$. Set $C' := \bar{P} = S \circ P \circ S$ (obtained by swapping wire labels $a \leftrightarrow b$ in every gate of $P$). Then $C'(x, 0, 0) = S(P(x, 0, 0)) = (x, 0, f(x))$ for all $x \in \{0, 1\}^k$, with $w(C') = w(P) = w(C_{\mathrm{CNTS}}) - s \cdot w(S)$.

**Step 4 (Odd $s$, cases (A), (A$'$), (B), (C) — forcing lemma).**
By symmetry under conjugating the specification by $S$ (exchanging $a \leftrightarrow b$), case (A$'$) follows identically from case (A) with $C_{a\to b}$ in place of $C_{b\to a}$. We treat cases (A), (B), (C).

Since $s$ is odd, $C_{\mathrm{CNTS}} = S \circ P$, so for every valid input $(x, a, b)$ in the specification, $P(x, a, b) = S(C_{\mathrm{CNTS}}(x, a, b))$.

**Claim:** $P$ must contain at least one occurrence of $C_{b\to a}$.

*Proof of Claim:* Suppose for contradiction that $P$ contains no gate equal to $C_{b\to a}$. Write $P = G_L \circ \cdots \circ G_1$, with each $G_t \in \mathcal{G} \setminus \{C_{b\to a}\}$. Restrict to the input slice $x = 0^k$ (which is in the domain $\{0, 1\}^k$ in all cases). By property (1), every intermediate state stays in $\{0^k\} \times \{0, 1\}^2$. By property (4), each $G_t$ acts on the $a$-coordinate of $(0^k, a, b)$ as either $\mathrm{id}$ or $\mathrm{NOT}$ (independent of $b$). By induction on $L$, there is a single constant $c \in \{0, 1\}$ such that for **all** $(a, b) \in \{0, 1\}^2$,
$$\bigl(P(0^k, a, b)\bigr)_a = a \oplus c.$$
Now evaluate at specific inputs:
- In cases (A) and (B), both $(0^k, 0, 0)$ and $(0^k, 0, 1)$ are valid inputs, and
  $$P(0^k, 0, 0) = (0^k, h(0^k, 0), 0), \qquad P(0^k, 0, 1) = (0^k, 1 \oplus h(0^k, 0), 0)$$
  (with $h(0^k, 0) = f(0^k)$ in case (B)). Their $a$-coordinates are $h(0^k, 0)$ and $1 \oplus h(0^k, 0)$, which are **unequal**, contradicting $(P(0^k, 0, 0))_a = c = (P(0^k, 0, 1))_a$.
- In case (C), both $(0^k, 0, 0)$ and $(0^k, 1, 0)$ are valid inputs, and
  $$P(0^k, 0, 0) = (0^k, f(0^k), 0), \qquad P(0^k, 1, 0) = (0^k, f(0^k), 1).$$
  Their $a$-coordinates are **equal**, contradicting $(P(0^k, 0, 0))_a = c \ne 1 \oplus c = (P(0^k, 1, 0))_a$.

This proves the Claim. $\square$

**Step 5 (Exact elimination via $C_{b\to a} = C_{a\to b} \circ S \circ C_{a\to b}$).**
By the Claim, decompose $P$ at any occurrence of $C_{b\to a}$:
$$P = A \circ C_{b\to a} \circ B,$$
where $A$ and $B$ are pure $\mathcal{G}$-circuits with $w(A) + w(B) = w(P) - w(C_{b\to a})$.

Verify the exact 2-bit identity on all $(x, a, b) \in \{0, 1\}^{k+2}$:
$$(C_{a\to b} \circ S \circ C_{a\to b})(x, a, b) = C_{a\to b}(S(x, a, b \oplus a)) = C_{a\to b}(x, b \oplus a, a) = (x, b \oplus a, a \oplus (b \oplus a)) = (x, a \oplus b, b) = C_{b\to a}(x, a, b).$$
Substituting into $C_{\mathrm{CNTS}} = S \circ P$:
$$C_{\mathrm{CNTS}} = S \circ A \circ C_{a\to b} \circ S \circ C_{a\to b} \circ B.$$
Push the inner $S$ to the left past $A \circ C_{a\to b}$ using $S \circ G = \bar{G} \circ S$ and $\overline{C_{a\to b}} = C_{b\to a}$:
$$C_{\mathrm{CNTS}} = S \circ S \circ \bar{A} \circ C_{b\to a} \circ C_{a\to b} \circ B = \bar{A} \circ C_{b\to a} \circ C_{a\to b} \circ B.$$
Define $C' := \bar{A} \circ C_{b\to a} \circ C_{a\to b} \circ B$.
- $C'$ computes the **exact same permutation on all $\{0, 1\}^{k+2}$** as $C_{\mathrm{CNTS}}$ (hence satisfies the specification in all cases (A), (B), (C)).
- $C'$ uses only gates in $\mathcal{G}$ (zero $S$ gates).
- The cost of $C'$ is:
  $$w(C') = w(\bar{A}) + w(C_{b\to a}) + w(C_{a\to b}) + w(B) = w(A) + w(B) + 2 w(C_{a\to b}) = w(P) + w(C_{a\to b}) = w(C_{\mathrm{CNTS}}) - s \cdot w(S) + w(C_{a\to b}) \le w(C_{\mathrm{CNTS}}),$$
  since $s \ge 1$ and $w(S) \ge w(C_{a\to b}) = w(C_{b\to a}) \ge 0$.
- For unit gate count ($w \equiv 1$): $|C'| = |C_{\mathrm{CNTS}}| - s + 1 \le |C_{\mathrm{CNTS}}|$ (and strictly smaller whenever $s \ge 3$). $\blacksquare$

---

## Remarks & Tightness Check

1. **Tightness for $w(S) = 0$ (free wire relabeling at the output):**
   Our proof gives $\operatorname{opt}_{\mathrm{CNT}}(\pi_f) \le \operatorname{opt}_{\mathrm{CNT}}(S \circ \pi_f) + 1$.
   Experimentally (`notes/prove_k3.cpp`), for the 1-ROM-control restricted library (`OPT T`) at $k = 3$ and $f(x_0, x_1, x_2) = (1 \oplus x_2)(x_0 \oplus x_1)$ (`tt = 6`), we found the exact gap $+1$:
   - $\operatorname{opt}_{\mathrm{OPT\,T}}(\pi_f) = 8$,
   - $\operatorname{opt}_{\mathrm{OPT\,T}}(S \circ \pi_f) = 9$, with witness (in execution order):
     `C(a;b) T(x2,a;b) C(x0;a) C(x1;a) T(x2,a;b) C(b;a) C(a;b) C(x1;b) C(x0;b)`.
   Applying Step 5 to the unique `C(b;a)` gate produces an 8-gate pure `OPT T` circuit (after canceling the resulting adjacent `C(b;a) C(b;a)` pair)!
   In fact, for $k = 2, r = 1, \mathrm{NOR}_2$ (`tt = 1`), $\operatorname{opt}(\pi_f) = 7, \operatorname{opt}(S \circ \pi_f) = 9$ (gap $+2$).
   For $k = 3, r = 0$ (unrestricted `OPT`), across all 80 $S_3$-canonical 3-variable functions (`tt` up to depth 9; max `OPT` is 11), `min(opt(S o pi_f) - opt(pi_f)) = 2` (e.g., `tt = 104`, $7$ vs $9$).
   Whether $\operatorname{opt}_{\mathrm{CNT}}(S \circ \pi_f) = \operatorname{opt}_{\mathrm{CNT}}(\pi_f) - 1$ can ever occur (i.e., whether a *zero-cost* wire relabeling $S$ at the end could ever save 1 gate) is a distinct sub-question not needed for SPMH's unit-cost `CNTS` library.

2. **Sharp boundary / why hypothesis (4) matters:**
   - The proof crucially uses that $x = 0^k$ kills all ROM-controlled gates (so `C(b; a)` is forced).
   - If **negated** (0-active) ROM controls were added to the library, or if the specification were a **partial** function whose domain excludes a single common point killing all ROM-controlled gates, the forcing argument would fail (for example, $T(x_0, b; a)$ and $T(\bar{x}_0, b; a)$ together act as $C_{b\to a}$ without containing $C_{b\to a}$). Note that in SPMH (2002), `CNT` has only positive controls and $f$ is a total Boolean function on $\{0, 1\}^k$.
   - For **general $k+m$ with $m \ge 3$ writable wires**, the forcing lemma for a single direct gate $C_{a_2 \to a_1}$ no longer applies directly because intermediate wires $a_3, \dots, a_m$ can mediate $a_2 \to a_1$ (e.g., via $C_{a_2\to a_3}$ and $C_{a_3\to a_1}$), and more general permutations in $S_m$ can occur. The theorem above settles the exact $k+2$ question posed by SPMH (2002).
