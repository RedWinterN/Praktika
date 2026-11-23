hex_code = input("цветовой код (например, a0351f): ").strip().lower()

if hex_code.startswith("#"):
    hex_code = hex_code[1:]

r = int(hex_code[0:2], 16)
g = int(hex_code[2:4], 16)
b = int(hex_code[4:6], 16)

if r == 0 and g == 0 and b == 0:
    print("черный")
elif r == 255 and g == 255 and b == 255:
    print("белый")
elif r == g == b:
    print("серый")
else:
    max_val = max(r, g, b)
    if max_val == r:
        print("Ближе к красному")
    elif max_val == g:
        print("Ближе к зеленому")
    else:
        print("Ближе к синему")