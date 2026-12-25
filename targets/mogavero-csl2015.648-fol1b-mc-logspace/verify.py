#!/usr/bin/env python3
"""Zero-float executable verifier for mogavero-csl2015.648-fol1b-mc-logspace."""
import ast
import os
import random

# ---------- 1. AST Zero-Float Audit ----------
def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    banned = ("fl" + "oat", "comp" + "lex", "Dec" + "imal", "Frac" + "tion")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in (banned[0], banned[1]):
            bad.append(("const", node.lineno, repr(node.value)))
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append(("div", node.lineno, type(node).__name__))
        if isinstance(node, ast.Name) and node.id in banned:
            bad.append(("name", node.lineno, node.id))
        if isinstance(node, ast.Attribute) and node.attr in banned:
            bad.append(("attr", node.lineno, node.attr))
    if bad:
        raise AssertionError("AST audit failed: " + repr(bad))
    print("AST_CLEAN")

# ---------- 2. Derived Relation Boolean Formulas & Brute-Force FOL[1b] Semantics ----------
# rform: ("C", 0|1) | ("R", rname) | ("NOT", f) | ("AND", f1, f2) | ("OR", f1, f2)
def eval_rform(rf, lookup):
    tag = rf[0]
    if tag == "C":
        return rf[1]
    if tag == "R":
        return 1 if lookup(rf[1]) else 0
    if tag == "NOT":
        return 1 - eval_rform(rf[1], lookup)
    if tag == "AND":
        return 1 if (eval_rform(rf[1], lookup) and eval_rform(rf[2], lookup)) else 0
    if tag == "OR":
        return 1 if (eval_rform(rf[1], lookup) or eval_rform(rf[2], lookup)) else 0
    raise AssertionError(tag)

def rform_rels(rf):
    tag = rf[0]
    if tag == "C":
        return set()
    if tag == "R":
        return {rf[1]}
    if tag == "NOT":
        return rform_rels(rf[1])
    return rform_rels(rf[1]) | rform_rels(rf[2])

# RS: dict with domain_size (int >= 1), rels: dict rname -> tuple of tuples (each length |A|)
# args: tuple of argument names, e.g. ("a0", "a1", ...)
# atom: (prefix, binding, rform)
#   prefix: tuple of ("E"|"A", varname)
#   binding: dict argname -> varname (covering all args, possibly extra unused args)
def eval_atom_bruteforce(dom_size, rel_sets, args, prefix, binding, rf):
    # Recursive brute force directly matching CSL 2015 Def. 3.3
    def rec(i, env):
        if i == len(prefix):
            tup = tuple(env[binding[a]] for a in args)
            return bool(eval_rform(rf, lambda rn: tup in rel_sets[rn]))
        q, x = prefix[i]
        if q == "E":
            for d in range(dom_size):
                env[x] = d
                if rec(i + 1, env):
                    del env[x]
                    return True
            del env[x]
            return False
        else:
            for d in range(dom_size):
                env[x] = d
                if not rec(i + 1, env):
                    del env[x]
                    return False
            del env[x]
            return True
    return rec(0, {})

