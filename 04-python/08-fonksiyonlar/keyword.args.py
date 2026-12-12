def fullName(firstName:str,lastName:str)->str:
    return f"Your name is {firstName} {lastName}"

sonuc = fullName("Kadir","Kaşkaya")
print(sonuc)
sonuc = fullName(lastName="Ataç",firstName="Yusuf")
print(sonuc)
