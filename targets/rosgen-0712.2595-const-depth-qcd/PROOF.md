# Constant-Depth Quantum Circuit Distinguishability Without Fan-Out Is $\mathsf{QIP}$-Complete

**Target:** Bill Rosgen, *"Distinguishing Short Quantum Computations"*, `arXiv:0712.2595v1` (*STACS 2008*, `doi:10.4230/LIPIcs.STACS.2008.1322`), Section 7 (`\section{Conclusion}`), bullet 3 (also repeated as open in Rosgen's 2009 PhD thesis, `arXiv:0909.3930v1`, `conclusion.tex:45–49`):
> *"What is the complexity of distinguishing constant depth quantum circuits that do not use the unbounded fan-out gate?"*

---

## Theorem & Model Specification

We work in the mixed-state quantum circuit model used in Rosgen (`arXiv:0712.2595v1`, Section 2, following Aharonov–Kitaev–Nisan 1998): circuits act on qubits using unitary gates from the fixed finite universal 1- and 2-qubit gate set
$$\mathcal{G} = \{H, T, \mathrm{CNOT}\}$$
(where $T = \mathrm{diag}(1, e^{i\pi/4})$, so $S = T^2$, $Z = T^4$, $S^\dagger = T^6$, $T^\dagger = T^7$, $X = HZH$, and $\mathrm{SWAP}$ is 3 $\mathrm{CNOT}$s), with ancillary qubits initialized to $|0\rangle$ at the start of the circuit and computational-basis measurements / partial traces performed at the end.

Crucially, **no unbounded fan-out gate is permitted**: at every depth layer, each gate acts on at most $2$ qubits, the gates within each layer act on pairwise disjoint sets of qubits (so every wire has fan-out $1$ per layer), and the total number of layers is bounded by a universal constant $D_0 = O(1)$ independent of the input size $n$ and the instance circuits.

For constants $0 < b < a \le 2$, $\mathsf{Const\text{-}depth\ QCD}_{a,b}$ (without unbounded fan-out, over $\mathcal{G}$) is the promise problem whose input is a pair of such constant-depth mixed-state quantum circuits $(R_0, R_1)$ with equal input and output dimensions, promised that either:
- **YES:** $\|R_0 - R_1\|_\diamond \ge a$, or
- **NO:** $\|R_0 - R_1\|_\diamond \le b$.

Here $\| \Phi \|_\diamond = \sup_{\rho \in \mathcal{D}(\mathcal{H}\otimes \mathcal{H})} \|(\Phi \otimes I_{\mathcal{L}(\mathcal{H})})(\rho)\|_{\mathrm{tr}}$ is the diamond norm and $\|X\|_{\mathrm{tr}} = \mathrm{tr}\sqrt{X^* X}$.

> **Theorem.** *For every constant $0 < b < 2$, $\mathsf{Const\text{-}depth\ QCD}_{2,b}$ without the unbounded fan-out gate (in the mixed-state circuit model over $\mathcal{G} = \{H, T, \mathrm{CNOT}\}$) is $\mathsf{QIP}$-complete (hence $\mathsf{PSPACE}$-complete) under deterministic polynomial-time Karp reductions.*

In fact, the reduction yields **exact** completeness $\|R_0 - R_1\|_\diamond = 2$ on every YES instance and soundness $\|R_0 - R_1\|_\diamond \le b$ on every NO instance.

### Containment in $\mathsf{QIP}$
$\mathsf{Const\text{-}depth\ QCD}_{2,b}$ is a syntactic restriction of polynomial-size $\mathsf{QCD}_{2,b}$, which lies in $\mathsf{QIP}$ by Rosgen–Watrous (`cs/0407056`, *CCC 2005*, Theorem 3.1 / Protocol 3.1: the verifier sends a hidden bit $r \in \{0,1\}$'s output $R_r(\rho)$ along with a reference register to the prover and accepts with probability $\frac{1}{2} + \frac{1}{4}\|R_0 - R_1\|_\diamond$).

---

## Proof Overview

The hardness proof has four self-contained steps, all executed in deterministic polynomial time and producing circuits of universal constant depth over $\mathcal{G} = \{H, T, \mathrm{CNOT}\}$ with no unbounded fan-out:

1. **Exact-completeness $\mathsf{QIP}(3)$ over $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}, C\text{-}H, C^3\text{-}\mathrm{NOT}\}$:** Reduce any $L \in \mathsf{QIP}$ (via $\mathsf{QIP} = \mathsf{PSPACE} = \mathsf{IP}$) to a 3-message quantum interactive proof with exact completeness $c = 1$ and soundness $s = 1 - 1/\mathrm{poly}(n)$, using no irrational rotations.
2. **$\mathsf{QIP}(3) \to \mathsf{Const\text{-}depth\ CI}_{1, 1 - 1/q(n)}$ (no fan-out):** Encode the two bounded-degree verifier circuits $\widetilde{V}_1, \widetilde{V}_2^{-1}$ into two constant-depth mixed-state circuits $C_0, C_1$ that measure the local terms of Feynman–Kitaev Hamiltonians $H_0, H_1$ in $O(1)$ vertex-disjoint parallel layers, output a decohered clock flag plus a conditionally reset output register $\mathcal{K}$, and achieve exact maximum output fidelity $1$ on YES instances and $\le 1 - 1/q(n)$ on NO instances.
3. **Amplification ($\mathsf{Const\text{-}depth\ CI}_{1, 1 - 1/q(n)} \to \mathsf{Const\text{-}depth\ CI}_{1, b/2}$):** Take the $k$-fold parallel tensor power $(C_0^{\otimes k}, C_1^{\otimes k})$ with $k = \lceil q(n) \ln(2/b) \rceil$. Depth is unchanged and maximum output fidelity multiplies exactly.
4. **$\mathsf{Const\text{-}depth\ CI}_{1, b/2} \to \mathsf{Const\text{-}depth\ QCD}_{2, b}$ (no fan-out):** Purify $C_0^{\otimes k}, C_1^{\otimes k}$ to constant-depth unitaries $P_0, P_1$ of $N_0, N_1$ gates ($N = N_0 + N_1$). Introduce $N$ control qubits $b_1,\dots,b_N$, enforce equality $b_1 = \dots = b_N$ *coherently* via the local parity-and-tag gadget $s_i = b_i \oplus b_{i+1}$, $g_i = s_i \land b_i$ (traced out), apply each slot gate controlled on its own $b_i$ (placing the control *before* compiling to $\mathcal{G}$ so no non-exact $C\text{-}T$ gate ever appears), and apply $Z(b_1)$ in $R_1$ only.

---

## Step 1: Exact-Completeness $\mathsf{QIP}(3)$ Over an Exact Gate Set

Let $L \in \mathsf{QIP}$. By Jain–Ji–Upadhyay–Watrous (*J. ACM* 2011, `arXiv:0907.4737`), $\mathsf{QIP} = \mathsf{PSPACE}$; by Shamir (1992), $\mathsf{PSPACE} = \mathsf{IP}$, so $L$ admits a classical interactive proof system with **exact completeness** $c = 1$ and soundness $s_0 \le 1/2$, whose verifier flips fair coins and performs deterministic polynomial-time computation.

By padding with dummy no-op rounds (appended at the end, leaving the output unchanged) and padding all messages to a common length $\mu_0$ and workspaces to a common length $w_0$, we assume the verifier has $m_0 = 2^r + 1$ moves $V^{(0)}_1, \dots, V^{(0)}_{2^r+1}$ with $r := \lceil \log_2 \max(2, m_{\mathrm{orig}} - 1) \rceil \ge 1$ (so $2^r < 2 \max(2, m_{\mathrm{orig}} - 1) = \mathrm{poly}(n)$ and $r = O(\log n)$). Realize each $V^{(0)}_s$ as a reversible unitary circuit over $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}\}$ acting on $(\mathcal{W}^{(0)}, \mathcal{M}^{(0)})$ (with all verifier ancillas initially $|0\rangle$ inside $\mathcal{W}^{(0)}_0$, internal reversible scratch ancillas uncomputed back to $|0\rangle$ after each move, fair coins prepared as $H|0\rangle$ into fresh private registers retained in $\mathcal{W}^{(0)}$, and each incoming prover message copied via $\mathrm{CNOT}$s into a private untouched transcript register so quantum soundness equals classical soundness $\le s_0$).

We apply the following turn-halving reduction (following Kitaev–Watrous 2000) $r$ times for $j = 1, \dots, r$, compressing $m_{j-1} = 2k_j - 1$ verifier moves down to $m_j = k_j$ verifier moves where $k_j := 2^{r-j} + 1 \ge 2$ (thus $2^r + 1 \to 2^{r-1} + 1 \to \cdots \to 3 \to 2$, stopping at $2$ verifier moves, i.e., $3$ messages):

