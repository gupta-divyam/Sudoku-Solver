from math import isfinite

units = {
    "Length": {
        "mm": 0.001, "cm": 0.01, "m": 1, "km": 1000,
        "in": 0.0254, "ft": 0.3048, "yd": 0.9144, "mi": 1609.344
    },
    "Weight": {
        "mg": 0.001, "g": 1, "kg": 1000,
        "oz": 28.349523125, "lb": 453.59237
    },
    "Temperature": ["C", "F", "K"],
    "Time": {
        "sec": 1, "min": 60, "hr": 3600,
        "day": 86400, "week": 604800
    }
}


def menu(name, opts):
    print("\n" + name)

    for i, v in enumerate(opts, 1):
        print(f"{i}. {v}")

    if name == "Unit Converter":
        print("0. Exit")
    else:
        print("0. Back")

    while True:
        try:
            n = int(input("Choice: "))
            if n == 0:
                return None
            if 1 <= n <= len(opts):
                return opts[n - 1]
        except ValueError:
            pass

        print("Choose a number from the menu.")


def get():
    while True:
        try:
            x = float(input("Value: "))
            if isfinite(x):
                return x
        except ValueError:
            pass

        print("Enter a finite number.")


def conv(cat, x, a, b):
    if a == b:
        return x

    if cat != "Temperature":
        u = units[cat]
        return x * (u[a] / u[b])

    if a == "F":
        x = (x - 32) / 1.8
    elif a == "K":
        x = x - 273.15

    if b == "F":
        x = x * 1.8 + 32
    elif b == "K":
        x = x + 273.15

    return x


def main():
    while True:
        cat = menu("Unit Converter", list(units))
        if not cat:
            break

        opts = list(units[cat])

        a = menu("From", opts)
        if not a:
            continue

        b = menu("To", opts)
        if not b:
            continue

        x = get()
        y = conv(cat, x, a, b)

        if isfinite(y):
            print(f"\n{x:.12g} {a} = {y:.12g} {b}")
        else:
            print("Result is too large.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
