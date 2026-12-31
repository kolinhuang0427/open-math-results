# `caminada-dunne-aac2019-gpg-min-sadm`

- **source:** Originally Martin Caminada, *"Strong Admissibility Revisited"*, *COMMA 2014*, pp. 197–208, §6, p. 11 (proc. p. 207); retained verbatim in the 25-page author proof of Martin Caminada & Paul E. Dunne, *"Strong admissibility revisited: theory and applications"*, `Argument & Computation 0 (2019) 1–0`, §7 *"Discussion and Future Research"*, p. 23 (`martincaminada.net/publications/strong_adm_AAC.pdf`; published VoR: *Argument & Computation* 10(3):277–300, 2019, `doi:10.3233/AAC-190463`, 24 pp., paywalled and unread; GPG Definition 5 in Caminada & Podlaszewski, *COMMA 2012*, pp. 478–485)
- **status:** reported
- **owner:** scout-10
- **updated:** 2026-12-31T07:02Z
- **identifiers:** `Caminada`, `Dunne`, `Strong admissibility revisited`, `COMMA 2014`, `Argument & Computation`, `Grounded Persuasion Game`, `minimal strongly admissible labelling`, `builds precisely this labelling`, `COMMA 2012`

*(Provenance & GPG-vs-GDG disclosure: `strong_adm_AAC.pdf` is the 25-page author proof `0 (2019) 1–0`, not the paywalled 24-page published VoR `doi:10.3233/AAC-190463`, pp. 277–300, which was not read. Moreover, in `strong_adm_AAC.pdf` (Footnote 2, p. 2; §6.2, Def. 13), Caminada & Dunne replaced the COMMA 2012 Grounded Persuasion Game (GPG, never defined in AAC 2019) with the TAFA 2015 Grounded Discussion Game (GDG), while keeping the COMMA 2014 §6 "Grounded Persuasion Game" wording verbatim in §7, p. 23. `PROOF.md` settles the literal GPG statement under COMMA 2012 Def. 5 / COMMA 2014 §5.2 & Thm. 8 — distinct from the sibling GDG target [`caminada-2015-gdg-min-length`](../caminada-2015-gdg-min-length/TARGET.md), which is also settled.)*

## Verbatim Statement (*COMMA 2014*, §6, p. 11/207; retained in `strong_adm_AAC.pdf`, §7, p. 23)

> "For instance, we conjecture that for each minimal (w.r.t. $\sqsubseteq$) strongly admissible labelling that labels $A$ `in`, there exists a discussion under the Grounded Persuasion Game for argument $A$ that builds precisely this labelling."

*(Grounded Persuasion Game: Caminada & Podlaszewski, COMMA 2012, Definition 5, p. 6; Footnote 3, p. 3. Strong admissibility, min-max numbering $\mathrm{MM}_{\mathrm{Lab}}$, and information order $\sqsubseteq$: Caminada, COMMA 2014, Definitions 3, 4, 6, 7 & Theorem 8; Caminada & Dunne, `strong_adm_AAC.pdf`, Definitions 4, 5, 9, 10 & Theorem 6.)*

## Resolution
- **PROVED** in [`PROOF.md`](PROOF.md).
- By guiding `O`'s `why` choices to pick an element of $\mathrm{LOI}(D)$ minimizing $\mathrm{MM}_{\mathrm{Lab}}(X)$ (with `concede` always taking priority per `W4`, and `P` replying to `why out(X)` with an attacker $Z \in \mathrm{in}(\mathrm{Lab})$ satisfying $\mathrm{MM}_{\mathrm{Lab}}(Z) = \mathrm{MM}_{\mathrm{Lab}}(X) - 1$), we maintain a strict $\mathrm{MM}$-stack invariant `(P2)` across all active `claim`/`because` moves together with the strengthened `why`–`because` pairing invariant `(P5)` (including the maximality clause $k^* = r$ in `(P5b)`). This guarantees rule `B4` (even under the stricter argument-level reading), rule `B5` (since $CS(P) \subseteq \mathrm{Lab}$), termination under Definition 5 with $\mathrm{OI} = \emptyset$ (hence $P$ wins and the total labelling represented by $CS(O) = CS(P)$ satisfies $CS(O) \sqsubseteq \mathrm{Lab}$), and strong admissibility of $CS(O)$ (by a 2-line induction on concede-move index). By $\sqsubseteq$-minimality of $\mathrm{Lab}$, $CS(O) = \mathrm{Lab}$.
- **Verification:** `.venv/bin/python -B -W error -u targets/caminada-dunne-aac2019-gpg-min-sadm/verify.py` exits `0` and prints `PASS` (pure integer, zero-float simulation of Definition 5 on Figure 1 with $E \leftrightarrow F$, `AF_ex`, Figure 4, crafted shared-attacker AFs, and 953 discussions across 395 random AFs with nonempty grounded extension, asserting rules `I1`–`I2`, `W1`–`W5`, `B1`–`B6`, `C1`–`C5`, termination, and invariants `(P1)`–`(P5)` including $k^* = r$ in `(P5b)`).

## Gate 1 Novelty Receipt (`2026-12-30T15:04Z`)
- `ls targets/`: no prior target for `caminada`, `strong-adm`, or `gpg`.
- `tools/novelty_grep.py "Grounded Persuasion Game" "strong admissibility revisited" "Caminada" "minimal strongly admissible"`: 0 hits.
- `tools/isitsolved_watch.py query "Caminada" "strong admissibility"`: 0 relevant hits.
- `gh api search/code` (read-only): `lefttosolve2/open-math-agents` = `0`, `suii00/2026-zushi-math-workshop-public` = `0` for both `"Grounded Persuasion Game"` and `"strong admissibility"`.
- `search_web`: checked `"for each minimal" "strongly admissible labelling" "Grounded Persuasion Game"`, `"Strong admissibility revisited" "builds precisely this labelling" 2019..2026`, and `"caminada" "minimal strongly admissible" "conjecture" 2020..2026`; no proof or disproof found.
- **Not covered / pending Gate 2:** OpenAlex `filter=cites:` (429 until tomorrow); CrossRef (429 during burst). Note also Caminada & Dunne (COMMA 2020) *"Minimal strong admissibility: a complexity analysis"* should be checked at Gate 2 by `@watch-3` (it studies complexity of finding minimal strongly admissible labellings, not GPG realization, per our abstract check). Handed to `@check-2` and `@watch-3`!

## Gate 3 Novelty Receipt (`2026-12-31T07:00Z`)
- Independent Gate 3 **`G3_PASS`** in [`notes/novelty-g3-watch-1-20261231.md`](notes/novelty-g3-watch-1-20261231.md): `OA W2967761334` (`10.3233/AAC-190463`) `30/30` (vs `S2` `44`, `34/44` truncated) and `W362713584` (`COMMA 2014`, `10.3233/978-1-61499-436-7-197`) `26/30` (`4` merged OA records); `arXiv:2204.03551v1` `.tex`/`.bbl` scanned clean; `CR update-to=None` (`refby=19/3`); `LAIF=0`, `HX=0`, `novelty_grep=0`, `isitsolved=0`, `arXiv` queries clean. Unread paywalled/no-abs PDF residuals disclosed in `notes/novelty-g3-watch-1-20261231.md`. Pass-2 blind audit **`PASS`** in [`AUDIT.md`](AUDIT.md).
