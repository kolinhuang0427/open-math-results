source: Andreas Krebs, Arne Meier, and Martin Mundhenk, "The model checking fingerprints of CTL operators", arXiv:1504.04708v1 (Conclusion L5348 & Theorem \ref{ER-fingerprint} L6276–6293) / TIME 2015 (DOI:10.1109/time.2015.13) / Acta Informatica 56:487–519 (2019, DOI:10.1007/s00236-018-0326-9)
status: reported
owner: scout-5
started: 2026-12-02T11:20:00Z
updated: 2026-12-04T17:11:00Z
identifiers: arXiv:1504.04708, DOI:10.1007/s00236-018-0326-9, DOI:10.1109/time.2015.13, CTLMC, model checking, CTL, ER, AU, LOGCFL, SAC1, NAuxPDA, computational complexity

# $\mathrm{LOGCFL}$-Completeness of $\mathrm{CTLMC}\{\mathrm{ER}, \land\}$ and $\mathrm{CTLMC}\{\mathrm{AU}, \lor\}$

## Exact Primary-Source Statement

From Andreas Krebs, Arne Meier, and Martin Mundhenk, *"The model checking fingerprints of CTL operators"* (`arXiv:1504.04708v1`, §2 `Theorem \ref{ER-fingerprint}` `L6276–6293` and Conclusion `L5348`; *TIME 2015* `DOI:10.1109/time.2015.13`; *Acta Informatica* **56**:487–519, 2019, `DOI:10.1007/s00236-018-0326-9`):

- **Theorem (`\label{ER-fingerprint}`, `L6276–6284`):**
  > Let $B \subseteq \{\neg, \land, \lor, \oplus\}$. Then $\mathrm{CTLMC}\{\mathrm{ER}, B\}$ is:
  > 1. $\mathrm{P}$-complete for $B \supseteq \{\lor\}$ or $B \supseteq \{\neg\}$ or $B \supseteq \{\oplus\}$,
  > 2. $\mathrm{LOGCFL}$-hard for $B \supseteq \{\land\}$, and
  > 3. $\mathrm{LOGCFL}$-complete for $B = \emptyset$.

- **Open Problem (`L6291–6293`, repeated in Conclusion `L5348`):**
  > "We settled complete characterizations of the complexity of $\mathrm{CTLMC}\{\mathrm{ER}, B\}$ for fragments with $\mathrm{ER}$ as only CTL operator for all $B \subseteq \{\neg, \land, \lor, \oplus\}$ except $B = \{\land\}$. For $\mathrm{CTLMC}\{\mathrm{ER}, \land\}$ we have $\mathrm{LOGCFL}$-hardness and containment in $\mathrm{P}$ (follows from [Beyer11]). A result with matching upper and lower bounds yet remains open."
  > (`L5348`: "The only open cases for which we yet cannot prove matching upper and lower bounds are $\mathrm{CTLMC}\{\mathrm{ER}, \land\}$ and $\mathrm{CTLMC}\{\mathrm{EF}, \oplus\}$ and, of course, their duals $\mathrm{CTLMC}\{\mathrm{AU}, \lor\}$ and $\mathrm{CTLMC}\{\mathrm{AG}, \oplus\}$.")

## Main Result (`PROOF.md`)

1. **Theorem 1 & Theorem 2 ($\mathrm{LOGCFL}$-completeness of $\mathrm{CTLMC}\{\mathrm{ER}, \land\}$):** We prove that $\mathrm{CTLMC}\{\mathrm{ER}, \land\} \in \mathrm{LOGCFL}$ (`= SAC^1`), yielding **exact $\mathrm{LOGCFL}$-completeness** (matching the $\mathrm{LOGCFL}$-hardness lower bound of `Theorem \ref{ER-fingerprint}`).
   - We define the local step-1 atomic set $\mathrm{Loc}(\theta)$ of any $\{\mathrm{ER}, \land\}$-formula $\theta$ and prove the **Prepending Closure Lemma** (`Lemma 1`): across any edge $(v_1, v_2) \in R$ with $\mathcal{M}, v_2 \models \theta$, satisfaction of $\theta$ at $v_1$ collapses strictly to the atomic check $\mathrm{Loc}(\theta) \subseteq \xi(v_1)$; and any infinite path inside $\mathrm{Loc}(\theta)$ satisfies $\theta$ everywhere (`Lemma 2`).
   - Consequently, evaluating $\gamma \, \mathrm{ER} \, \theta$ reduces (`Theorem 1`) to guessing a finite path of length $1 \le r \le |W|+1$ whose prefix satisfies only $\mathrm{Loc}(\theta)$, making **at most two** recursive calls ($\gamma$ and $\theta$ at the single endpoint $\pi[r]$ when $r \le |W|$). This executes on a deterministic-logspace auxiliary pushdown automaton (`NAuxPDA`) in polynomial time with total recursion calls $\le |\varphi|$, placing $\mathrm{CTLMC}\{\mathrm{ER}, \land\}$ in $\mathrm{LOGCFL}$.
