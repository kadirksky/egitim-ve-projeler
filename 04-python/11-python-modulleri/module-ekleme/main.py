import module

sonuc=module.sayi
print(sonuc)
sonuc=module.sayilar
print(sonuc)
sonuc=module.toplama(20,30)
print(sonuc)

import module as m
sonuc = m.sayilar

from module import sayilar,sayi,urun
sonuc =sayi
sonuc =sayilar
sonuc=urun

from module import *
sonuc=urun

print(sonuc)