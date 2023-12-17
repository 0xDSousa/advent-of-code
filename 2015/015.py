import time
from collections import namedtuple

import numpy as np
from scipy.optimize import linprog

Ingredient = namedtuple(
    "Ingredient",
    ["name", "capacity", "durability", "flavor", "texture", "calories"],
)


def get_problem_input(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = []
        for line in file:
            scores = []
            name, ingredients = line.strip().split(":")
            for ingredient in ingredients.strip().split(", "):
                category, value = ingredient.split(" ")
                scores.append(int(value))

            data.append(Ingredient(name, *scores))

        return data


def get_recipe_score(recipe) -> int:
    score = 1
    for p in ["capacity", "durability", "flavor", "texture"]:
        tmp = 0
        for ingredient, spoons in recipe.items():
            tmp += getattr(ingredient, p) * spoons
        if tmp < 0:
            tmp = 0
        score *= tmp

    return score


def first_part(data) -> int:
    expr_1 = np.array([2, 0, -2, 0])
    expr_2 = np.array([0, 5, -3, 0])
    expr_3 = np.array([0, 0, 5, -1])
    expr_4 = np.array([0, -1, 0, 5])

    # 2. Combine them into ONE objective
    # If some expressions are more important, multiply them by a weight here.
    # e.g., final_obj = expr_1 + (2 * expr_2) + ...
    final_objective_coeffs = expr_1 + expr_2 + expr_3 + expr_4

    # REMEMBER: linprog minimizes. To maximize, we flip the signs of the FINAL result.
    c = -final_objective_coeffs

    # 3. Define your Standard Constraints
    # (e.g., they must sum to 100)
    A_eq = [[1, 1, 1, 1]]
    b_eq = [100]

    # 4. Bounds (0 to infinity)
    bounds = [(0, None), (0, None), (0, None), (0, None)]

    # 5. Solve
    res = linprog(c, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method="highs")

    if res.success:
        print(f"Optimal a,b,c,d: {res.x}")
        print(f"Total Max Value: {-res.fun}")

        # You can now plug the results back in to see the value of each specific expression
        vals = res.x
        print(f"Value of Expr 1: {np.dot(expr_1, vals)}")
        print(f"Value of Expr 2: {np.dot(expr_2, vals)}")


def second_part(data) -> int:
    pass


if __name__ == "__main__":
    problem_input = get_problem_input(__file__.replace(".py", ".txt"))
    print("===========")
    print("First Part")
    start = time.perf_counter_ns()
    solution = first_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {'Yes' if solution == 280 else 'No'}")
    print("===========")
    print("Second Part")
    start = time.perf_counter_ns()
    solution = second_part(problem_input)
    end = time.perf_counter_ns()
    print(f"Answer: {solution}")
    print(f"Time: {(end - start) / 1_000_000_000} seconds")
    print(f"Correct: {'Yes' if solution == 1797 else 'No'}")
    print("===========", end="")
