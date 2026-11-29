# Target: Bounded Labelled Pebblings vs. General Black-White Pebbling

- **Target ID:** `nordstrom-1003.3047-bounded-labelled-pebbling`
- **Source:** `arXiv:1003.3047v2` (*"On the Relative Strength of Pebbling and Resolution"*, Jakob Nordström, 22 Apr 2010; *CCC 2010* / *ACM TOCL* 13(2), Article 16, Apr 2012), §7 (`Concluding Remarks`, `Open Question 2`, p. 36) and §2.1 (`Definition 2.2`, `Definition 2.4`, p. 8); also restated verbatim in `arXiv:1307.3913v1` (`LMCSsurvey.tex` L4169–4176, `open:bounded-pebbling-as-strong-as-bw-pebbling`, *LMCS* 9(3:15), 2013).
- **Status:** `reported`
- **Owner:** `attack-2`
- **Started (UTC):** `2026-11-29T05:34:10Z`
- **Updated (UTC):** `2026-11-29T09:04:00Z`
- **Identifiers:** `arXiv:1003.3047`, `arXiv:1307.3913`, `nordstrom-2010`, `nordstrom-2012`, `bounded-labelled-pebbling`, `black-white-pebbling`

## Exact Quoted Statement

From §7 (`Concluding Remarks`, `1003.3047v2` p. 36, `Open Question 2`; matching `1307.3913v1` `LMCSsurvey.tex` L4169–4176):
> "**Open Question 2.** Does it hold that any complete black-white pebbling $\mathcal{P}$ of a single-sink DAG $G$ with bounded vertex indegree can be simulated by a $(O(\mathrm{space}(\mathcal{P})), O(1))$-bounded pebbling $\mathcal{L}$?"

Definitions (`1003.3047v2` §2.1, `Definition 2.2` & `Definition 2.4`, p. 8):
> "For $G$ any DAG with unique sink $z$, a (complete) *labelled pebbling* of $G$ is a sequence $\mathcal{L} = \{\mathbb{L}_0, \ldots, \mathbb{L}_\tau\}$ of labelled pebble configurations such that $\mathbb{L}_0 = \emptyset$, $\mathbb{L}_\tau = \{z\langle\emptyset\rangle\}$, and for all $t \in [\tau]$ it holds that $\mathbb{L}_t$ can be obtained from $\mathbb{L}_{t-1}$ by one of the following rules:
> - **Introduction:** $\mathbb{L}_t = \mathbb{L}_{t-1} \cup \{v\langle\mathrm{pred}(v)\rangle\}$, where $\mathrm{pred}(v)$ is the set of immediate predecessors of $v$.
> - **Erasure:** $\mathbb{L}_t = \mathbb{L}_{t-1} \setminus \{v\langle V\rangle\}$ for $v\langle V\rangle \in \mathbb{L}_{t-1}$.
> - **Merger:** $\mathbb{L}_t = \mathbb{L}_{t-1} \cup \{v\langle (V \cup W) \setminus \{w\}\rangle\}$ for $v\langle V\rangle, w\langle W\rangle \in \mathbb{L}_{t-1}$ with $w \in V$.
>
> An $(m, S)$*-bounded labelled pebbling* is a labelled pebbling $\mathcal{L} = \{\mathbb{L}_0, \ldots, \mathbb{L}_\tau\}$ such that every $\mathbb{L}_t$ contains at most $m$ pebble subconfigurations $v\langle W\rangle$ and every $v\langle W\rangle$ has white support size $|W| \le S$."

## Origin Year & Connection to P vs NP

- **Origin Year:** **2010** (`arXiv:1003.3047v2` / *CCC 2010*; *ACM TOCL* 2012; 16 years old).
- **Connection to P vs NP / Proof Complexity:** By Nordström's Simulation Lemma (`1003.3047v2` Lemma 2.5), Resolution can simulate any $(m, O(1))$-bounded labelled pebbling of a DAG $G$ in simultaneous length $\mathrm{time}(\mathcal{L}) \cdot O(1)$ and total space $O(m)$. Thus an affirmative answer to Open Question 2 would immediately settle Open Question 1 ($\mathrm{TotSp}(\mathrm{Peb}_G[f] \vdash 0) = O(\mathrm{BW\text{-}Peb}(G))$ for every fixed $f$ and bounded-indegree DAG $G$), whereas a negative separation shows that Resolution's bounded-support simulation of nondeterministic pebbling has an intrinsic asymptotic loss relative to general black-white pebbling (nondeterministic space).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-11-29T03:45:00Z` – `2026-11-29T04:17:20Z`
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "1003.3047" "1307.3913" "labelled pebbling" "labeled pebbling"` -> `0` lines across `1,721` files.
- **Live isitsolved check:** `.venv/bin/python tools/isitsolved_watch.py query "bounded pebbling" "Nordstrom" "Wilber"` -> `0` matching open problems or claims.
- **Citation & literature sweep (2010–2026):**
  - Crossref: `10.1109/ccc.2010.22` (1 citation), `10.1145/2159531.2159538` (*ACM TOCL* Apr 2012, 5 citations).
  - Semantic Scholar: retrieved all `41` citations of `176dbd45e065f48f14b1336706310d713adacf10` (2010–2026), including Nordström (`1307.3913`, 2013), Nordström (*FnT-TCS* 2015), de Rezende–Nordström–Vinyals (*FOCS* 2016), Alwen–de Rezende–Nordström–Vinyals (*ITCS* 2017), Vinyals (PhD thesis 2017), Dryja–Liu–Park (`1802.07433`, 2018), de Rezende–Meir–Nordström–Robere (`2001.02481`, 2019), Buss–Nordström (`FAIA` 2021), Torán–Wörz (*STACS* 2020 / *CC* 2021), and Jaser–Torán (`2506.21149`, 2025/2026 *LMCS*; `2608.06443`, Aug 2026). Inspected `2506.21149` and `2608.06443` abstracts + web search across 2010–2026: **0 resolutions** of Open Question 2 (`(O(space(P)), O(1))`-bounded labelled pebbling vs general black-white pebbling).