- **Halving step ($j - 1 \to j$, compressing $2k - 1 \to k$ moves with $k = k_j \ge 2$):** Given verifier unitaries $(V^{(j-1)}_1, \dots, V^{(j-1)}_{2k-1})$ with completeness $1$, soundness $s \le 1 - \delta$ ($\delta > 0$), message width $\mu_{j-1}$, and workspace width $w_{j-1}$, define a $k$-move verifier $V^{(j)} = (V^{(j)}_1, \dots, V^{(j)}_k)$ with workspace width $w_j := w_{j-1} + 4$ (adding fresh qubits $b_j, b_j^{\mathrm{copy}}, b_j^{\mathrm{msg}}, \mathcal{O}^{(j)}$ to $\mathcal{W}^{(j-1)}_0$) and message width $\mu_j := \mu_{j-1} + w_{j-1} + 1$ (padding all messages after message $2$ with $w_{j-1} + 1$ untouched $|0\rangle$ qubits):
  1. **Move $V^{(j)}_1$:** Receive $\mathcal{M}^{(j)}_1$ containing $(\mathcal{W}^{(j-1)}_k, \mathcal{M}^{(j-1)}_{2k})$ (plus $1$ dummy $|0\rangle$ qubit). Prepare a fair coin $b_j$ via $H|0\rangle$, copy it via $\mathrm{CNOT}(b_j \to b_j^{\mathrm{copy}})$ and $\mathrm{CNOT}(b_j \to b_j^{\mathrm{msg}})$, and $\mathrm{SWAP}$ the $w_{j-1}$ qubits of $\mathcal{W}^{(j-1)}_k$ with the $|0^{w_{j-1}}\rangle$ slots of $\mathcal{W}^{(j)}_0$ (and $\mathrm{SWAP}$ $b_j^{\mathrm{msg}}$ out into $\mathcal{M}^{(j)}_2$, taking the dummy slot in).
     - If $b_j = 0$: apply $(V^{(j-1)}_k)^{-1}$ to $(\mathcal{W}^{(j-1)}_k, \mathcal{M}^{(j-1)}_{2k}) \to (\mathcal{W}^{(j-1)}_{k-1}, \mathcal{M}^{(j-1)}_{2k-1})$, and send $(\mathcal{M}^{(j-1)}_{2k-1}, b_j^{\mathrm{msg}}, |0^{w_{j-1}}\rangle)$ as $\mathcal{M}^{(j)}_2$.
     - If $b_j = 1$: leave $\mathcal{M}^{(j-1)}_{2k}$ intact (via $\mathrm{CSWAP}$), and send $(\mathcal{M}^{(j-1)}_{2k}, b_j^{\mathrm{msg}}, |0^{w_{j-1}}\rangle)$ as $\mathcal{M}^{(j)}_2$.
  2. **Middle moves $V^{(j)}_t$ ($2 \le t \le k - 1$):**
     - If $b_j = 0$: apply $(V^{(j-1)}_{k-t+1})^{-1}$.
     - If $b_j = 1$: apply $V^{(j-1)}_{k+t-1}$.
  3. **Final move $V^{(j)}_k$:**
     - If $b_j = 0$: apply $(V^{(j-1)}_1)^{-1}$ (producing $\mathcal{W}^{(j-1)}_0$ in the workspace register), compute the classical AND $a_0$ of $\mathcal{W}^{(j-1)}_0 = |0^{w_{j-1}}\rangle$ via a reversible $\{X, \mathrm{CNOT}, \mathrm{Toffoli}\}$ tree into clean scratch ancillas, toggle $\mathcal{O}^{(j)}$ by $\mathrm{Toffoli}(\neg b_j, a_0 \to \mathcal{O}^{(j)})$, and uncompute the AND-tree.
     - If $b_j = 1$: apply $V^{(j-1)}_{2k-1}$ (producing $\mathcal{O}^{(j-1)}$), and toggle $\mathcal{O}^{(j)}$ by $\mathrm{Toffoli}(b_j, \mathcal{O}^{(j-1)} \to \mathcal{O}^{(j)})$.
     Accept iff $\mathcal{O}^{(j)} = |1\rangle$ (outputting all remaining qubits as garbage $\mathcal{G}^{(j)}$).

  Note that on branch $b_j = 0$, move $1$ executes $(V^{(j-1)}_k)^{-1}$ and $k - 1$ moves remain ($(V^{(j-1)}_{k-1})^{-1}, \dots, (V^{(j-1)}_1)^{-1}$), totaling $k$ moves; on branch $b_j = 1$, move $1$ returns $\mathcal{M}^{(j-1)}_{2k}$ and $(2k - 1) - k = k - 1$ moves remain ($V^{(j-1)}_{k+1}, \dots, V^{(j-1)}_{2k-1}$), also totaling exactly $k$ moves!

- **Completeness ($c = 1$):** An honest prover runs the $(2k - 1)$-move protocol to the midpoint state $|\psi_{\mathrm{mid}}\rangle_{\mathcal{W}^{(j-1)}_k, \mathcal{M}^{(j-1)}_{2k}, \mathcal{P}}$, sends $(\mathcal{W}^{(j-1)}_k, \mathcal{M}^{(j-1)}_{2k})$ (padded with $|0\rangle$), then upon receiving $b_j^{\mathrm{msg}} = b_j$ runs the inverse prover unitaries $P_{k-1}^{-1}, \dots, P_1^{-1}$ if $b_j = 0$ (restoring $\mathcal{W}^{(j-1)}_0 = |0^{w_{j-1}}\rangle$ with probability $1$) or the forward prover unitaries $P_k, \dots, P_{2k-2}$ if $b_j = 1$ (producing $\mathcal{O}^{(j-1)} = |1\rangle$ with probability $1$).

- **Soundness ($s' \le \frac{1 + \sqrt{s}}{2}$):** Since $b_j$ is copied into the private untouched register $b_j^{\mathrm{copy}}$ (and $b_j$ itself is never modified by $V^{(j)}_2, \dots, V^{(j)}_k$), the prover's first message $|\Phi\rangle_{\mathcal{W}^{(j-1)}_k, \mathcal{M}^{(j-1)}_{2k}, \mathcal{P}}$ (ignoring the dummy qubit swapped into an unused workspace slot) is independent of $b_j$. Set $|\Phi_0\rangle := |\Phi\rangle \otimes |0^{w_{j-1}}\rangle_{\mathrm{pad}} \otimes |0\rangle_{b_j^{\mathrm{msg}}}$, and pad $\mathcal{P}$ so both branch strategies act on the same finite-dimensional space $\mathcal{P}$. Let any cheating prover achieve acceptance probabilities $p_0$ on $b_j = 0$ and $p_1$ on $b_j = 1$ (overall acceptance $\frac{1}{2}(p_0 + p_1)$). In branch $b_j = 0$, let $U_0$ denote the joint verifier–prover unitary from just after $b_j$ is flipped and swapped in $V^{(j)}_1$ (starting from $|\Phi_0\rangle$) through $V^{(j)}_k$, and let $\Pi_0 = |0^{w_{j-1}}\rangle\langle 0^{w_{j-1}}|_{\mathcal{W}^{(j-1)}_0}$. In branch $b_j = 1$, let $U_1$ first apply $X$ to $b_j^{\mathrm{msg}}$ (changing $|0\rangle \to |1\rangle$) and then execute the $b_j = 1$ joint verifier–prover unitary through $V^{(j)}_k$, and let $\Pi_1 = |1\rangle\langle 1|_{\mathcal{O}^{(j-1)}}$; thus $p_1 = \|\Pi_1 U_1 |\Phi_0\rangle\|^2$. Assuming $p_0 > 0$, set $|\alpha_0\rangle = \Pi_0 U_0 |\Phi_0\rangle / \sqrt{p_0}$ and $|\psi_0\rangle = U_0^{-1} |\alpha_0\rangle$. Then:
  1. $|\langle \psi_0 | \Phi_0 \rangle| = \langle \alpha_0 | U_0 | \Phi_0 \rangle = \sqrt{p_0}$.
  2. Since $|\alpha_0\rangle$ has $\mathcal{W}^{(j-1)}_0 = |0^{w_{j-1}}\rangle$ in tensor product with a state on $\mathcal{M}^{(j-1)}_1 \otimes \mathcal{P} \otimes \mathrm{pad} \otimes b_j^{\mathrm{msg}}$, reversing the $b_j = 0$ interaction gives a valid first-half prover strategy against $(V^{(j-1)}_1, \dots, V^{(j-1)}_k)$ (holding $\mathrm{pad} \otimes b_j^{\mathrm{msg}}$ inside its private space) that prepares the exact joint state $|\psi_0\rangle$.
  3. Continuing from $|\psi_0\rangle$ with $U_1$ (which treats $\mathrm{pad} \otimes b_j^{\mathrm{msg}}$ as part of the prover's private workspace and returns $\mathcal{M}^{(j-1)}_{2k}$ as input) against $(V^{(j-1)}_{k+1}, \dots, V^{(j-1)}_{2k-1})$ produces a valid full prover for the $(2k - 1)$-move protocol whose acceptance probability is $q_1 = \|\Pi_1 U_1 |\psi_0\rangle\|^2 \le s$.

  Write $\alpha = \arccos\sqrt{p_0}$, $\beta = \arccos\sqrt{p_1}$, $\gamma = \arccos\sqrt{s}$, and $\gamma' = \arccos\sqrt{q_1}$ in $[0, \pi/2]$ (note $\gamma' \ge \gamma$ since $q_1 \le s$; if $p_0 = 0$ then $\frac{p_0 + p_1}{2} \le \frac{1}{2} \le \frac{1 + \sqrt{s}}{2}$ trivially). Applying the 2-outcome projective measurement $\{\Pi_1, I - \Pi_1\}$ to the pure states $U_1|\psi_0\rangle$ and $U_1|\Phi_0\rangle$ yields classical Bernoulli distributions $(q_1, 1 - q_1)$ and $(p_1, 1 - p_1)$; by unitary invariance and monotonicity of fidelity under CPTP maps,
  $$\cos(\gamma' - \beta) = \cos\gamma'\cos\beta + \sin\gamma'\sin\beta = \sqrt{q_1 p_1} + \sqrt{(1 - q_1)(1 - p_1)} \ge F(U_1|\psi_0\rangle, U_1|\Phi_0\rangle) = |\langle \psi_0 | \Phi_0 \rangle| = \cos\alpha.$$
  Since $|\gamma' - \beta|, \alpha \in [0, \pi/2]$ and $\cos$ is decreasing on $[0, \pi/2]$, we get $|\gamma' - \beta| \le \alpha$, and hence $\alpha + \beta \ge \gamma' \ge \gamma$. Now
  $$\frac{p_0 + p_1}{2} = \frac{\cos^2\alpha + \cos^2\beta}{2} = \frac{1}{2} + \frac{\cos(\alpha+\beta)\cos(\alpha-\beta)}{2}.$$
  If $\alpha + \beta \le \pi/2$, then $\cos(\alpha+\beta) \ge 0$ and $\cos(\alpha-\beta) \le 1$, so $\cos(\alpha+\beta)\cos(\alpha-\beta) \le \cos(\alpha+\beta) \le \cos\gamma = \sqrt{s}$. If $\alpha + \beta > \pi/2$, then $\cos(\alpha+\beta) < 0$ while $|\alpha - \beta| \le \pi/2$, so $\cos(\alpha-\beta) \ge 0$ and the product is $\le 0 \le \sqrt{s}$. Thus in all cases,
  $$s' = \frac{p_0 + p_1}{2} \le \frac{1 + \sqrt{s}}{2}, \qquad 1 - s' \ge \frac{1 - \sqrt{s}}{2} = \frac{1 - s}{2(1 + \sqrt{s})} \ge \frac{1 - s}{4}.$$

After $r$ halvings (note $2^r < 2 \max(2, m_{\mathrm{orig}} - 1) = \mathrm{poly}(n)$), we obtain a 2-verifier-move (3-message) verifier $(V_1, V_2) = (V^{(r)}_1, V^{(r)}_2)$ with exact completeness $c = 1$ and soundness $s \le 1 - \frac{1 - s_0}{4^r} = 1 - \frac{1 - s_0}{(2^r)^2} = 1 - 1/\mathrm{poly}(n)$, where:
- $V_1 : \mathcal{M}_1 \otimes \mathcal{W}_0 \to \mathcal{M}_2 \otimes \mathcal{W}$,
- $V_2 : \mathcal{M}_3 \otimes \mathcal{W} \to \mathcal{O} \otimes \mathcal{G}$ (where $\mathcal{O} = \mathcal{O}^{(r)}$ is a single qubit, accepting on $|1\rangle$).

**Gate set, workspace branch bits, and polynomial size of $V_1, V_2$:** Only the outermost coin $b_r$ is freshly flipped in $V_1 = V^{(r)}_1$; the earlier branch bits $b_1, \dots, b_{r-1}$ (along with $b_j^{\mathrm{copy}}, b_j^{\mathrm{msg}}$) are received from the prover inside the midpoint workspace register $\mathcal{W}^{(r-1)}_2$ sent in message $1$, and whenever a branch takes $b_{j+1} = 0$, the inverted move $(V^{(j)}_1)^{-1}$ inside $V_2$ uncomputes $b_j, b_j^{\mathrm{copy}}, b_j^{\mathrm{msg}}$ back to $|0\rangle$ (verified by the $\mathcal{W}^{(j)}_0 = |0^{w_j}\rangle$ check; in the soundness proof above, inverting $U_0$ guarantees that $|\psi_0\rangle$ agrees with the honest coin preparation of $b_1, \dots, b_{r-1}$). To avoid nesting controlled Hadamards ($C^k\text{-}H$ for $k \ge 2$), each recursive controlled call $\mathrm{ctrl}_f(V^{(j)}_t)$ (or its inverse) computes two fresh single-qubit flags $f_0 = f \land \neg b_j$ and $f_1 = f \land b_j$ (via $X$ and $2$ $\mathrm{Toffoli}$s, uncomputed afterward) and passes $f_0, f_1$ as the *single* control qubit to the two sub-calls into $V^{(j-1)}$ (never stacking controls!). By induction on $j = 0, \dots, r$:
- At base $j = 0$, controlling any gate of $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}\}$ by a single flag $f$ produces $\{C\text{-}H, \mathrm{CNOT}, \mathrm{Toffoli}, C^3\text{-}\mathrm{NOT}\}$, where $C^3\text{-}\mathrm{NOT}$ decomposes with $1$ clean $|0\rangle$-ancilla into $3$ $\mathrm{Toffoli}$ gates (leaving the ancilla in $|0\rangle$).
- At step $j - 1 \to j$, controlling the coin operations of $V^{(j)}_1$ produces $C\text{-}H(f, b_j)$ and $\mathrm{Toffoli}$s; controlling $\mathrm{SWAP}$ gives $\mathrm{CSWAP}$ (expanded as $\mathrm{CNOT}, \mathrm{Toffoli}, \mathrm{CNOT}$); the zero-check AND-tree uses $\{X, \mathrm{CNOT}, \mathrm{Toffoli}\}$ (uncomputing all scratch ancillas); and every gate stays strictly inside the **self-adjoint** gate set
  $$\mathcal{G}_0 = \{H, X, \mathrm{CNOT}, \mathrm{Toffoli}, \mathrm{SWAP}, C\text{-}H\}$$
  ($U^\dagger = U$ for every $U \in \mathcal{G}_0$), with zero irrational rotations.
