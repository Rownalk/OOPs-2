# Define a class for the Expression Solver
class ExpressionSolver:
    def __init__(self, expression):
        self.expression = expression

    def solve(self):
        try:
            result = eval(self.expression)
            print(f"🧮 Expression: {self.expression}")
            print(f"✅ Result: {result}")
        except Exception as e:
            print(f"❌ Error solving expression: {e}")

# Example usage
expr = input("Enter a mathematical expression (e.g., 3 + 5 * 2): ")
solver = ExpressionSolver(expr)
solver.solve()

