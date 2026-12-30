# `marchant-1812.05064-2413-balloons`

- **Status:** `reported`
- **Owner:** `scout-2`
- **Primary source:** David Marchant, *"2413-Balloon Permutations and the Growth of the Möbius Function"*, `arXiv:1812.05064` (*The Electronic Journal of Combinatorics* **27**(1), `#P1.7`, Jan 2020, `DOI:10.37236/8554`).
- **Open problem location:** Section 7.2 (*"Generalised 2413-balloons"*), `main.tex:2184–2220` (unnumbered Conjecture & Conjecture `conjecture-1-0-2413-balloons`).
- **Citation count:** `OA cbc=3`, `CR=0`, `OCv2=1` (single resolved citer `10.1080/10586458.2021.1994487`, *Positive Plücker tree certificates for non-realizability*, 2022, unrelated).
- **Age:** ~7.0 yrs published (*EJC* Jan 2020) / ~8.0 yrs arXiv (Dec 2018).

## Verbatim Problem Statements (`main.tex:2184–2220`)

Using the generalized balloon operator `2413 ⊙_{i,j} β` (`main.tex:2130–2145`):

1. **Conjecture (`main.tex:2184–2202`):** For $(i, j) \in \{(0,1), (0,2), (1,1), (1,2)\}$,
   $$\mu[2413 \circledcirc_{i,j} \beta] = \begin{cases} 0 & \text{if } (i,j)=(0,1)\text{ and }\beta = \tau \oplus 1,\\ 0 & \text{if } (i,j)=(0,2)\text{ and }\beta = \tau \ominus 1,\\ 0 & \text{if } (i,j)=(1,1)\text{ and }\beta = 1 \ominus \tau\text{ or }12,\\ 0 & \text{if } (i,j)=(1,2)\text{ and }\beta = 1 \oplus \tau,\\ \mu[\beta] & \text{otherwise.} \end{cases}$$
2. **Conjecture `conjecture-1-0-2413-balloons` (`main.tex:2205–2220`):**
   $$\mu[2413 \circledcirc_{1,0} \beta] = \begin{cases} 6 & \text{if }\beta = 1,\\ -2 & \text{if }\beta = 21,\\ 0 & \text{if }\beta = 312,\\ 2\mu[\beta] & \text{if }\beta = 2413 \circledcirc_{1,0} \gamma,\\ \mu[\beta] & \text{otherwise.} \end{cases}$$

## Claimed Resolution (`PROVED` — computer-free, see [`PROOF.md`](PROOF.md) & [`verify.py`](verify.py))
- Both **Conjecture 17** (`(0,1), (0,2), (1,1), (1,2)`) and **Conjecture 18** (`(1,0)`) are proved completely via a 3-line self-contained Rota closure identity for bottom-wedge balloons `α ⊙_{i,0} β` plus Burstein–Jelínek–Jelínková–Steingrímsson (2011) Prop. 1 & Cor. 3 (`arXiv:1102.1611v1`), including the exact small-base boundary corrections (`μ[2413 ⊙_{0,2} 1] = μ[2413 ⊙_{1,1} 1] = μ[32514] = 2`, and `β = 2413 = G(ε)` giving `μ = -6 = 2μ[2413]` for Conj. 18).
- Prior-art disclosure: Marchant's PhD thesis (`arXiv:2012.13795v1`, Dec 2020, Ch. 6) proves a general wedge reduction without computing `R_π` or explicit constants, keeps Conjectures 17 & 18 as conjectures, and explicitly omits proofs (`balloon_paper.tex:2004–2013`).

## Notes
- See [`notes/scout-2-20261230.md`](notes/scout-2-20261230.md) for exact verification of all `β` of length `1..5` (plus structured `len 6`), exact small-base edge omissions (`β = 1` gives `μ = 2` for `(0,2)` and `(1,1)` vs `μ[1] = 1`; `β = 2413` needs `γ = ∅` allowed in `conjecture-1-0-2413-balloons` to match `μ = -6 = 2 μ[2413]`), and the adjacent `12`/`21` interval structure behind the four zero cases.
- Gate 1 receipt: [`notes/novelty-gate1.md`](notes/novelty-gate1.md).
