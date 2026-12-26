import ast
import sys

# Exact pure-integer verifier for the counterexample to Question 5 of
# Bartnicki-Bresar-Grytczuk-Kovse-Miechowicz-Peterin (E-JC 15, 2008, #R72).
# Zero floats, division, modulo, shifts, or bitwise operations.

NUM_V = 6
EDGES = (
    (1, 2, 4),
    (0, 1, 3),
    (1, 2, 3),
    (1, 3, 4),
    (3, 4, 5),
    (0, 2, 4),
    (2, 3, 5),
)

# Color encoding: 0 = color 0, 1 = color 1, 2 = uncolored.
INIT_STATE = (2, 2, 2, 2, 2, 2)

# Explicit winning strategy for Alice in the 2-color game on G (Alice moves first).
STRAT_A = {
    (0, 0, 0, 2, 1, 2): (3, 1),
    (0, 0, 0, 2, 2, 0): (3, 1),
    (0, 1, 0, 0, 2, 2): (4, 1),
    (0, 1, 0, 2, 1, 2): (3, 0),
    (0, 2, 0, 0, 1, 2): (1, 1),
    (0, 2, 0, 0, 2, 1): (1, 1),
    (0, 2, 0, 1, 1, 2): (1, 0),
    (0, 2, 0, 2, 1, 0): (1, 0),
    (0, 2, 0, 2, 1, 1): (1, 1),
    (0, 2, 0, 2, 2, 2): (3, 0),
    (1, 0, 0, 2, 2, 0): (3, 1),
    (1, 1, 0, 0, 2, 2): (4, 0),
    (1, 2, 0, 0, 0, 2): (1, 1),
    (1, 2, 0, 0, 1, 2): (1, 1),
    (1, 2, 0, 0, 2, 1): (1, 1),
    (1, 2, 0, 1, 1, 2): (1, 0),
    (1, 2, 0, 2, 2, 2): (3, 0),
    (2, 0, 0, 1, 1, 2): (0, 0),
    (2, 0, 0, 1, 2, 0): (0, 0),
    (2, 0, 0, 2, 1, 0): (0, 0),
    (2, 0, 0, 2, 2, 2): (5, 0),
    (2, 1, 0, 0, 0, 2): (0, 1),
    (2, 1, 0, 0, 1, 2): (0, 0),
    (2, 1, 0, 0, 2, 1): (0, 0),
    (2, 1, 0, 2, 2, 2): (3, 0),
    (2, 2, 0, 0, 0, 1): (0, 1),
    (2, 2, 0, 0, 1, 1): (0, 0),
    (2, 2, 0, 0, 2, 2): (0, 0),
    (2, 2, 0, 1, 1, 0): (0, 0),
    (2, 2, 0, 1, 2, 2): (4, 1),
    (2, 2, 0, 2, 0, 2): (3, 0),
    (2, 2, 0, 2, 1, 2): (0, 0),
    (2, 2, 0, 2, 2, 0): (1, 0),
    (2, 2, 0, 2, 2, 1): (3, 0),
    (2, 2, 2, 2, 2, 2): (2, 0),
}

# Explicit winning strategy for Bob in Gamma*(G) (Bob moves first, Alice may pass,
# neither player may create a monochromatic edge in G, Bob wins on a stuck vertex).
STRAT_B = {
    (0, 0, 0, 2, 2, 1): (3, 1),
    (0, 0, 2, 1, 2, 1): (2, 0),
    (0, 0, 2, 2, 0, 1): (2, 1),
    (0, 0, 2, 2, 2, 1): (2, 0),
    (0, 0, 2, 2, 2, 2): (5, 1),
    (1, 0, 0, 2, 2, 1): (3, 1),
    (1, 0, 0, 2, 2, 2): (5, 1),
    (1, 0, 1, 2, 2, 2): (3, 0),
    (1, 0, 2, 0, 2, 0): (2, 1),
    (1, 0, 2, 0, 2, 1): (2, 1),
    (1, 0, 2, 0, 2, 2): (2, 1),
    (1, 0, 2, 1, 2, 1): (2, 0),
    (1, 0, 2, 1, 2, 2): (5, 1),
    (1, 0, 2, 2, 0, 1): (2, 1),
    (1, 0, 2, 2, 0, 2): (5, 1),
    (1, 0, 2, 2, 1, 2): (3, 0),
    (1, 0, 2, 2, 2, 0): (3, 0),
    (1, 0, 2, 2, 2, 1): (2, 0),
    (1, 0, 2, 2, 2, 2): (3, 0),
    (2, 0, 0, 2, 2, 1): (0, 0),
    (2, 0, 0, 2, 2, 2): (5, 1),
    (2, 0, 1, 0, 2, 0): (0, 1),
    (2, 0, 1, 0, 2, 1): (0, 1),
    (2, 0, 1, 0, 2, 2): (0, 1),
    (2, 0, 1, 2, 2, 2): (3, 0),
    (2, 0, 2, 0, 1, 0): (0, 1),
    (2, 0, 2, 0, 1, 1): (0, 1),
    (2, 0, 2, 0, 1, 2): (0, 1),
    (2, 0, 2, 0, 2, 0): (0, 1),
    (2, 0, 2, 0, 2, 2): (0, 1),
    (2, 0, 2, 1, 2, 1): (0, 0),
    (2, 0, 2, 1, 2, 2): (5, 1),
    (2, 0, 2, 2, 0, 1): (0, 0),
    (2, 0, 2, 2, 0, 2): (5, 1),
    (2, 0, 2, 2, 1, 2): (3, 0),
    (2, 0, 2, 2, 2, 0): (3, 0),
    (2, 0, 2, 2, 2, 1): (0, 0),
    (2, 0, 2, 2, 2, 2): (0, 1),
    (2, 2, 2, 2, 2, 2): (1, 0),
}

