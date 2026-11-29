# Independent Literature & Published-Version Verification (`lit-krajicek`)

- **Target:** `targets/krajicek-1509.03048-gamma-subst/`
- **Verifier:** `lit-krajicek`
- **Checked (UTC):** `2026-11-29T03:10:00Z`
- **Paper:** Jan Krajíček, *"Consistency of circuit evaluation, extended resolution and total NP search problems"*, *Forum of Mathematics, Sigma*, Vol. 4 (2016), e15, 13 pp., DOI: `10.1017/fms.2016.13`.

---

## 1. Published Journal Version vs. Homepage Revised PDF vs. `arXiv:1509.03048v1`

### Primary Sources Inspected
1. **arXiv preprint (`arXiv:1509.03048v1`):**
   - URL: `https://arxiv.org/abs/1509.03048v1` (e-print `defc.tex`, submitted `10 Sep 2015`; only `v1` exists).
2. **Krajíček homepage revised PDF:**
   - URL: `https://www.karlin.mff.cuni.cz/~krajicek/defc.pdf` (13 pp., HTTP `Last-Modified: Sun, 27 Mar 2016 08:24:35 GMT`).
3. **Published journal version (*Forum of Mathematics, Sigma*, Gold Open Access):**
   - Landing URL: `https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/consistency-of-circuit-evaluation-extended-resolution-and-total-np-search-problems/EAAD056DB8FF0C8AD37397862741DAB3`
   - Direct OA PDF URL: `https://www.cambridge.org/core/services/aop-cambridge-core/content/view/EAAD056DB8FF0C8AD37397862741DAB3/S205050941600013Xa.pdf/div-class-title-consistency-of-circuit-evaluation-extended-resolution-and-total-np-search-problems-div.pdf`
   - Metadata: *Forum of Mathematics, Sigma* (2016), Vol. 4, e15, 13 pages; `doi:10.1017/fms.2016.13`; Received 24 September 2015; accepted 16 May 2016.

### Section-by-Section Comparison

#### Section 1 ($\mathrm{R}^w$, $\gamma 1$–$\gamma 5$, Lemma 1.1)
- **One added sentence in `defc.pdf` (p. 3) and *FoM Sigma* (p. 3)** compared to `arXiv:1509.03048v1` (`defc.tex` L153–156):
  > *"We also allow that both a variable and its negation occur in a clause."*
- **All three clerical omissions in $\gamma 1$–$\gamma 5$ remain UNFIXED in both `defc.pdf` (pp. 3–5) and the published *FoM Sigma* e15 version (pp. 3–6):**
  1. **Untied $\mathbf{p}_{3r-2}, \mathbf{p}_{3r-1}, \mathbf{p}_{3r}$ (*FoM Sigma* p. 4, $\gamma 1$–$\gamma 2$):** No clauses constrain $\mathbf{p}_{3r-2}, \mathbf{p}_{3r-1}, \mathbf{p}_{3r}$ to encode the same instruction for $y_r$.
  2. **Omission of $j=0$ in $\gamma 4(a)$ (*FoM Sigma* p. 5, $\gamma 4(a)$):**
     > *"Let $i \in \{(-(n+s), \dots, -1, 1, \dots, (n+s)\}$ correspond to $\ell$ and $-i$ to $\ell^0$. ... and for $j \neq i, -i$, $j \in \{(-(n+s), \dots, -1, 1, \dots, (n+s)\}$ $\Gamma(n,s,k)$ contains further clauses $\mathbf{p}_u(\mathbf{a}), q^v_j \to q^u_j \quad \mathbf{p}_u(\mathbf{a}), q^w_j \to q^u_j \quad \mathbf{p}_u(\mathbf{a}), q^u_j \to q^v_j, q^w_j$"*
     (Even the unmatched `(` typo in `{(−(n+s)` is identical across all three versions.)
  3. **No tautology/surviving-literal guard in $\gamma 4(a)$ (*FoM Sigma* p. 5):** Only $\mathbf{p}_u(\mathbf{a}) \to q^v_i$, $\mathbf{p}_u(\mathbf{a}) \to q^w_{-i}$, $\mathbf{p}_u(\mathbf{a}) \to \neg q^u_i$, $\mathbf{p}_u(\mathbf{a}) \to \neg q^u_{-i}$ and the $j \neq i,-i$ clauses appear; neither $\neg q^v_{-i}, \neg q^w_i$ nor $q^w_i \to q^u_i$ is added. (The `q^u_{-n+j}` index typo on p. 4 of *FoM Sigma* / p. 3 of `defc.pdf` also remains.)
