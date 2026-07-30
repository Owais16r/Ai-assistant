class CalculatorTool:
    @staticmethod
    def evaluate(expression: str) -> str:
        try:
            # Clean expression
            expr = expression.lower().replace("calculate", "").replace("what is", "").strip()
            allowed_chars = set("0123456789+-*/(). ^%")
            if not all(c in allowed_chars for c in expr):
                return "Invalid characters in mathematical expression."
            expr = expr.replace("^", "**")
            result = eval(expr)
            return str(result)
        except Exception as e:
            return f"Calculation error: {str(e)}"