- The widths satisfy $w_r = w_0 + 4r = \mathrm{poly}(n)$ and $\mu_r = \mu_0 + r w_0 + 2r^2 - r = \mathrm{poly}(n)$, and the max gate count per move satisfies $T_j \le 2 T_{j-1} + O(w_r + \mu_r)$, giving $T_r \le 2^r T_0 + O(2^r (w_r + \mu_r)) = \mathrm{poly}(n)$ (since $2^r = O(m_{\mathrm{orig}}) = \mathrm{poly}(n)$). Hence $V_1$ and $V_2^{-1}$ are both polynomial-size circuits over $\mathcal{G}_0$.

---

## Step 2: $\mathsf{QIP}(3) \to \mathsf{Const\text{-}depth\ CI}_{1, 1 - 1/q(n)}$ (No Fan-Out)

### 2.1 Bounded-degree compilation and channels $Q_0, Q_1$
Let $\widetilde{V}_1, \widetilde{V}_2$ be obtained from $V_1, V_2$ by replacing each logical qubit wire after every gate it participates in with a fresh $|0\rangle$-ancilla wire via $\mathrm{SWAP}$ (so every physical wire participates in at most $3$ gates, and $\mathrm{SWAP}$ is in $\mathcal{G}_0$). Pad $\mathcal{M}_2, \mathcal{M}_3$ and the ancilla/garbage registers so that:
- $\widetilde{V}_1 : \mathcal{M}_1 \otimes \mathcal{A}_1 \to \mathcal{W} \otimes \mathcal{M}_2 \otimes \mathcal{B}_1$ satisfies $\widetilde{V}_1(|\psi\rangle \otimes |0^{a_1}\rangle) = (V_1|\psi\rangle) \otimes |0^{b_1}\rangle$ (for $\psi \in \mathcal{M}_1 \otimes \mathcal{W}_0$, where $\mathcal{W}_0 \subseteq \mathcal{A}_1$),
- $\widetilde{V}_2^{-1} : \mathcal{O} \otimes \mathcal{G} \otimes \mathcal{A}_2 \to \mathcal{W} \otimes \mathcal{M}_3 \otimes \mathcal{B}_2$ is the inverse of $\widetilde{V}_2 : \mathcal{W} \otimes \mathcal{M}_3 \otimes \mathcal{B}_2 \to \mathcal{O} \otimes \mathcal{G} \otimes \mathcal{A}_2$, which satisfies $\widetilde{V}_2(|\phi\rangle \otimes |0^{b_2}\rangle) = (V_2|\phi\rangle) \otimes |0^{a_2}\rangle$.

Set the common output space to $\mathcal{K} := \mathcal{W} \otimes \mathcal{B}_2$ of dimension $2^{w'}$ ($w' = |\mathcal{W}| + b_2$), and define the two quantum channels $Q_0 : \mathcal{D}(\mathcal{M}_1) \to \mathcal{D}(\mathcal{K})$ and $Q_1 : \mathcal{D}(\mathcal{G}) \to \mathcal{D}(\mathcal{K})$ (padding $\mathcal{M}_1$ and $\mathcal{G}$ with ignored dummy qubits so both have the same input dimension) by:
$$Q_0(\rho_0) = \mathrm{tr}_{\mathcal{M}_2 \mathcal{B}_1}\!\left(\widetilde{V}_1\bigl(\rho_0 \otimes |0^{a_1}\rangle\langle 0|\bigr)\widetilde{V}_1^\dagger\right) \otimes |0^{b_2}\rangle\langle 0|_{\mathcal{B}_2},$$
$$Q_1(\rho_1) = \mathrm{tr}_{\mathcal{M}_3}\!\left(\widetilde{V}_2^{-1}\bigl(|1\rangle\langle 1|_{\mathcal{O}} \otimes \rho_1 \otimes |0^{a_2}\rangle\langle 0|_{\mathcal{A}_2}\bigr)\widetilde{V}_2\right).$$

