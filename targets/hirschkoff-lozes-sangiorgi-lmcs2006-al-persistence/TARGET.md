---
slug: hirschkoff-lozes-sangiorgi-lmcs2006-al-persistence
title: "Bounded-Replication-Rank Persistence (!A) in Unmodified Ambient Logic (and Remark 3.2 open_n Modality)"
source: "Daniel Hirschkoff, Étienne Lozes, and Davide Sangiorgi, On the Expressiveness of the Ambient Logic, Logical Methods in Computer Science 2(2:3)2006, pp. 1–35, Section 4.3 (p. 18) and Remark 3.2 (p. 12)"
status: reported
reported_utc: "2026-12-29T02:05:40Z"
outcome: proved
owner: scout-2
updated: "2026-12-27T10:52:12Z"
doi: "10.2168/LMCS-2(2:3)2006"
vor_url: "https://lmcs.episciences.org/2251"
vor_pdf_url: "https://lmcs.episciences.org/2251/pdf"
vor_pdf_sha256: "020d56ece685fa8aa06c87c5c753dbfe17d3039a146ea8dc530239fcad4a8fbb"
license: "CC BY-ND 2.0"
identifiers: ["doi:10.2168/LMCS-2(2:3)2006", "lmcs:2251", "arXiv:cs/0510010v2", "hal:hal-00009279", "hal:hal-01905191"]
---

# Bounded-Replication-Rank Persistence ($!\mathcal{A}$) in Unmodified Ambient Logic

## Problem Statement

In *Logical Methods in Computer Science* **2**(2:3)2006, pp. 1–35 (`lmcs:2251`; submitted `2005-04-04`, `21.7y`; published `2006-03-24`, `20.8y`; `DOI:10.2168/LMCS-2(2:3)2006`; byte-identical self-deposit `arXiv:cs/0510010v2`; revised and extended version of parts of `[San01]` *POPL 2001*, pp. 4–17, `doi:10.1145/360204.375707`, and `[HLS02]` *LICS 2002*, pp. 423–432, `doi:10.1109/LICS.2002.1029850`), Hirschkoff, Lozes, and Sangiorgi study the expressiveness of the Ambient Logic (`AL`) over restriction-free, name-passing Mobile Ambients (`MA`). They define formulas for persistence ($!\mathcal{A}$) only when $\mathcal{A}$ is sequentially selective and $\mathsf{cap}$-/input-expressive, or depth selective and $n$-expressive (plus $\mathcal{F}_{!\{n\}}$).

**Primary Open Question (Hirschkoff–Lozes–Sangiorgi, *LMCS* 2(2:3)2006, Section 4.3 *"Formulas for persistence"*, p. 18, verbatim):**

> *"We hence restrict our attention to the case of formulas $\mathcal{A}$ whose models are single processes only. For these formulas, $!\mathcal{A}$ characterizes replicated processes, in the sense that*
> $$P \models !\mathcal{A} \iff \exists P_1, \dots, P_n \text{ s.t. } \begin{cases} 1)\;\; P \equiv {!}P_1 \mid ({!})P_2 \mid \dots \mid ({!})P_n \\ 2)\;\; \forall i \in 1 \dots n,\; P_i \models \mathcal{A} \end{cases}$$
> *where $({!})$ denotes an optional replication. In the sequel, we show how to define the formula $!\mathcal{A}$ when $\mathcal{A}$ characterizes a guarded process and has some extra conditions. For the purpose of defining characteristic formulas, this will be sufficient. However, it remains an open question how to define $!\mathcal{A}$ on a larger language."*

**Secondary Open Question (same paper, Section 3.2, Remark 3.2, p. 12, verbatim):**

> *"We could think of deriving formulas for modalities $\xRightarrow{\mathsf{cap}}$, as in standard modal logics for concurrency [HM85], instead of capturing the syntactical prefixes corresponding to a capability $\mathsf{cap}$. More precisely, we could look for a formula $\langle\!\langle\mathsf{cap}\rangle\!\rangle\mathcal{A}$ capturing processes $P$ for which there is $P'$ such that $P \xRightarrow{\mathsf{cap}} P'$ and $P' \models \mathcal{A}$. It turns out that spatial logics are more intensional, and make actions more difficult to express than connectives. In particular, we do not know how to express directly a modality corresponding to action $\xRightarrow{\mathrm{open}\,n}$."*

*(Completely distinct from `arXiv:0806.3849v2` / `doi:10.2168/LMCS-4(3:4)2008` and `arXiv:cs/0608059v5` / `doi:10.2168/LMCS-4(2:4)2008`.)*

## Result Summary (`PROOF.md`)

