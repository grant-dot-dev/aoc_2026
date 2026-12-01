def parse_input(filename, lines=True):
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()
    return content.splitlines() if lines else content