- **Lemma 1.1 (*FoM Sigma* p. 6):** Unchanged:
  > *"LEMMA 1.1. For all $n \geqslant 0, s > n, k \geqslant 3s$ the set $\Gamma(n, s, k)$ contains $O(k^5)$ clauses of width at most $3 + 3 \log k$ and it is not satisfiable."*

#### Section 2 (Clause-Substitution Reduction & Theorem 2.1)
- **Definition of clause substitution / clause reduction (*FoM Sigma* p. 6):** Substantively identical to `arXiv:1509.03048v1` (`defc.tex` L351–376), with minor copyediting (*"is a clause reduction of $\Delta$ to $\Gamma$"*) and one clarifying remark at the end:
  > *"Note that in cases (a) and (b) $\sigma(D)$ is logically valid, and if $\sigma(D)$ is written in the sequent form then being a 1-axiom may also mean that $\neg 1$ is in its antecedent."*
- **$\mathrm{sel}(z, a_i, b_i)$ typo fixed (*FoM Sigma* p. 7; `defc.pdf` p. 6):** $a_1$ in `defc.tex` L385 was corrected to $a_i$.
- **Theorem 2.1 (*FoM Sigma* p. 7):** Identical statement:
  > *"THEOREM 2.1. Assume $\Delta$ is a set of clauses of width $\leqslant w$ in $n$ variables that has an ER-refutation $\pi$ with $k(\pi)$ clauses. Then for some $k = O(nk((\pi))$ and $s \leqslant k/3$ there is a clause reduction $\sigma$ of $\Delta$ to $\Gamma(0, s, k)$ and $\sigma$ has the width at most $\max(w, 3)$."*

#### Section 4 (Concluding Remarks, Open Problems Q1 and Q2)
- **CRITICAL RESULT:** In **both** the revised homepage PDF (`defc.pdf` pp. 11–12) and the **published *Forum of Mathematics, Sigma* Vol. 4, e15 (2016, pp. 12–13)**, Krajíček **did NOT** change $n = 0$ to $n > 0$ and **did NOT** remove or alter Open Problems Q1 or Q2.
- **Verbatim quote from published *FoM Sigma* (2016, Vol. 4, e15, p. 12):**
  > *"For a given $s \geqslant 1$ and $k \geqslant 3s$ we can define the following random process yielding a set of clauses ($\mathbf{r}$ are the random bits used):*
  > *(i) pick $s$ instructions for computing variables $\mathbf{y}$ defining a circuit $C_{\mathbf{r}}$ without variables: the instruction for $y_i$ is picked uniformly at random from all legal instructions for $y_i$;*
  > *(ii) substitute in $\Gamma(0, s, k)$ for all variables $\mathbf{p}_u$ and $q^u_i$ with $u \leqslant 3s$ the bits defining clauses of $\mathrm{Def}^{0,s}_C$ corresponding to $C_{\mathbf{r}}$ chosen in step (i).*
  >
  > *Let us denote the random set of clauses so constructed by $\Gamma(0, s, k)(C_{\mathbf{r}})$; it is always unsatisfiable. The following seem to be interesting open problems:*
  >
  > *Q1 Is it true that with a high probability over $\mathbf{r}$ the set $\Gamma(0, s, k)(C_{\mathbf{r}})$ requires long refutations in any proof system not simulating ER?*
  >
  > *Q2 Is it true that $\Gamma(0, s, k)$ can be reduced by a clause substitution to a problem $\Gamma(0, s', k')(C)$ for some $k'$ polynomially bounded in $k$ and some **specific** size $s'$ circuit $C$?"*

---

## 2. Literature & Errata Search for Prior Refutation of Q1 / Q2 or Poly-Size Resolution of $\Gamma(0,s,k)(C)$

**Verdict: No prior published or preprint observation found.** No paper, book chapter, erratum, or preprint inspected or indexed online notes that $\Gamma(0, s, k)(C)$ has a polynomial-size Resolution (or $\mathsf{AC}^0$-Frege) refutation for fixed 0-input $C$, or refutes Q1 or Q2 of Krajíček (2015/2016).

### Specific Sources Checked
1. **Krajíček's homepage, errata, and up-to-date bibliography:**
   - `https://www.karlin.mff.cuni.cz/~krajicek/biblio.html` and `https://www.ae-info.org/attach/User/Krajicek_Jan/Publications/biblio-jan-krajicek.pdf` (updated `1.October 2026`): list *FoM Sigma* 2016 e15 (`DOI: 10.1017/fms.2016.13`) with no erratum or correction.
   - `https://www.karlin.mff.cuni.cz/~krajicek/upravy.html` (1995 book corrections) and ORCID `0000-0003-0670-3957` (Proton Drive errata for books): apply only to books, not this 2016 paper.