Let $\sigma_1 := \widetilde{V}_2^{-1}(|1\rangle\langle 1|_{\mathcal{O}} \otimes \rho_1 \otimes |0^{a_2}\rangle\langle 0|_{\mathcal{A}_2})\widetilde{V}_2 \in \mathcal{D}(\mathcal{W} \otimes \mathcal{M}_3 \otimes \mathcal{B}_2)$.
- **YES ($c = 1$):** There is an honest pure state $|\psi_0\rangle_{\mathcal{M}_1 \mathcal{P}}$ such that $(V_1 \otimes I_{\mathcal{P}})(|\psi_0\rangle|0^{w_0}\rangle)$ equals, after the honest prover applies $P_2$ on $\mathcal{M}_2 \mathcal{P} \to \mathcal{M}_3 \mathcal{P}$, a state $|\chi\rangle_{\mathcal{W}\mathcal{M}_3\mathcal{P}}$ satisfying $(V_2 \otimes I_{\mathcal{P}})|\chi\rangle = |1\rangle_{\mathcal{O}} |\psi_1\rangle_{\mathcal{G}\mathcal{P}}$. Hence $\widetilde{V}_2(|\chi\rangle |0^{b_2}\rangle) = |1\rangle_{\mathcal{O}} |\psi_1\rangle_{\mathcal{G}\mathcal{P}} |0^{a_2}\rangle_{\mathcal{A}_2}$, so taking $\rho_0 = \mathrm{tr}_{\mathcal{P}}|\psi_0\rangle\langle\psi_0|$ and $\rho_1 = \mathrm{tr}_{\mathcal{P}}|\psi_1\rangle\langle\psi_1|$ gives **exact equality** $Q_0(\rho_0) = Q_1(\rho_1)$, i.e., $F(Q_0(\rho_0), Q_1(\rho_1)) = 1$.
- **NO (soundness $\le s$):** Let $\rho_0 \in \mathcal{D}(\mathcal{M}_1)$ and $\rho_1 \in \mathcal{D}(\mathcal{G})$ be arbitrary, and let $\tau_0 = \mathrm{tr}_{\mathcal{M}_2\mathcal{B}_1}(\widetilde{V}_1(\rho_0 \otimes |0^{a_1}\rangle\langle 0|)\widetilde{V}_1^\dagger) \in \mathcal{D}(\mathcal{W})$, so $Q_0(\rho_0) = \tau_0 \otimes |0^{b_2}\rangle\langle 0|_{\mathcal{B}_2}$. By Uhlmann's theorem (with a sufficiently large purification space $\mathcal{P}$), there exist a purification $|\phi_0\rangle_{\mathcal{W}\mathcal{M}_3\mathcal{B}_2\mathcal{P}}$ of $Q_0(\rho_0)$ and a purification $|\phi_1\rangle_{\mathcal{W}\mathcal{M}_3\mathcal{B}_2\mathcal{P}}$ of $Q_1(\rho_1)$ achieving $F(Q_0(\rho_0), Q_1(\rho_1)) = |\langle \phi_1 | \phi_0 \rangle|$. Since $Q_0(\rho_0)$ is pure ($|0^{b_2}\rangle$) on $\mathcal{B}_2$, we have $|\phi_0\rangle = |\phi_0'\rangle_{\mathcal{W}\mathcal{M}_3\mathcal{P}} \otimes |0^{b_2}\rangle_{\mathcal{B}_2}$ where $\mathrm{tr}_{\mathcal{M}_3\mathcal{P}}|\phi_0'\rangle\langle\phi_0'| = \tau_0$; similarly, by unitary equivalence of purifications, $|\phi_1\rangle = (\widetilde{V}_2^{-1} \otimes I_{\mathcal{P}})(|1\rangle_{\mathcal{O}} |\psi_1\rangle_{\mathcal{G}\mathcal{P}} |0^{a_2}\rangle_{\mathcal{A}_2})$ for some unit vector $|\psi_1\rangle_{\mathcal{G}\mathcal{P}}$. Hence:
  $$F(Q_0(\rho_0), Q_1(\rho_1)) = \bigl|\langle 1|_{\mathcal{O}}\langle \psi_1|_{\mathcal{G}\mathcal{P}}\langle 0^{a_2}|_{\mathcal{A}_2}\, (\widetilde{V}_2 \otimes I_{\mathcal{P}})\bigl(|\phi_0'\rangle_{\mathcal{W}\mathcal{M}_3\mathcal{P}} \otimes |0^{b_2}\rangle_{\mathcal{B}_2}\bigr)\bigr|$$
  $$\le \bigl\|(|1\rangle\langle 1|_{\mathcal{O}} \otimes I_{\mathcal{G}\mathcal{A}_2\mathcal{P}})(V_2 \otimes I_{\mathcal{P}})|\phi_0'\rangle\bigr\| \le \sqrt{s},$$
  because $|\phi_0'\rangle$ is reachable by a cheating prover after message 1 (since $\mathrm{tr}_{\mathcal{M}_3\mathcal{P}}|\phi_0'\rangle\langle\phi_0'| = \tau_0$, by Uhlmann's theorem the prover can apply an isometry on its purification register $\mathcal{M}_2 \mathcal{P}_0$ to obtain $|\phi_0'\rangle$). Thus $F(Q_0(\rho_0), Q_1(\rho_1)) \le \sqrt{s}$ for all $\rho_0, \rho_1$.

Notice that both $\widetilde{V}_1$ and $\widetilde{V}_2^{-1}$ act on the same total data wire count (pad the smaller one with unused $|0\rangle$-ancillas) and have polynomial gate count over $\mathcal{G}_0$ with wire degree $\le 3$.

### 2.2 Feynman–Kitaev Hamiltonian with local clock & exact $1/2$ output weight
Let $w_{\mathrm{init}}$ be the total number of $|0\rangle$-ancillas checked in $C_0$ and $C_1$:
- For $C_0$: all qubits of $\mathcal{A}_1$ plus all qubits of $\mathcal{B}_2$ (which are initialized to $|0\rangle$ and never touched by $\widetilde{V}_1$) plus $w'$ fresh flag ancillas $z_1, \dots, z_{w'}$ (total $a_1 + b_2 + w'$ qubits).
- For $C_1$: qubit $\mathcal{O}$ (checked to be $|1\rangle$!) plus all qubits of $\mathcal{A}_2$ plus $w'$ fresh flag ancillas $z_1, \dots, z_{w'}$ (total $1 + a_2 + w'$ qubits).
Pad whichever list is shorter with unused $|0\rangle$-ancillas so both have the exact same count $w_{\mathrm{init}}$.

Let $T_0$ be the maximum of the gate counts of $\widetilde{V}_1$ and $\widetilde{V}_2^{-1}$ (padded with identity gates $I$ so both have length $T_0$). Set:
$$T := w_{\mathrm{init}} + T_0, \qquad L := 2(T + w') + 1.$$
Note $L + 1 = 2(T + w' + 1)$ is even and $L \ge 3$. On a clock register $c_1, \dots, c_L$ (domain-wall encoding $|t\rangle_{\mathrm{clk}} := |1^t 0^{L-t}\rangle$ for $t = 0, 1, \dots, L$), define the gate sequence $(U_1^{(r)}, \dots, U_L^{(r)})$ for $r \in \{0, 1\}$:
- $t = 1, \dots, w_{\mathrm{init}}$: $U_t^{(r)} = I$ (identity).
- $t = w_{\mathrm{init}} + 1, \dots, T$: the gates of $\widetilde{V}_1$ (for $r = 0$) or $\widetilde{V}_2^{-1}$ (for $r = 1$).
- $t = T + 1, \dots, T + w'$: $U_{T+j}^{(r)} = X_{z_j}$ (flips flag qubit $z_j$ from $|0\rangle$ to $|1\rangle$, one per step).
- $t = T + w' + 1, \dots, L$: $U_t^{(r)} = I$ (identity).

Define the local projector Hamiltonian $H_r = H_{\mathrm{clock}} + H_{\mathrm{in}}^{(r)} + H_{\mathrm{prop}}^{(r)}$:
1. **Clock terms ($L - 1$ terms, 2-local):**
   $$H_{\mathrm{clock}} = \sum_{t=1}^{L-1} \Pi_{\mathrm{clk}, t}, \qquad \Pi_{\mathrm{clk}, t} := |01\rangle\langle 01|_{c_t, c_{t+1}}.$$
   A computational basis state $c \in \{0,1\}^L$ lies in $\ker(H_{\mathrm{clock}})$ iff it contains no adjacent `01`, i.e., iff $c = 1^t 0^{L-t}$ for some $t \in \{0, \dots, L\}$.
2. **Input/ancilla check terms ($w_{\mathrm{init}}$ terms, 3-local):**
   For each $j \in \{1, \dots, w_{\mathrm{init}}\}$, checking that the $j$-th checked qubit $q_j^{(r)}$ equals $|v_j^{(r)}\rangle$ (where $v_j^{(r)} = 0$ except $v_1^{(1)} = 1$ for qubit $\mathcal{O}$):
   $$\Pi_{\mathrm{in}, j}^{(r)} := |10\rangle\langle 10|_{c_j, c_{j+1}} \otimes |1 - v_j^{(r)}\rangle\langle 1 - v_j^{(r)}|_{q_j^{(r)}}.$$
   (Since $w_{\mathrm{init}} < L$, both $c_j$ and $c_{j+1}$ exist.) Note $\Pi_{\mathrm{in}, j}^{(r)}$ is diagonal in the computational basis and hence commutes with $H_{\mathrm{clock}}$.
3. **Propagation terms ($L$ terms, at most 6-local):**
   Let $f_t$ be the clock-validity indicator: $f_1 := \neg c_2$, $f_L := c_{L-1}$, and $f_t := c_{t-1} \land \neg c_{t+1}$ for $2 \le t \le L - 1$. Set
   $$\Pi_{\mathrm{prop}, t}^{(r)} := \frac{1}{2}\Pi_{f_t = 1} \otimes \Big(|0\rangle\langle 0|_{c_t} + |1\rangle\langle 1|_{c_t} - |1\rangle\langle 0|_{c_t} \otimes U_t^{(r)} - |0\rangle\langle 1|_{c_t} \otimes (U_t^{(r)})^\dagger\Big).$$
   Every $U_t^{(r)} \in \mathcal{G}_0 \cup \{I\}$ acts on at most $3$ qubits ($\mathrm{Toffoli}$), so $\Pi_{\mathrm{prop}, t}^{(r)}$ acts on at most $3 + 3 = 6$ qubits and is an orthogonal projector ($\Pi^2 = \Pi = \Pi^\dagger$).

**Exact commutation with $H_{\mathrm{clock}}$:** For $s \notin \{t-1, t\}$, $\Pi_{\mathrm{clk}, s}$ and $\Pi_{\mathrm{prop}, t}^{(r)}$ act on disjoint qubits. For $s = t - 1$ ($t \ge 2$), $\Pi_{\mathrm{clk}, t-1}$ fixes $c_{t-1} = 0$, on which $f_t = 0$ and $\Pi_{\mathrm{prop}, t}^{(r)}$ vanishes while preserving $c_{t-1}$. For $s = t$ ($t \le L - 1$), $\Pi_{\mathrm{clk}, t}$ fixes $c_{t+1} = 1$, on which $f_t = 0$ and $\Pi_{\mathrm{prop}, t}^{(r)}$ vanishes while preserving $c_{t+1}$. Hence $H_{\mathrm{clock}}$ commutes with every $\Pi_{\mathrm{prop}, t}^{(r)}$ and every $\Pi_{\mathrm{in}, j}^{(r)}$.

**Exact kernel and spectral gap (no Projection Lemma needed):**
Let $m_r = (L - 1) + w_{\mathrm{init}} + L = 2L + w_{\mathrm{init}} - 1 =: m$ (identical for $r = 0, 1$).
- On $\ker(H_{\mathrm{clock}})^\perp$, $H_{\mathrm{clock}} \succeq I$ and $H_{\mathrm{in}}^{(r)}, H_{\mathrm{prop}}^{(r)} \succeq 0$, so $H_r \succeq I$.
- On $\ker(H_{\mathrm{clock}})$, conjugate by the history unitary $U_{\mathrm{hist}}^{(r)} := \sum_{t=0}^L |t\rangle\langle t|_{\mathrm{clk}} \otimes U_t^{(r)} \cdots U_1^{(r)}$. Since $U_1^{(r)} = \dots = U_{w_{\mathrm{init}}}^{(r)} = I$, this maps $H_{\mathrm{in}}^{(r)} + H_{\mathrm{prop}}^{(r)}$ identically to a block-diagonal sum over computational basis states $x$ of the initial data register:
  $$H_{r, x} = \mathcal{L}(P_{L+1}) + \sum_{j \in S_r(x)} |j\rangle\langle j|,$$
  where $\mathcal{L}(P_{L+1}) = \frac{1}{2}\sum_{t=0}^{L-1} (|t\rangle - |t+1\rangle)(\langle t| - \langle t+1|)$ is the (scaled) path-graph Laplacian on $\{0, \dots, L\}$ and $S_r(x) \subseteq \{1, \dots, w_{\mathrm{init}}\}$ is the set of violated input checks.
  - **If $S_r(x) = \emptyset$:** $\ker(H_{r,x}) = \mathrm{span}\{\frac{1}{\sqrt{L+1}}\sum_{t=0}^L |t\rangle\}$. For any unit vector $v \perp \mathbf{1}$ with $E := v^* \mathcal{L}(P_{L+1}) v = \frac{1}{2}\sum_{t=0}^{L-1}|v_{t+1}-v_t|^2$, Cauchy–Schwarz gives $|v_j - v_k|^2 \le |j-k|\sum_t |v_{t+1}-v_t|^2 \le 2LE$, so
    $$(L+1)^2 |v_j|^2 = \Bigl|\sum_{k=0}^L (v_j - v_k)\Bigr|^2 \le (L+1)\sum_{k=0}^L |v_j - v_k|^2 \le 2L(L+1)^2 E,$$
    giving $|v_j|^2 \le 2LE$; summing over $j = 0, \dots, L$ yields $1 \le 2L(L+1)E$, so $E \ge \frac{1}{2L(L+1)}$.
  - **If $S_r(x) \neq \emptyset$:** Pick $j_0 \in S_r(x)$, so $H_{r,x} \succeq \mathcal{L}(P_{L+1}) + |j_0\rangle\langle j_0|$. For any unit vector $v$ with $E := |v_{j_0}|^2 + \frac{1}{2}\sum_{t=0}^{L-1}|v_{t+1}-v_t|^2$, we have $|v_j - v_{j_0}|^2 \le 2L \cdot \frac{1}{2}\sum_t |v_{t+1}-v_t|^2$, so
    $$|v_j|^2 \le 2|v_{j_0}|^2 + 2|v_j - v_{j_0}|^2 \le 4LE \quad (L \ge 1).$$
    Summing over $j = 0, \dots, L$ gives $1 \le 4L(L+1)E$, hence $E \ge \frac{1}{4L(L+1)}$.

Combining all sectors, $\ker(H_r)$ consists precisely of the history states
$$|\eta_r(\psi)\rangle = \frac{1}{\sqrt{L+1}}\sum_{t=0}^L |1^t 0^{L-t}\rangle_{\mathrm{clk}} \otimes U_t^{(r)} \cdots U_1^{(r)} |\psi\rangle$$
with $|\psi\rangle$ satisfying all input checks ($q_j^{(r)} = |v_j^{(r)}\rangle$ for $j = 1, \dots, w_{\mathrm{init}}$), and
$$\lambda_{\min}\bigl(H_r\big|_{\ker(H_r)^\perp}\bigr) \ge \gamma := \frac{1}{4L(L+1)}.$$

### 2.3 Constant-depth coloring & exact measurement circuits
Check the maximum number of terms of $H_r$ incident to each qubit:
- Each clock qubit $c_t$ appears in at most $2$ terms of $H_{\mathrm{clock}}$ ($\Pi_{\mathrm{clk},t-1}, \Pi_{\mathrm{clk},t}$), at most $2$ terms of $H_{\mathrm{in}}^{(r)}$ ($\Pi_{\mathrm{in},t-1}^{(r)}, \Pi_{\mathrm{in},t}^{(r)}$), and at most $3$ terms of $H_{\mathrm{prop}}^{(r)}$ ($\Pi_{\mathrm{prop},t-1}^{(r)}, \Pi_{\mathrm{prop},t}^{(r)}, \Pi_{\mathrm{prop},t+1}^{(r)}$): total **$\le 7$** terms!
- Each data/ancilla qubit appears in at most $1$ term of $H_{\mathrm{in}}^{(r)}$ and at most $3$ terms of $H_{\mathrm{prop}}^{(r)}$ (since wire degree of $\widetilde{V}_1, \widetilde{V}_2^{-1}$ is $\le 3$ and each $z_j$ is in $1$ gate $X_{z_j}$): total **$\le 4$** terms!

Therefore, in the conflict graph of the $m$ terms of $H_r$ (edge if two terms share a qubit), every term touches at most $6$ qubits. More tightly: at most $3$ clock qubits (each in $\le 6$ other terms) and at most $3$ data qubits (each in $\le 3$ other terms), giving max conflict degree $\Delta \le 3 \cdot 6 + 3 \cdot 3 = 27$. Hence a deterministic greedy coloring partitions all $m$ terms into at most
$$D := \Delta + 1 = 28$$
layers $L_1^{(r)}, \dots, L_D^{(r)}$ of **pairwise qubit-disjoint** (hence commuting) projectors! (In particular, $D$ is an absolute constant independent of $n$.)

Each projector $\Pi \in L_\ell^{(r)}$ is coherently measured into its own fresh $|0\rangle$-ancilla $a_\Pi$ by a constant-size unitary circuit $M_\Pi$ over $\mathcal{G} = \{H, T, \mathrm{CNOT}\}$ (plus clean scratch ancillas uncomputed back to $|0\rangle$):
- **$\Pi_{\mathrm{clk}, t} = |01\rangle\langle 01|_{c_t, c_{t+1}}$:** $X(c_t)$, $\mathrm{Toffoli}(c_t, c_{t+1} \to a_\Pi)$, $X(c_t)$.
- **$\Pi_{\mathrm{in}, j}^{(r)} = |10\rangle\langle 10|_{c_j, c_{j+1}} \otimes |1 - v_j^{(r)}\rangle\langle 1 - v_j^{(r)}|_{q_j}$:** flip $c_{j+1}$ (and $q_j$ if $v_j^{(r)} = 1$), apply $C^3\text{-}\mathrm{NOT}$ into $a_\Pi$ (using $1$ scratch $|0\rangle$-ancilla and $3$ $\mathrm{Toffoli}$s, uncomputing the scratch), undo flips.
- **$\Pi_{\mathrm{prop}, t}^{(r)}$:** Let $W_t := \mathrm{ctrl}_{g}(U_t^{(r)})$ where $g = f_t \land c_t$ and $f_t = c_{t-1} \land \neg c_{t+1}$ (omitting $c_0$ at $t=1$ and $c_{L+1}$ at $t=L$). Since $U_t^{(r)}$ is self-adjoint,
  $$W_t^\dagger \bigl(\Pi_{f_t=1} \otimes |-\rangle\langle -|_{c_t}\bigr) W_t = \Pi_{\mathrm{prop}, t}^{(r)}.$$
  Thus: compute $f_t$ into scratch ancilla $f$ (via $X$ and $\mathrm{Toffoli}$/$\mathrm{CNOT}$); compute $g = f \land c_t$ into scratch ancilla $g$ ($\mathrm{Toffoli}$); apply $\mathrm{ctrl}_g(U_t^{(r)})$; uncompute $g$; apply $C\text{-}H(f, c_t)$ (mapping $|-\rangle \mapsto |1\rangle$); apply $\mathrm{Toffoli}(f, c_t \to a_\Pi)$; apply $C\text{-}H(f, c_t)$; recompute $g$; apply $\mathrm{ctrl}_g(U_t^{(r)})$; uncompute $g$ and $f$.
  Notice that for every $U_t^{(r)} \in \mathcal{G}_0 \cup \{I\}$, $\mathrm{ctrl}_g(U_t^{(r)})$ belongs to $\{I, \mathrm{CNOT}, \mathrm{Toffoli}, C^3\text{-}\mathrm{NOT}, C\text{-}H, CC\text{-}H, C\text{-}\mathrm{SWAP}\}$, **every single one of which has an exact constant-size circuit over $\mathcal{G} = \{H, T, \mathrm{CNOT}\}$** (using the identity $R_y(\pi/4) = S H T H S^\dagger$, up to the global phase $e^{i\pi/8}$ which cancels in $C^k\text{-}H = R_y(\pi/4)\,C^k Z\,R_y(-\pi/4)$, with $C^k Z = H\,C^k\text{-}\mathrm{NOT}\,H$, and $C^k\text{-}\mathrm{NOT}$ using $k - 2$ scratch $|0\rangle$-ancillas and $2k - 3$ $\mathrm{Toffoli}$s)!

Because the terms in each layer $L_\ell^{(r)}$ act on disjoint sets of qubits (and use disjoint scratch and output ancillas $a_\Pi$), all circuits $M_\Pi$ for $\Pi \in L_\ell^{(r)}$ run in parallel in universal constant depth $O(1)$.

### 2.4 Definition of $C_0, C_1$ and analysis
After running layers $\ell = 1, \dots, D$ in order:
1. For each $j = 1, \dots, w'$ in parallel, reset $\mathcal{K}[j]$ to $|0\rangle$ iff $z_j = 0$, by introducing a fresh $|0\rangle$-ancilla $u_j$ and applying $X(z_j)$, $\mathrm{CSWAP}(z_j; \mathcal{K}[j], u_j)$, $X(z_j)$ (then tracing out $u_j$). This has depth $O(1)$ and fan-out $1$.
2. Output the register $\bigl(\mathbf{a}^{(0)}, \mathbf{a}^{(1)}, c_{T+1}, c_{T+w'+1}, \mathcal{K}\bigr)$, where in $C_0$ the vector $\mathbf{a}^{(1)}$ is fixed to $0^m$ (and in $C_1$, $\mathbf{a}^{(0)}$ is fixed to $0^m$), and trace out all remaining qubits (all other clock qubits, all $\mathcal{M}_2, \mathcal{B}_1$ / $\mathcal{M}_3$, all $z_j$, all $u_j$, and all uncomputed scratch ancillas). Here we also decohere the classical output qubits $(\mathbf{a}^{(0)}, \mathbf{a}^{(1)}, c_{T+1}, c_{T+w'+1})$ by copying each via $\mathrm{CNOT}$ to a fresh $|0\rangle$-ancilla that is traced out. (Input register is the full clock + data space of $H_r$, padded to equal size.)

Check the **3 classical values** of $(c_{T+1}, c_{T+w'+1})$ on any history state $|\eta_r(\psi)\rangle \in \ker(H_r)$ (where $L + 1 = 2(T + w' + 1)$):
- $(0, 0)$, corresponding to $t \in \{0, \dots, T\}$ (probability $\frac{T+1}{L+1}$): all $z_j = 0$, so every $\mathcal{K}[j]$ is reset to $|0\rangle$, yielding $|0^{w'}\rangle\langle 0|_{\mathcal{K}}$.
- $(1, 0)$, corresponding to $t \in \{T+1, \dots, T+w'\}$ (probability $\frac{w'}{L+1}$): at step $t = T + j$, $z_1 = \dots = z_j = 1$ and $z_{j+1} = \dots = z_{w'} = 0$, while the clock states $|1^{T+j} 0^{L-T-j}\rangle$ are mutually orthogonal and traced out; thus the reduced state on $\mathcal{K}$ is $\frac{1}{w'}\sum_{j=1}^{w'} \bigl(\mathrm{tr}_{\mathcal{K}_{>j}}(Q_r(\rho_r)) \otimes |0^{w'-j}\rangle\langle 0|_{\mathcal{K}_{>j}}\bigr)$, where $\rho_r$ is the corresponding input state to $Q_r$.
- $(1, 1)$, corresponding to $t \in \{T+w'+1, \dots, L\}$ (probability $\frac{L - T - w'}{L+1} = \frac{T+w'+1}{2(T+w'+1)} = \mathbf{\frac{1}{2}}$): all $z_j = 1$, so $\mathcal{K}$ is completely untouched, yielding the exact state $Q_r(\rho_r)$.

