def power(base, exponent):
    if exponent == 0:
        return 1
    elif exponent > 0:
        return base * pow(base, exponent - 1)
    return None


print(power(2, 3))
print(power(5, 0))
print(power(4, 2))