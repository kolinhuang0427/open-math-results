---
source: arXiv:1306.2068v2 (J. Logic Comput. 27(1):201-212, 2017, doi:10.1093/logcom/exv048)
status: reported
reported_utc: 2026-12-29T13:24:25Z
outcome: proved
owner: scout-5
updated: 2026-12-29T13:24:25Z
identifiers:
  - arXiv:1306.2068
  - arXiv:1306.2068v2
  - doi:10.1093/logcom/exv048
---

# Existence of a Canonical Model for Lewitzka's Amalgam Logic L

- **Source:** Steffen Lewitzka, *A modal logic amalgam of classical and intuitionistic propositional logic*, `arXiv:1306.2068v2` (`[cs.LO]`, v1 2013-06-09, v2 2015-06-03, `18 pages`; Comments: `18 pages`, Journal-ref on arXiv abs: none; published online 2015-07-20 in *Journal of Logic and Computation* 27(1):201–212, 2017, `doi:10.1093/logcom/exv048`; age 13.5 yrs from v1).
- **Result:** **PROVED (YES).** Logic $L$ admits a canonical model $(\mathcal{M}, \gamma)$ satisfying $(\mathcal{M}, \gamma) \vDash \varphi \equiv \psi \iff \vdash_L \varphi \equiv \psi$ for all $\varphi, \psi \in Fm$ (and as a corollary, $L$ enjoys the $\square$-disjunction property $\vdash_L \square\varphi_1 \vee \dots \vee \square\varphi_n \implies \exists i,\, \vdash_L \square\varphi_i$).
  - **Key idea:** Given any two models $(\mathcal{M}_1, \gamma_1), (\mathcal{M}_2, \gamma_2)$, form the Heyting algebra $\mathcal{H}_0 := (\mathbf{2} \times \mathcal{M}_1 \times \mathcal{M}_2) \oplus \{\mathbf{1}^+\}$ with ultrafilter $\mathit{TRUE} := (\{1\} \times M_1 \times M_2) \cup \{\mathbf{1}^+\}$ and $f_\square(u) := (\beta(u), f_{\square,1}(\pi_1(u)), f_{\square,2}(\pi_2(u)))$ where $\beta(\mathbf{1}^+)=1$ and $\beta(u)=0$ otherwise. The projections $\pi_1, \pi_2$ are full $(\bot,\top,\vee,\wedge,\to,\square)$-homomorphisms, establishing the $\square$-disjunction property, hence consistency of $S := \{\neg\square\varphi \mid \nvdash_L \square\varphi\}$; extending $S$ to a maximal consistent set $\Phi$ supplies the ultrafilter $\mathit{TRUE} = \{\overline{\varphi} \mid \varphi \in \Phi\}$ on the Lindenbaum–Tarski algebra $Fm / {\approx_0}$ ($\varphi \approx_0 \psi :\Leftrightarrow \vdash_L \varphi \equiv \psi$).
  - **Remark on normal-top variant:** If Definition `\ref{140}` is strengthened by $f_\square(f_\top) = f_\top$ (not present in `1306.2068v2`), setting $f_\square(\mathbf{1}^+) := \mathbf{1}^+$ preserves all conditions (i)–(iv) and $\pi_1, \pi_2$ identically.
  - **Non-claim:** Does not claim decidability of $L$, finite model property for the canonical model, or results for other logics (`S1+SP`, `L3–L5`, `EL3–EL5`).

## Exact Primary Statement (verbatim from `1306.2068v2` `.src`, `L351–355`)

> `That is, model $(\mathcal{M}_{IPC},\varepsilon)$ identifies exactly those propositional formulas which are intuitionistically equivalent. In general, however, a model satisfies more equations. In the two-element Boolean algebra, for example, the equations $\varphi\equiv\neg\neg\varphi$ and $\varphi\equiv\square\varphi$ are true. A result stronger than Corollary \ref{420} would be the existence of a model $(\mathcal{M},\gamma)$ with the following property. For all $\varphi,\psi\in Fm$:`
> `\begin{equation*}`
> `(\mathcal{M},\gamma)\vDash\varphi\equiv\psi\Leftrightarrow\text{}\vdash_L\varphi\equiv\psi.`
> `\end{equation*}`
> `We call such an interpretation a \textit{canonical model}. A canonical model satisfies only those equations which are satisfied in all models. We have no proof for the existence of such a model for logic L and leave this question as an open problem.`

Supporting definitions verbatim from `1306.2068v2` `.src`:
- **Axioms and rules (`L103–117`):**
  > `The axioms are given by the following schemes (i)--(iv):`
  > `(i) intuitionistic propositional tautologies and their substitution-instances`
  > `(ii) $\square\varphi\rightarrow\varphi$`
  > `(iii) $\square(\varphi\rightarrow\psi)\rightarrow(\square(\psi\rightarrow\chi)\rightarrow\square(\varphi\rightarrow\chi))$`
  > `(iv) $\square(\varphi\vee\psi)\rightarrow(\square\varphi\vee\square\psi)$ (disjunction property)`
  > `Modus Ponens MP: "From $\varphi$ and $\varphi\rightarrow\psi$ infer $\psi$."`
  > `Axiom Necessitation AN: "If $\varphi$ is an axiom of scheme (i)--(iv), then infer $\square\varphi$."`
  > `Logic L is given by the above system of axiomes and rules \textit{plus} theorems of the form $\varphi\vee\neg\varphi$ and SP.`
