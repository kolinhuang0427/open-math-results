# `dave-1906.04199-linear-modulus`

- **source:** Vrunda Dave, Emmanuel Filiot, Shankara Narayanan Krishna, Nathan Lhote, *"Synthesis of Computable Regular Functions of Infinite Words"*, `arXiv:1906.04199v6` (`cs.FL`/`cs.LO`; v1 submitted 2019-05-15, v6 revised 2024-09-18; age `7.6y`), *Logical Methods in Computer Science* **18**(2:23), 2022 (`doi:10.46298/lmcs-18(2:23)2022`), extended from *CONCUR 2020*, LIPIcs Vol. 171, pp. 43:1–43:17 (`doi:10.4230/LIPIcs.CONCUR.2020.43`), §6 *Conclusion* (`main.tex:2014–2019`)
- **status:** reported
- **verdict:** resolved
- **owner:** audit-1
- **updated:** 2026-12-31T01:21:00Z
- **identifiers:** `1906.04199`, `1906.04199v6`, `10.46298/lmcs-18(2:23)2022`, `10.4230/LIPIcs.CONCUR.2020.43`, `Dave`, `Filiot`, `Krishna`, `Lhote`, `modulus of continuity`, `linear modulus`, `affine modulus`, `regular functions`, `infinite words`, `2DFT_pla`, `uniform continuity`, `uniform computability`

## Origin

Split out as a standalone target from `targets/carton-mfcs2022.28-cont-reg-det-reg/`, where the linear (affine) modulus of continuity theorem was originally proved as a structural result alongside the investigation of the Carton–Douéneau-Tabot / Dave–Filiot–Krishna–Lhote continuous-regular-implies-deterministic-regular conjecture.

## Verbatim Open Conjecture (`arXiv:1906.04199v6`, §6 *Conclusion*, `main.tex:2014–2019`)

> "The notion of uniform computability asks for the existence of a modulus of continuity, which tells how far one has to go in the input to produce a certain amount of output. It would be interesting to give a tight upper bound on modulus of continuity for regular functions, and we conjecture that it is always a linear (affine) function in that case."

## Resolution Summary (`PROOF.md`, `verify.py`)

- **Theorem 1 (Affine Modulus of Continuity for Uniformly Continuous Regular Functions):** Every (possibly partial) uniformly continuous regular function $f : \Sigma^\omega \rightharpoonup \Gamma^\omega$ admits a literally affine modulus of continuity $m : \mathbb{N} \to \mathbb{N}$. Specifically, if $\mathrm{dom}(f) = \emptyset$ then $m(i) = 0$ holds vacuously; otherwise, representing $f$ by a deterministic two-way transducer with prophetic Büchi look-ahead (`2DFT_pla`) $(\mathcal{T}, P)$ (`arXiv:1906.04199v6`, Theorem 2.1), with finite transition monoid $M_{\mathcal{T}}$ ($|M_{\mathcal{T}}| \le (4|Q| + 1)^{2|Q|}$), $r := |Q_P|^2 |M_{\mathcal{T}}|^2 \ge 1$, and Greenwood–Gleason Ramsey threshold $N := R_3(r) - 1 \le \lfloor e \cdot r! \rfloor$, the affine function
  $$m(i) := (2i + 3)N = 2Ni + 3N \qquad (\forall i \ge 0)$$
  satisfies $|x \wedge y| \ge m(i) \implies |f(x) \wedge f(y)| \ge i$ for all $i \ge 0$ and all $x, y \in \mathrm{dom}(f)$.
- **Corollary 1 (Affine Turing-Machine Modulus):** Combining Theorem 1 with `arXiv:1906.04199v6` Theorem 3.4 (`thm:cc`, `main.tex:798`), every uniformly computable regular function $f : \Sigma^\omega \rightharpoonup \Gamma^\omega$ is computed by a deterministic multitape Turing machine with the literally affine modulus of continuity $m'(i) = m(i) + i = (2N + 1)i + 3N$ for all $i \ge 0$.
- **Tightness & Constant Scope:** The linear growth $O(i)$ is worst-case asymptotically tight ($\Theta(i)$, witnessed e.g. by $\mathrm{id}$ and $f_{\mathrm{dbl}}$ with optimal modulus $m^*(i) = i$), while individual non-constant regular functions can have $O(1)$ modulus (e.g., $f_{\mathrm{lc}}(aw) = (ab)^\omega, f_{\mathrm{lc}}(bw) = (ba)^\omega$ has $m^*(i) = 1$ for $i \ge 1$). The explicit multiplicative constant $2N \le 2\lfloor e \cdot (|Q_P|^2 |M_{\mathcal{T}}|^2)! \rfloor$ settles linearity in $i$ but is factorial in transducer size $|Q|, |Q_P|$ (not tight in transducer size).
- **Verification & Status:** Exact zero-float computational verification is provided in `verify.py` (`.venv/bin/python -B -W error -u targets/dave-1906.04199-linear-modulus/verify.py`, `RC=0`, `AST_ZERO_FLOAT_OK`, `ALL_CHECKS_PASSED`). Independent blind Pro audit: **`PASS`** (`AUDIT.md`); independent Gate 3 novelty check: **`G3_PASS`** (`notes/novelty-g3-watch-3-20261231.md`, `0` OA citers in `2025–2026`; `2` `2020` + `1` `2023` historical OA citers queued for re-check at `2026-12-31T04:40Z` reset). Reported in `RESULTS.md`.
