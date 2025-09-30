def arithmetic_arranger(problems, display_answers=False):
    
    # Error: too many problems
    if len(problems) > 5:
        return "Error: Too many problems."

    first_line = []
    second_line = []
    dashes_line = []
    results_line = []

    for problem in problems:
        parts = problem.split()

        if len(parts) != 3:
            return "Error: Each problem must contain two operands and one operator."

        first, operator, second = parts

        # Error: invalid operator
        if operator not in ["+", "-"]:
            return "Error: Operator must be '+' or '-'."

        # Error: non-digit numbers
        if not first.isdigit() or not second.isdigit():
            return "Error: Numbers must only contain digits."

        # Error: more than 4 digits
        if len(first) > 4 or len(second) > 4:
            return "Error: Numbers cannot be more than four digits."

        # Width calculation
        width = max(len(first), len(second)) + 2

        # Format lines
        first_line.append(first.rjust(width))
        second_line.append(operator + second.rjust(width - 1))
        dashes_line.append("-" * width)

        # If answers are displayed
        if display_answers:
            if operator == "+":
                result = str(int(first) + int(second))
            else:
                result = str(int(first) - int(second))
            results_line.append(result.rjust(width))

    # Join with 4 spaces
    arranged_problems = (
        "    ".join(first_line) + "\n" +
        "    ".join(second_line) + "\n" +
        "    ".join(dashes_line)
    )

    if display_answers:
        arranged_problems += "\n" + "    ".join(results_line)

    return arranged_problems