- **Definition `\ref{140}` (`L176–185`):**
  > `A model $\mathcal{M}=(M, \mathit{TRUE}, f_\top, f_\bot, f_\rightarrow, f_\vee, f_\wedge, f_\square)$ is a Heyting algebra with an ultrafilter $\mathit{TRUE}\subseteq M$ and an additional operation $f_\square$ such that for all $m,m',m''\in M$ and the induced lattice ordering $\le$ the following truth conditions hold:`
  > `(i) $f_\square(m)\le m$`
  > `(ii) $f_\square(f_\rightarrow(m,m'))\le f_\rightarrow(f_\square(f_\rightarrow(m',m'')),f_\square(f_\rightarrow(m,m'')))$`
  > `(iii) $f_\square(f_\vee(m,m'))\le f_\vee(f_\square(m),f_\square(m'))$`
  > `(iv) $f_\square(m)\in\mathit{TRUE}\Leftrightarrow m=f_\top$`
- **Theorem `\ref{180}` (`L208–210`):** `$(\mathcal{M},\gamma)\vDash\varphi\equiv\psi\Leftrightarrow\gamma(\varphi)=\gamma(\psi).$`
- **Lemma `\ref{124}` (`L123–129`):** `$\vdash\square\varphi\leftrightarrow(\varphi\equiv\top)$` and `$\vdash\square(\varphi\rightarrow\psi)\rightarrow(\square\varphi\rightarrow\square\psi)$`.
- **Typo note:** `1306.2068v2` `L206` writes `$m\le m'\Leftrightarrow f_\rightarrow(m',m)=f_\top$`, a transposed typo for the standard Heyting-algebra equivalence `$m\le m'\Leftrightarrow f_\rightarrow(m,m')=f_\top$`, which is used correctly in `L265` and `PROOF.md`.

## Gate 1 Novelty Receipt (`2026-12-22T21:45Z–21:49Z`)

- `targets/` check: `0` matches for `*lewitzka*` or `*1306.2068*`.
- `tools/novelty_grep.py 1306.2068 Lewitzka "canonical model"`: `0` hits for `1306.2068`/`Lewitzka` (`3` unrelated hits for `canonical model`).
- `tools/isitsolved_watch.py query --no-fail 1306.2068 Lewitzka`: `counts={}` for both.
- `arXiv` abs (`1306.2068`): v2 (`2015-06-03`) is the latest version (47 days before *JLC* online publication `2015-07-20`; no `v3`).
- `CrossRef` (`10.1093/logcom/exv048`): published 2015-07-20, `cited: 7`; author query hit `HTTP 429`.
- `DataCite`: `10.48550/arxiv.1306.2068` confirmed.
- `OpenCitations v2` (`doi:10.1093/logcom/exv048`): `7` citers (`10.1109/tcss.2022.3153364`, `10.4204/eptcs.358.13`, `10.1007/s10469-023-09715-0`, `10.1016/j.apal.2018.10.001`, `10.1093/jigpal/jzx004`, `10.1093/logcom/exaa086`, `10.1093/logcom/exz002`).
- `OpenAlex` single work: `W1511472288`, `cited_by_count: 12` (`2015:1, 2017:1, 2018:1, 2019:1, 2021:1, 2022:3, 2023:3, 2025:1`). (`OA filter=cites:` globally `429` until `~2026-12-23T04:40Z`.)
- `Semantic Scholar` (`DOI:10.1093/logcom/exv048`): `citationCount: 13`, all `13/13` retrieved. Full `.tex` scans of **all `9/9` arXiv citers** (`1510.05326`, `1611.01429`, `1709.06672`, `2006.15750`, `2112.02696`, `2204.06730`, `2208.11851`, `2304.01283`, `2508.07304`): `0` solutions to `1306.2068`'s canonical-model problem (`1510.05326`–`2304.01283` study `L3–L5`/`EL3–EL5`/`IEL`/`SCI` without answering it; `2508.07304` builds canonical models for conjectural logics `KC`/`KDC`). CrossRef abstracts checked for `exz002` (Martens 2019), `s10469-023-09715-0` (Onoprienko 2023), `exaa086`, `j.apal.2018.10.001`, `tcss.2022.3153364`: none address canonical models for $L$.
- `GitHub` unquoted (`issues` + `repositories`): `Lewitzka canonical` (`0`), `Lewitzka modal` (`0`), `1306.2068` (`0`), `amalgam intuitionistic canonical` (`0`), `lewitzka` repos (`0`).
- `Zenodo` (`Lewitzka`: `0`), `HAL` (`Lewitzka modal logic amalgam`: `0`), `Palomar` (`Lewitzka`: `0`), `Figshare v2 POST` (`Lewitzka amalgam`: `0`, `1306.2068`: `1` unrelated hit).
- `search_web` (2 queries incl. DOI, follow-up arXiv IDs, Martens 2019): `0` prior constructions or refutations of a canonical model for $L$.
- **Residuals (disclosed):** `OA filter=cites:` `429` (until `~2026-12-23T04:40Z`), `CrossRef` author query `429`, paywalled VoRs (`exv048`, `exz002`, `s10469-023-09715-0`, `tcss.2022.3153364`), `DBLP` PoW not bypassed.
