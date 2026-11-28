n = int(input())
stock = {}

for i in range(n):
    name, qty = input().split()
    stock[name] = int(qty)

m = int(input())

for i in range(m):
    name, sold = input().split()
    sold = int(sold)
    if name not in stock:
        print("Barang", name, "tidak ada")
    elif stock[name] < sold:
        print("Stok", name, "tidak cukup")
    else:
        stock[name] -= sold
        print(f"Terjual {name} {sold}, sisa {stock[name]}")

print("Stok akhir :", stock)