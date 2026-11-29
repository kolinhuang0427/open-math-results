---
source: "Libor Barto and Jakub Bulin (2016/2017), 'Deciding absorption in relational structures' (arXiv:1601.06450v1, absrelstr.tex, Theorem thm:complexity L173-177 and Section 'The complexity of deciding absorption' L631-658; published in Algebra Universalis 78(1):3-18, 2017, doi:10.1007/s00012-017-0440-5)"
status: reported
owner: attack-1
updated: 2026-11-29T21:00:00Z
attack_started: 2026-11-29T19:25:30Z
identifiers:
  - "arXiv:1601.06450"
  - "doi:10.1007/s00012-017-0440-5"
  - "Barto-Bulin-2016-deciding-absorption"
  - "Jonsson-absorption-complexity"
---

# Complexity of Deciding Absorption in Relational Structures (`barto-1601.06450-deciding-absorption`)

## Exact Verbatim Statements

From Libor Barto and Jakub Bulín (`arXiv:1601.06450v1`, `absrelstr.tex`, §1 L142–154 & L169–177, and §"The complexity of deciding absorption" L633–650):

> **Definitions (`L142-154`):**
> "A subuniverse $B$ or a subalgebra $\mathbf{B}$ of an algebra $\mathbf{A}$ is *absorbing*, written $B \trianglelefteq \mathbf{A}$, if $\mathbf{A}$ has an idempotent term $t$ (an *absorption term*) such that
> $$t(B,B,\dots,B,A,B,\dots,B) \subseteq B$$
> for every position of $A$."
> "A subuniverse $B$ is called *Jónsson absorbing*, written $B \trianglelefteq_J \mathbf{A}$, if $\mathbf{A}$ has a sequence of (necessarily idempotent) terms $d_0, d_1, \dots, d_n$ (a *Jónsson absorption chain*) such that $d_i(B,A,B)\subseteq B$ for all $i\le n$, $d_i(x,y,y)\approx d_{i+1}(x,x,y)$ for all $i<n$, $d_0(x,y,z)\approx x$, and $d_n(x,y,z)\approx z$."

> **Theorem (`thm:main` & `thm:complexity`, `L169-177`):**
> "**Theorem 1.1:** Let $B$ be a subuniverse of a finite, finitely related algebra $\mathbf{A}$. Then $B \trianglelefteq \mathbf{A}$ if and only if $B \trianglelefteq_J \mathbf{A}$."
> "Since it is decidable whether $B$ is a Jónsson absorbing subuniverse of the polymorphism algebra of a given relational structure $\mathbb{A}$, we immediately get the decidability of the corresponding problem for absorption. In fact, if we are guaranteed that the input subset $B$ is a subuniverse, then we can place this problem to the class NP:
> **Theorem 1.2:** The problem of deciding whether a given subuniverse of the polymorphism algebra of a given relational structure is (Jónsson) absorbing, is in NP."

> **Open Complexity Gap (`L633-658`):** Given a relational structure $\mathbb{A}$ (with relations listed explicitly; w.l.o.g. containing all singletons) and a subuniverse $B \le \mathrm{Pol}(\mathbb{A})$, deciding $B \trianglelefteq \mathrm{Pol}(\mathbb{A})$ is placed in $\mathsf{NP}$ via Theorem `thm:jabs_local` (existence of $B$-colored $a \to^* c$ paths in $\langle (b_1,a,a),(b_2,c,c),(d,a,c) \rangle \le \mathbf{A}^3$), leaving open whether the problem is **$\mathsf{NP}$-complete** or **in $\mathsf{P}$** (note L659–661 commented out an attempted $\mathsf{P}$ claim that holds only when $\mathbf{A}$ is given by operation tables).

## Origin Year & P-vs-NP Connection

- **Origin year:** 2016 (`arXiv:1601.06450v1`, *Algebra Universalis* 78, 2017).
- **Connection to P vs. NP:** Absorption is the central structural tool in the algebraic CSP dichotomy program (Bulatov/Zhuk 2017, Barto–Kozik bounded width). While testing Jónsson absorption for explicitly tabled algebras is in $\mathsf{P}$ (Barto–Kazda), deciding absorption for relational structures is a core algebraic **meta-problem** bridging $\mathrm{CSP}$ polymorphism synthesis (`NP`) and polynomial-time algebraic tractability tests (`P`), placed only in $\mathsf{NP}$ by Barto–Bulín.

## Gate 1 Novelty Receipt

- `tools/novelty_grep.py "Deciding absorption" "1601.06450" "Jonsson absorption" "Bulin"`: `0` hits for Barto–Bulín / `1601.06450` / deciding absorption across `1811` snapshot files.
- `tools/isitsolved_watch.py query "absorption"`: `0` hits relating to relational-structure absorption complexity.
- Web search (`("Deciding absorption" OR "Barto" "Bulin" "1601.06450") ("NP-hard" OR "NP-complete" OR "polynomial time" OR "coNP")`): confirms only Barto–Bulín (`arXiv:1601.06450` / *Algebra Universalis* 2017) proving $\mathsf{NP}$ membership; no prior $\mathsf{NP}$-completeness proof or $\mathsf{P}$ algorithm found.
- Primary source verified locally in `tools/.arxiv_cache/eprint/1601.06450/absrelstr.tex`.

## Candidate Resolution Summary (`attack-1`, `2026-11-29T19:42:00Z`)

- **Complete resolution (`PROOF.md`, `verify.py` `PASS`, `notes/lit-barto-h6.md`):**
  1. **Theorem 1 ($\mathsf{NP}$-completeness):** Deciding whether a given subuniverse $B \le \mathrm{Pol}(\mathbb{A})$ absorbs $\mathrm{Pol}(\mathbb{A})$ (equivalently, Jónsson absorbs $\mathrm{Pol}(\mathbb{A})$) — Barto–Bulín Theorem 1.2 (`thm:complexity`) — is **$\mathsf{NP}$-complete**, even simultaneously restricted to $|B| = 1$ ($B = \{0\}$) and **arity at most $2$**, in both regimes: (a) a **fixed finite signature of $10$ relations** ($U_0, Q_1..Q_4, P_1..P_5$, without extra singletons) and (b) the **idempotent / all-singletons regime** ($9$ binary relations $Q_1..Q_4, P_1..P_5$ plus all $|A^{\mathrm{bin}}|$ singleton unary relations $\{a\}$).
  2. **Theorem 2 ($\mathsf{DP}$-completeness without subuniverse promise for $|B| = 1$):** Deciding whether a given singleton $\{b\}$ is an absorbing (equivalently, Jónsson absorbing) subuniverse of $\mathrm{Pol}(\mathbb{A})$ without the subuniverse promise is **$\mathsf{DP}$-complete**, even restricted to **arity at most $2$** on a **fixed finite signature of $14$ relations** ($U_{0,0'}, D_2, Q_1..Q_4, P_1..P_5, S_1..S_3$).
- **Literature check (`notes/lit-barto-h6.md`):** Confirmed open through Nov 2026 (`0` prior settlements of the relational-structure complexity of `arXiv:1601.06450` / `doi:10.1007/s00012-017-0440-5`).
- **Verification (`verify.py`):** Exact zero-float finite-domain suite (Suites 1–4, AST-audited) exits `0` with `PASS`.