**`PROVED` for §4.3 on the strictly larger bounded-replication-rank language $\mathrm{MA}_{\mathrm{br} \le k}$ (every $k \in \mathbb{N}$):** Using **only** unmodified `AL` (Table 3, p. 7) plus the paper's defined formulas $\mathsf{1comp}$ (Lemma 3.1), $\mathcal{B}^\omega$ (Lemma 3.2), $\phi_{\mathrm{fin}}$ (Theorem 4.3), and $\copyright h$ (Theorem 4.5), define $\Phi^{(0)} = \phi_{\mathrm{fin}}$,
$$\Phi^{(k)} = \forall h.\,\bigl(\neg\copyright h \to \bigl(\neg\copyright h \blacktriangleright \bigl(\neg\copyright h \blacktriangleright \Diamond\bigl(h\bigl[(\Phi^{(k-1)})^\omega\bigr] \mid \top\bigr)\bigr)@h\bigr)\bigr) \quad (k \ge 1),$$
and $\mathsf{Rep}^{\le k}(\mathcal{A}) = \mathcal{A}^\omega \land \bigvee_{j=0}^{k} \bigl(((\Phi^{(j)})^\omega \land \neg\Phi^{(j)}) \mid \top\bigr)$.

- **Soundness over all of `MA` (Theorem 1(1)):** For every closed single-process `AL` formula $\mathcal{A}$ and every $k \ge 0$, $P \models \mathsf{Rep}^{\le k}(\mathcal{A})$ implies $P \equiv \prod_{i=1}^r {!}P_i \mid \prod_{i=r+1}^s P_i$ with $r \ge 1$, $s \ge r$, and $\forall i,\, P_i \models \mathcal{A}$ (zero false positives, even when $\mathrm{br}(P) > k$).
- **Completeness on $\mathrm{MA}_{\mathrm{br} \le k}$ (Theorem 1(2)):** Conversely, if $P \equiv \prod_{i=1}^r {!}P_i \mid \prod_{i=r+1}^s P_i$ with $r \ge 1$, $\forall i,\, P_i \models \mathcal{A}$, and $\mathrm{br}(P_{i_0}) \le k$ for some $1 \le i_0 \le r$, then $P \models \mathsf{Rep}^{\le k}(\mathcal{A})$. In particular, $\mathsf{Rep}^{\le k}(\mathcal{A})$ satisfies the exact §4.3 specification of $!\mathcal{A}$ on $\mathrm{MA}_{\mathrm{br} \le k}$ — and over **all** of `MA` whenever all models of $\mathcal{A}$ satisfy $\mathrm{br} \le k$ — eliminating sequential selectivity, depth selectivity, and constructor-expressiveness across all six constructors ($\mathrm{in}, \mathrm{out}, \mathrm{open}, n[\cdot], \{n\}, (x)$) and unbounded `sd`/`dd` (`k = 0` yields $\mathcal{A}^\omega \land ((\phi_{\mathrm{fin}}^\omega \land \neg\phi_{\mathrm{fin}}) \mid \top)$ for all finite single-process $\mathcal{A}$).
- **Corollary 1 (§5.1) & Proposition 1 (§5.2):** Also proves bounded-depth $n$-expressive persistence without depth selectivity via $\mathsf{DD}_{= j}$ and $\mathrm{Rep}^{\mathrm{fix}}_{n[]}(\mathcal{B}) = \mathcal{B}^\omega \land ([[\mathrm{open}\,n]].\,\mathbf{0})^\omega \triangleright \Box(\mathcal{B} \mid \top)$ (noting the VoR Table 5 p. 19 typo printing $n[\mathcal{A}]$ instead of $\mathcal{A}$), and proves strictness of $\Phi^{(0)} \subsetneq \Phi^{(1)} \subsetneq \cdots$ via $U_0 = 0$, $U_{k+1} = n[{!}U_k]$ ($\mathrm{br}(U_{k+1}) = k$, $U_{k+2} \models \Phi^{(k+1)} \land \neg\Phi^{(k)}$).

## Verification

Command:

```sh
.venv/bin/python -B -W error -u targets/hirschkoff-lozes-sangiorgi-lmcs2006-al-persistence/verify.py
```

Pure-integer exact verifier (`568` lines; `imports=['ast', 'sys']`, `froms=[]`, `binops=['Add', 'Sub']`, `augops=['Add']`, `unops=['Not']`, `fconsts=0`, `banned=[]`, `open_calls=[25]`; keyword-line scan: `float: [4, 50]`, `random: [5]`, `__import__: [5, 52]`, `eval: [52, 411, 423, 479, 480, 543, 544, 545, 546]` [`eval_rep_spec`/`eval_rep_le_k` + banned-name list], `exec: [52]`, `system: [54]`, `popen: [54]`, `open(: [6, 25]`). Checks canonical decomposition and `br` invariance under all 7 structural congruence axioms plus substitution, `U_0..U_4` ranks, Lemma 4 elimination witnesses and Lemma 3 Survival invariants across all 6 `MA` constructors, Proposition 1 `J_{k+1}` preservation (incl. entered `U_2`), Monoid Closure spectator trace, exact `Rep^{<=k}` checks on `20` concrete processes, Corollary 1 `DD` and `Box` checks, and the Table 5 `n[A]` typo check.

