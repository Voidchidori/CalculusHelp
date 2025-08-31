from sympy import symbols, solve_univariate_inequality
from sympy.parsing.sympy_parser import parse_expr

# define the variable
x = symbols('x')

def solve_inequality(expr_str):
    try:
        # Parse the inequality string into a SymPy expression
        expr = parse_expr(expr_str, evaluate=False)

        # Solve the inequality
        solution = solve_univariate_inequality(expr, x)
        return solution
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    print("Enter an inequality (use x as the variable).")
    print("Examples: 2*x + 3 > 7   OR   x**2 - 4 <= 0")
    user_input = input("Inequality: ")

    result = solve_inequality(user_input)
    print("Solution:", result)
