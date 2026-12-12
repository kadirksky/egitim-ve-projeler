#enumerate

# markalar = ["BMW","Ford","Toyota"]

# index=1
# for marka in markalar:
#     print(f"{index}-{marka}")
#     index+=1

# obj = enumerate(markalar,1)
# print(type(obj))
# print(list(obj))

# for index,marka in enumerate(markalar,1):
#     print(f"{index}-{marka}")

#zip

numara=[100,101,102]
ogrenci=["Kadir","Yusuf","Barış"]

print(list(zip(numara,ogrenci)))

for no,isim in zip(numara,ogrenci):
    print(no,isim)