By linearity, the same holds for any mixed state $\tilde{\rho}_r \in \mathcal{D}(\ker H_r)$, since $|\psi\rangle \mapsto |\eta_r(\psi)\rangle$ is an isometry from valid initial states onto $\ker(H_r)$!

- **Completeness (YES):** Take $\tilde{\rho}_0, \tilde{\rho}_1$ corresponding to $\rho_0, \rho_1$ with $Q_0(\rho_0) = Q_1(\rho_1)$. On both circuits $\mathbf{a}^{(0)} = \mathbf{a}^{(1)} = 0^m$ with probability $1$, and all three branches $(0,0), (1,0), (1,1)$ yield identically equal states on $\mathcal{K}$ (for $(1,0)$, equal $Q_r$ implies equal marginals $\mathrm{tr}_{\mathcal{K}_{>j}}(Q_r)$!). Thus $C_0(\tilde{\rho}_0) = C_1(\tilde{\rho}_1)$ and $F(C_0(\tilde{\rho}_0), C_1(\tilde{\rho}_1)) = 1$.

- **Soundness (NO):** Set $\delta := \frac{1 - \sqrt{s}}{2} \in (0, 1/2]$ and
  $$\varepsilon := \left(\frac{\delta^2}{320 D m L(L+1)}\right)^2 \in (0, 1).$$
  Let $\rho, \xi$ be arbitrary input density operators to $C_0, C_1$. Let $p_{\mathrm{bad}}^{(0)} = \Pr[\mathbf{a}^{(0)} \neq 0^m]$ in $C_0(\rho)$ and $p_{\mathrm{bad}}^{(1)} = \Pr[\mathbf{a}^{(1)} \neq 0^m]$ in $C_1(\xi)$. Since $(\mathbf{a}^{(0)}, \mathbf{a}^{(1)})$ is decohered and $C_0$ always outputs $\mathbf{a}^{(1)} = 0^m$ while $C_1$ always outputs $\mathbf{a}^{(0)} = 0^m$, the only outcome with nonzero weight in both outputs is $(0^m, 0^m)$, giving
  $$F(C_0(\rho), C_1(\xi)) = \sqrt{(1 - p_{\mathrm{bad}}^{(0)})(1 - p_{\mathrm{bad}}^{(1)})}\, F\!\bigl(C_0(\rho)\big|_{\mathbf{a}^{(0)}=0^m},\, C_1(\xi)\big|_{\mathbf{a}^{(1)}=0^m}\bigr).$$
  - *Case 1:* $\max(p_{\mathrm{bad}}^{(0)}, p_{\mathrm{bad}}^{(1)}) \ge \varepsilon$. Then $F(C_0(\rho), C_1(\xi)) \le \sqrt{1 - \varepsilon} \le 1 - \varepsilon/2$.
  - *Case 2:* Both $p_{\mathrm{bad}}^{(0)} < \varepsilon$ and $p_{\mathrm{bad}}^{(1)} < \varepsilon$. Fix $r = 0$ (the case $r = 1$ is identical). Let $\rho^{(0)} = \rho$ and, for $\ell = 1, \dots, D$, let $\rho^{(\ell)} = \Pi^{(\ell)}\rho^{(\ell-1)}\Pi^{(\ell)} / p_\ell$ be the post-measurement state after layer $\ell$ conditioned on all $\Pi \in L_\ell^{(0)}$ returning $0$, where $\Pi^{(\ell)} = \prod_{\Pi \in L_\ell^{(0)}} (I - \Pi)$ and $p_\ell = \mathrm{tr}(\Pi^{(\ell)}\rho^{(\ell-1)})$. Since $\prod_{\ell=1}^D p_\ell = 1 - p_{\mathrm{bad}}^{(0)} > 1 - \varepsilon$, every $p_\ell > 1 - \varepsilon$.
    By the Gentle Measurement Lemma (for any state $\sigma$ and projector $\Pi$ with $p = \mathrm{tr}(\Pi\sigma) > 0$, purifying $\sigma$ gives $F(\sigma, \Pi\sigma\Pi/p) \ge \sqrt{p}$, so Fuchs–van de Graaf gives $\|\sigma - \Pi\sigma\Pi/p\|_{\mathrm{tr}} \le 2\sqrt{1 - F^2} \le 2\sqrt{1 - p}$), we have $\|\rho^{(\ell)} - \rho^{(\ell-1)}\|_{\mathrm{tr}} \le 2\sqrt{\varepsilon}$, hence $\|\rho^{(\ell)} - \rho\|_{\mathrm{tr}} \le 2\ell\sqrt{\varepsilon}$ for all $\ell \le D$.
    Let $H^{(\ell)} = \sum_{\Pi \in L_\ell^{(0)}} \Pi$. Since the projectors in $L_\ell^{(0)}$ are pairwise qubit-disjoint (hence commuting), $\Pi \preceq I - \Pi^{(\ell)}$ for each $\Pi \in L_\ell^{(0)}$, so $\mathrm{tr}(H^{(\ell)} \rho^{(\ell-1)}) \le |L_\ell^{(0)}|(1 - p_\ell) \le |L_\ell^{(0)}|\varepsilon$. Using $\|H^{(\ell)}\|_\infty \le |L_\ell^{(0)}|$ and $\varepsilon \le \sqrt{\varepsilon}$,
    $$\mathrm{tr}(H^{(\ell)}\rho) \le |L_\ell^{(0)}|\varepsilon + |L_\ell^{(0)}|\cdot 2(\ell-1)\sqrt{\varepsilon} \le 3D|L_\ell^{(0)}|\sqrt{\varepsilon}.$$
    Summing over $\ell = 1, \dots, D$ gives $\mathrm{tr}(H_0 \rho) \le 3Dm\sqrt{\varepsilon}$, and hence
    $$\mathrm{tr}(H_0 \rho^{(D)}) \le \mathrm{tr}(H_0 \rho) + \|H_0\|_\infty \|\rho^{(D)} - \rho\|_{\mathrm{tr}} \le 3Dm\sqrt{\varepsilon} + m \cdot 2D\sqrt{\varepsilon} = 5Dm\sqrt{\varepsilon}.$$
    Let $P_0$ be the orthogonal projector onto $\ker(H_0)$. Since $H_0 \succeq \gamma(I - P_0)$ with $\gamma = \frac{1}{4L(L+1)}$,
    $$\mathrm{tr}((I - P_0)\rho^{(D)}) \le \frac{5Dm\sqrt{\varepsilon}}{\gamma} = 20DmL(L+1)\sqrt{\varepsilon} = \frac{\delta^2}{16} < 1.$$
    Set $\tilde{\rho}_0 := P_0 \rho^{(D)} P_0 / \mathrm{tr}(P_0 \rho^{(D)}) \in \mathcal{D}(\ker H_0)$. By Gentle Measurement again, $\|\rho^{(D)} - \tilde{\rho}_0\|_{\mathrm{tr}} \le 2\sqrt{\delta^2/16} = \delta/2$. Notice that $C_0(\rho)|_{\mathbf{a}^{(0)}=0^m}$ equals the remaining CPTP map (resetting $\mathcal{K}$ and tracing out) applied to $\rho^{(D)}$, so by trace-norm contractivity,
    $$\bigl\|C_0(\rho)\big|_{\mathbf{a}^{(0)}=0^m} - C_0(\tilde{\rho}_0)\bigr\|_{\mathrm{tr}} \le \frac{\delta}{2}, \qquad \bigl\|C_1(\xi)\big|_{\mathbf{a}^{(1)}=0^m} - C_1(\tilde{\rho}_1)\bigr\|_{\mathrm{tr}} \le \frac{\delta}{2}.$$
    On $\ker(H_0), \ker(H_1)$, the three classical branches give
    $$F(C_0(\tilde{\rho}_0), C_1(\tilde{\rho}_1)) \le \frac{T+1}{L+1} + \frac{w'}{L+1} + \frac{1}{2} F(Q_0(\rho_0), Q_1(\rho_1)) \le \frac{1}{2} + \frac{\sqrt{s}}{2} = 1 - \delta.$$
    By Fuchs–van de Graaf, $\frac{1}{2}\|C_0(\tilde{\rho}_0) - C_1(\tilde{\rho}_1)\|_{\mathrm{tr}} \ge 1 - F(C_0(\tilde{\rho}_0), C_1(\tilde{\rho}_1)) \ge \delta$. By the triangle inequality,
    $$\frac{1}{2}\bigl\|C_0(\rho)\big|_{\mathbf{a}^{(0)}=0^m} - C_1(\xi)\big|_{\mathbf{a}^{(1)}=0^m}\bigr\|_{\mathrm{tr}} \ge \delta - \frac{\delta}{4} - \frac{\delta}{4} = \frac{\delta}{2}.$$
    Applying Fuchs–van de Graaf again ($\frac{1}{2}\|\sigma_1 - \sigma_2\|_{\mathrm{tr}} \le \sqrt{1 - F(\sigma_1, \sigma_2)^2}$) yields
    $$F(C_0(\rho), C_1(\xi)) \le F\!\bigl(C_0(\rho)\big|_{\mathbf{a}^{(0)}=0^m},\, C_1(\xi)\big|_{\mathbf{a}^{(1)}=0^m}\bigr) \le \sqrt{1 - \frac{\delta^2}{4}} \le 1 - \frac{\delta^2}{8} \le 1 - \frac{\varepsilon}{2},$$
    since $\varepsilon < \delta^2/4$.

Hence in both cases, for $q(n) := 2/\varepsilon = 2\bigl(320 D m L(L+1)/\delta^2\bigr)^2 = \mathrm{poly}(n)$,
- **YES:** $\max_{\rho, \xi} F(C_0(\rho), C_1(\xi)) = 1$,
- **NO:** $\max_{\rho, \xi} F(C_0(\rho), C_1(\xi)) \le 1 - 1/q(n)$.

---

## Step 3: Parallel Amplification to Fidelity Gap $(1, b/2)$

Fix any constant $0 < b < 2$ and let
$$k := \bigl\lceil q(n) \ln(2/b) \bigr\rceil = \mathrm{poly}(n).$$
Define $\Phi_0 := C_0^{\otimes k}$ and $\Phi_1 := C_1^{\otimes k}$. Running $k$ independent copies in parallel preserves the universal constant depth and fan-out $1$ per layer, with polynomial circuit size.

By Theorem `thm:outfid-mult` of Kitaev–Shen–Vyalyi (cited in Rosgen `0712.2595v1`, Section 2, Problem 11.10), the maximum output fidelity $\omega(\Phi_0, \Phi_1) := \max_{\rho, \xi} F(\Phi_0(\rho), \Phi_1(\xi))$ is multiplicative under tensor products. For completeness, we include the short self-contained proof:
- By the fidelity SDP $F(A, B) = \min\bigl\{\frac{1}{2}(\mathrm{tr}(AY_0) + \mathrm{tr}(BY_1)) : \bigl(\begin{smallmatrix} Y_0 & I \\ I & Y_1 \end{smallmatrix}\bigr) \succeq 0\bigr\}$ (note that any feasible pair satisfies $Y_0, Y_1 \succ 0$ and $Y_1 \succeq Y_0^{-1}$ by Schur complement), Sion's minimax theorem on compact convex $\mathcal{D}(\mathcal{X})^2$ and the closed convex spectrahedron yields
  $$\omega(\Phi_0, \Phi_1) = \inf\left\{\frac{1}{2}\bigl(\|\Phi_0^*(Y_0)\|_\infty + \|\Phi_1^*(Y_1)\|_\infty\bigr) : Y_0, Y_1 \succ 0,\; Y_1 \succeq Y_0^{-1}\right\}.$$
  Rescaling $(Y_0, Y_1) \mapsto (tY_0, t^{-1}Y_1)$ and applying AM–GM gives
  $$\omega(\Phi_0, \Phi_1) = \inf\left\{\sqrt{\lambda_0\lambda_1} : Y_0, Y_1 \succ 0,\; Y_1 \succeq Y_0^{-1},\; \Phi_r^*(Y_r) \preceq \lambda_r I\right\}.$$
- For any feasible $(Y_0, Y_1, \lambda_0, \lambda_1)$, we have $Y_0^{\otimes k}, Y_1^{\otimes k} \succ 0$, $(Y_0^{\otimes k})^{1/2} Y_1^{\otimes k} (Y_0^{\otimes k})^{1/2} = (Y_0^{1/2} Y_1 Y_0^{1/2})^{\otimes k} \succeq I^{\otimes k}$ (so $Y_1^{\otimes k} \succeq (Y_0^{\otimes k})^{-1}$), and $(\Phi_r^{\otimes k})^*(Y_r^{\otimes k}) = (\Phi_r^*(Y_r))^{\otimes k} \preceq \lambda_r^k I^{\otimes k}$ (since $\Phi_r^*(Y_r) \succeq 0$). Thus $\omega(\Phi_0^{\otimes k}, \Phi_1^{\otimes k}) \le (\sqrt{\lambda_0\lambda_1})^k$, and taking the infimum yields $\omega(\Phi_0^{\otimes k}, \Phi_1^{\otimes k}) \le \omega(\Phi_0, \Phi_1)^k$ (with equality by product inputs).

Consequently:
- **YES:** $\omega(\Phi_0, \Phi_1) = 1^k = 1$.
- **NO:** $\omega(\Phi_0, \Phi_1) \le (1 - 1/q(n))^k \le e^{-k/q(n)} \le b/2$.

---

## Step 4: $\mathsf{Const\text{-}depth\ CI}_{1, b/2} \to \mathsf{Const\text{-}depth\ QCD}_{2, b}$ (No Fan-Out)

Purify $\Phi_0, \Phi_1$ (by keeping all traced-out qubits in a common garbage register $\mathcal{B}_{\mathrm{tot}}$, padded to equal size, and all ancillas in $\mathcal{A}_{\mathrm{tot}}$, padded to equal size) into constant-depth unitaries $P_0, P_1 : \mathcal{X}_{\mathrm{tot}} \otimes \mathcal{A}_{\mathrm{tot}} \to \mathcal{K}_{\mathrm{tot}} \otimes \mathcal{B}_{\mathrm{tot}}$, so that for every pure state $|\psi\rangle \in \mathcal{X}_{\mathrm{tot}} \otimes \mathcal{R}$,
$$\mathrm{tr}_{\mathcal{B}_{\mathrm{tot}}, \mathcal{R}}\!\bigl((P_r \otimes I_{\mathcal{R}})(|\psi\rangle|0\rangle\langle 0|\langle\psi|)(P_r^\dagger \otimes I_{\mathcal{R}})\bigr) = \Phi_r(\mathrm{tr}_{\mathcal{R}}|\psi\rangle\langle\psi|).$$
**Gate-set subtlety (exactness without $C\text{-}T$):** We expand every $\mathrm{CSWAP}$ occurring in Step 2's measurement and reset layers as $(\mathrm{CNOT}, \mathrm{Toffoli}, \mathrm{CNOT})$, and keep $P_0$ and $P_1$ expressed in the exact pre-compiled gate set $\mathcal{G}_{\mathrm{pre}} = \{X, H, \mathrm{CNOT}, \mathrm{Toffoli}, \mathrm{SWAP}, C\text{-}H, CC\text{-}H, C^3\text{-}\mathrm{NOT}\}$ (every remaining gate occurring in Step 2's measurement and reset layers). Let $N_0$ be the number of gates in $P_0$, $N_1$ the number of gates in $P_1$, and $N := N_0 + N_1 \ge 2$ (pad if needed). Index the gates of $P_0$ as slots $1, \dots, N_0$ and those of $P_1$ as slots $N_0 + 1, \dots, N$.

