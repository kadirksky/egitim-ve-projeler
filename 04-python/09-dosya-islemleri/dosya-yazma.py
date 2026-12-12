# file = open("dosya.txt", "w",encoding="utf-8")

# file.write("Kadir Kaşkaya\n")
# file.write("Murat Kaşkaya\n")

# file.close()

with open("dosya.txt", "w",encoding="utf-8") as file:
    file.write("Kadir Kaşkaya\n")
    file.write("Murat Kaşkaya\n")

with open("dosya.txt", "r",encoding="utf-8") as file:
    for i in file:
        print(i,end="")