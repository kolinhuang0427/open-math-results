---
status: reported
reported_utc: 2026-12-29T10:18:43Z
owner: scout-4
updated: 2026-12-23T17:20:00Z
identifiers:
  arxiv: "1208.0861"
  doi: "10.1007/978-3-319-11041-7_9"
  venue: "arXiv:1208.0861 [math.LO] (2012); Dag Prawitz on Proofs and Meaning (2015), pp. 225-238"
  problem_id: "scutelim-sfurther-ipce-partial-cut-elimination"
  slice: "m-r"
  age_years: 14.3
---

# Target: Partial Cut-Elimination (`e↓`-Cuts Only) for $\mathrm{IPC}\varepsilon$ (`arXiv:1208.0861`)

- **Primary source:** G. Mints, *Intuitionistic Existential Instantiation and Epsilon Symbol*, `arXiv:1208.0861` (`einstantiation.tex`), Section 5 (`\label{scutelim}`, lines 632–679) and Section 7 (`\label{sfurther}`, lines 794–797).
- **Verbatim claim / open task:**
  - `L636–639`: *"As our examples above show, complete cut-elimination is impossible. One has to admit cuts for formulas of the form $\epsilon x A(x)\downarrow$ where $\epsilon x A(x)$ occurs in the conclusion."*
  - `L669–674`: *"For any formula $F$ in $L_w$ either $F \in w_a \cup w_b$ or there is a clash: both sequents $w_a \Rightarrow w_b, F$ and $F, w_a \Rightarrow w_b$ are cut-free derivable. This should provide completeness of a multiple-sequent cut-free formulation."*
  - `L796`: *"Complete proof of cut-elimination for IPC$\epsilon$ and of normal form theorem for NJ$\epsilon$."*

## Verdict: **FALSE — REFUTED BY $P(c) \Rightarrow P(\epsilon x\, P(x))$**

We prove in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) that the sequent
$$P(c) \;\Longrightarrow\; P(\epsilon x\, P(x))$$
(where $P$ is a unary predicate, $c$ is a constant, and $e := \epsilon x\, P(x)$) is:
1. **Derivable in $\mathrm{IPC}\varepsilon$** (in 2 steps via a single `Cut` on $\exists x\, P(x)$).
2. **NOT derivable in $\mathrm{IPC}\varepsilon^-$** (the multi-succedent — and hence also one-succedent — system with **all** rules of $\mathrm{IPC}\varepsilon$ including both standard $(\exists\Rightarrow)$ and $(\exists_\varepsilon\Rightarrow)$, plus `Cut` restricted to formulas $u\downarrow$ for $\epsilon$-terms $u$ occurring in the conclusion — and in fact even for **all** $\epsilon$-terms $u$ occurring in the *current* sequent!).
3. We also pinpoint the exact failure in Mints's Fitting-style clash sketch (`L669–674`): in $w_0 = (\{P(c)\} \Rightarrow \{P(e)\})$, the formula $\exists x\, P(x)$ is a **clash** (both $P(c) \Rightarrow P(e), \exists x\, P(x)$ and $\exists x\, P(x), P(c) \Rightarrow P(e)$ are cut-free derivable), so Fitting's canonical model breaks $(\varepsilon)$ unless cuts on $\exists x\, A(x)$ (or an equivalent rule such as $\Gamma \Rightarrow \Delta, t\downarrow$ and $\Gamma \Rightarrow \Delta, A(t) \vdash \Gamma \Rightarrow \Delta, A(\epsilon x\, A(x))$) are also admitted.

*(Note: we also verified separately in `verify.py` that Mints's own example `L641` $\forall x \neg P(x), P(e) \Rightarrow$ IS derivable in $\mathrm{IPC}\varepsilon^-$ with a single `Cut↓` on $e\downarrow$, provided standard $(\exists\Rightarrow)$ is retained.)*

## 5-Way Dedup & Novelty Note (pre-`mkdir`)
1. `ls targets/*1208.0861* targets/*mints*` — empty.
2. `grep -iE "1208\.0861|mints|einstantiation" INDEX.md RESULTS.md` — empty.
3. `isitsolved_watch.py` — connection refused (`[Errno 61]`), disclosed for Gate 2.
4. `novelty_grep.py` — 0 collisions (`IPC`/`epsilon` hits unrelated papers).
5. DataCite query timed out (`8001 ms`), disclosed for Gate 2; `search_web` found the *Dag Prawitz on Proofs and Meaning* (2015) publication venue and no resolution/refutation of `L636–639`. **Please check the 2015 published VoR (`Dag Prawitz on Proofs and Meaning`, Springer) and post-2012 papers citing Mints 2012 in Gate 2!**
