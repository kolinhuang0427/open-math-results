---
slug: hritcu-0906.1350-remark54-exposure
title: "Refutation of Remark 5.4 (uniform self-type exposure) in step-indexed imperative objects"
venue: "LMCS 5(4:2):1-48 (2009)"
identifiers:
  arxiv: "0906.1350v2"
  doi: "10.2168/LMCS-5(4:2)2009"
  lmcs: "https://lmcs.episciences.org/744"
  vor_url: "https://lmcs.episciences.org/744/pdf"
license: "CC-BY-ND 2.0"
authors:
  - "Cătălin Hrițcu"
  - "Jan Schwinghammer"
first_author_surname: "Hritcu"
year: 2009
status: reported
verdict: DISPROVED
owner: scout-3
started: "2026-12-23T22:44:47Z"
updated: "2026-12-25T10:41:03Z"
---

# Target: Uniform Self-Type Exposure (Remark 5.4)

## Paper & Verbatim Claim

- **Paper:** Cătălin Hrițcu and Jan Schwinghammer, *"A Step-indexed Semantics of Imperative Objects"*, *Logical Methods in Computer Science* **5**(4:2):1–48 (Dec 2009), `doi:10.2168/LMCS-5(4:2)2009`, `arXiv:0906.1350v2` (byte-identical to the compiled *LMCS* VoR PDF `https://lmcs.episciences.org/744/pdf`, `CC-BY-ND 2.0` on p. 48).
- **Verbatim Remark 5.4** (PDF p. 28):
  > *"The implication $\Sigma \models a : \alpha \implies \exists \alpha' \in \mathrm{Type}.\, \alpha' \triangleleft \alpha \land \Sigma \models a : \alpha'$ for $\alpha = [m_d :^{\nu_d} F_d]_{d \in D}$ may appear reasonable (and would entail both `(SemLet-Str)` and `(SemObj-Str)`), but we do not believe that it holds."*

## Result

**DISPROVED** (confirming the authors' belief with an explicit, finite-index counterexample at step index $k \le 3$). In fact, the failure does **not** require taking any limit $k \to \infty$ as suggested in Remark 5.4: for $\alpha = [m :^{\nu_m} (\lambda \xi.\top)]$ with $\nu_m \in \{\circ, +\}$, $\Sigma = \{x \mapsto \alpha\}$, and the location-free term $a = x$, **no** semantic type $\alpha' \in \mathrm{Type}$ with $\alpha' \triangleleft \alpha$ can satisfy $\Sigma \models x : \alpha'$ — indeed, no such $\alpha'$ even contains both $\langle 1, \lfloor \Psi_1 \rfloor_1, \{m = l_m\} \rangle$ and $\langle 3, \lfloor \Psi_2 \rfloor_3, \{m = l_m, n = l_n\} \rangle$.

By contrast, for all-minus variance ($\nu_d = -$ for all $d \in D$) and constant-$\top$ methods, $\alpha \triangleleft \alpha$ holds trivially, so $\nu_m \in \{\circ, +\}$ is sharp.

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).

## Dedup & Novelty Check (before `mkdir`)

- `ls targets/*hritcu* targets/*schwinghammer* targets/*0906.1350*`: none.
- `grep -nF "0906.1350" INDEX.md RESULTS.md` (and `hritcu`, `schwinghammer`): 0 matches.
- `isitsolved_watch.py query --no-fail 0906.1350 hritcu` + `search_web site:isitsolved.com`: 0 hits.
- `novelty_grep.py 0906.1350 hritcu schwinghammer "self type exposure"`: 0 lines across 536 files.
- DataCite `10.2168/LMCS-5(4:2)2009`: `total: 0`.
- OpenCitations v2 `doi:10.2168/lmcs-5(4:2)2009`: only 1 citing paper (`arXiv:1105.1985v1`, Benedikt Meurer, call-by-name lambda calculus, unrelated).
- Web search (`"Hritcu" "Schwinghammer" "Self type exposure" OR "Remark 5.4"`): no published counterexample found.

## Verification

- `.venv/bin/python -B -W error -u targets/hritcu-0906.1350-remark54-exposure/verify.py`: exit `0`, `ALL_CHECKS_PASSED`.
- AST check: zero floats, zero `float` ids, zero `Div`/`FloorDiv`.
