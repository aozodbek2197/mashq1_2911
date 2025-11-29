matn = input("Iltimos, biror matn kiriting: ")

# 1-P:
print("1-P:")
for harf in matn:
    print(harf)

print("\n2-Y:")
# 2-Y:
for i, harf in enumerate(matn, 1):
    print(f"{i}-{harf}")

print("\n3-t:")
# 3-t:
for harf in matn:
    if harf.lower() == 't':
        print(harf)

print("\n4-h:")
# 4-h:
for harf in matn:
    print(f"-{harf}")

print("\n5-o:")
# 5-o:
for harf in matn:
    print(f"o{harf}")

print("\n6-n:")
# 6-n:
for i, harf in enumerate(matn, 1):
    print(f"{i}{harf}")
