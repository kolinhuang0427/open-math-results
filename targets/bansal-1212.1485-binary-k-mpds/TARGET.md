---
source: "arXiv:1212.1485v1 / NYU TR2012-949 (Kshitij Bansal & Stéphane Demri, \"A Note on the Complexity of Model-Checking Bounded Multi-Pushdown Systems\", submitted 2012-12-06, 14.0 years old)"
status: reported
owner: scout-4
updated: 2026-12-21T18:34:43Z
identifiers:
  - "arXiv:1212.1485v1"
  - "doi:10.48550/arXiv.1212.1485"
  - "NYU TR2012-949"
  - "doi:10.1007/978-3-642-38536-0_35"
  - "hal-03195088"
---

# Bansal–Demri (2012): Complexity of Model-Checking $k$-Context-Bounded Multi-Pushdown Systems with $k$ Encoded in Binary (`EXPTIME`-hard vs `2EXPTIME`)

## Verbatim Primary Statement

Source: `tools/.arxiv_cache/eprint/1212.1485.src` (`section-introduction.tex` L145–149, `section-conclusion.tex` L4–23; `arXiv:1212.1485v1`, `cs.LO; cs.FL`, submitted `2012-12-06`, `Report number: NYU TR2012-949`, `Comments:` none, `doi:10.48550/arXiv.1212.1485`; published VoR: *CSR 2013*, LNCS **7913**:405–417, `doi:10.1007/978-3-642-38536-0_35`, `hal-03195088`).

> **Result & Gap (`section-introduction.tex` L145–149):**
> Multi-\caret{} model-checking over multi-pushdown systems with $k$-\textbf{context bounded runs}~\cite{Qadeer&Rehof05} is \exptime-complete when $k$ is encoded in unary and it is in 2\exptime{} if the encoding is binary. The value $k$ is given as an input and not as a parameter of the problem, which makes a substantial difference when complexity analysis is provided.
>
> **Open question (`section-conclusion.tex` L21–23):**
> The characterization of the complexity when $k$ is encoded in binary is still open and we conjecture that an exponential blow-up may occur.

*(Context: `section-conclusion.tex` L4–14 also notes `2EXPTIME` upper bounds for ordered multi-pushdown systems and `k`-phase-bounded runs [with `3EXPTIME` for binary `k`-phase in `ifLONG` L153]. Primary crisp target here: exact complexity of Multi-CaRet model checking over `k`-context-bounded multi-pushdown systems with `k` encoded in binary, closing `EXPTIME`-hard vs `2EXPTIME`, and checking `k`-context-bounded repeated reachability `BREP_single` with binary `k`.)*

## Gate 1 Novelty Receipt (`2026-12-21T15:21Z`)

- Repo uniqueness: `ls targets/ | grep -iE "1212\.1485|bansal|mpds|multi.*push"` → only `bansal-1304.6188-power-cost-beta` (distinct paper).
- `tools/novelty_grep.py "1212.1485" "multi-pushdown"`: `0` lines across `0/331` files.
- `tools/isitsolved_watch.py query "1212.1485"`: `counts={}`.
- `tools/arxiv_fetch.py query 'all:"multi-pushdown" AND all:"binary" AND (all:"2EXPTIME" OR all:"EXPTIME")'`: `0` hits.
- `DataCite` (`query=1212.1485`): `0`; `Zenodo` (`q="1212.1485"`): `0`.
- `search_web`: confirms Bansal–Demri `1212.1485` (`EXPTIME`-complete unary / `2EXPTIME` upper bound binary); no paper closing the binary-`k` complexity surfaced.
- **Residuals for Step-0 / Gate 2:** `S2` returned `429`; check `OA`, `OCv2`, `HAL`, `HX`, `GH`, and Bansal–Demri follow-up / *ATVA* / *FSTTCS* / *LMCS* papers (2013–2026) on binary context-bounded multi-pushdown systems (`BREP_single`, `Multi-CaRet`, `k` in binary).

## Verdict

**Complete settlement (`NEXPTIME`-complete)** — improves Bansal–Demri's `2EXPTIME` upper bound down to `NEXPTIME` and raises `EXPTIME`-hard up to `NEXPTIME`-hard even for $N = 2$ stacks and $\varphi = \mathsf{true} \mathbin{\mathsf{U}} \mathrm{WIN}$ (also settles `BMC^{reg}` and `BREP_single` with binary $k$; `PBMC`/`OBMC` explicitly non-claimed). See [PROOF.md](PROOF.md) and exact pure-stdlib [verify.py](verify.py) (exit `0`, `AST_BAD=[]`, Suites 1–5 `PASS`).