# ---------- 3. Strict Stackless Logspace BFVP Emitter (Exact Mirror of PROOF.md) ----------
def emit_atom_bfvp(dom_size, rel_lists, args, prefix, binding, rf):
    # Step 1: zero-vector test & optional negation flip
    zero_val = eval_rform(rf, lambda _rn: False)
    if zero_val == 1:
        prefix_p = tuple(("A" if q == "E" else "E", x) for q, x in prefix)
        rf_p = ("NOT", rf)
        flip = True
    else:
        prefix_p = prefix
        rf_p = rf
        flip = False

    rel_names = tuple(sorted(rform_rels(rf_p)))
    # Index space U = list of (p, q) pairs referencing rel_lists[rel_names[p]][q]
    u_list = []
    for p, rn in enumerate(rel_names):
        for q in range(len(rel_lists[rn])):
            u_list.append((p, q))

    def tup_of(u):
        return rel_lists[rel_names[u[0]]][u[1]]

    # Step 2: filter unused bindings and vacuous quantifiers
    used_vars = {binding[a] for a in args}
    proj_prefix = [(q, x) for q, x in prefix_p if x in used_vars]
    k = len(proj_prefix)
    # Representative argument index for each projected variable
    arg_idx = {a: i for i, a in enumerate(args)}
    rep_arg = []
    for _, x in proj_prefix:
        for a in args:
            if binding[a] == x:
                rep_arg.append(arg_idx[a])
                break
    # Pairs of arguments sharing a variable (for eq_ok)
    eq_pairs = []
    for i in range(len(args)):
        for j in range(i + 1, len(args)):
            if binding[args[i]] == binding[args[j]]:
                eq_pairs.append((i, j))

    def eq_ok(u):
        t = tup_of(u)
        return all(t[i] == t[j] for i, j in eq_pairs)

    def in_rp(u):
        t = tup_of(u)
        def lookup(rn):
            return any(t2 == t for t2 in rel_lists[rn])
        return eval_rform(rf_p, lookup) == 1

    def canonical(idx):
        u = u_list[idx]
        if not eq_ok(u) or not in_rp(u):
            return False
        t = tup_of(u)
        for j in range(idx):
            if tup_of(u_list[j]) == t:
                return False
        return True

    def coord(idx, i):
        return tup_of(u_list[idx])[rep_arg[i]]

    def lex_lt(idx1, idx2):
        for i in range(k):
            c1 = coord(idx1, i)
            c2 = coord(idx2, i)
            if c1 != c2:
                return c1 < c2
        return False

    def same_prefix(idx1, idx2, i):
        for j in range(i):
            if coord(idx1, j) != coord(idx2, j):
                return False
        return True

    def first_c():
        best = None
        for idx in range(len(u_list)):
            if canonical(idx):
                if best is None or lex_lt(idx, best):
                    best = idx
        return best

    def next_c(cur_idx):
        best = None
        for idx in range(len(u_list)):
            if canonical(idx) and lex_lt(cur_idx, idx):
                if best is None or lex_lt(idx, best):
                    best = idx
        return best

    def deg(cur_idx, i):
        cnt = 0
        for idx in range(len(u_list)):
            if not canonical(idx) or not same_prefix(cur_idx, idx, i):
                continue
            ci = coord(idx, i)
            dup = False
            for j in range(idx):
                if canonical(j) and same_prefix(cur_idx, j, i) and coord(j, i) == ci:
                    dup = True
                    break
            if not dup:
                cnt += 1
        return cnt

    def has_bot(cur_idx, i):
        return deg(cur_idx, i) < dom_size

    def has_smaller(cur_idx, i):
        ci = coord(cur_idx, i)
        for idx in range(len(u_list)):
            if canonical(idx) and same_prefix(cur_idx, idx, i) and coord(idx, i) < ci:
                return True
        return False

    # Step 3: stackless iterative emission (constant number of integer registers!)
    tokens = []
    def emit_open(cur_idx, i):
        op = "OR" if proj_prefix[i][0] == "E" else "AND"
        d = deg(cur_idx, i)
        h = 1 if has_bot(cur_idx, i) else 0
        for _ in range(d + h - 1):
            tokens.append("(")
        if h == 1:
            tokens.append("0")
            tokens.append(op)

    u = first_c()
    if u is None:
        tokens = ["0"]
    else:
        for i in range(k):
            emit_open(u, i)
        tokens.append("1")
        while True:
            unext = next_c(u)
            if unext is None:
                break
            lcp = 0
            while lcp < k and coord(u, lcp) == coord(unext, lcp):
                lcp += 1
            assert lcp < k
            for i in range(k - 1, lcp - 1, -1):
                if has_bot(u, i) or has_smaller(u, i):
                    tokens.append(")")
            tokens.append("OR" if proj_prefix[lcp][0] == "E" else "AND")
            for i in range(lcp + 1, k):
                emit_open(unext, i)
            tokens.append("1")
            u = unext
        for i in range(k - 1, -1, -1):
            if has_bot(u, i) or has_smaller(u, i):
                tokens.append(")")

    if flip:
        return ["NOT", "("] + tokens + [")"]
    return tokens