Construct two circuits $R_0, R_1$ with input register $(\mathbf{b}, \mathcal{X}_{\mathrm{tot}})$ where $\mathbf{b} = (b_1, \dots, b_N)$ is an $N$-qubit control register, fresh ancillas $\mathcal{A}_{\mathrm{tot}}$, $\mathbf{s} = (s_1, \dots, s_{N-1})$, $\mathbf{g} = (g_1, \dots, g_{N-1})$ initialized to $|0\rangle$, and output register $(\mathbf{b}, \mathcal{B}_{\mathrm{tot}})$ (tracing out $\mathcal{K}_{\mathrm{tot}}, \mathbf{s}, \mathbf{g}$):

1. **Parity-and-tag layers (constant depth, fan-out $1$ per layer):**
   - Layer 1 (odd $i$): $\mathrm{CNOT}(b_i \to s_i)$.
   - Layer 2 (even $i$): $\mathrm{CNOT}(b_i \to s_i)$.
   - Layer 3 (odd $i$): $\mathrm{CNOT}(b_{i+1} \to s_i)$.
   - Layer 4 (even $i$): $\mathrm{CNOT}(b_{i+1} \to s_i)$.
   - Layer 5 (odd $i$): $\mathrm{Toffoli}(s_i, b_i \to g_i)$.
   - Layer 6 (even $i$): $\mathrm{Toffoli}(s_i, b_i \to g_i)$.
   On computational basis state $|x\rangle_{\mathbf{b}}$, this computes $s_i(x) = x_i \oplus x_{i+1}$ and $g_i(x) = s_i(x) \cdot x_i$ for every $i = 1, \dots, N - 1$.
