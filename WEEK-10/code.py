import math
print("AVIRAL Pandey-1WA24CS069")
tree = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": ["L1", "L2"],
    "E": ["L3", "L4"],
    "F": ["L5", "L6"],
    "G": ["L7", "L8"],
}

leaf_values = {
    "L1": 10,
    "L2": 9,
    "L3": 14,
    "L4": 18,
    "L5": 5,
    "L6": 4,
    "L7": 50,
    "L8": 3,
}

node_values = {}
pruned_edges = []


def alpha_beta_slide_exact(node, alpha, beta, is_maximizing):
    if node in leaf_values:
        return leaf_values[node], [f"{node}({leaf_values[node]})"]

    if is_maximizing:
        max_val = -math.inf
        best_path = []

        for idx, child in enumerate(tree[node]):
            val, path = alpha_beta_slide_exact(child, alpha, beta, False)
            if val > max_val:
                max_val = val
                best_path = [node] + path

            alpha = max(alpha, max_val)

            # Prune remaining children when beta <= alpha
            if beta <= alpha:
                for unvisited in tree[node][idx + 1 :]:
                    pruned_edges.append(
                        f"{node} -> {unvisited}({leaf_values.get(unvisited, '')}) "
                        f"[Cutoff at {node}: alpha={alpha}, beta={beta}]"
                    )
                break

        node_values[node] = max_val
        return max_val, best_path

    else:
        min_val = math.inf
        best_path = []

        for idx, child in enumerate(tree[node]):
            # Notice on the slide: Node C explores G even after F returns 5,
            # passing beta=5 down into G, which causes leaf 3 to be pruned inside G.
            val, path = alpha_beta_slide_exact(child, alpha, beta, True)
            if val < min_val:
                min_val = val
                best_path = [node] + path

            beta = min(beta, min_val)

        node_values[node] = min_val
        return min_val, best_path


# Run Alpha-Beta starting from Root 'A' in MAX mode
root_val, opt_path = alpha_beta_slide_exact("A", -math.inf, math.inf, True)

print(f"Value of Root Node (A): {root_val}")
print(f"Path to Root Node     : {' -> '.join(opt_path)}\n")

print("Computed Node Values (matching slide):")
for n in ["A", "B", "C", "D", "E", "F", "G"]:
    print(f"  Node {n}: {node_values[n]}")

print("\nPruned (Cutoff) Paths:")
for edge in pruned_edges:
    print(f"  - {edge}")
