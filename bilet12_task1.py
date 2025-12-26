def min_additions_expression(s, a):
    s = str(s)
    n = len(s)
    best = None

    for mask in range(1 << (n - 1)):
        parts = []
        current = s[0]

        for i in range(n - 1):
            if mask & (1 << i):
                parts.append(int(current))
                current = s[i + 1]
            else:
                current += s[i + 1]

        parts.append(int(current))

        if sum(parts) == a:
            expr = "+".join(str(p) for p in parts)
            if best is None or expr.count("+") < best.count("+"):
                best = expr

    return best


s = int(input("Введіть число s: "))
a = int(input("Введіть число a: "))

result = min_additions_expression(s, a)

if result:
    print(f"{result} = {a}")
else:
    print("Рішення не знайдено")
