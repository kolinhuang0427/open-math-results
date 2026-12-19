---
source: "Edith Hemaspaandra, Henning Schnoor, and Ilka Schnoor, 'Generalized Modal Satisfiability', Journal of Computer and System Sciences 76(7):561–578 (2010), doi:10.1016/j.jcss.2009.10.011; arXiv:0804.2729v1 [cs.CC] (modal_sat_CoRR.tex §3 L424–432, §4.1 L462–465, §5 L990–1023, §6 L1029–1033); conference version STACS 2006 (doi:10.1007/11672142_41) — 20 yrs open; explicitly reaffirmed open for S4 and T in Krebs & Meier, arXiv:2512.17378v1 (Dec 2025, L520) and arXiv:2603.05055v1 (Mar 2026, L2316–2320)."
status: reported
owner: scout6b
started: 2026-12-12T05:54:54Z
updated: 2026-12-12T06:28:30Z
identifiers:
  - arXiv:0804.2729
  - doi:10.1016/j.jcss.2009.10.011
  - doi:10.1007/11672142_41
  - arXiv:2512.17378
---

# Refutation of the Polynomial-Time Conjecture for **All** $\mathbf{S4}$ Affine Modal Circuit Problems (`arXiv:0804.2729` / *JCSS* 2010)

## Verbatim Open Problem Statement (`tools/.arxiv_cache/eprint/0804.2729/modal_sat_CoRR.tex`)

Section 3 (`L422–432`) classifies $\mathbf{T}$ and $\mathbf{S4}$ completely except for $[B] \in \{\mathcal{L}, \mathcal{L}_0\}$:

> "The following is our classification for the logics $\mathbf{T}$ and $\mathbf{S4}$, which gives a complete classification except for the cases where $[B]$ is one of the clones $\mathcal{L}$ or $\mathcal{L}_0$.
> - If $B \subseteq \mathcal{R}_1, \mathcal{D}, \mathcal{N}$ or $\mathcal{M}$, then $\mathrm{CM\text{-}SAT}_{\mathcal{F}}^M(k, B) \in \mathbf{P}$
> - If $\mathcal{S}_1 \subseteq [B]$, then $\mathrm{CM\text{-}SAT}_{\mathcal{F}}^M(k, B)$ is $\mathbf{PSPACE}$-complete.
> - Otherwise, $[B] \in \{\mathcal{L}, \mathcal{L}_0\}$."

Section 6 (`L1029–1033`; note `L1032` prints $\mathcal{L}_0, \mathcal{L}_1$ for the two missing clones $\mathcal{L}, \mathcal{L}_0$ of §3 `L430`):

> "For $\mathcal{F} \in \{\mathbf{T}, \mathbf{S4}, \mathbf{S5}\}$, our proofs already give a complete classification with the exception of the complexity of the problems $\mathrm{FM\text{-}SAT}_{\mathcal{F}}^M(k, B)$ and $\mathrm{CM\text{-}SAT}_{\mathcal{F}}^M(k, B)$ where $[B] \in \{\mathcal{L}_0, \mathcal{L}_1\}$ [i.e., $\mathcal{L}, \mathcal{L}_0$]. **We conjecture that these cases are solvable in polynomial time as well**, however, to solve these cases different ideas from the ones used in the proof for $\mathbf{K}$ and $\mathbf{KD}$ are required."

While Krebs & Meier (`arXiv:2512.17378`, Dec 2025 / *FoIKS* 2026) refuted the conjecture for *multi-modal* $\mathbf{S5}(k \ge 2)$ formulas via $\mathbf{NP}$-hardness (explicitly leaving $\mathbf{S4}$ and $\mathbf{T}$ open at L520), and our earlier Report (`hemaspaandra-0804.2729-s5-unimodal-xor`) settled *unimodal* $\mathbf{S5}(k = 1)$, **all** $\mathbf{S4}$ (and $\mathbf{T}$) affine problems remained open.

## Main Result (`PROOF.md` — 1-Page, Zero-Black-Box Refutation for ALL $\mathbf{S4}$ Circuits!)

**Theorem 1.** *For **every** $k \ge 1$, **every** nonempty $M \subseteq \{\Box, \Diamond\}$, and **every** finite set of Boolean functions $B$ with $[B] \in \{\mathcal{L}, \mathcal{L}_0\}$:*
1. *$\mathrm{CM\text{-}SAT}_{\mathbf{S4}}^M(k, B)$ is **$\mathbf{NP}$-hard** under logspace many-one reductions (and in $\mathbf{PSPACE}$ by `0804.2729` Theorem `th:circuit-to-formula`).*
2. *For $[B] = \mathcal{L}$, dually (`0804.2729` §5), $\mathrm{CM\text{-}TAUT}_{\mathbf{S4}}^M(k, B)$ is **$\mathbf{coNP}$-hard** (and in $\mathbf{PSPACE}$); for $[B] = \mathcal{L}_0$, $\mathrm{CM\text{-}TAUT}_{\mathbf{S4}}^M(k, B) = \emptyset \in \mathbf{P}$ since $\mathcal{L}_0 \subseteq \mathcal{R}_0$.*