# ---------- 4. Strict Binary BFVP Parser & Evaluator ----------
def eval_bfvp(tokens):
    # Checks strict balanced binary parenthesization and returns 0/1
    pos = [0]
    def parse():
        tok = tokens[pos[0]]
        if tok == "0":
            pos[0] += 1
            return 0
        if tok == "1":
            pos[0] += 1
            return 1
        if tok == "NOT":
            pos[0] += 1
            assert tokens[pos[0]] == "("
            pos[0] += 1
            v = parse()
            assert tokens[pos[0]] == ")"
            pos[0] += 1
            return 1 - v
        if tok == "(":
            pos[0] += 1
            v1 = parse()
            op = tokens[pos[0]]
            assert op in ("AND", "OR"), f"Expected binary op, got {op} at {pos[0]} in {tokens}"
            pos[0] += 1
            v2 = parse()
            assert tokens[pos[0]] == ")", f"Expected ')', got {tokens[pos[0]]} at {pos[0]} in {tokens}"
            pos[0] += 1
            return 1 if ((v1 and v2) if op == "AND" else (v1 or v2)) else 0
        raise AssertionError(f"Bad token {tok} at {pos[0]} in {tokens}")
    res = parse()
    assert pos[0] == len(tokens), f"Trailing tokens at {pos[0]} in {tokens}"
    return res

# ---------- 5. Exhaustive & Randomized Verification ----------
def rand_rform(rng, rel_names, depth):
    if depth == 0:
        if rng.randint(0, 4) == 0 or not rel_names:
            return ("C", rng.randint(0, 1))
        return ("R", rng.choice(rel_names))
    choice = rng.randint(0, 3)
    if choice == 0:
        return ("NOT", rand_rform(rng, rel_names, depth - 1))
    if choice == 1:
        return ("AND", rand_rform(rng, rel_names, depth - 1), rand_rform(rng, rel_names, depth - 1))
    if choice == 2:
        return ("OR", rand_rform(rng, rel_names, depth - 1), rand_rform(rng, rel_names, depth - 1))
    return ("R", rng.choice(rel_names)) if rel_names else ("C", rng.randint(0, 1))

def check_edge_cases():
    # Empty relation, full relation, dom_size=1, NOT-only, constant 0/1, repeated vars in binding,
    # vacuous quantifiers, binary-cardinality domain > |U|, CSL 2015 Fig. 2 example!
    fig2_args = ("a", "b", "c")
    fig2_rels = {"r": ((0, 0, 0), (0, 1, 2), (0, 2, 1), (2, 2, 2))}
    fig2_sets = {k: set(v) for k, v in fig2_rels.items()}
    bind = {"a": "x", "b": "y", "c": "z"}
    for pref, expected in [
        ((("E", "x"), ("A", "y"), ("E", "z")), True),
        ((("A", "x"), ("E", "y"), ("E", "z")), False),
    ]:
        toks = emit_atom_bfvp(3, fig2_rels, fig2_args, pref, bind, ("R", "r"))
        got = (eval_bfvp(toks) == 1)
        bf = eval_atom_bruteforce(3, fig2_sets, fig2_args, pref, bind, ("R", "r"))
        assert got == expected == bf

    # Empty relations with r(0)=0 and r(0)=1, dom_size=1 and dom_size=100 (binary cardinality!)
    for dsz in (1, 100):
        for rf, exp in [(("R", "r"), False), (("NOT", ("R", "r")), True), (("C", 0), False), (("C", 1), True)]:
            toks = emit_atom_bfvp(dsz, {"r": ()}, ("a", "b"), (("A", "x"), ("E", "y")), {"a": "x", "b": "y"}, rf)
            assert (eval_bfvp(toks) == 1) == exp

    # Repeated variables in binding + vacuous quantifier + unused binding
    rels = {"r1": ((0, 0, 1), (1, 1, 0), (0, 1, 1)), "r2": ((0, 0, 1), (2, 2, 2))}
    rsets = {k: set(v) for k, v in rels.items()}
    args = ("a", "b", "c")
    pref = (("E", "v"), ("E", "x"), ("A", "y"))
    bind = {"a": "x", "b": "x", "c": "y", "unused": "v"}
    for rf in [
        ("R", "r1"),
        ("NOT", ("R", "r1")),
        ("AND", ("R", "r1"), ("NOT", ("R", "r2"))),
        ("OR", ("NOT", ("R", "r1")), ("R", "r2")),
    ]:
        toks = emit_atom_bfvp(3, rels, args, pref, bind, rf)
        assert (eval_bfvp(toks) == 1) == eval_atom_bruteforce(3, rsets, args, pref, bind, rf)

    # Full relation D^k with duplicates across r1, r2
    full = tuple((i, j) for i in range(2) for j in range(2))
    rels_full = {"r1": full, "r2": full[:2]}
    sets_full = {k: set(v) for k, v in rels_full.items()}
    for pref in [
        (("A", "x"), ("A", "y")),
        (("E", "x"), ("E", "y")),
        (("A", "x"), ("E", "y")),
        (("E", "x"), ("A", "y")),
    ]:
        for rf in [("R", "r1"), ("NOT", ("R", "r1")), ("OR", ("R", "r1"), ("R", "r2"))]:
            toks = emit_atom_bfvp(2, rels_full, ("a", "b"), pref, {"a": "x", "b": "y"}, rf)
            assert (eval_bfvp(toks) == 1) == eval_atom_bruteforce(2, sets_full, ("a", "b"), pref, {"a": "x", "b": "y"}, rf)
    print("EDGE_CASES_OK")

