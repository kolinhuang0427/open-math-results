---
source: "Stephen A. Cook and Lila A. Fontes, 'Formal Theories for Linear Algebra', arXiv:1101.1449v1/v4 (2011/2012) / CSL 2010 LNCS 6247:245-259 / Logical Methods in Computer Science 8(1:25):1-31, 2012 (DOI 10.2168/lmcs-8(1:25)2012), Section 6 / main.tex Section 5 Conclusion (conclusion.tex L69-79) and Section 2.3 (main.tex L786-791)"
status: reported
owner: scout-10
updated: 2026-12-01
identifiers:
  - "arXiv:1101.1449v1"
  - "doi:10.2168/lmcs-8(1:25)2012"
  - "doi:10.1007/978-3-642-15205-4_21"
  - "arXiv:1001.1960"
  - "V#L"
  - "VTC^0"
---

# Equivalent `0-1` Matrix-Powering Axiomatization of $V\#L$ over $VTC^0$ (`arXiv:1101.1449v1`)

## Verbatim Open Problem Statement

From `arXiv:1101.1449v1` (`conclusion.tex`, `L69–79`, Section 6 "Conclusion"):

> "Finally, we point out a lesser open problem. The main axiom for our new theory $V\#L$ asserts that integer matrix powers exist, where integers are represented in binary. As explained at the end of Section \ref{s:newClasses} integer matrix powering is complete for the complexity class $DET$ even when restricted to 0-1 matrices, because the binary case is $AC^0$-reducible to the 0-1 case. It would be interesting to investigate whether the nontrivial reduction (see \cite{Fontes09}) can be proved correct in the base theory $VTC^0$, so that $V\#L$ could equivalently be axiomatized by the axiom for the 0-1 case rather than the binary case."

Supporting context in `new_theories.tex` (`L341–346`, Definition `d:VNumL`) and `old_theories.tex` (`L356–360`, Section `s:newClasses`):

> "**Definition (`d:VNumL`):** The theory $V\#L$ has vocabulary $\LtwoA$ and axioms those of $VTC^0$ and the $\Sigma_1^B$ formula $\exists Y {\le} t \; \delta'_{\PowSeqZ}(n,k,X,Y)$ for a suitable bounding term $t$."
>
> "Although $\PowZ(n,k,X)$ allows the entries of the matrix $X$ to be arbitrary binary integers, it turns out that the function is still complete for $DET$ when the argument $X$ is restricted to matrices with entries in $\{0,1\}$ (see for example the proof of Lemma 16 in \cite{Fontes09})."

## Origin Year & Relevance to P vs. NP

- **Origin year:** 2010 (*CSL 2010*, `LNCS 6247`; `arXiv:1101.1449v1` 2011; *LMCS* `8(1:25)` 2012) — **16 years old**.
- **Relevance to P vs. NP / Proof Complexity:** Bounded reverse mathematics calibrates the exact logical strength of subsystems of $V^1$ (corresponding to $P$ and Extended Frege) needed to prove matrix-algebraic and counting-logspace principles in $DET \subseteq NC^2 \subseteq P$. Determining whether the $0$-$1$ matrix-powering axiom over $VTC^0$ already captures full binary-integer matrix powering eliminates an apparent binary-weight axiomatic strengthening in $V\#L$.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-01`
- **Local catalog & novelty tools:** `ls targets/` (`0` matches for `1101.1449`, `1001.1960`, `fontes`, `vsharpl`), `.venv/bin/python tools/novelty_grep.py "V#L" "0-1 case" "Formal Theories for Linear Algebra" "Fontes09"` (`0` matches in open-math targets), `.venv/bin/python tools/isitsolved_watch.py query "V#L"` (`0` matches), `.venv/bin/python tools/isitsolved_watch.py query "0-1 matrix"` (`0` matches).
- **Published VoR & citing literature (`2010–Nov 2026`):** Verified open-access *LMCS* VoR (`doi:10.2168/lmcs-8(1:25)2012`, `https://lmcs.episciences.org/716/pdf`) and `Fontes09` (`arXiv:1001.1960`, `parityLnumberL.tex` `L342–437`); inspected all `53` OpenAlex citers of `10.2168/lmcs-8(1:25)2012` (including `Tzameret–Cook 2021` `arXiv:1811.04313` / *JACM*, `Lê 2014` PhD thesis `hdl:1807/94486`, `Cook` festschrift 2023, and `APAL 2026` `10.1016/j.apal.2026.103852`) plus Google web search. None prove the equivalence of the `0-1` matrix-powering axiom and the binary-integer matrix-powering axiom for $V\#L$ over $VTC^0$.
- **Scope note:** Rather than formalizing Fontes' nondeterministic logspace Turing-machine branching simulation (`Claim claim:ZMPcomplnL` in `arXiv:1001.1960` `L342–437`), our proof in `PROOF.md` exhibits an explicit, elementary $FAC^0$-definable layered `0-1` graph reduction $(n,k,X) \mapsto (N, k(m+1), M)$ and proves its correctness completely in $\overline{VTC^0}$ (conservatively $VTC^0$), directly establishing that $V\#L$ is equivalently axiomatized by the `0-1` case over $VTC^0$.

## Settlement Status

- **Resolved (`PROOF.md`, `verify.py`):** **YES** — $VTC^0$ together with the binary-integer matrix-powering axiom restricted to $\{0,1\}$-valued matrices ($V\#L_{01}$) proves the unrestricted binary-integer matrix-powering axiom of $V\#L$, so $V\#L = V\#L_{01}$ (same theorems over $\LtwoA$).
- **Verification & Audit Receipts:** [`verify.py`](verify.py) (Suites 0–3 `PASS`, AST-clean, exit 0), [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`[1/3]`–`[3/3]` `ALL INDEPENDENT CHECKS PASSED`, AST-clean, exit 0; [`notes/check-check-2.md`](notes/check-check-2.md)), blind Pro Gate 3 audit PASS on Pass 1 with zero blocking defects ([`notes/audit-attack-1.md`](notes/audit-attack-1.md)), Gate 2 novelty audit ([`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md)), and specialist 2010–Nov 2026 prior-art & *LMCS* 2012 VoR audit ([`notes/watch-1-prior-art.md`](notes/watch-1-prior-art.md)).
