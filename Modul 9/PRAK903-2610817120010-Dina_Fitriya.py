n = int(input())
cities = []

for i in range(n):
    name, lat, lon = input().split()
    cities.append((name, float(lat), float(lon)))

for name, lat, lon in cities:
    print(f"{name} : lintang {lat}, bujur {lon}")

print("Tujuan pertama :", cities[0])