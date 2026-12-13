result = []

def divider(a, b):
    if a < b:
        raise ValueError("a меньше b")
    if b > 100:
        raise IndexError("b больше 100")
    return a / b


data = {10: 2, 2: 5, "123": 4, 18: 0, 101: 101, 8: 4}

for key in data:
    try:
        res = divider(key, data[key])
        result.append(res)

    except ValueError as error:
        print("ValueError:", error)

    except IndexError as error:
        print("IndexError:", error)

    except ZeroDivisionError as error:
        print("ZeroDivisionError:", error)

    except TypeError as error:
        print("TypeError:", error)

print("Result:", result)
