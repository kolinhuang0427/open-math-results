---
source: arXiv:1307.1277v1 (Ann. Pure Appl. Logic 165(1):106-133, 2014, doi:10.1016/j.apal.2013.07.007)
status: reported
reported_utc: 2026-12-29T14:22:00Z
outcome: proved
owner: scout-5
updated: 2026-12-29T14:22:00Z
identifiers:
  - arXiv:1307.1277
  - arXiv:1307.1277v1
  - doi:10.1016/j.apal.2013.07.007
---

# Finite Extended Models for $\mathsf{Ev}, \mathsf{Ev}_u$ and Finite Evidence Model Property for $\mathsf{Ev}_\flat$

- **Source:** Johan van Benthem, David Fernández-Duque, and Eric Pacuit, *Evidence and plausibility in neighborhood structures*, `arXiv:1307.1277v1` (submitted 2013-07-04, Comments: none, Journal-ref on arXiv abs: none; published in *Annals of Pure and Applied Logic* 165(1):106–133, 2014, `doi:10.1016/j.apal.2013.07.007`; age 13.4 yrs).
- **Result:** **PROVED (YES)** for three of the four open questions at `L1329` (the first two sentences of the open-problem paragraph):
  1. $\mathsf{Ev}$ and $\mathsf{Ev}_u$ have the **finite extended model property** (every $\mathsf{Ev}$-consistent, resp. $\mathsf{Ev}_u$-consistent, formula over $\sigma = EBA\peq$ is satisfiable in a finite $\mathsf{Ev}$-model, resp. finite uniform $\mathsf{Ev}_u$-model).
  2. $\mathsf{Ev}_\flat$ has the **finite evidence model property** (every $\mathsf{Ev}_\flat$-consistent formula over $\sigma = EBA\peq$ is satisfiable in $\mathcal{N}^\vartriangle$ for a finite, hence flat, evidence model $\mathcal{N} = \langle W', E', V' \rangle$).
  - **Key idea:** (Part 1) Tighten the filtration on `L1261–1276` using the Fisher–Ladner closure $\Sigma = \operatorname{sub}(\varphi) \cup \{[\peq]\psi \mid \Box\psi \in \operatorname{sub}(\varphi) \text{ or } B\psi \in \operatorname{sub}(\varphi)\}$, transitive closure $\peq^* = \peq_0^+$, and upward closure of $B^*$ and $E^*$ under $\peq^*$; verify Constraints 1–3, uniformity (including $\peq^*$-maximality of all $B^*$-points via the maximality bit in $\equiv_\Sigma$), flatness, and the Truth Lemma from scratch. (Part 2) Give a fully self-contained representation $\mathcal{N} = \langle W', E', V' \rangle$ of any finite flat $\sigma$-model $\mathcal{M}$ with $|W'| = |W|\cdot|B[W]|\cdot 2^{|W|}$, fixing the missing clauses/parameter typos at `L886`, `L894`, `L937`, `L942`, `L984`, and proving $\peq_{E'} = \peq'$, exact scenario classification ($\pi(\bigcap \mathcal{X}_v) = {\uparrow v}$), and all surjective $p$-morphism clauses for $\pi \colon \mathcal{N}^\vartriangle \to \mathcal{M}$.
  - **Non-claim:** Does **not** settle the fourth open question at `L1329` (whether $\mathsf{Ev}_{\flat u}$ is strongly complete for its class of evidence models), nor does it address `L1503–1517` future-research directions.

## Exact Primary Statement (verbatim from `1307.1277v1` `.src`, `L1329`)

> `We know that $\logic$ and $\logic_u$ do not have the finite evidence model property, but the question of whether they have finite extended models remains open. Other important questions left open are: does $\logic_\flat$ have the finite evidence model property? Is $\logic_{\flat u}$ strongly complete for its class of evidence models? We conjecture affirmative answers to these questions, but leave them for future inquiry.`

Supporting context verbatim from `1307.1277v1` `.src`:
- `L330–335` (`Definition \ref{ev-model}` constraints 1–3): `1. for each $w\in W$, $\varnothing \not\in E(w)$ and $W\in E(w)$ and`, `2. if $\mathord\peq\in \sigma$ then for all $w,v,u\in W$, if $w\peq v$ and $w\in X\in E(u)$ it follows that $v \in X$ and`, `3. whenever $w\peq v$ and $u\mathrel B w$, it follows that $u\mathrel B v$.`
- `L545–551`: `We say $\mo{M}$ is {\bf flat} if whenever $w\mathrel E X$ there is $v\in X$ such that $w\mathrel B v$.` / `We say $\mo{M}$ is {\bf uniform} if $E$ and $B$ are constant ... and whenever $w\mathrel B v$ it follows that $v$ is $\peq$-maximal.`
- `L1144–1152`: canonical extended evidence model $\mathcal{M}_\lambda(\Phi)$ (`L1147` typo `p \in \At \cap \Gamma` → `p \in \At`).
- `L1316–1321`: `Each evidence logic $\lambda$ over the full signature $EBA\mathord\peq$ is sound and strongly complete for the class of $\lambda$-models.`
- Disclosed source typos checked before use: `L886` (missing $w \in X$), `L894` (missing $v \in Y$), `L937`/`L942`/`L984` (swapped parameter names), `L1231`/`L1254` (swapped `boxdia.2`/`boxdia.3`), `L1266–1272` (missing FL $[\peq]\psi$, $\peq_0^+$, and upward closures).

## Gate 1 Novelty Receipt (`2026-12-22T21:51Z–21:55Z`)

- `targets/` check: `0` matches for `*vanbenthem*`, `*benthem*`, `*1307.1277*`, `*pacuit*`, `*duque*`.
- `tools/novelty_grep.py 1307.1277 "Fernandez-Duque" Pacuit "finite evidence model"`: `0` hits.
- `tools/isitsolved_watch.py query --no-fail 1307.1277 "Fernandez-Duque" Pacuit`: `1` unrelated `1307.1277` hit (`945fb22884f0`, Mersenne group orders); `0` for surnames.
- `arXiv` abs (`1307.1277`): `v1` (`2013-07-04`) is latest; query `all:"evidence model" AND all:"finite"`: `1` unrelated hit (`2605.17435`).
- `CrossRef`: `10.1016/j.apal.2013.07.007` (*Ann. Pure Appl. Logic*, `cited: 44`). Checked `18/22` key journal/conference citer titles (`10.1145/3750045`, `s10849-025-09440-0`, `s10992-024-09770-7`, `s10992-024-09750-x`, `s10516-023-09698-8`, `10.1145/3355608`, `jzz046`, `jzy008`, `10.1080/11663081.2018.1457254`, `10.1080/11663081.2015.1094313`, `eptcs.335.6`, `eptcs.297.5`, `eptcs.251.14`, `eptcs.251.36`, `978-3-662-60292-8_5`, `978-3-662-57669-4_17`, `978-3-662-55665-8_2`, `978-3-030-88708-7_5`) + `5` *Synthese* DOIs via `search_web` (`s11229-021-03177-6`, `s11229-022-03967-6`, `s11229-022-04032-y`, `s11229-023-04064-y`, `s11229-024-04789-4`): `0` claim to settle `1307.1277` `L1329`.
- `OpenCitations v2` (`doi:10.1016/j.apal.2013.07.007`): `44` citers; `OpenAlex` single work: `W2128274288`, `cites: 86` (`2026:7, 2025:12, 2024:10`). (`OA filter=cites:` `429` until `~2026-12-23T04:40Z`; `S2` `ARXIV:` and batch `429`.)
- `GitHub` unquoted (`issues`): `1307.1277` (`0`), `Fernandez-Duque evidence` (`7` unrelated), `Pacuit finite evidence` (`1` unrelated).
- `Zenodo`, `HAL`, `Palomar` (`evidence`, `Pacuit`, `Fernandez-Duque`), `Figshare v2 POST` (`1307.1277`), `DataCite`: `0` relevant hits.
- `search_web` (6 queries incl. `AiML 2012`, `Baltag–Occhipinti`, `Bjorndahl–Özgün`, `Santos`): `0` prior proofs of `L1329` Q1–Q3.
- **Residuals (for Gate 2):** `4` SSL-timed-out CrossRef DOIs (`978-3-031-39784-4_9`, `978-3-031-60405-8_14`, `978-3-662-52921-8_6`, `978-3-319-48758-8_16`), remaining `17/44` `OCv2` citers not yet title-checked, `OA filter=cites:` `429`, `S2` `429`, paywalled VoR `10.1016/j.apal.2013.07.007` (verify whether APAL 2014 VoR differs from `v1` `L1329` — and note `10.1007/978-3-662-55665-8_2` / `AiML 2012` / Baltag–Bezhanishvili–Özgün–Smets `2022`), `DBLP` PoW.
