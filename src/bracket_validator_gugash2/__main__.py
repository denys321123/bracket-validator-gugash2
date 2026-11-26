from .validator import BracketError, highlight, validate


def main() -> None:
    text = input("Введіть строку: ")
    try:
        validate(text)
    except BracketError as e:
        print(text)
        print(highlight(text, e.positions))
        raise
    print("Строка валідна")


if __name__ == "__main__":
    main()