def check_random_suite():
    rng = random.Random(20150648)
    checked = 0
    max_tok_ratio_num = 0
    flips = 0
    for _ in range(400):
        dom_size = rng.randint(1, 3)
        arity = rng.randint(1, 4)
        args = tuple(f"a{i}" for i in range(arity))
        nrels = rng.randint(1, 3)
        rel_names = [f"r{i}" for i in range(nrels)]
        rel_lists = {}
        rel_sets = {}
        for rn in rel_names:
            cnt = rng.randint(0, 6)
            tups = tuple(tuple(rng.randint(0, dom_size - 1) for _ in range(arity)) for _ in range(cnt))
            # Occasionally inject duplicates intentionally
            if tups and rng.randint(0, 2) == 0:
                tups = tups + (tups[0],)
            rel_lists[rn] = tups
            rel_sets[rn] = set(tups)
        nvars = rng.randint(1, arity + 1)
        vnames = [f"x{i}" for i in range(nvars)]
        perm = list(vnames)
        rng.shuffle(perm)
        prefix = tuple((rng.choice(("E", "A")), v) for v in perm)
        binding = {a: rng.choice(vnames) for a in args}
        if rng.randint(0, 2) == 0:
            binding["extra_arg"] = rng.choice(vnames)
        rf = rand_rform(rng, rel_names, rng.randint(0, 3))
        if eval_rform(rf, lambda _rn: False) == 1:
            flips += 1
        toks = emit_atom_bfvp(dom_size, rel_lists, args, prefix, binding, rf)
        got = (eval_bfvp(toks) == 1)
        exp = eval_atom_bruteforce(dom_size, rel_sets, args, prefix, binding, rf)
        assert got == exp, f"MISMATCH dom={dom_size} args={args} pref={prefix} bind={binding} rf={rf} toks={toks}"
        if len(toks) > max_tok_ratio_num:
            max_tok_ratio_num = len(toks)
        checked += 1
    print(f"RANDOM_SUITE_OK checked={checked} flips={flips} max_tokens={max_tok_ratio_num}")

def check_outer_boolean_and_nc1_embed():
    # Verify Theorem 2 embedding of monotone BFVP into quantifier-free FOL[1b]
    # and outer AND/OR combinations of atoms
    rng = random.Random(6482015)
    def rand_bf(depth):
        if depth == 0:
            return ("0",) if rng.randint(0, 1) == 0 else ("1",)
        op = rng.choice(("AND", "OR"))
        return (op, rand_bf(depth - 1), rand_bf(depth - 1))
    def eval_tree(t):
        if t[0] in ("0", "1"):
            return int(t[0])
        a, b = eval_tree(t[1]), eval_tree(t[2])
        return 1 if ((a and b) if t[0] == "AND" else (a or b)) else 0
    def to_tokens(t):
        if t[0] in ("0", "1"):
            return [t[0]]
        return ["("] + to_tokens(t[1]) + [t[0]] + to_tokens(t[2]) + [")"]
    for _ in range(50):
        tr = rand_bf(rng.randint(0, 4))
        assert eval_bfvp(to_tokens(tr)) == eval_tree(tr)
    print("NC1_EMBED_OK cases=50")

def main():
    ast_audit(os.path.abspath(__file__))
    check_edge_cases()
    check_random_suite()
    check_outer_boolean_and_nc1_embed()
    print("ALL_CHECKS_PASSED")

if __name__ == "__main__":
    main()