N_CLIQUE = 100


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = ("ast", "sys")
    forbidden_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
    )
    forbidden_names = (
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "divmod",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
    )
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in allowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Disallowed ImportFrom")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("Disallowed numeric constant")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_ops):
            raise AssertionError("Disallowed binary op: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, forbidden_ops):
            raise AssertionError("Disallowed augassign op: " + type(node.op).__name__)
        elif isinstance(node, ast.Name) and node.id in forbidden_names:
            raise AssertionError("Disallowed name: " + node.id)
    if sorted(imports) != ["ast", "sys"]:
        raise AssertionError("Unexpected imports: " + str(sorted(imports)))


def check_hypergraph():
    if len(EDGES) != 7:
        raise AssertionError("Expected 7 edges")
    seen_edges = set()
    degrees = [0] * NUM_V
    for e in EDGES:
        if len(e) != 3:
            raise AssertionError("Edge not of size 3: " + str(e))
        if len(set(e)) != 3:
            raise AssertionError("Duplicate vertex in edge: " + str(e))
        if list(e) != sorted(e):
            raise AssertionError("Edge not sorted: " + str(e))
        for v in e:
            if not (0 <= v < NUM_V):
                raise AssertionError("Vertex out of range: " + str(v))
            degrees[v] = degrees[v] + 1
        if e in seen_edges:
            raise AssertionError("Duplicate edge: " + str(e))
        seen_edges.add(e)
    for v in range(NUM_V):
        if degrees[v] < 1:
            raise AssertionError("Isolated vertex: " + str(v))
    return degrees


def has_mono_edge(state):
    for e in EDGES:
        c0 = state[e[0]]
        if c0 != 2 and state[e[1]] == c0 and state[e[2]] == c0:
            return True
    return False


def apply_move(state, v, c):
    if not (0 <= v < NUM_V):
        raise AssertionError("Vertex out of range: " + str(v))
    if c not in (0, 1):
        raise AssertionError("Color out of range: " + str(c))
    if state[v] != 2:
        raise AssertionError("Vertex already colored: " + str((state, v)))
    return state[:v] + (c,) + state[v + 1 :]


def completing_edge(state, v, c):
    for e in EDGES:
        if v in e:
            all_c = True
            for u in e:
                if u != v and state[u] != c:
                    all_c = False
                    break
            if all_c:
                return e
    return None


def find_stuck_witness(state):
    for v in range(NUM_V):
        if state[v] == 2:
            e0 = completing_edge(state, v, 0)
            e1 = completing_edge(state, v, 1)
            if e0 is not None and e1 is not None:
                return (v, e0, e1)
    return None


def verify_lemma_1():
    # Lower bound: chi_g(G) >= 2 since EDGES is nonempty (any 1-coloring makes an edge mono).
    one_colored = (0, 0, 0, 0, 0, 0)
    if not has_mono_edge(one_colored):
        raise AssertionError("1-coloring unexpectedly proper")

    # Upper bound: exhaustively check STRAT_A (Alice moves first, 2 colors).
    used_keys = set()
    visited = set()
    terminal_count = [0]

    def dfs(state, turn_alice):
        key = (state, turn_alice)
        if key in visited:
            return
        visited.add(key)

        if has_mono_edge(state):
            raise AssertionError("Reached monochromatic edge in Lemma 1: " + str(state))
        if 2 not in state:
            terminal_count[0] = terminal_count[0] + 1
            return
        if find_stuck_witness(state) is not None:
            raise AssertionError("Reached stuck vertex in Lemma 1: " + str(state))

        if turn_alice:
            if state not in STRAT_A:
                raise AssertionError("Missing STRAT_A state: " + str(state))
            used_keys.add(state)
            v, c = STRAT_A[state]
            ns = apply_move(state, v, c)
            if has_mono_edge(ns):
                raise AssertionError("Alice move creates mono edge: " + str((state, v, c)))
            dfs(ns, False)
        else:
            for v in range(NUM_V):
                if state[v] != 2:
                    continue
                for c in (0, 1):
                    ns = apply_move(state, v, c)
                    if has_mono_edge(ns):
                        continue
                    dfs(ns, True)

    dfs(INIT_STATE, True)
    if len(used_keys) != len(STRAT_A):
        raise AssertionError("Unused keys in STRAT_A")
    return (len(used_keys), len(visited), terminal_count[0])


def verify_lemma_3():
    # Exhaustively verify STRAT_B in Gamma*(G):
    # Bob moves first, Alice may pass or make any non-monochromatic legal move,
    # Bob may never make a monochromatic edge, Bob wins on a stuck vertex.
    used_keys = set()
    visited = set()
    terminal_count = [0]
    max_bob_moves = [0]

    def dfs(state, turn_bob, bob_moves):
        if has_mono_edge(state):
            raise AssertionError("Reached monochromatic edge in Lemma 3: " + str(state))
        if 2 not in state:
            raise AssertionError("Alice colored all vertices in Lemma 3: " + str(state))

        wit = find_stuck_witness(state)
        if wit is not None:
            v, e0, e1 = wit
            if state[v] != 2 or v not in e0 or v not in e1:
                raise AssertionError("Invalid stuck witness: " + str(wit))
            for u in e0:
                if u != v and state[u] != 0:
                    raise AssertionError("e0 witness invalid")
            for u in e1:
                if u != v and state[u] != 1:
                    raise AssertionError("e1 witness invalid")
            terminal_count[0] = terminal_count[0] + 1
            if bob_moves > max_bob_moves[0]:
                max_bob_moves[0] = bob_moves
            return

        key = (state, turn_bob, bob_moves)
        if key in visited:
            return
        visited.add(key)

        if turn_bob:
            if state not in STRAT_B:
                raise AssertionError("Missing STRAT_B state: " + str(state))
            used_keys.add(state)
            v, c = STRAT_B[state]
            ns = apply_move(state, v, c)
            if has_mono_edge(ns):
                raise AssertionError("Bob move creates mono edge: " + str((state, v, c)))
            dfs(ns, False, bob_moves + 1)
        else:
            # Alice may pass (modeled as playing outside the active fiber).
            dfs(state, True, bob_moves)
            # Alice may make any legal non-monochromatic move inside the fiber.
            for v in range(NUM_V):
                if state[v] != 2:
                    continue
                for c in (0, 1):
                    ns = apply_move(state, v, c)
                    if has_mono_edge(ns):
                        continue
                    dfs(ns, True, bob_moves)

    dfs(INIT_STATE, True, 0)
    if len(used_keys) != len(STRAT_B):
        raise AssertionError("Unused keys in STRAT_B")
    return (len(used_keys), len(visited), terminal_count[0], max_bob_moves[0])


def verify_row_bound(max_bob_moves):
    max_pairs = 2 * len(EDGES)
    # In any completed phase (not ending in immediate Bob win):
    # - Case A (Alice completes mono edge in active row on move k <= b <= max_bob_moves):
    #   at most (k - 1) Alice moves outside active row + 1 active row <= max_bob_moves rows.
    # - Case B (Bob plays retiring move B_{b+1} on stuck vertex, then Alice plays A_{b+1}):
    #   at most (b + 1) <= max_bob_moves + 1 Alice moves + 1 active row = max_bob_moves + 2 rows.
    case_a_rows = max_bob_moves
    case_b_rows = max_bob_moves + 2
    max_rows_per_phase = case_a_rows if case_a_rows >= case_b_rows else case_b_rows
    # Before phase p (for p = 1..max_pairs+1), Alice's opening move touches at most 1 row,
    # and the previous (p - 1) <= max_pairs completed phases touch at most max_rows_per_phase each.
    max_touched_before_final_phase = 1 + max_pairs * max_rows_per_phase
    if not (max_touched_before_final_phase < N_CLIQUE):
        raise AssertionError("N_CLIQUE too small")
    k_edges = 0
    for i in range(N_CLIQUE):
        k_edges = k_edges + i
    return (max_pairs, max_rows_per_phase, max_touched_before_final_phase, k_edges)


def main():
    ast_self_audit(__file__)
    degrees = check_hypergraph()
    a_keys, a_states, a_terms = verify_lemma_1()
    b_keys, b_states, b_terms, max_bob = verify_lemma_3()
    max_pairs, rows_per_phase, max_touched, k_edges = verify_row_bound(max_bob)
    prod_verts = NUM_V * N_CLIQUE
    prod_edges = len(EDGES) * k_edges
    print("AST audit: PASS (imports=['ast', 'sys'], zero float/div/mod/shift/bitwise)")
    print(f"Hypergraph G: |V|={NUM_V} |E|={len(EDGES)} 3-uniform simple degrees={degrees}")
    print(f"Lemma 1 (chi_g(G) = 2): PASS (STRAT_A={a_keys}, states={a_states}, terminals={a_terms})")
    print(
        f"Lemma 3 (Bob wins Gamma*(G)): PASS (STRAT_B={b_keys}, (state,turn,d)={b_states}, stuck_terminals={b_terms}, max_bob_moves={max_bob})"
    )
    print(
        f"Theorem 4 (G x K_{N_CLIQUE}): |V|={prod_verts} |E|={prod_edges} max_pairs={max_pairs} max_rows_per_phase={rows_per_phase} max_touched={max_touched} < {N_CLIQUE}"
    )
    print("PASS")


if __name__ == "__main__":
    main()
    sys.exit(0)
