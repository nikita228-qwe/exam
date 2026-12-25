# parser.add_argument("--values", type=int, nargs="+", required=True)
# parser.add_argument("--coef", type=int, required=True)
# parser.add_argument("--c", type=int, required=True)
# parser.add_argument("--roots", action="store_true")


def print_list(values):
    if values:
        print(*values)
    else:
        print("EMPTY")
