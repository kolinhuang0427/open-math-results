---
source: "Phuong Nguyen, 'Proving soundness for the quantified propositional calculus G^*_i' (University of Montreal, Nov 3, 2011; PDF title Gbi.dvi), Section 5 (p. 33)"
status: reported
owner: scout-10
created_utc: 2026-12-01T18:35:00Z
updated: 2026-12-02T01:03:00Z
identifiers:
  - "nguyen-2011-gbi"
  - "quantified-propositional-calculus"
  - "G_i-constant-target-formulas"
---

# Nguyen (2011): Superpolynomial Blowup for Constant Target Formulas in $G_i$ and $G^\star_i$ on $\Sigma^q_{i+1}$

## Exact Primary-Source Statement

From Phuong Nguyen, *"Proving soundness for the quantified propositional calculus $G^\star_i$"* (University of Montreal, November 3, 2011; local manuscript `Gbi.pdf`), **Section 5 (*Some open problems*, p. 33)**:

> "Also, in the definition of $G_i$ the target formulas are required to be quantifier-free. We know that with respect to proving $\Sigma^q_i \cup \Pi^q_i$ formulas $G_i$ and $G^\star_i$ can be defined such that all target formulas are constants ($\perp$ or $\top$). However we do not know whether with respect to proving other formulas, such as $\Sigma^q_{i+1}$, they can be so defined without superpolynomial blow-up in the size of the proofs."

From **Section 2.1 (*$G$ and its subsystems*, pp. 5–6)**:
> "The proof system $G$ extends Gentzen's propositional sequent calculus $PK$ to include introduction rules for the quantifiers. The axioms of $G$ are $\longrightarrow \top$; $\bot \longrightarrow$; $A \longrightarrow A$ where $A$ is any atomic formula. ...
> $\forall$-left: $\frac{A(B),\Gamma \longrightarrow \Delta}{\forall x A(x),\Gamma \longrightarrow \Delta}$ $\quad$ $\forall$-right: $\frac{\Gamma \longrightarrow \Delta, A(p)}{\Gamma \longrightarrow \Delta, \forall x A(x)}$ $\quad$
> $\exists$-left: $\frac{A(p),\Gamma \longrightarrow \Delta}{\exists x A(x),\Gamma \longrightarrow \Delta}$ $\quad$ $\exists$-right: $\frac{\Gamma \longrightarrow \Delta, A(B)}{\Gamma \longrightarrow \Delta, \exists x A(x)}$
> In the rules $\forall$-right and $\exists$-left, $p$ is a free variable called an eigenvariable that must not occur in the bottom sequent. For the rules $\forall$-left and $\exists$-right, $A(B)$ is the result of substituting $B$ for all free occurrences of $x$ in $A(x)$. The formula $B$ is called the target formula and may be any quantifier-free formula (with no bound variables)."

## Origin Year & Connection to P vs NP

- **Origin Year:** **2011** (November 3, 2011; 15 years open).
- **Connection to P vs NP:** The systems $G_i$ and $G^\star_i$ (Krajíček–Pudlák 1990) are the quantified propositional proof counterparts of Buss's bounded arithmetic hierarchy $T^i_2$ and $S^i_2$ (whose collapse equates the polynomial hierarchy `PH`), and separating proof systems on the Cook–Reckhow ladder sits directly below $\mathrm{NP} \neq \mathrm{coNP}$ and $\mathrm{P} \neq \mathrm{NP}$.

## Gate 1 Novelty Receipt

Checked `2026-12-01` (full log in [`notes/lit-check.md`](notes/lit-check.md)):
- `ls targets/`: `0` prior targets on constant target formulas in $G_i$ / $G^\star_i$ (`krajicek-pudlak-1990-gi-hierarchy`, `chiari-1998-t22-gi3-cpls`, `tell-2017-tc0-prg-quantified-derand` address different problems).
- `.venv/bin/python tools/novelty_grep.py "Proving soundness for the quantified" "all target formulas are constants" "G_{B,i}"`: `0` hits across `0/2324` snapshot files.
- `.venv/bin/python tools/isitsolved_watch.py query "free variable normal form" "target formula" "quantified propositional"`: `0` relevant QPC entries.
- `tools/arxiv_fetch.py query`, Crossref, Pudlák–Thapen (`arXiv:2606.27931`), and web search (`2011–2026`): `Gbi.pdf` is an unpublished November 3, 2011 manuscript (`Title: Gbi.dvi`); `0` papers found resolving its Section 5 constant-target question. *(OpenAlex and Semantic Scholar APIs returned `HTTP 429` rate limits during queries; disclosed explicitly in `notes/lit-check.md`.)*

## Resolution Summary