*Consequently, assuming $\mathbf{P} \ne \mathbf{NP}$, the Hemaspaandra–Schnoor–Schnoor polynomial-time conjecture (`0804.2729` §6, `L1032`) is **FALSE** for **every** $\mathbf{S4}$ modal circuit satisfiability fragment $\mathrm{CM\text{-}SAT}_{\mathbf{S4}}^M(k, B)$ (and for every $\mathrm{CM\text{-}TAUT}_{\mathbf{S4}}^M(k, B)$ with $[B] = \mathcal{L}$).*

### Proof Sketch

Take the linear-size ($O(m + n)$) `S5_1` constant-free `3-SAT` DAG circuit $C_\psi^{\mathrm{op}} \in \mathcal{C}^1_{\{\mathrm{op}\}}(\{\oplus\})$ ($\mathrm{op} \in \{\Box, \Diamond\}$), with anchor $H_0 := \mathrm{op}(t)$, $\mathrm{Gate}(+i, H) := \mathrm{op}(x_i \oplus H) \oplus \mathrm{op}(x_i)$, $\mathrm{Gate}(-i, H) := H \oplus \mathrm{Gate}(+i, H)$, and $H_j := H_{j-1} \oplus \mathrm{Gate}(\overline{\ell}_{j,1}, \mathrm{Gate}(\overline{\ell}_{j,2}, \mathrm{Gate}(\overline{\ell}_{j,3}, H_{j-1})))$:
- **Case $\Box \in M$:** Output $\Phi_\psi^{\Box} := \Box(C_\psi^{\Box})$ ($\le n + 16m + 3$ gates, pure $\{\Box, \oplus\}$).
- **Case $M = \{\Diamond\}$:** Output $\Phi_\psi^{\Diamond} := H_0 \oplus \Diamond(H_0 \oplus C_\psi^{\Diamond})$ ($\le n + 16m + 5$ gates, pure $\{\Diamond, \oplus\}$).

By a self-contained 4-line transitive filtration (Finite Model Property of $\mathbf{S4}$), any $\mathbf{S4}$-satisfiable circuit holds at $w_0$ of a **finite** preorder $(W', R')$:
- For $\Phi_\psi^{\Box}$, take any maximal SCC (sink cluster) $K \subseteq R'(w_0)$; then $R'(u) = K$ for all $u \in K$, so $C_\psi^{\Box}|_K = \psi(g_1, \dots, g_n) = 1$ with $g_i = [x_i \text{ const on } K]$.
- For $\Phi_\psi^{\Diamond}$, Claim A shows $H_0(v) = 0 \implies H \equiv 0$ on $R'(v)$ for every $H$-wire; Claim B forces $w_0 \in S := \{v \in R'(w_0) : H_0(v) = 1\}$ and $C_\psi^{\Diamond} \equiv 1$ on $S$. Taking any maximal SCC $K \subseteq S$ and $Z := R'(u^*) \setminus S$ ($u^* \in K$), we have $R'(u) = K \sqcup Z$ and $H|_Z \equiv 0$ for every $u \in K$ and every $H$-wire, giving $C_\psi^{\Diamond}(u^*) = \psi(g_1, \dots, g_n) = 1$ with $g_i = [x_i \text{ const on } K \land x_i|_Z \equiv 0]$.
- Completeness for both cases uses the exact same `2`-world $\mathbf{S5}_1$ (hence $\mathbf{S4}_1$) model $W = \{w_0, w_1\}, R = W \times W, t \equiv 1, x_i(w_0) = 0, x_i(w_1) = 1 - \alpha(x_i)$.
- All $[B] \in \{\mathcal{L}, \mathcal{L}_0\}$ and all $k \ge 1$ follow from `0804.2729` Lemma `lemma:classes work multi-modal` (`L359–361`) and Proposition `prop:trivial reductions` (`L269`).

## Scope / What Is NOT Established

- **Not claimed:** Exact tightness (`NP`-complete vs `PSPACE`-complete) of $\mathrm{CM\text{-}SAT}_{\mathbf{S4}}^M(k, B)$ (only $\mathbf{NP}$-hard and $\in \mathbf{PSPACE}$, exactly analogous to Krebs & Meier `arXiv:2512.17378` refuting the $\mathbf{P}$-conjecture for $\mathbf{S5}(k \ge 2)$), nor **formula** satisfiability $\mathrm{FM\text{-}SAT}_{\mathbf{S4}}^M(k, B)$, nor frame classes $\mathbf{T}$ or $\mathbf{B}$ (reflexive symmetric).
- **Gate 1 Receipt:** [`notes/novelty-gate1.md`](notes/novelty-gate1.md) (`PASS`, `2026-12-12T06:00:00Z`).
