shape, value = input().split()
x = float(value)

if shape == "kv":
    area = x * x 
    print(int(area) if area.is_integer() else area)
elif shape == "circ":
    print(round(3.14 * x * x, 2))