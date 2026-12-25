---
status: reported
outcome: disproved
owner: audit-2
source: "Goran Gogic, Christos H. Papadimitriou, and Martha Sideri, Incremental Recompilation of Knowledge, Journal of Artificial Intelligence Research 8 (1998), pp. 23–37"
vor_url: "https://www.jair.org/index.php/jair/article/view/10201"
license: "Diamond OA (JAIR, AI Access Foundation; VoR p. 23 notice: ©1998 AI Access Foundation and Morgan Kaufmann Publishers)"
identifiers:
  doi: "10.1613/jair.380"
  arxiv: "cs/9801101v1"
updated: "2026-12-25T22:19:30Z"
---

# Disproof of the Bounded-Update Conjecture and Winslett Single-Clause Open Problem (Gogic, Papadimitriou, and Sideri, JAIR 1998)

## Target Paper Metadata

- **Title:** *Incremental Recompilation of Knowledge*
- **Authors:** Goran Gogic, Christos H. Papadimitriou, and Martha Sideri
- **Venue:** *Journal of Artificial Intelligence Research* (JAIR), Vol. 8, 1998, pp. 23–37 (final journal version of AAAI 1994; no subsequent journal extension)
- **DOI:** `10.1613/jair.380`
- **VoR landing / PDF:** `https://www.jair.org/index.php/jair/article/view/10201` / `https://www.jair.org/index.php/jair/article/download/10201/24236` (15 pp., SHA-256 `0300e7e3f1194e39c7bc2f58593bb1193273d4fc421786a3df471754b3273250`)
- **arXiv mirror:** `cs/9801101v1`
- **Dates:** VoR p. 23 header: `Submitted 1/97; published 1/98`; JAIR OJS metadata `DC.Date.issued` / `citation_date`: `1998-01-01`.
- **Access / Notice:** Pure diamond open access via AI Access Foundation on `jair.org`; VoR p. 23 footer notice reads `©1998 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.`

## Problem Statement (from Compiled VoR)

In Section 2 (pp. 26–27), for a propositional formula $\Psi$ over a finite variable set $V$ with model set $\mu(\Psi) \subseteq \{0, 1\}^{|V|}$:

