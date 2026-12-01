n = int(input())
total = 0
sets = {}
maks = 0

for i in range(n):
    nama, angka = input().split()
    nilai = int(angka)
    total += nilai
    if nama in sets:
        sets[nama] += nilai
    else:
        sets[nama] = nilai
for nama in sets:
    print(f"{nama}: {sets[nama]}")
    if sets[nama] > maks:
        maks = sets[nama]
        top = nama

print(f"Total cash: {total}")
print(f"Top contributor: {top} ({maks})")