2. **Krajíček's post-2015 preprints and papers inspected directly:**
   - Downloaded and searched arXiv LaTeX sources `1604.06560`, `1605.00263`, `1909.03691`, `2004.02448`, `2004.11582`, `2208.11642`, `2506.20221`, `2604.04830`, `2606.13367` (*Extended Frege proofs, circuits and rewriting*, Oct 2026), `2607.13540`, `2609.35927`, plus homepage PDFs `mfo2020.pdf`, `prfsearch.pdf`, `consistency-lmcs.pdf`, `finitary.pdf`, `unprov.pdf`, `rres.pdf`, `rand.pdf`.
   - None cites `fms.2016.13` or discusses $\Gamma(0,s,k)(C)$, Q1, or Q2 (`2606.13367` uses `Def_C` solely for circuit-equivalence rewriting).
3. **Citing works (Semantic Scholar API `DOI:10.1017/fms.2016.13`, 30 citation entries):**
   - **A. Beckmann & S. Buss (2017)**, *"The NP Search Problems of Frege and Extended Frege Proofs"*, *ACM TOCL* 18(2), Art. 11 (`10.1145/3060145`; UCSD preprint `https://mathweb.ucsd.edu/~sbuss/ResearchWeb/NPsearchFrege/paper.pdf` inspected): cites Krajíček 2016 on pp. A:2 and A:4 only for $V^1_2$ TFNP completeness via implicit proofs; no mention of $\Gamma(0,s,k)(C)$, Q1, or Q2.
   - **P. W. Goldberg & C. H. Papadimitriou (2018)**, *"Towards a Unified Complexity Theory of Total Functions"*, *ITCS 2018* (`10.4230/LIPIcs.ITCS.2018.37` / ECCC TR17-056 PDF inspected): cites Krajíček (2004, *Implicit proofs*), not 2016; no mention of $\Gamma(0,s,k)$, Q1, or Q2.
   - **N. Arteche, E. Khaniki, J. Pich, R. Santhanam (2024)**, *"From Proof Complexity to Circuit Complexity via Interactive Protocols"*, *ICALP 2024* / `arXiv:2405.02232v1` (LaTeX source inspected): cites `Kra16` once (`main.tex` L518) with `[Kra90, KNT11, BS17]` for the $V^1_2$ TFNP theorem; no mention of $\Gamma(0,s,k)(C)$, Q1, or Q2.
   - **E. Khaniki (2024)**, *"Jump Operators, Interactive Proofs and Proof Complexity Generators"*, *FOCS 2024* (`10.1109/FOCS61266.2024.00044`), plus Khaniki arXiv sources `1904.01362`, `2312.08163`, `2506.16956`, `2611.08305` inspected: zero matches for `1509.03048`, `fms.2016.13`, `Gamma(0,s,k)`, or `Consistency of circuit evaluation` (`2506.16956` mentions clause substitutions only in the context of $\mathrm{Ref}$ / Proof Analysis Problem).
   - **J. Li, Y. Li, H. Ren (`arXiv:2411.15515`)** (LaTeX source inspected): zero matches for `1509.03048`, `Gamma(0,s,k)`, or `Consistency of circuit evaluation`.
4. **Web / ECCC / Cambridge Core searches:**
   - Searched Google/web, Cambridge Core (`10.1017/9781108242066` *Proof Complexity* 2019; `10.1017/9781009611664` *Proof Complexity Generators* 2025), and ECCC (`eccc.weizmann.ac.il`) for `"Gamma(0, s, k)"`, `"Gamma(0,s,k)"`, `"Consistency of circuit evaluation"`, `"clause-substitution"`, `"10.1017/fms.2016.13"`, and author queries (Pudlák, Thapen, Garlík, Pich, Khaniki, Atserias, Müller, Fleming, Göös, Pitassi, Beckmann, Buss): zero hits noticing polynomial-size Resolution refutations of $\Gamma(0,s,k)(C)$ or refuting Q1 or Q2.

### Bounded-Search Caveats
- Paywalled full texts of Krajíček (2019) *Proof Complexity* (`10.1017/9781108242066`), Krajíček (2025) *Proof Complexity Generators* (`10.1017/9781009611664`), Khaniki (2024 FOCS) full proceedings PDF, and Khaniki's CUNI PhD thesis (CUNI DSpace `handle/20.500.11956/188999` / `dspace.cuni.cz`) were not directly downloaded/inspected in full.
- OpenAlex API returned HTTP rate-limit (`Insufficient budget`) on our live follow-up call, though Semantic Scholar (`30` citing entries) and `watch-6`'s prior OpenAlex check (`W2222642079`) were already consistent.
