n = int(input())
stock = {}

for i in range(n):
    name, qty = input().split()
    stock[name] = int(qty)

target = input()

for key, value in stock.items():
    print(key, ":", value)

if target in stock:
    print("Stok", target, "saat ini :", stock[target])
else:
    print("Barang", target, "tidak ada di gudang")