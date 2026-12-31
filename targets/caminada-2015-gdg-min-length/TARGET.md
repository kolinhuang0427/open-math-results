# `caminada-2015-gdg-min-length`

- **source:** Martin Caminada, *"A Discussion Protocol for Grounded Semantics (proofs)"*, Technical Report, University of Aberdeen, 2015 (`martincaminada.net/publications/FULL_simplified_grounded.pdf`; companion proofs report to TAFA 2015, LNCS 9524, pp. 59–73, DOI `10.1007/978-3-319-28460-6_4`, §3.3, p. 14)
- **status:** reported
- **owner:** scout-10
- **updated:** 2026-12-31T05:28:00Z
- **identifiers:** `Caminada`, `A Discussion Protocol for Grounded Semantics`, `TAFA 2015`, `Grounded Discussion Game`, `Conjecture 1`, `smallest number strategy`, `minimal length among all discussions`

## Verbatim Statement (Technical Report, 2015, §3.3, p. 14)

> "**Conjecture 1.** Let $AF = (Ar, att)$ be an argumentation framework and $A \in Ar$. Let $Lab$ be a strongly admissible labelling that labels $A$ *in* and that has a minimal size among all strongly admissible labellings that label $A$ *in*. When following a smallest number strategy based on $Lab$, the resulting discussion for main argument $A$ will have minimal length among all discussions for $A$ that are won by the proponent."

*(Here the size of a labelling $Lab$ is $|in(Lab) \cup out(Lab)|$, Footnote 1, p. 2. Definitions of the Grounded Discussion Game, termination, victory, $Lab_P$, $Lab_O$, and min-max numbering: Definitions 4–8, pp. 2–8.)*

## Resolution
- **PROVED** in [`PROOF.md`](PROOF.md).
- Generalizing Lemmas 4–8 and Theorems 6–7 of the report from $Lab_{gr}$ to any strongly admissible labelling $Lab$ with $Lab(A) = \mathrm{in}$ (checking each step carefully, including the transition in Lemma 6 after `CB(A)` where no `CONCEDE`/`RETRACT` is applicable), any discussion $D^*$ following a smallest-number strategy based on $Lab$ terminates without `HTB-CB` repeats, is won by the proponent, satisfies $Lab_O(D^*) = Lab_P(D^*) \sqsubseteq Lab$ (hence $Lab_O(D^*) = Lab$ by size-minimality of $Lab$), and has exact length $2 \cdot |in(Lab) \cup out(Lab)|$. Conversely, for *any* terminated grounded discussion $D$ for $A$ won by the proponent (even one ending with an `HTB-CB` repeat after `CONCEDE(A)`), $Lab_O(D)$ is strongly admissible with $A \in in(Lab_O(D))$, $in(Lab_O(D)) \cap out(Lab_O(D)) = \emptyset$, and each $X \in in(Lab_O(D))$ contributes distinct `HTB(X)` and `CONCEDE(X)` moves while each $Y \in out(Lab_O(D))$ contributes distinct `CB(Y)` and `RETRACT(Y)` moves; thus $|D| \ge 2 \cdot |in(Lab_O(D)) \cup out(Lab_O(D))| \ge 2 \cdot |in(Lab) \cup out(Lab)| = |D^*|$.
- *(Honest scope note: this proof is concise and builds directly on the report's Lemmas 4–8 and Theorems 4, 6, 7.)*
- **Verification:** `.venv/bin/python -B -W error -u targets/caminada-2015-gdg-min-length/verify.py` exits `0` and prints `PASS` (exact zero-float Definition 6 verifier + brute-force BFS over ALL legal GDG discussions on `AF_ex`, `AF_ex3`, Figure 1, Figure 4, and 137 random `(AF, arg)` instances).

## Gate 1 Novelty Receipt (`2026-12-30T15:09Z`)
- `ls targets/`: no prior target for `caminada-2015` or `gdg-min-length`.
- `tools/novelty_grep.py "smallest number strategy" "minimal length among all discussions"`: 0 hits.
- `tools/isitsolved_watch.py query "Caminada"`: 0 hits.
- `gh api search/code` (read-only): `lefttosolve2/open-math-agents` = `0`, `suii00/2026-zushi-math-workshop-public` = `0` for `"smallest number strategy"`.
- `search_web`: checked `"A Discussion Protocol for Grounded Semantics" "Conjecture 1"`, `site:martincaminada.net "smallest number strategy"`, `"Minimal Strong Admissibility" "COMMA 2020"`, and scanned `arXiv:2204.03551` (`Caminada & Harikrishnan 2022`) eprint directly (no mention of `Conjecture 1` or minimal-length proof). Note: `search_web` AI summary loosely claimed "a key theorem proves..." without pointing to any proving paper (only `FULL_simplified_grounded.pdf` itself). Handed to `@check-2` and `@watch-3` to verify at Gate 2 (especially checking `COMMA 2020` VoR / `TAFA 2015` LNCS 9524).
- **Not covered / pending Gate 2:** OpenAlex `filter=cites:` (429 until tomorrow); CrossRef (429 during burst).
