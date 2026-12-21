
import math

# Game Tree
tree = [
    [
        [[3, 5], [6, 9]],
        [[1, 2], [0, 7]]
    ]
]


# =====================================
# PART A: MINIMAX ALGORITHM
# =====================================

def minimax(node, maximizing):

    # Base case: Leaf node
    if isinstance(node, int):
        return node

    if maximizing:

        best = float('-inf')

        for child in node:
            value = minimax(child, False)
            best = max(best, value)

        return best

    else:

        best = float('inf')

        for child in node:
            value = minimax(child, True)
            best = min(best, value)

        return best


# =====================================
# PART B: ALPHA-BETA PRUNING
# =====================================

evaluated_leaves = 0
pruned_leaves = 0


# Count leaves in a subtree 
def count_leaves(node):

    if isinstance(node, int):
        return 1

    total = 0

    for child in node:
        total += count_leaves(child)

    return total


def alpha_beta(node, maximizing, alpha, beta):

    global evaluated_leaves, pruned_leaves

    # Base case: Leaf node
    if isinstance(node, int):
        evaluated_leaves += 1
        print("Evaluated:", node)
        return node

    if maximizing:

        best = float('-inf')

        for i, child in enumerate(node):

            value = alpha_beta(child, False, alpha, beta)

            best = max(best, value)

            # Update Alpha
            alpha = max(alpha, best)

            # Pruning condition
            if alpha >= beta:

                for remaining in node[i + 1:]:
                    count = count_leaves(remaining)
                    pruned_leaves += count
                    print("Pruned leaves:", count)

                break

        return best

    else:

        best = float('inf')

        for i, child in enumerate(node):

            value = alpha_beta(child, True, alpha, beta)

            best = min(best, value)

            # Update Beta
            beta = min(beta, best)

            # Pruning condition
            if alpha >= beta:

                for remaining in node[i + 1:]:
                    count = count_leaves(remaining)
                    pruned_leaves += count
                    print("Pruned leaves:", count)

                break

        return best


# =====================================
# EXECUTION
# =====================================

# Actual root is tree[0]
root = tree[0]


# Run Minimax
minimax_result = minimax(root, True)

print("\n========== MINIMAX ==========")
print("Final Minimax Value:", minimax_result)


# Run Alpha-Beta
print("\n====== ALPHA-BETA PRUNING ======")

evaluated_leaves = 0
pruned_leaves = 0

alpha_beta_result = alpha_beta(
    root,
    True,
    -math.inf,
    math.inf
)


# Display Results
print("\n========== FINAL RESULTS ==========")

print("Minimax Value:", minimax_result)
print("Alpha-Beta Value:", alpha_beta_result)

print("Evaluated Leaves:", evaluated_leaves)
print("Pruned Leaves:", pruned_leaves)

print("Total Leaves:",
      evaluated_leaves + pruned_leaves)
