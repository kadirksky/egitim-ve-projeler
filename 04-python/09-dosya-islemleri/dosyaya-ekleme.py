with open("dosya.txt","a",encoding="utf-8") as file:
    file.write("3. Satır\n")
    file.seek(0)
    file.write("4. Satır\n")

