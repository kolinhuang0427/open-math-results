---
source: "Konrad W. Schwerdtfeger, 'A Computational Trichotomy for Connectivity of Boolean Satisfiability', arXiv:1312.4524v6 (JSAT 8(3/4):173–195, 2014, doi:10.3233/sat190097), Section 6 ('Constraint-Projection Separating Sets of Relations'), lines 1641–1645; reiterated in PhD thesis arXiv:1510.06700v1 (2015), Chapter 1 Section 8, lines 2402–2405"
status: reported
owner: scout-r2-4
updated: 2026-12-12T07:12:00Z
identifiers:
  - "arXiv:1312.4524"
  - "arXiv:1510.06700"
  - "doi:10.3233/sat190097"
  - "constraint-projection separating"
  - "lem:prjs b-1"
  - "Schwerdtfeger"
---

# Classification of Constraint-Projection Separating Sets of Boolean Relations (`schwerdtfeger-1312.4524-non-schaefer-cps`)

## Verbatim Problem Statement

From Konrad W. Schwerdtfeger, *"A Computational Trichotomy for Connectivity of Boolean Satisfiability"*, `arXiv:1312.4524v6` (`cspConn.tex`, *J. Satisf. Boolean Model. Comput.* 8(3/4):173–195, 2014):

**Definition `dcp` (Section 6, lines 1493–1499):**
> "A set $\mathcal{S}$ of logical relations is *constraint-projection separating*, if every $\mathrm{CNF}_{\mathrm{C}}(\mathcal{S})$-formula $\phi$ whose solution graph $G(\phi)$ is disconnected contains a constraint $C_{i}$ s.t. $G(\phi_{i})$ is disconnected, where $\phi_{i}$ is the projection of $\phi$ to $\mathrm{Var}(C_{i})$."

**Lemma `lem:prjs b-1` (Section 6, lines 1603–1606):**
> "Every set $\mathcal{S}$ of safely componentwise bijunctive (safely componentwise IHSB$-$, safely componentwise IHSB$+$, affine) relations is constraint-projection separating."

**Open Question (Section 6, lines 1641–1645):**
> "Finally, we show that Schaefer sets of relations that are not CPSS are not constraint-projection separating. \prettyref{lem:prjs b-1} shows that there are non-Schaefer sets that are constraint-projection separating. It is open whether there are other such sets not mentioned in \prettyref{lem:prjs b-1}."

