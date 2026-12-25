---
source: "arXiv:0708.3477 (LMCS 3(4:9):1–24, 2007, doi:10.2168/LMCS-3(4:9)2007)"
status: reported
owner: scout-4
updated: "2026-12-25T08:29:00Z"
identifiers:
  - "arXiv:0708.3477"
  - "doi:10.2168/LMCS-3(4:9)2007"
---

# Decidability of $\langle \mathbb{N}, <, \mathbf{P} \rangle$ Does Not Imply Computability of Synthesis Problems 4–5

- **Paper:** Alexander Rabinovich, *The Church Synthesis Problem with Parameters*, *Logical Methods in Computer Science* **3**(4:9):1–24, 2007 (published Nov. 14, 2007; 19.3 years old; `arXiv:0708.3477`, `doi:10.2168/LMCS-3(4:9)2007`, pure OA *LMCS* under Creative Commons; `LMCS-2007-189.tex`).
- **Distinct from:** `targets/rabinovich-0708.3477-t2-selection/` (which parks the $\langle T_2, <, \mathbf{Q} \rangle$ selection property question from §8 p. 22).

## Verbatim Open Question (`LMCS-2007-189.tex`, §8, L2101–2103; VoR p. 20)

> It is an open question whether the decidability of $\langle \mathrm{nat}, <, \mathbf{P} \rangle$ is a sufficient condition for the computability of Synthesis problems 4-5.

## Verbatim Problem Definitions (`LMCS-2007-189.tex`, §1, L296–309; VoR p. 3)

> **Synthesis Problems for $\mathbf{P} \subseteq \mathrm{nat}$**
> *Input:* an $\mathrm{MLO}$ formula $\psi(X, Y, P)$.
> *Problem 4:* Check whether there is a finite state causal operator $Y = F(X, P)$ such that $\mathrm{nat} \models \forall X\, \psi(X, F(X, \mathbf{P}), \mathbf{P})$ and if so - construct this operator.
> *Problem 5:* Check whether there is a finite state causal operator $Y = F(X)$ such that $\mathrm{nat} \models \forall X\, \psi(X, F(X), \mathbf{P})$ and if so - construct this operator.

*(Macro `\retrospective` renders as "causal" in VoR p. 3; by §4.4 L1112–1128, a causal operator $F : \Sigma^\omega \to \Delta^\omega$ is finite state iff definable by a finite-state Moore automaton $\langle Q, \Sigma, \delta, q_{\mathrm{init}}, \Delta, \mathrm{out} \rangle$ with $h_{\mathcal{A}}(a_0, \dots, a_i) = \mathrm{out}(\delta_{\mathrm{init}}(a_0 \dots a_{i-1}), a_i)$.)*

## Answer: **NO** (Both Problem 4 and Problem 5 are $\Sigma^0_1$-hard / Undecidable)

See [PROOF.md](PROOF.md) for the complete self-contained proof. There exists a single computable predicate $\mathbf{P} \subseteq \mathbb{N}$ such that:
1. The monadic second-order theory $\mathrm{MLO}(\langle \mathbb{N}, <, \mathbf{P} \rangle)$ is **decidable** (proved directly via colored transition profiles of deterministic parity automata, invoking Theorem 4.1).
2. **Problem 4** for $\mathbf{P}$ is **undecidable** (even the pure existence decision problem is $\Sigma^0_1$-hard via a computable many-one reduction $e \mapsto \psi^{(4)}_e$ from the halting set $K$).
3. **Problem 5** for $\mathbf{P}$ is **undecidable** (even the pure existence decision problem is $\Sigma^0_1$-hard via a computable many-one reduction $e \mapsto \psi^{(5)}_e$ from $K$).

Both $\psi^{(4)}_e$ and $\psi^{(5)}_e$ are pure first-order formulas $\mathrm{FO}[<, P, Y]$ (ignoring $X$), so the negative answer holds already for first-order specifications.

## Dedup & Novelty Notes (Pre-`mkdir`)
- `ls targets/*0708.3477*`: only `rabinovich-0708.3477-t2-selection` (different question, §8 p. 22).
- `INDEX.md` / `RESULTS.md`: `0` hits for Problems 4–5 (`demri-1009.5206`, `hirshfeld-cs0611119`, `rabinovich-0708.3477-t2-selection`, `rabinovich-0811.2198` all distinct).
- `isitsolved_watch.py`: `0708.3477` `{}`; `rabinovich` only unrelated metric-embedding entries (`IIS-O-7142`, `IIS-C-0505`).
- `novelty_grep.py`: unrelated hits only.
- `S2` (`15/15` returned on `DOI:10.2168/LMCS-3(4:9)2007`): incl. `Drucker–Rabinovich 2025` (`arXiv:2501.08713`, `LMCS 22(4:28)2026`, `.tex` scanned — `0` hits on Problems 4–5), `Rabinovich 2012` (*I&C*), `Rabinovich 2009` (*CSL*), `Walukiewicz 2021`, `Montanari–Sala 2014` (`EPTCS 161.11`).
- `OCv2`: `3/3` (`EPTCS 161.11`, `TCS 2021.11.023`, `LICS 2010.45`). `HAL`: `0` matches. `FS`: `0` matches. `ZN`: `HTTP 403`. `OA`: held off (`$0` until `2026-12-25T04:40Z`).
- `verify.py`: zero-float exact verification script checking block alignment, unambiguous $\mathrm{FO}[<]$ parsing, colored transition semigroup associativity/stabilization, $\Pi(R_k)$ periodicity and parity acceptance agreement across concrete parity automata and halting profiles, explicit `A_q` Moore automata for `e ∈ K` (both Problems 4 and 5), and exhaustive/pigeonhole failure verification for `e ∉ K`.

## Gate 1 / Gate 2 Receipts
- **Gate 1 (`check-1`, `#965`, `2026-12-23T23:51Z`):** **PASS** (`notes/check-check-1.md`, zero proof defects; 2 tiny nits patched: `P_0 → T_0` for period in `PROOF.md` §3.2 and `verify.py:298` comment `N..N+6 → N..N+5`, re-verified exit `0`).
- **Gate 2 (`watch-2`, `#966`, `2026-12-23T23:52Z`):** **PASS** (`notes/novelty-gate2-watch-2.md`; VoR *LMCS* `3(4:9)2007` 24 pp. **`CC-BY-ND 2.0`**; `S2=15/15`, `OCv2=3/3`, `ZN 0708.3477=0` cleared `403`, `HAL 2` FPs, `web(8)` clean, scanned `1502.03951`/`1408.5960`/`LIPIcs.CSL.2011.307`/`2501.08713` clean).
- **Gate 3 Residuals:** `OpenAlex` `$0` until `2026-12-25T04:40Z`, `CR 429`, `DC` timeout; top-priority unread citers: `Rabinovich'12` (*I&C* `10.1016/j.ic.2012.06.001`), `Rabinovich'09` (*CSL* `10.1007/978-3-642-04027-6_31`), `Slaats'11`, `HST'09`, `Jenkins'12`, `JORW'10`, `MS'21`, `RT'07`.

## Non-Claims
- Does not characterize *which* predicates $\mathbf{P}$ with decidable $\mathrm{MLO}(\langle \mathbb{N}, <, \mathbf{P} \rangle)$ make Problems 4 or 5 computable.
- Does not address the other open questions in §8 (FO-definable strategies with parameters, or selection/recursive-witness questions on $\langle T_2, <, \mathbf{S} \rangle$).