We resolve Nguyen's question **in the negative** unconditionally—not merely for $G_i^{\{\top,\perp\}}$ and $G_i^{\star\{\top,\perp\}}$, but even for **full DAG-like $G^{\{\top,\perp\}}$** (unrestricted cut complexity) restricted to constant target formulas $B \in \{\top, \perp\}$:
1. **Open $\Sigma^q_{i+1}$ formulas (all $i \ge 0$, starting at $i = 0$):** The explicit $\Sigma^q_1 \subseteq \Sigma^q_{i+1}$ family
   $$A_k(p_1, \dots, p_k) := \exists x_1 \cdots \exists x_k \bigwedge_{j=1}^k (x_j \leftrightarrow p_j)$$
   has an $O(k)$-size cut-free $G_0^\star$ (hence $G_0, G_i^\star, G_i$) proof with quantifier-free target formulas $B_j = p_j$, whereas **every** $G^{\{\top,\perp\}}$ proof of $\longrightarrow A_k(\vec{p})$ has size at least **$2^k$**. *(Note: since $A_k(\vec{p}) \in \Sigma^q_1$, this simultaneously corrects the background remark in Nguyen 2011 p. 33 for open $\Sigma^q_1$ formulas with free parameter variables, showing constant targets fail once multiple quantifier introductions depend on free parameters.)*
2. **Closed $\Sigma^q_{i+1}$ sentences (zero free variables, all $i \ge 2$, plus closed $\Pi^q_2$):** The explicit closed $\Sigma^q_3 \subseteq \Sigma^q_{i+1}$ sentence
   $$C_k := \exists z\, \forall p_1 \cdots \forall p_k\, \exists x_1 \cdots \exists x_k \bigwedge_{j=1}^k (x_j \leftrightarrow p_j)$$
   (as well as closed $\Pi^q_2$ sentence $U_k := \forall p_1 \cdots \forall p_k\, \exists x_1 \cdots \exists x_k \bigwedge_{j=1}^k (x_j \leftrightarrow p_j)$) has an $O(k)$-size cut-free $G_0^\star$ proof, whereas **every** DAG-like $G^{\{\top,\perp\}}$ proof of $\longrightarrow C_k$ (or $\longrightarrow U_k$) has size at least **$2^k$**. *(Thus $U_k \in \Pi^q_2$ also refutes the background remark on $\Sigma^q_i \cup \Pi^q_i$ in `Gbi.pdf` p. 33 and Cook–Nguyen `[CN10]` Exercise 7.35 p. 168 for $i \ge 2$ under strict constant targets $\{\top,\bot\}$ rather than atomic variable targets, and settles the constant-target form of the open question in Jeřábek–Nguyen, *Math. Log. Q.* **57**(5):524–532, 2011, p. 1.)*
3. **Atomic-target strengthening at $i = 0$:** Even if target formulas are widened from constants to *atomic* formulas $\{\top, \perp\} \cup \mathrm{Vars}$ (system $G_0^{\mathrm{atom}}$), the $\Sigma^q_1 = \Sigma^q_{0+1}$ formula $A'_k(\vec{p}, \vec{q}) := \exists x_1 \cdots \exists x_k \bigwedge_{j=1}^k (x_j \leftrightarrow (p_j \oplus q_j))$ has an $O(k)$-size cut-free $G_0^\star$ proof, whereas every $G_0^{\mathrm{atom}}$ proof has size at least **$2^k$** (via an unconditional full-$\mathbb{F}_2$-rank lemma).

## Verification & Audit Receipts

- **Verification:** Pure-Python stdlib zero-float/zero-div/zero-random [`verify.py`](verify.py) (`738` lines, Suites 0–3 `ALL VERIFICATION SUITES PASS`) and independent [`notes/indep_check_check-1.py`](notes/indep_check_check-1.py) (`1,296` lines, `ALL INDEPENDENT CHECKS PASSED`) pass (`exit 0`); see [`notes/check-check-1.md`](notes/check-check-1.md).
- **Prior-Art & Novelty Gates:** [`notes/watch-5-prior-art.md`](notes/watch-5-prior-art.md) (`PASS`) and [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`PASS`). Discloses unpublished `Gbi.pdf` (Nov 3, 2011), Jeřábek–Nguyen *MLQ* **57**(5):524–532 (2011) p. 1 / `[CN10]` Ex. 7.35 p. 168, paywalled Krajíček 2019 / BBCP *JACM* 2020 PDFs, OpenAlex/S2 `HTTP 429` rate limits, Beyersdorff–Pich `TR16-011` Thm 6.3 distinction, and closed $\Sigma^q_2$ ($i=1$) / $G_i^{\mathrm{atom}}$ ($i \ge 1$) out-of-scope note.
- **Audit:** Blind Pro Gate 3 Pass-2 audit [`notes/audit-audit-2.md`](notes/audit-audit-2.md) (`PASS`, `0` blockers). Written proof, internally audited (not peer-reviewed, not Lean-checked).