2. **Controlled $P_0$ (depth $O(1)$):** Run the constant-depth layers of $P_0$ sequentially; for each gate $G \in \mathcal{G}_{\mathrm{pre}}$ at slot $i \in \{1, \dots, N_0\}$, apply $X(b_i)$, $\mathrm{ctrl}_{b_i}(G)$, $X(b_i)$.
3. **Controlled $P_1$ (depth $O(1)$):** Run the constant-depth layers of $P_1$ sequentially; for each gate $G \in \mathcal{G}_{\mathrm{pre}}$ at slot $i \in \{N_0 + 1, \dots, N\}$, apply $\mathrm{ctrl}_{b_i}(G)$.
   Every $\mathrm{ctrl}_{b_i}(G)$ for $G \in \mathcal{G}_{\mathrm{pre}}$ belongs to $\{\mathrm{CNOT}, C\text{-}H, \mathrm{Toffoli}, C^3\text{-}\mathrm{NOT}, C\text{-}\mathrm{SWAP}, CC\text{-}H, C^3\text{-}H, C^4\text{-}\mathrm{NOT}\}$, and **every one compiles exactly in constant size over $\mathcal{G} = \{H, T, \mathrm{CNOT}\}$** (using at most $2$ scratch $|0\rangle$-ancillas uncomputed back to $|0\rangle$, and $C^k\text{-}H = R_y(\pi/4)\,H\,C^k\text{-}\mathrm{NOT}\,H\,R_y(-\pi/4)$ with $R_y(\pi/4) = SHTHS^\dagger$ up to cancelling phase $e^{i\pi/8}$)! Each $b_i$ is used in exactly one slot gate, so all gates within each layer remain pairwise qubit-disjoint.
4. **Phase flip in $R_1$ only (depth $1$):** Apply $Z = T^4$ to qubit $b_1$ in $R_1$ (and $I$ in $R_0$).
5. **Output:** Trace out $\mathcal{K}_{\mathrm{tot}}, \mathbf{s}, \mathbf{g}$ (and all uncomputed scratch ancillas), outputting $(\mathbf{b}, \mathcal{B}_{\mathrm{tot}})$.

Both $R_0$ and $R_1$ are deterministic polynomial-size circuits over $\mathcal{G} = \{H, T, \mathrm{CNOT}\}$ of **universal constant depth** with **no unbounded fan-out**.