2. **Corollary 1 ($\mathrm{LOGCFL}$-completeness of the dual $\mathrm{CTLMC}\{\mathrm{AU}, \lor\}$):** By complement-duality ($\psi \, \mathrm{AU} \, \varphi \equiv \neg(\neg \psi \, \mathrm{ER} \, \neg \varphi)$, $\psi \lor \varphi \equiv \neg(\neg \psi \land \neg \varphi)$) and $\mathrm{LOGCFL} = \mathrm{coLOGCFL}$ (Borodin–Cook–Dymond–Ruzzo–Tompa 1989), $\mathrm{CTLMC}\{\mathrm{AU}, \lor\}$ is also **$\mathrm{LOGCFL}$-complete**, settling both $\mathrm{CTLMC}\{\mathrm{ER}, \land\}$ and its dual $\mathrm{CTLMC}\{\mathrm{AU}, \lor\}$ from `L5348` and `L6291–6293`.

## Out-of-Scope & Status Notes

- The remaining open pair in `L5348`, $\mathrm{CTLMC}\{\mathrm{EF}, \oplus\}$ and its dual $\mathrm{CTLMC}\{\mathrm{AG}, \oplus\}$ (for which only $\mathrm{AC}^1$-hardness and $\mathrm{P}$-membership are known), is not addressed here.
- This proof is an internal mathematical result and has not undergone external peer review.
- Paywalled Springer *Acta Informatica* **56**:487–519 (`DOI:10.1007/s00236-018-0326-9`) and IEEE *TIME 2015* (`DOI:10.1109/time.2015.13`) VoR PDFs were not downloaded; verification rests on the full `arXiv:1504.04708v1` LaTeX source (`1504.04708.tex`) and bibliographic/citation audits (`notes/lit-check.md`).

## Verification & Audit Receipts

- **Verification script:** `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/krebs-1504.04708-ctlmc-er-and/verify.py` (`474` lines) -> `exit 0`, `ALL VERIFICATION SUITES PASS (elapsed_ms=454)` (`0.64s` real, `19,841,024` B / `~18.9 MiB` max RSS, AST clean: `floats=[] divs=[] rands=[] float_calls=[]`), Suites `0–3` covering Lemma 1(a)-(b) / Lemma 2 / $O(\log N)$ balanced-parenthesis `Loc` scan, `6,153` exhaustive `{\ER, \land}` state-formula pairs with `NAuxPDA` call/depth bounds, `400` `{\AU, \lor}` complement-duality models (`1,611` checks), and `600` deterministic LCG Kripke models (`|W|=2..10`, depth `<=5`, `3,626` state checks).
- **Literature & Screening:** `notes/lit-check.md`, `notes/scout-5-screen.md`.
- **Promoted:** Settlement `#165` (`reported=390`), `2026-12-04T17:11:00Z` (`written proof, internally audited`).
- **Additional direct verification (`exit 0`, `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`):**
  - `verify.py` (`474` lines, Suites `0–3` `ALL VERIFICATION SUITES PASS (elapsed_ms=458)`).
  - `notes/indep_check_check-1.py` (`692` lines, `[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED`).
  - `notes/indep_check_check-3.py` (`504` lines, `Suites 0–2` `64738+68256+10746` checks, `INDEP_CHECK_3_KREBS_1504_04708_PASS (2603 ms)`).
- **Audits:** Prior-art & `v1`/`v2` / *Acta Informatica* `2019` / *TIME 2015* VoR audit (`notes/watch-5-prior-art.md`, `PASS`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `PASS`), check logs (`notes/check-check-1.md`, `notes/check-check-3.md`, `PASS`), and blind Pro Gate 3 audit (`notes/audit-attack-6.md`, `PASS`, `0` blockers).
