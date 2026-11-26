BASIC = {"(": ")"}
ADVANCED = {"(": ")", "{": "}", "<": ">"}


class BracketError(ValueError):
    def __init__(self, positions: list[int]):
        self.positions = positions
        if positions:
            nums = ", ".join(str(p) for p in positions)
            super().__init__(f"Дужки незбалансовані на позиціях {nums}")
        else:
            super().__init__("Дужки незбалансовані")


def find_errors(text: str, brackets: dict[str, str] = ADVANCED) -> list[int]:
    """Повертає відсортований список позицій хибних дужок."""
    closing = {c: o for o, c in brackets.items()}
    stack: list[tuple[str, int]] = []
    errors: list[int] = []

    for i, ch in enumerate(text):
        if ch in brackets:
            stack.append((ch, i))
        elif ch in closing:
            if stack and stack[-1][0] == closing[ch]:
                stack.pop()
            else:
                errors.append(i)

    errors.extend(pos for _, pos in stack)
    return sorted(errors)


def validate(text: str, brackets: dict[str, str] = ADVANCED) -> None:
    errors = find_errors(text, brackets)
    if errors:
        raise BracketError(errors)


def highlight(text: str, positions: list[int]) -> str:
    marks = set(positions)
    return "".join("^" if i in marks else " " for i in range(len(text))).rstrip()