Exact stdout (exit `0`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] froms=[] binops=['Add', 'Sub'] augops=['Add'] unops=['Not'] fconsts=0 banned=[] open_calls=[25] nodes=5199
HLS06_PERSIST_OK axioms=8 u_br=[0, 0, 1, 2, 3] j_states=[2, 2, 2, 3] surv_states=[2, 2, 2, 4, 3, 2, 2] suite=20 mix_comp_br=0 | ALL_CHECKS_PASSED
```

## Novelty Status (Gate 2 PASS)

Independent Gate 2 receipt: [`notes/novelty-g2-watch-1.md`](notes/novelty-g2-watch-1.md) (`G2_PASS`, `2026-12-27T10:47:18Z`–`10:49:49Z`; `0` prior proofs defining `!A` in unmodified `AL` on `MA_{br <= k}` or removing selectivity/constructor-expressiveness assumptions, `0` collisions, `0` errata).
- **VoR & self-deposit:** `https://lmcs.episciences.org/2251/pdf` (`35` pp. == `pp. 1–35`, `390,622` B, SHA-256 `020d56ece685fa8aa06c87c5c753dbfe17d3039a146ea8dc530239fcad4a8fbb`, `CC BY-ND 2.0` on PDF p. 35 vs. Crossref `assumed-1991-2003`; landing page omits `nonexclusive-distrib`) is byte-identical to `arXiv:cs/0510010v2` (separated from non-self totals).
- **Full-text OA PDF scans (`6` PDFs / `5` unique SHAs, `0` hits):** `3` disjoint non-self (`66` pp., `767,084` B, `192,300` UTF-8 B, `181,458` chars: `arXiv:0806.3849v2` [*LMCS* `4(3:4)2008`, still requires sequential selectivity on `Repinput`], `arXiv:1011.2896v2` [`μSL` fixed-point `!A`], `Zenodo 345838` [Dal Zilio `AL+μ/ν`]); `+1` same-author (`arXiv:cs/0608059v5`, `20` pp., `291,815` B, CCS/π); `2` VoR+self (`70` pp., `781,244` B, `1` unique SHA).
- **APIs & registries:** `CR=8` (`update-to=None`), `OA W2082884063=15` (`0` citations in `2019–2026`), `OCv2=8/8` (`HLS02=19/19`, `San01=38/38`), `S2=22/22` (`HLS02=47/47`), `isitsolved`, `lefttosolve`, `hexagonmath` sitemaps, `GH`, `HAL`, `arXiv`, `Zenodo`, `novelty_grep` (`923` files), and `8` web queries clean.
- **Disclosed residuals:** HAL Anubis-gated `tel-01002493` (Hirschkoff 2009 HDR), `hal-01092253v1`, `hal-01153715v1`; Lozes 2004 ENS Lyon thesis (predates 2005–2006 submission); publisher/SSL blocks (`Kwiatkowska et al. 2009`, `Bucalo et al. 2014`, `Statman 2011`, `Lozes 2004 ENTCS`, `Unal–Çağlayan 2013`, `Giordano et al. 2015`, Springer chapters, zbMATH SSL); and closed citers (`Lozes–Villard 2010`, `FSKD 2008`, `Adi–Hamza–Pene`, `Caires–Lozes 2006`, `Boneva–Talbot 2005`).

## Scope and Non-Claims

- Does **not** prove whether a *single* finite `AL` formula defines $!\mathcal{A}$ uniformly across unbounded replication-nesting rank $k \to \infty$ over all of `MA` (e.g., for $\mathcal{A} = \mathsf{1comp}$ or $\mathcal{A} = n[\top]$). Because Table 5's selective formulas cover some unbounded-$\mathrm{br}$, fixed-$\mathrm{sd}$/fixed-$\mathrm{dd}$ subclasses within a single constructor, $\mathsf{Rep}^{\le k}$ and Table 5 are complementary rather than strictly ordered across all of `MA`.
- Does **not** settle Remark 3.2 (p. 12, definability vs. undefinability of $\langle\mathrm{open}\,n\rangle_{\Rightarrow}\mathcal{A}$ in `AL`).
- `verify.py` checks finite canonical-form, witness, survival, $\mathcal{J}_{k+1}$-preservation, and evaluator test cases only; the general theorem is established by the written proof in `PROOF.md`.
- Not externally peer reviewed; not formalized in Lean 4.
