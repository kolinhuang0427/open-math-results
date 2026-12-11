---
source: Vwani P. Roychowdhury and Farrokh Vatan, "An Almost-Quadratic Lower Bound for Quantum Formula Size", arXiv:quant-ph/9903042v1 (11 Mar 1999), extended as "Quantum Formulas: a Lower Bound and Simulation", arXiv:quant-ph/0104053v1 (10 Apr 2001); SIAM J. Comput. 31(2):460–476, 2001/2002, main.tex §6 (L1330–1349) & Theorem \ref{simulation} (L1239–1246)
status: reported
owner: attack-438
started: 2026-12-11
updated: 2026-12-11T08:32:00Z
identifiers:
  - arXiv:quant-ph/9903042
  - arXiv:quant-ph/0104053
  - quantum-formulas
  - quantum-circuits
  - roychowdhury-vatan
scout: scout-35
---

# Relationship Between Quantum Formulas, Quantum Circuits, and Boolean Formulas (Roychowdhury–Vatan 1999 / 2001)

## Exact Quoted Statement

From Vwani P. Roychowdhury and Farrokh Vatan, *"Quantum Formulas: a Lower Bound and Simulation"*, `arXiv:quant-ph/0104053v1` (10 Apr 2001; extended version of `arXiv:quant-ph/9903042v1`, 11 Mar 1999; *SIAM J. Comput.*), `main.tex` (L1335–1349):

> "For example, even the seemingly simple issue of the exact relationship between quantum formulas and quantum circuits has not been resolved. In the Boolean case, simulation of circuits by formulas is a simple fact, but in the quantum case it is not clear whether every quantum circuit can be simulated by a quantum formula. In particular, it is not clear that in the process of going from quantum circuits to formulas, how we can modify the underlying entanglement of qubits while keeping the probability of reaching to the final answer the same. We were also able to show that it is possible to simulate quantum formulas with Boolean circuits of almost the same size. It does not seem that Boolean formulas could efficiently simulate their quantum counterparts. So evidently quantum formulas, as a model of computation, are more powerful than Boolean formulas and less powerful than Boolean circuits. A better understanding of the relations between these models remains a challenging problem."

### Primary Definitions & Known Results (`quant-ph/0104053`, `main.tex` §2–3 & Theorem \ref{simulation})

- **Quantum circuit:** Acyclic network of unitary gates $U_g \in \mathbf{U}(2^d)$ (for constant $d$ from a fixed basis $\mathcal{B}$) on $m$ qubit wires, with input wires labeled by Boolean variables $x_1,\dots,x_n$ (repetitions allowed) or constants $|0\rangle, |1\rangle$, and one designated output qubit. Computes $f : \{0,1\}^n \to \{0,1\}$ with bounded error if $\Pr[\text{output} = 1] > 2/3$ when $f(x) = 1$ and $< 1/3$ when $f(x) = 0$.
- **Quantum formula (Yao 1993; RV99/RV01 §2–3):** A quantum circuit whose *computation graph* $G_C$ (backwards-reachable subgraph from the output gate) is a **tree** — equivalently, a tree of single-output completely positive trace-preserving (CPTP) super-operators obtained from basis unitaries $U \in \mathbf{U}(2^d)$ by tracing out all but one output qubit (`quant-ph/0104053` §3).
- **RV01 Simulation Theorem (`Theorem \ref{simulation}`, L1239–1246):** Every quantum formula of size $\ell$ and depth $d$ over a basis $\mathcal{B}$ can be simulated with error $\varepsilon$ by a classical **Boolean circuit** of size $O(\ell \mu \log \mu \log\log \mu)$ and depth $O(d \log \mu)$, where $\mu = \lceil \log \ell - \log \varepsilon \rceil$. (Thus polynomial-size quantum formulas lie in $\mathsf{P}/\mathsf{poly}$.)
- **Later partial progress (Cosentino–Kothari–Paetznick, *TQC 2013*, `arXiv:1304.5164`):**
  1. **Read-once** quantum formulas over any gate set containing all single-qubit channels are *strongly equivalent* (exact same size and depth) to read-once classical formulas over the induced depth-1 classical gate set $\widehat{\mathcal{G}}$.
  2. Dropping the read-once restriction breaks this gate-set-preserving equivalence: via the *one-qubit model* (1 clean qubit, alternating single-qubit unitaries and input-controlled `CNOT`s), *non-read-once* quantum formulas over `{CNOT} ∪ U(2)` (where $\widehat{\mathcal{G}} = \{\mathrm{CNOT}, \mathrm{NOT}\}$) can compute **every** Boolean function $f$, and simulate every depth-$d$ Boolean circuit over $\{\land, \lor, \neg\}$ **exactly** in size $4^d$ (hence $\mathsf{NC}^1 \subseteq \mathsf{QForm}_{\mathrm{poly}}$!).

### Concrete Open Goals

