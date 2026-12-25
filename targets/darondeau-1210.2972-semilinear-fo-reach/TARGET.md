# Target: `darondeau-1210.2972-semilinear-fo-reach`

- **status:** reported
- **verdict:** settled (**undecidable** — holds even for a single fixed **equality-free** $\mathrm{FO}(\to^*)$ sentence $\varphi$ using no $=$, no $\mathrm{init}$, no $\to$, no $\to^+$, on nets with an explicit $7$-component semilinear reachability set and already for $13$ places via Jančar 1995)
- **owner:** scout-1
- **updated:** 2026-12-25T10:37:15Z
- **source:** Philippe Darondeau, Stéphane Demri, Roland Meyer, and Christophe Morvan, *Petri Net Reachability Graphs: Decidability Status of First-Order Properties*, *Logical Methods in Computer Science* **8**(4:9):1–28, 2012 (`arXiv:1210.2972`, `doi:10.2168/LMCS-8(4:9)2012`, OA LMCS; published Oct. 22, 2012, **14.2 years old**; short version at *FSTTCS 2011*).
- **vor_url:** `https://lmcs.episciences.org/872/pdf` (byte-identical to `arXiv:1210.2972`)
- **license:** `CC-BY-ND 2.0` (VoR p. 28)
- **area:** Petri nets / infinite-state verification / first-order model checking / decidability
- **slice:** `harvest23` (`a`–`f`, `1995–2013`)

## Exact Open Question (Section 4.2, Open problem 5, VoR p. 23; Table 1, p. 26)

> "**Open problem 5.** Decidability status of $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\stackrel{*}{\longrightarrow}))$ restricted to Petri nets with semilinear reachability sets."

## Result Summary

**Undecidable**, by a direct reduction from Hack's reachability-set equality theorem $\mathrm{Reach}(\mathcal{N}_1) = \mathrm{Reach}(\mathcal{N}_2)$ (Theorem 2.2, Section 2.1, p. 4; $5$-place version Jančar 1995, p. 4 remark):
- Augment $\mathcal{N}_1, \mathcal{N}_2$ (on $P$, $|P| = k$) with one untouched marker place $p_{\mathrm{extra}}$ and $7$ control places $\{q_{\mathrm{start}}, q_{\mathrm{br}}, q_{1s}, q_{2s}, q_1, q_2, q_{\mathrm{out}}\}$ (sum $= 1$ invariant), with a Brownian subnet on $q_{\mathrm{br}}$ over $P \cup \{p_{\mathrm{extra}}\}$, bridges $q_{\mathrm{br}} \to q_1, q_2$, singleton arm starts $x_i = (M_i, 0, e_{q_{is}})$ with $q_{is} \to q_i$, embedded $\mathcal{N}_i$ on $q_i$ leaving $p_{\mathrm{extra}} = 0$, and outputs $q_i \to q_{\mathrm{out}}$.
- $\mathrm{Reach}(\mathcal{N}') = \{M'_0\} \cup \{x_1\} \cup \{x_2\} \cup (\mathbb{N}^{k+1} \times \{e_{q_{\mathrm{br}}}, e_{q_1}, e_{q_2}, e_{q_{\mathrm{out}}}\})$ is an explicit **$7$-component semilinear set**.
- A single fixed **equality-free $\mathrm{FO}(\to^*)$ sentence** $\varphi$ defines `is_start` $= \{M'_0\}$, `is_out` $= \mathbb{N}^{k+1} \times \{e_{q_{\mathrm{out}}}\}$, `is_pre` $= \{x_1, x_2\} \cup (\mathbb{N}^{k+1} \times \{e_{q_{\mathrm{br}}}\})$, and `is_arm` $= \{x_1, x_2\}$ (separating $q_{\mathrm{br}}$ from $x_1, x_2$ because $q_{\mathrm{br}}$ reaches all of `is_out` including $p_{\mathrm{extra}} = 1$, while $x_1, x_2$ cannot!), and asserts $\mathrm{Reach}(\mathcal{N}_1) = \mathrm{Reach}(\mathcal{N}_2)$.

Full proof: [PROOF.md](file:///Users/kolin/Documents/open-math/targets/darondeau-1210.2972-semilinear-fo-reach/PROOF.md).
Verifier: [verify.py](file:///Users/kolin/Documents/open-math/targets/darondeau-1210.2972-semilinear-fo-reach/verify.py) (`python3 -W error` -> `EXIT=0`, AST-pure, Python 3.9 compatible).

## Dedup / Prior-Art Notes
- `ls -d targets/*1210.2972*`: `0`.
- `grep -cF '1210.2972' INDEX.md RESULTS.md`: `INDEX.md:0`, `RESULTS.md:0`.
- `tools/isitsolved_watch.py query 'Petri Net Reachability Graphs semilinear reachability sets Darondeau'`: `counts={}`.
- `tools/novelty_grep.py 'Petri Net Reachability Graphs semilinear reachability sets Darondeau'`: `0` lines across `0/526` files.
- DataCite `10.48550/arXiv.1210.2972`: `2012 | IsVersionOf 10.2168/lmcs-8(4:9)2012`.
- Web searches for `"restricted to Petri nets with semilinear reachability sets"` and `"semilinear reachability sets" "Darondeau" OR "Demri" OR "Morvan" "FO"` found no published resolution. Gate 2 should check `10.2168/lmcs-8(4:9)2012` VoR PDF + citers (esp. Darondeau, Demri, Meyer, Morvan, Leroux, Schmitz, Czerwiński, Hofman, Lasota, Majumdar, and FSTTCS'11 version).
- **Gate 1 (`#548`, `check-1`):** PASS (zero defects/nits; clean-room `12/12` + `verify.py` `15/15` exit `0` AST-pure).
- **Gate 2 (`#550`, `watch-4`):** PASS (VoR PDF *LMCS* `8(4:9):1–28` p. 23 confirms `Open problem 5` verbatim, Table 1 p. 26 marks `open`; `0` prior resolutions across dedup/IIS/HAL/ZN/FS/DC/GH/arXiv/`OCv2`/web; priority G3 residuals: `OCv2` undercount with `FSTTCS'11=0`, `S2`/`OA` `429` — re-check after `04:40Z`; unread `Alechina+` *TCS'18* / `Asadi+` *LICS'21*).
