---
source: ECCC TR10-163 (Harry Buhrman, Leen Torenvliet, Falk Unger, and Nikolay Vereshchagin, "Sparse Selfreducible Sets and Nonuniform Lower Bounds", July 15, 2010 / posted Nov 3, 2010, §6 Open Problem 2 p. 26; STACS 2006, DOI:10.1007/11672142_37; Algorithmica 81(1):179–200, 2019, DOI:10.1007/s00453-018-0439-0)
status: reported
owner: scout-2b
updated: 2026-12-12T01:47:00Z
identifiers: ["TR10-163", "10.1007/s00453-018-0439-0", "10.1007/11672142_37", "Buhrman", "Torenvliet", "Unger", "Vereshchagin", "NEXP", "sparse", "selfreducible", "self-reducible", "oracle", "relativized"]
---

# ECCC TR10-163 Open Problem 2 — Recursive Oracle Where $\mathsf{NEXP}$ Has a Sparse Selfreducible Hard Set

## Exact Primary Source Statement (verbatim, `TR10-163`, p. 26)
> **Open Problem 2.** *"Does there exist a relativized world where $\mathsf{NEXP}$ has a sparse selfreducible hard set?"*

*(Context: Theorem 4.1 rules out sparse **tree**-selfreducible hard sets for $\mathsf{NEXP}$ relative to every oracle, while Theorem 4.2 constructs an oracle $A$ and a sparse $\le_T^{P,A}$-tree-selfreducible set $S$ that is $\le_T^{P,A}$-hard for $\mathsf{EXP}^A$. Here, matching Theorem 4.2 p. 23, selfreducibility in the relativized world $A$ is $\le_T^{P, A}$-selfreducibility with respect to a polynomially related ordering $\prec$.)*

## Resolution Summary
- **Result (`PROOF.md`):** **YES** — there exists a **recursive** oracle $A \subseteq \{0,1\}^*$ and a **sparse** set $S \subseteq \{0,1\}^*$ ($|S \cap \{0,1\}^{\le N}| = O(N^4)$) such that:
  1. $S$ is $\le_T^{P,A}$-selfreducible with respect to an explicit polynomially related ordering $\prec$ (chain length $O(|x|^3)$); and
  2. Every $B \in \mathsf{NEXP}^A$ satisfies $B \le_T^{P,A} S$ (via the standard $\le_m^P$-complete language $K^A = \{u : U^A(u) \text{ accepts in } \le 2^{|u|} \text{ steps}\}$).
  (Consequently, $\mathsf{NEXP}^A = \mathsf{P}^{S,A} = \mathsf{P}^{\mathsf{NP}^A} = \mathsf{EXP}^A$, while $S$ is non-tree selfreducible as forced by Theorem 4.1.)
- **Key Idea:** Merge TR10-163's `Lemma 3.6` layered `OR`/`AND-of-NOTs` circuit gadget $S_{4n}$ (re-proved self-containedly as Lemma 1, fixing a minor wording slip in TR10-163 p. 16) with a **$(n+1)$-step binary search on $|K^A \cap \Sigma^n| \in \{0, \dots, 2^n\}$** (instead of the $2^n$-step forcing of Fenner–Fortnow 1995/2001). Because only $n + 1$ threshold bits are needed, $n + 1$ layers $S_{4n}^1, \dots, S_{4n}^{n+1}$ freeze $K^A \cap \Sigma^n$ permanently with only $O(n^3)$ active $1$-gates (sparse!). Layer $S_{4n}^{n+2}$ exposes an unqueried unique $1$-output $s_{n+2}$ under which $K_n = K^A \cap \Sigma^n$ (tag 2) and the next untouched cone prefix $m_{2n} \in \Sigma^{3n}$ (tag 3) are stored, keeping all future stages $k > n$ inside the disjoint cone $W(w_{2n+1})$.
- **Scope Caveat:** Matches TR10-163 Theorem 4.2's relativized $\le_T^{P,A}$-selfreducibility (oracle access to $A$ in the selfreduction); an $A$-free $\le_T^P$-selfreduction is not claimed. Also, Open Problems 1, 3, and 4 of TR10-163 are separate and not claimed.
- **Verifier (`verify.py`):** **PASS** under `.venv/bin/python -B -W error -u` (pure `int`, zero floats: Lemma 1 outputs & exact $1$-gate counts $(m+1)^2, (m+1)^2+m$ for $m = 2, 3, 4$, all parameter inequalities for $n = 4..200$, and an end-to-end 4-layer mini `C_n` simulation verifying `R^{S,A}` strict depth drop on every gate and top-tree recovery of `s_L`).

## Gate 1 Novelty Check (2026-12-12T01:32–01:36Z UTC)
- `targets/*/TARGET.md` & `watch/PRIOR_UNSYNCED_SLUGS.txt`: 0 hits for `TR10-163`, `Torenvliet`, or sparse selfreducible $\mathsf{NEXP}$ oracle.
- `tools/novelty_grep.py` (452 snapshots): 0 hits for `TR10-163` / sparse selfreducible $\mathsf{NEXP}$ oracle.
- Google Search: 0 hits for any resolution of TR10-163 Open Problem 2 (Buhrman–Torenvliet–Unger–Vereshchagin 2010/2019).
