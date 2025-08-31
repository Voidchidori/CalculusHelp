from sympy import symbols, simplify, expand, factor
from sympy.parsing.sympy_parser import parse_expr

# define some symbols (you can add more if needed)
x, y, z = symbols('x y z')

def process_expression(expr_str):
    try:
        # Parse the input into a SymPy expression
        expr = parse_expr(expr_str, evaluate=False)

        # Different forms
        simplified = simplify(expr)
        expanded = expand(expr)
        factored = factor(expr)

        return simplified, expanded, factored
    except Exception as e:
        return f"Error: {e}", None, None

if __name__ == "__main__":
    print("Enter an algebraic expression (use x, y, z as variables).")
    print("Examples:")
    print("  (x**2 + 2*x + 1)/(x+1)")
    print("  (x + y)**3")
    print("  x**2*y + 2*x*y**2 + y**3")
    user_input = input("\nExpression: ")

    simplified, expanded, factored = process_expression(user_input)

    print("\n--- Results ---")
    print("Simplified:", simplified)
    print("Expanded:  ", expanded)
    print("Factored:  ", factored)