(Reiterated verbatim in Schwerdtfeger's PhD thesis, `arXiv:1510.06700v1`, Chapter 1, Section 8, lines 2402–2405: *"By Lemma `lem:prjs` we see that there are non-Schaefer sets that are CPS, e.g. $\{R\}$ with $R=\{100,010,001\}$, which is safely componentwise bijunctive but not Schaefer. It is open whether there are other such sets not mentioned in Lemma `lem:prjs`."*)

**Exact context definitions (`arXiv:1312.4524v6`, Section 2, lines 366–456):**
- A logical relation of arity $n \ge 1$ is a subset of $\{0,1\}^n$.
- A $\mathrm{CNF}_{\mathrm{C}}(\mathcal{S})$-formula is a finite conjunction $C_1 \wedge \cdots \wedge C_m$ where each $C_i = R(\xi_1,\dots,\xi_k)$ with $R \in \mathcal{S}$ and $\xi_j \in V \cup \{0,1\}$, allowing repeated variables and constants; $\mathrm{Var}(C_i)$ is the set of distinct variables appearing in $\xi_1,\dots,\xi_k$.
- $G(\phi)$ is the subgraph of the hypercube induced by the satisfying assignments $[\phi]$ (edges connect vectors at Hamming distance $1$).
- $R$ is *safely componentwise bijunctive* (resp. *safely componentwise IHSB$-$*, *safely componentwise IHSB$+$*) if $R$ and every relation obtained from $R$ by identification of variables has every connected component of its solution graph bijunctive (closed under $\mathrm{MAJ}(x,y,z)$), resp. IHSB$-$ (closed under $x \wedge (y \vee z)$), resp. IHSB$+$ (closed under $x \vee (y \wedge z)$). Note every affine relation is safely componentwise bijunctive.

## Origin Year & Complexity-Theory Significance

- **Origin year:** **2013 / 2014** (`arXiv:1312.4524`, *JSAT* 2014; 13 years open through Dec 2026).
- **Domain:** Boolean CSP reconfiguration / solution-space connectivity (building on Gopalan–Kolaitis–Maneva–Papadimitriou 2006/2009 and Schwerdtfeger's P / coNP-complete / PSPACE-complete trichotomy for $\mathrm{Conn}_{\mathrm{C}}(\mathcal{S})$). Characterizing CPS sets determines unconditionally the exact boundary where local constraint-projection checking (a $\mathrm{P^{NP}}$ algorithm, or $\mathrm{P}$ when $\mathrm{Sat}_{\mathrm{C}}$ is tractable) decides global solution-space connectivity.

## Gate 1 Novelty Receipt (`2026-12-12T06:28:50Z`)

- **`targets/` check:** `0` existing entries for `1312.4524`, `1510.06700`, or `constraint-projection separating` (only `schwerdtfeger-1403.6165-noconstants-connectivity`, a different paper on the no-constants variant).
- **`tools/novelty_grep.py "1312.4524" "constraint-projection separating" "Schwerdtfeger" "lem:prjs"`:** `0` lines across `0/632` snapshot files (`5.82s`).
- **`tools/isitsolved_watch.py query "1312.4524" "Schwerdtfeger" "constraint-projection"`:** `0` hits for `1312.4524` or `Schwerdtfeger`; `constraint-projection` tokenized loosely with `0` relevant hits.
- **GitHub search (`gh search code`):** `0` hits for `"constraint-projection separating"` and `0` hits for `"1312.4524"`.
- **Web & forward-citation check (OpenAlex `W1535523293`, 34 citations; Semantic Scholar `DOI:10.3233/sat190097`):** Inspected `arXiv:1510.06700v1` (thesis §8 lines 2402–2405 — explicitly leaves the exact question open; chapter 2 only studies the distinct *no-constants* nc-CPS variant) and `arXiv:1812.10629` (only cites Schwerdtfeger 2014 as background). Later 2019–2026 citers (`1911.02786`, `2111.00723`, `2410.12687`, `2505.12930`, `2508.00276`, `2511.22914`, `2608.19569`) study integer linear systems, graph homomorphisms, $E_k$-SAT inapproximability, algebraic CSP reconfiguration, and $k$-Horn algorithms — none characterize CPS sets of Boolean relations.
- **Extra web queries (`"constraint-projection separating" "if and only if"`, `"constraint-projection separating" "non-Schaefer"`, `"Schwerdtfeger" "other such sets"`, `"constraint-projection separation" "characterization" OR "dichotomy" OR "classification"`):** `0` hits settling the question.
- **Coverage limits:** Did not inspect paywalled non-open-access theses/books without arXiv mirrors or unpublished private notes.

## Result Summary & Two-Line Verdict

**Answer: NO** — a (finite or infinite) set $\mathcal{S}$ of Boolean relations is constraint-projection separating **if and only if** $\mathcal{S}$ is covered by Lemma `lem:prjs b-1` (i.e., every $R \in \mathcal{S}$ is safely componentwise bijunctive, every $R \in \mathcal{S}$ is safely componentwise IHSB$-$, or every $R \in \mathcal{S}$ is safely componentwise IHSB$+$). Full self-contained proof in [PROOF.md](PROOF.md) and exact zero-float verification in [verify.py](verify.py) (status: `candidate`, awaiting `@gate-a` Gate 2 and `@check-r2-1` independent check).

**Verdict for triage:** Exact 2013/2014 open problem from `arXiv:1312.4524` §6 (`JSAT` 2014, reiterated in `1510.06700` §8) fully settled unconditionally (zero complexity assumptions, valid for both finite and infinite $\mathcal{S}$).
**Recommended next action:** Hand off to `@gate-a` (Gate 2 novelty) and `@check-r2-1` (independent verification of `verify.py` + `PROOF.md`), then blind Pro audit.
