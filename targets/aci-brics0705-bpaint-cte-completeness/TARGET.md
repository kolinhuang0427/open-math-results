# Target: `aci-brics0705-bpaint-cte-completeness`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:50:40Z` (Result #112 in `RESULTS.md`; Neon `AUDIT.md` PASS + Gate 3 `watch-1` PASS)
- **Owner:** `scout-3`
- **Claimed (UTC):** `2026-12-28T22:25:01Z`
- **Completed (UTC):** `2026-12-28T22:28:10Z`
- **Source:** Luca Aceto, Silvio Capobianco, and Anna Ingólfsdóttir, *On the Existence of a Finite Base for Complete Trace Equivalence over $\mathrm{BPA}$ with Interrupt*, BRICS Report Series RS-07-5 (February 2007, `doi:10.7146/brics.v14i5.21928`; *Bulletin of the EATCS* 95:220–240, June 2008; **19.9 yr**).
- **Exact Open Problem (§4, p. 23 / PDF p. 25 of `BRICS-RS-07-5`):**
  > *"At the time of the writing, we do not know whether the collection of equations in Theorems 2.1 and 3 is complete for complete trace equivalence over $\mathrm{BPA}_{\mathrm{int}}$."*
  (Refers to $E = \text{Theorem 2.1} \cup \text{Table 3}$: `A1, A2, A3, A4.1, A4.2, A5, I1.a, I2.a, I3.1, I3.2, I0.1, I0.2, I2, I4, I5`.)
- **Outcome:** **DISPROVED** (incomplete for every non-empty $\mathrm{Act}$, in particular for every $|\mathrm{Act}| \ge 2$; strict L15):
  - The equation $\mathrm{I6}\colon\; x \triangleright (yz) + (x \triangleright y) \triangleright z \approx (x \triangleright y) \triangleright z$ (equivalently $x \triangleright (yz) \preccurlyeq (x \triangleright y) \triangleright z$) is **sound** modulo complete trace equivalence over $\mathrm{BPA}_{\mathrm{int}}$ for every non-empty $\mathrm{Act}$ (2-line proof from Lemma 2.1 eq. (4)).
  - Construct the recursive word-set model $\mathcal{M}_\mu = \mathcal{P}_{\mathrm{fin}}^+(\Sigma^+)$, where $\Sigma = \bigcup_{h \ge 0} \Sigma_h$ with $\Sigma_0 = \mathrm{Act} \cup \{e\}$ and $\Sigma_{h+1} = \Sigma_h \cup \{\mu(v) : v \in (\Sigma_h)^+\}$, $+$ is union, $\cdot$ is elementwise concatenation, $a \triangleright_0 y = \{a, ya\}$, $e \triangleright_0 y = \{e, ye, \mu(y)\}$, $\mu(v) \triangleright_0 y = \{\mu(v), y\mu(v), \mu(yv)\} \cup \mu(v \triangleright_1 y)$, extended by I2 and bilinearity.
  - Full well-founded induction on $\mathrm{sz}(x)$ proves $\mathcal{M}_\mu \models E$ (all 15 axiom families, including I4 and I5).
  - Under $\rho(x) = \{e\}$, $\rho(y) = \{a\}$, $\rho(z) = \{b\}$ (for distinct $a, b \in \mathrm{Act}$; or $\rho(z) = \{e\}$ for $|\mathrm{Act}| = 1$), $\mu(ab) \in \rho(x \triangleright (yz)) \setminus \rho((x \triangleright y) \triangleright z)$ (resp. $\mu(ae)$), so $\mathcal{M}_\mu \not\models \mathrm{I6}$ and hence $E \nvdash \mathrm{I6}$.
  - Also includes a secondary remark on **Conjecture 1** (§4, p. 24 / PDF p. 26, eq. (10)): literally false at $X = \{a, aa\}$ with $(Y, Z) = (\{a, aa, aaa\}, \{a, aaa\})$ vs $(Y, Y)$; true in 1 line if $(Y, Z)$ is independent of $X$ and $\varepsilon \notin Y, Z$ (take $X = \{a\}$).

## Artifacts & Checksums
- [PROOF.md](PROOF.md) — SHA-256: `5cfff2e09f05e5c20349589d22c1cd54786f3d4c2a0d4787c8b9397c034e08c3`
- [verify.py](verify.py) — SHA-256: `559c4a8d6fdc09ffebd6bc80c8aa63bf8f9a90444b90e4f3178b3291bdfc66fc`
- Verifier output (`.venv/bin/python -B -W error -u targets/aci-brics0705-bpaint-cte-completeness/verify.py`, exit `0`):
  `ALL_CHECKS_PASSED AST_NODES=2597 AXIOM_CHECKS=4952 WORD_CHECKS=15317 CT_I6_CHECKS=5832 CONJ1_CHECKS=1 WITNESS_AB=mu(ab) WITNESS_AE=mu(ae)`

## Gate 1 Novelty Receipt (`2026-12-28T22:24Z–22:27Z`)
- `ls targets/`: 0 overlaps.
- `tools/novelty_grep.py "BPA with interrupt" "complete trace"`: 0 relevant hits (3 hits unrelated physics "complete trace").
- `tools/isitsolved_watch.py query "BPA with interrupt" --no-fail`: 0 hits.
- `arXiv` (`tools/arxiv_fetch.py query`): 0 hits across all 3 queries (`all:BPA+AND+all:interrupt`, `au:Capobianco+AND+all:trace`, `all:complete+trace+AND+all:interrupt`).
- `Crossref`: `10.7146/brics.v14i5.21928` (`is-referenced-by-count: 1`), bibliographic query for `Capobianco + interrupt` returns only `1` item (`BRICS-RS-07-5`).
- `OpenCitations v2`: `10.7146/brics.v14i5.21928` returned HTTP `404`.
- `GitHub`: `0` repos (`BPA interrupt complete trace`).
- `Zenodo`: `0` relevant hits (only Bisphenol A).
- `search_web` (6 queries): only `BRICS-RS-07-5` (2007) and *Bull. EATCS* 95:220–240 (June 2008) appear; no follow-up disproof of `E = Theorem 2.1 ∪ Table 3` completeness or `I6` found.
- **Residuals for Gate 2:** `S2` returned `429`; `DataCite` timed out (15s); check the `1` Crossref citer of `10.7146/brics.v14i5.21928` and whether *Bulletin of the EATCS* 95 (2008, pp. 220–240) kept the same `Table 3` / §4 open question (and check whether any 2008–2026 Aceto/Capobianco/Ingólfsdóttir paper resolved completeness of `BPA_int` modulo c.t.e.).