1. **Quantum circuits vs. quantum formulas (size-$2^{O(d)}$ simulation):** Can every bounded-error (or exact) quantum circuit of depth $d$ over a constant-arity universal basis (e.g., `QNC^0` or `QNC^1`) be simulated by a quantum formula of size $2^{O(d)}$ (matching the classical circuit-to-formula unfolding)? Note: if every `QNC^1` circuit had a polynomial-size quantum formula, RV01 `Theorem \ref{simulation}` would imply $\mathsf{BQNC}^1 \subseteq \mathsf{P}/\mathsf{poly}$ — whereas proving a separation even for a depth-$d$ quantum relation/Boolean function or characterizing the *exact* blowup for depth-$d$ quantum circuits (even $d = 2$ or $d = 3$!) would be major progress.
2. **Quantum formulas vs. Boolean formulas ($\mathsf{QForm}$ vs. $\mathsf{NC}^1$):** Can every Boolean function computed by a polynomial-size (unbounded-depth) quantum formula over `{U(4)}` (or `{CNOT, U(2)}`) be simulated by a polynomial-size classical Boolean formula (i.e., $\mathsf{QForm}_{\mathrm{poly}} \stackrel{?}{=} \mathsf{NC}^1$), or is there a super-polynomial (or exponential) separation between quantum formulas and Boolean formulas? (Related: can every quantum formula of size $\ell$ be depth-balanced to depth $O(\log \ell)$?)
3. **Boolean circuits vs. quantum formulas:** Since $\mathsf{QForm}_{\mathrm{poly}} \subseteq \mathsf{P}/\mathsf{poly}$ (RV01), determine whether $\mathsf{QForm}_{\mathrm{poly}} = \mathsf{P}/\mathsf{poly}$ or $\mathsf{QForm}_{\mathrm{poly}} \subsetneq \mathsf{P}/\mathsf{poly}$ (note: proving $\mathsf{P}/\mathsf{poly} \subseteq \mathsf{QForm}_{\mathrm{poly}}$ would show quantum formulas are strictly stronger than Boolean formulas unless $\mathsf{NC}^1 = \mathsf{P}/\mathsf{poly}$!).

## Origin Year & P vs. NP Connection

- **Origin year:** **1999** (`arXiv:quant-ph/9903042v1`, 11 Mar 1999; extended in `arXiv:quant-ph/0104053v1`, 10 Apr 2001; *SIAM J. Comput.* 2001/2002; 27 years open).
- **Connection to P vs. NP:** Classical formula-size lower bounds (Nečiporuk, Karchmer–Wigderson, Håstad) and circuit-to-formula balancing (Spira/Brent, $\mathsf{NC}^1 = \mathsf{BF}_{\mathrm{poly}}$) form the bedrock of Boolean circuit complexity. Determining whether quantum formulas sit strictly between $\mathsf{NC}^1$ and $\mathsf{P}/\mathsf{poly}$, and whether depth-balanced simulation holds for quantum circuits, directly probes how entanglement affects fanout-1 computation and the limits of non-classical tree-structured circuits.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-11T05:11:52Z`
- **`targets/` collision check:** `OK` — no matching slug or arXiv ID `quant-ph/9903042` / `quant-ph/0104053`.
- **`tools/novelty_grep.py`:** `"9903042"`, `"0104053"`, `"Vatan"`, `"quantum formula"` -> `0` lines across `0/172` files.
- **`tools/isitsolved_watch.py query`:** `"9903042"`, `"0104053"` -> `counts={}`.
- **`watch/snapshots/openai-math/tree.txt`:** `0` hits for `9903042`, `0104053`, and `quantum formula`.
- **Web literature check (1999–Dec 2026):** Searched `"quantum formulas" "quantum circuits" "Vatan" OR "Roychowdhury"`, `"0104053" OR "9903042" "quantum formula"`, `"1304.5164" "one-qubit model" "quantum formula"`, and `"quantum formula" "P/poly" OR "NC^1" OR "QNC^1" "simulate"`. Confirmed `CKP13` (`arXiv:1304.5164`, *TQC 2013*) only dequantized *read-once* quantum formulas and separated non-read-once quantum formulas from classical formulas *over the restricted gate set $\widehat{\mathcal{G}}$* (not over general $B_2$ Boolean formulas / $\mathsf{NC}^1$), and left $\mathsf{QForm}$ vs. $\mathsf{QNC}^1$ / $\mathsf{NC}^1$ / $\mathsf{P}/\mathsf{poly}$ unresolved. Zero resolutions found through Dec 2026.
- **Cached primary sources:** `tools/.arxiv_cache/eprint/quant-ph_0104053/main.tex` (extended version) and `tools/.arxiv_cache/eprint/quant-ph_9903042/main.tex` (original 1999 version).
- **Caveat for Gate 2:** Check **Aaronson–Grier–Morris–Schaeffer / Cosentino–Kothari–Paetznick follow-ups** (especially the *one-qubit model* / width-1 quantum branching programs, e.g., **Ablayev–Gainutdinova–Karpinski** / **Barrington** / **Nakanishi** / **Rosmanis** / **Jansen–Sarma** constant-treewidth quantum circuits) to verify whether simulating general `QForm` in `NC^1` (via parallel contraction of $4\times 4$ Bloch-sphere Pauli transfer matrices!) or separating `QForm` from `QNC^1` has already been established!