### Exact diamond-norm analysis
Because $R_0 - R_1$ is Hermitian-preserving, by convexity of the trace norm the supremum in $\|R_0 - R_1\|_\diamond$ is attained on a pure state $|\Psi\rangle \in \mathbb{C}^{2^N} \otimes \mathcal{X}_{\mathrm{tot}} \otimes \mathcal{R}$ (where $\mathcal{R}$ has dimension $2^N \dim \mathcal{X}_{\mathrm{tot}}$). Expand
$$|\Psi\rangle = \sum_{x \in \{0,1\}^N} \alpha_x |x\rangle_{\mathbf{b}} |\psi_x\rangle_{\mathcal{X}_{\mathrm{tot}}\mathcal{R}}, \qquad \sum_{x} |\alpha_x|^2 = 1,\; \||\psi_x\rangle\| = 1.$$
Let $|\phi_x\rangle := (U_x \otimes I_{\mathcal{R}})|\psi_x\rangle|0\rangle_{\mathcal{A}_{\mathrm{tot}}} \in \mathcal{K}_{\mathrm{tot}} \otimes \mathcal{B}_{\mathrm{tot}} \otimes \mathcal{R}$, where $U_x$ is the unitary executed by Steps 2–3 when $\mathbf{b} = x$. In particular, $U_{0^N} = P_0$ and $U_{1^N} = P_1$.

Consider the $(x, x')$ block of $(R_0 \otimes I_{\mathcal{R}})(|\Psi\rangle\langle\Psi|) - (R_1 \otimes I_{\mathcal{R}})(|\Psi\rangle\langle\Psi|)$:
- **If $x_1 = x'_1$:** $Z(b_1)$ acts with identical sign $(-1)^{x_1} = (-1)^{x'_1}$ on both sides, so the block cancels identically ($1 - 1 = 0$).
- **If $x_1 \neq x'_1$:** Tracing out $(\mathbf{s}, \mathbf{g})$ multiplies the block by $\langle s(x'), g(x') | s(x), g(x) \rangle$. For this inner product to be nonzero we must have $s(x) = s(x')$ and $g(x) = g(x')$. From $x_1 \neq x'_1$ and $x_i \oplus x_{i+1} = x'_i \oplus x'_{i+1}$ for all $i = 1, \dots, N - 1$, induction yields $x'_i = 1 - x_i$ for all $i$. If $x \notin \{0^N, 1^N\}$, then there exists $i \in \{1, \dots, N - 1\}$ with $x_i \neq x_{i+1}$, hence $s_i(x) = s_i(x') = 1$, which forces $g_i(x) = x_i \neq 1 - x_i = g_i(x')$, killing the block!
- **Thus only $(x, x') = (0^N, 1^N)$ and $(1^N, 0^N)$ survive**, each multiplied by $1 - (-1) = 2$:
  $$(R_0 \otimes I_{\mathcal{R}})(|\Psi\rangle\langle\Psi|) - (R_1 \otimes I_{\mathcal{R}})(|\Psi\rangle\langle\Psi|) = 2\alpha_{0^N}\overline{\alpha_{1^N}}\,|0^N\rangle\langle 1^N| \otimes \mathrm{tr}_{\mathcal{K}_{\mathrm{tot}}}(|\phi_{0^N}\rangle\langle\phi_{1^N}|) + 2\alpha_{1^N}\overline{\alpha_{0^N}}\,|1^N\rangle\langle 0^N| \otimes \mathrm{tr}_{\mathcal{K}_{\mathrm{tot}}}(|\phi_{1^N}\rangle\langle\phi_{0^N}|).$$

Since $|0^N\rangle\langle 1^N|$ and $|1^N\rangle\langle 0^N|$ act between orthogonal subspaces,
$$\bigl\|(R_0 \otimes I_{\mathcal{R}})(|\Psi\rangle\langle\Psi|) - (R_1 \otimes I_{\mathcal{R}})(|\Psi\rangle\langle\Psi|)\bigr\|_{\mathrm{tr}} = 4|\alpha_{0^N}||\alpha_{1^N}|\,\bigl\|\mathrm{tr}_{\mathcal{K}_{\mathrm{tot}}}(|\phi_{0^N}\rangle\langle\phi_{1^N}|)\bigr\|_{\mathrm{tr}}.$$

**Exact partial-trace identity:** For any pure states $|u\rangle = \sum_{i,j} A_{ij}|i\rangle_{\mathcal{K}}|j\rangle_{\mathcal{E}}$ and $|v\rangle = \sum_{i,j} B_{ij}|i\rangle_{\mathcal{K}}|j\rangle_{\mathcal{E}}$, we have $\mathrm{tr}_{\mathcal{E}}(|u\rangle\langle u|) = AA^\dagger$, $\mathrm{tr}_{\mathcal{E}}(|v\rangle\langle v|) = BB^\dagger$, and $\mathrm{tr}_{\mathcal{K}}(|u\rangle\langle v|) = (B^\dagger A)^T$. Setting $M = (BB^\dagger)^{1/2} A$, the identity $\|X\|_{\mathrm{tr}} = \mathrm{tr}\sqrt{X^\dagger X} = \mathrm{tr}\sqrt{XX^\dagger}$ gives
$$\bigl\|\mathrm{tr}_{\mathcal{K}}(|u\rangle\langle v|)\bigr\|_{\mathrm{tr}} = \|B^\dagger A\|_{\mathrm{tr}} = \mathrm{tr}\sqrt{A^\dagger BB^\dagger A} = \mathrm{tr}\sqrt{M^\dagger M} = \mathrm{tr}\sqrt{MM^\dagger} = \mathrm{tr}\sqrt{(BB^\dagger)^{1/2}(AA^\dagger)(BB^\dagger)^{1/2}} = F\bigl(\mathrm{tr}_{\mathcal{E}}|u\rangle\langle u|,\, \mathrm{tr}_{\mathcal{E}}|v\rangle\langle v|\bigr).$$

Setting $\rho_0 := \mathrm{tr}_{\mathcal{R}}|\psi_{0^N}\rangle\langle\psi_{0^N}|$ and $\rho_1 := \mathrm{tr}_{\mathcal{R}}|\psi_{1^N}\rangle\langle\psi_{1^N}|$, we obtain
$$\bigl\|(R_0 \otimes I_{\mathcal{R}})(|\Psi\rangle\langle\Psi|) - (R_1 \otimes I_{\mathcal{R}})(|\Psi\rangle\langle\Psi|)\bigr\|_{\mathrm{tr}} = 4|\alpha_{0^N}||\alpha_{1^N}|\, F\bigl(\Phi_0(\rho_0), \Phi_1(\rho_1)\bigr).$$

- **YES:** Pick $\rho_0, \rho_1 \in \mathcal{D}(\mathcal{X}_{\mathrm{tot}})$ with $F(\Phi_0(\rho_0), \Phi_1(\rho_1)) = 1$, let $|\psi_{0^N}\rangle, |\psi_{1^N}\rangle \in \mathcal{X}_{\mathrm{tot}} \otimes \mathcal{R}$ be purifications of $\rho_0, \rho_1$, and choose $|\Psi\rangle = \frac{1}{\sqrt{2}}(|0^N\rangle|\psi_{0^N}\rangle + |1^N\rangle|\psi_{1^N}\rangle)$. Then $4|\alpha_{0^N}||\alpha_{1^N}| = 2$, so $\|R_0 - R_1\|_\diamond = 2$.
- **NO:** For every pure $|\Psi\rangle$, $4|\alpha_{0^N}||\alpha_{1^N}| \le 2(|\alpha_{0^N}|^2 + |\alpha_{1^N}|^2) \le 2$ and $F(\Phi_0(\rho_0), \Phi_1(\rho_1)) \le b/2$, so $\|R_0 - R_1\|_\diamond \le 2 \cdot (b/2) = b$.

This completes the proof. $\blacksquare$

---

## Non-Claims & Scope Boundaries

1. **Mixed-state circuit model:** As in Rosgen (`arXiv:0712.2595v1`, §2), our circuits allow $|0\rangle$-ancillas at the start and partial traces / computational-basis measurements at the end (mixed-state $\mathsf{QNC}^0$, no unbounded fan-out). We make **no claim** about pure unitary constant-depth circuits without ancillas or partial traces (bullet 2 of Rosgen §7).
2. **Exact finite gate set $\mathcal{G} = \{H, T, \mathrm{CNOT}\}$:** Completeness $a = 2$ (and exact compilation of $C^k\text{-}H$ and $C^k\text{-}\mathrm{NOT}$ in constant depth) uses the standard universal basis $\{H, T, \mathrm{CNOT}\}$. We do **not** claim exact $a = 2$ for an arbitrary finite universal basis lacking exact constant-size implementations of $C\text{-}H$ and $\mathrm{Toffoli}$; for approximate bases, one would replace exact compilation with Solovay–Kitaev approximation, changing $(a, b) = (2, b)$ to $(2 - 1/\mathrm{exp}(n), b + 1/\mathrm{exp}(n))$ (not analyzed here).
3. **Strict inequality $0 < b < 2$:** We do **not** claim hardness for exact distinguishability ($b = 0$) or for $a = 2, b = 2$.
4. **Black-box external theorems:** Step 1 invokes $\mathsf{QIP} = \mathsf{PSPACE}$ (Jain–Ji–Upadhyay–Watrous, *J. ACM* 2011) and $\mathsf{PSPACE} = \mathsf{IP}$ with exact completeness $1$ (Shamir 1992); containment in $\mathsf{QIP}$ invokes Rosgen–Watrous (`cs/0407056`, *CCC 2005*). Step 3 includes a self-contained SDP proof of multiplicativity of $\omega(\Phi_0, \Phi_1)$ citing Kitaev–Shen–Vyalyi (2002, Problem 11.10).
5. **Bounded computational verification (`verify.py`):** The companion zero-float script `verify.py` verifies exact algebraic identities in $\mathbb{Q}(\zeta_8)$ (gate decompositions, $H_{\mathrm{prop},t}$ measurement circuits, $H_{\mathrm{clock}}$ commutation, spectral-gap inequalities for $L = 1..5$, greedy coloring bound $D \le 28$, the Step 4 parity-and-tag gadget exhaustively for $N = 2..5$, a full tiny $R_0, R_1$ simulation on YES and NO instances, exact `Fraction` soundness/amplification bounds, and a tensor-power SDP dual check) — it does not mechanically formalize the full asymptotic reduction in Lean/Coq.