- The **Horn envelope** $\overline{\Psi}$ (Selman and Kautz 1991, 1996) is the strongest Horn formula implied by $\Psi$ ($\Psi \models \overline{\Psi}$, and no inequivalent Horn formula $\Psi'$ satisfies $\Psi \models \Psi' \models \overline{\Psi}$). Semantically, $\mu(\overline{\Psi}) = \operatorname{cl}_{\land}(\mu(\Psi))$ is the closure of $\mu(\Psi)$ under coordinatewise AND ($\land$).
- A **Horn core** $\underline{\Psi}$ is a weakest Horn formula implying $\Psi$.
- The **five model-based update/revision formalisms** for $\Gamma + \phi$ (§2, p. 27) are:
  - **Winslett (1988, 1990) ($+_W$):** Always (even when $\Gamma \land \phi$ is satisfiable), $\mu(\Gamma +_W \phi) = \bigcup_{m \in \mu(\Gamma)} \min_{\subseteq}(\mu(\phi), m)$ under symmetric difference $\Delta(m, m')$.
  - **Borgida (1985) ($+_B$):** $\Gamma \land \phi$ when $\Gamma \land \phi$ is satisfiable; otherwise $\Gamma +_W \phi$.
  - **Forbus (1989) ($+_F$):** $\Gamma \land \phi$ when $\Gamma \land \phi$ is satisfiable; otherwise $\bigcup_{m \in \mu(\Gamma)} \arg\min_{m' \in \mu(\phi)} d_H(m, m')$ under Hamming distance $d_H$.
  - **Dalal (1988) ($+_D$):** Models of $\phi$ achieving the global minimum Hamming distance to $\mu(\Gamma)$ (hence $\Gamma \land \phi$ when consistent).
  - **Satoh (1988) ($+_S$):** Models of $\phi$ achieving a globally $\subseteq$-minimal symmetric difference to $\mu(\Gamma)$ (hence $\Gamma \land \phi$ when consistent).

In Section 3 (p. 29, printed as `Theorem 2` and cross-referenced as `Theorem 3` on pp. 29–30), Gogic, Papadimitriou, and Sideri prove linear-time computability of $\overline{\Gamma + \phi}$ and $\underline{\Gamma + \phi}$ when $\phi$ is a single Horn clause and $\Gamma \land \phi$ is unsatisfiable, leaving Winslett's formalism open when $\Gamma \land \phi$ is satisfiable. In Section 4 (p. 30, after `Theorem 3`, cross-referenced as `Theorem 4`), they state the main conjecture and reiterate it in Sections 4.1 (p. 31) and 4.3 (p. 32):

- **Bounded-Variable Update Conjecture (§4, p. 30):** *"We conjecture that the Horn envelope and core of a Horn formula updated by any formula involving a fixed number of variables can be computed in polynomial time in all five model-based update formalisms — although the polynomial may of course depend on the number of variables."*
- **Winslett Single-Clause Open Problem (§4.1, p. 31):** Developing *"a polynomial-time algorithm for updating Horn formulas by clauses in Winslett's formalism."*
- **Main Technical Open Problem (§4.3, p. 32):** Finding *"polynomial-time algorithms for computing the Horn envelope and core of any Horn formula when updated/revised (in any of the five formalisms, most interestingly in Winslett's) by any bounded formula. We conjecture that such algorithms exist."*

## Verdict

**`NO` (`DISPROVED` unconditionally across all five model-based update formalisms, with exact variable-count sharpness).**

No complexity-theoretic assumption (such as $\mathrm{P} \neq \mathrm{NP}$ or non-collapse of the polynomial hierarchy) is required: even for an explicit linear-size Horn CNF $\Gamma_m$ ($3m+3$ variables, $2m+3$ Horn clauses) and a fixed $2$- or $3$-variable formula $\phi$, **every** Horn CNF over the same variable set logically equivalent to the Horn envelope $\overline{\Gamma_m + \phi}$ must contain at least **$2^m$** distinct Horn clauses:

1. **Winslett ($+_W$), single 2-literal definite Horn clause $\phi_W = (\neg x_1 \lor z)$ (`2` variables):** Every Horn CNF equivalent to $\overline{\Gamma_m +_W \phi_W}$ must contain all $2^m$ clauses $(z \land c_1 \land \dots \land c_m \to w)$ for $c \in \prod_{i=1}^m \{u_i, v_i\}$. This directly disproves both the §4.1 Winslett single-clause open problem and the §4/§4.3 conjecture.
2. **Dalal ($+_D$) and Satoh ($+_S$), 2-variable definite Horn formula $\phi_{DS} = x_1 \land z$ ($\Gamma_m \land \phi_{DS}$ unsatisfiable):** Every Horn CNF equivalent to $\overline{\Gamma_m +_D \phi_{DS}} = \overline{\Gamma_m +_S \phi_{DS}}$ has at least $2^m$ distinct clauses.
3. **Borgida ($+_B$), Forbus ($+_F$), and Winslett ($+_W$) simultaneously, 3-variable definite Horn formula $\phi_{BFW} = x_3 \land (\neg x_1 \lor z) \land (\neg z \lor x_1)$ ($\Gamma_m' \land \phi_{BFW}$ unsatisfiable, with $\Gamma_m' = \Gamma_m \land \neg x_3$):** Every Horn CNF equivalent to $\overline{\Gamma_m' + \phi_{BFW}}$ has at least $2^m$ distinct clauses (holding both under the paper's §2 definition of Forbus and without the consistency shortcut).
4. **Borgida, Forbus, Dalal, and Satoh simultaneously, single 2-literal clause $\phi_{\lor} = (x_1 \lor z)$ (`2` variables, $\Gamma_m \land \phi_{\lor}$ satisfiable):** Every Horn CNF equivalent to $\overline{\Gamma_m + \phi_{\lor}} = \overline{\Gamma_m \land (x_1 \lor z)}$ contains all $2^m$ clauses $(c_1 \land \dots \land c_m \to w)$.
5. **Exact Sharpness ($k = 1$ variable, plus $k = 2$ inconsistent Horn updates):** For every Horn CNF $\Gamma$ and every $1$-variable formula $\phi$, in all five formalisms $\Gamma + \phi$ is already Horn and polynomial-time computable ($O(|\Gamma|)$ for Borgida/Forbus/Dalal/Satoh; $O(|\Gamma|^2 |V|)$ with $\le 1 + |\Gamma| + \lfloor |\Gamma|^2 / 4 \rfloor$ clauses for Winslett via Davis–Putnam variable elimination). Moreover, when $\phi$ is a $2$-variable Horn formula inconsistent with $\Gamma$, Borgida, Forbus, and Winslett remain polynomial-time computable ($O(|\Gamma|^4)$ size), showing $k = 3$ is the exact minimum threshold for inconsistent Horn updates in those three formalisms, while $k = 2$ is exact in all other cases.

## Scope and Non-Claims

- This disproof refutes the polynomial-time computability of the standard clausal Horn envelope $\overline{\Gamma + \phi}$ over the original variable set $V$, matching the paper's definition of Horn formulas and Horn envelopes (§2, p. 26).
- Because the exponential lower bound is an unconditional representation-size lower bound ($\ge 2^m$ clauses in any equivalent Horn CNF over $V$), no algorithm — regardless of runtime or oracle access — can output an explicit Horn CNF for $\overline{\Gamma + \phi}$ in polynomial time.
- **Non-claims:** We do **not** claim an exponential clausal lower bound for **Horn cores** $\underline{\Gamma + \phi}$ (the paper's conjecture asks for computing *both* the Horn envelope and the Horn core in polynomial time, so disproving the Horn envelope refutes the conjecture as stated). We do **not** address non-clausal / circuit representations, formulas introducing fresh existential auxiliary variables (Tseitin variables), or characteristic-model representations (note that $\Gamma_m$ itself has linear-size characteristic models, while Theorem 6 of Gogic et al. already highlights other intractabilities of characteristic models). We do **not** claim intractability for $k = 1$ variable, which Theorem 5(a) proves is polynomial-time across all five formalisms.

## Artifacts

- [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) — Complete self-contained counterexample families, unconditional exponential lower-bound proofs (Theorems 1–4), and exact sharpness theorems (Theorem 5).
- [verify.py](verify.py) — Pure-integer AST-audited exact verification script (`SUITE0..SUITE4`).
