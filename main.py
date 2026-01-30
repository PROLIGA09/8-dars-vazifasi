# class Transport:
# #     def __init__(self, price_per, name):
# #         self.__price_per = price_per
# #         self.name = name
# #
# #     @property
# #     def price_par(self):
# #         return self.price_per
# #
# #     @price_par.setter
# #     def price_par(self, val):
# #         if type(val) is str and val > 0:
# #             self.price_per = val
# #         else:
# #             print("str")
# #             raise ValueError("str bolishi shart!!!")
# #
# #     def calculate_price(self, days):
# #         if type(days) is int:
# #             return  self.price_per * days
# #         else:
# #             print("xato")
# #             raise ValueError("int kiriting!")
# #
# # class Car(Transport):
# #     def __init__(self, price_per, name, feul_tupe):
# #         super().__init__(price_per, name)
# #         self.feul_tupe = feul_tupe
# #
# #     def calculate_price(self, days):
# #         if type(days) is int and days > 0:
# #             return self.feul_tupe * days
# #         else:
# #             print("xato")
# #             raise ValueError("int kiriting!")
# #
# #
# #
# # class Bike(Transport):
# #     def __init__(self, price_per, name, is_elektrik):
# #         super().__init__(price_per, name)
# #         self.is_elektrik = is_elektrik
# #
# #     def calculate_price(self, days)



# -------------------------------------------------------------------
#                                                   vazifa
# class Talaba:
#     talabalar_soni = 0
#     universitet_nomi = "Davlat Universiteti"
#     def __init__(self, ism, familiya, yosh, fakultet):
#         self.ism = ism
#         self.familiya = familiya
#         self.yosh = yosh
# class rp:
#     def __init__(self, ism, familiya, yoshi):
#         self.__ism = ism
#         self.__familiya = familiya
#         self.__yoshi = yoshi
#
#     @property
#     def ism(self):
#         return self.__ism
#     @ism.setter
#     def ism(self, ism):
#         self.__ism = ism
#
#     @ism.deleter
#     def ism(self):
#         del self.__ism
#
# class user(rp):
#     def __init__(self, ism, familiya, yoshi):
#         super().__init__(ism, familiya, yoshi)
# u1 = user("Otabek","adhamjonov", 16)
# print(u1.__dict__)


# ___________________________________________________________________________________
# ---------------------------------[ VAZIFA 1 ]----------------------#


# class Talaba:
#     talabalar_soni = 0
#     universitet_nomi = ""
#
#     def __init__(self, ism, familiya, yosh, fakultet):
#         Talaba.talabalar_soni += 1
#         self.ism = ism
#         self.familiya = familiya
#         self.yosh = yosh
#         self.fakultet = fakultet
#
#     @classmethod
#     def matn(cls, talaba_matni):
#         talaba_ma_lumotlari = talaba_matni.split(", ")
#         print(talaba_ma_lumotlari)
#         if len(talaba_ma_lumotlari) != 4:
#             raise ValueError("Talaba ma'lumotlari yetishmayapti!")
#         else:
#             ism = talaba_ma_lumotlari[0]
#             familiya = talaba_ma_lumotlari[1]
#             yosh = talaba_ma_lumotlari[2]
#             fakultet = talaba_ma_lumotlari[3]
#         return cls(ism, familiya, yosh, fakultet)
#
#     @classmethod
#     def lugat(cls, ma_lumotlar_lugati: dict):
#         ism = ma_lumotlar_lugati["ism"]
#         familiya = ma_lumotlar_lugati["familiya"]
#         yosh = ma_lumotlar_lugati["yosh"]
#         fakultet = ma_lumotlar_lugati["fakultet"]
#         return cls(ism, familiya, yosh, fakultet)
#
#     @staticmethod
#     def yoshsh(yosh):
#         if isinstance(yosh, int):
#             if 15 < yosh < 26:
#                 return True
#             else:
#                 raise ValueError(f"{yosh} 16 dan katta va 25 dan kichik bo'lishi kerak!")
#         else:
#             raise ValueError(f"{yosh} butun son bo'lishi kerak!")
#
#     def maqol(self):
#         ism = self.ism
#         familiya = self.familiya
#         fakultet = self.fakultet
#         return f"{familiya} {ism[0]}., {fakultet}"
#
#
# # Test qilish
# talaba1 = Talaba("Ali", "Valijonov", 45, "Fizika")
# print(talaba1.maqol_haqida())
# ---------------------------------[ VAZIFA 2 ]----------------------#
#
# from abc import ABC, abstractmethod
#
# class BaseKitob(ABC):
#     def __init__(self, nom, muallif, yili):
#         self.__nom = nom
#         self.__muallif = muallif
#         self.__yili = yili
#
#     @property
#     def nom(self):
#         return self.__nom
#
#     @nom.setter
#     def nom(self, value):
#         if type(value) == str:
#             self.__nom = value
#         else:
#             raise ValueError(f"{value} str bo'lishi kerak!")
#
#     @property
#     def muallif(self):
#         return self.__muallif
#
#     @muallif.setter
#     def muallif(self, value):
#         if type(value) == str:
#             self.__muallif = value
#         else:
#             raise ValueError(f"{value} str bo'lishi kerak!")
#
#     @property
#     def yili(self):
#         return self.__yili
#
#     @yili.setter
#     def yili(self, value):
#         if type(value) == int:
#             self.__yili = value
#         else:
#             raise ValueError(f"{value} int bo'lishi kerak!")
#
#
#     @abstractmethod
#     def __str__(self):
#         pass
#
#     @abstractmethod
#     def __repr__(self):
#         pass
#
#
# class Kitob(BaseKitob):
#     def __init__(self, nom, muallif, yili):
#         super().__init__(nom, muallif, yili)
#
#     def __str__(self):
#         return f"Nomi: {self.nom}, Muallifi: {self.muallif}, Yili: {self.yili}"
#
#     def __repr__(self):
#         return f"Nomi: {self.nom}, Muallifi: {self.muallif}, Yili: {self.yili} - REPR"
#
#
# class IlmiyKitob(Kitob):
#     def __init__(self, nom, muallif, yili, fan):
#         super().__init__(nom, muallif, yili)
#         self.__fan = fan
#
#     @property
#     def fan(self):
#         return self.__fan
#
#
#     def __str__(self):
#         return f"Nomi: {self.nom}, Muallifi: {self.muallif}, Yili: {self.yili}, Fani: {self.fan}"
#
#
# ---------------------------------[ VAZIFA 3 ]----------------------#
#
# from abc import ABC, abstractmethod
#
# class BaseTalaba(ABC):
#     def __init__(self, ism, baho):
#         self.__ism = ism
#         self.__baho = baho
#
#     @property
#     def ism(self):
#         return self.__ism
#
#     @ism.setter
#     def ism(self, value):
#         if type(value) == str:
#             self.__ism = value
#         else:
#             raise ValueError(f"{value} str bo'lishi kerak!")
#
#     @property
#     def baho(self):
#         return self.__baho
#
#     @baho.setter
#     def baho(self, value):
#         if type(value) == int or type(value) == float:
#             self.__baho = value
#         else:
#             raise ValueError(f"{value} int yoki float bo'lishi kerak!")
#
#     @abstractmethod
#     def __eq__(self, other):
#         pass
#
#     @abstractmethod
#     def __ne__(self, other):
#         pass
#
#
#
# class Talaba(BaseTalaba):
#     def __init__(self, ism, baho):
#         super().__init__(ism, baho)
#
#     def __eq__(self, other):
#         return self.baho == other.baho
#
#     def __ne__(self, other):
#         return self.baho != other.baho
#
# class MagistrTalaba(Talaba):
#     def __init__(self, ism, baho, dissertatsiya):
#         super().__init__(ism, baho)
#         self.__dissertatsiya = dissertatsiya
#
#     @property
#     def dissertatsiya(self):
#         return self.__dissertatsiya
#
#     @dissertatsiya.setter
#     def dissertatsiya(self, value):
#         if type(value) == str:
#             self.__dissertatsiya = value
#         else:
#             raise ValueError(f"{value} str bo'lishi kerak!")
#
#
#     def __eq__(self, other):
#         return self.baho == other.baho
#
#     def __ne__(self, other):
#         return self.baho != other.baho
#
# ---------------------------------[ VAZIFA 4 ]----------------------#
#
# from abc import ABC, abstractmethod
#
# class BaseMahsulot(ABC):
#     def __init__(self, nom, narx):
#         self.__nom = nom
#         self.__narx = narx
#
#     @property
#     def nom(self):
#         return self.__nom
#
#     @nom.setter
#     def nom(self, value):
#         if type(value) == str:
#             self.__nom = value
#         else:
#             raise ValueError(f"{value} str bo'lishi kerak!")
#
#     @property
#     def narx(self):
#         return self.__narx
#
#     @narx.setter
#     def narx(self, value):
#         if type(value) == int or type(value) == float:
#             self.__narx = value
#         else:
#             raise ValueError(f"{value} int yoki float bo'lishi kerak!")
#
#     @abstractmethod
#     def __gt__(self, other):
#         pass
#
#     @abstractmethod
#     def __lt__(self, other):
#         pass
#
#
#
# class Mahsulot(BaseMahsulot):
#     def __init__(self, nom, narx):
#         super().__init__(nom, narx)
#
#     def __gt__(self, other):
#         return self.narx > other.narx
#
#     def __lt__(self, other):
#         return self.narx < other.narx
#
#
#
# class Elektronika(Mahsulot):
#     def __init__(self, nom, narx, brend):
#         super().__init__(nom, narx)
#         self.__brend = brend
#
#     @property
#     def brend(self):
#         return self.__brend
#
#     @brend.setter
#     def brend(self, value):
#         if type(value) == str:
#             self.__brend = value
#         else:
#             raise ValueError(f"{value} str bo'lishi kerak!")
#
#     def __gt__(self, other):
#         return self.narx > other.narx
#
#     def __lt__(self, other):
#         return self.narx < other.narx

# class Talaba:
#     talabalar_soni = 0
#     universitet_nomi = ""
#
#     def __init__(self, ism, familiya, yosh, fakultet):
#         Talaba.talabalar_soni += 1
#         self.ism = ism
#         self.familiya = familiya
#         self.yosh = yosh
#         self.fakultet = fakultet
#
#     @classmethod
#     def matn(cls, talaba_matni):
#         talaba_ma_lumotlari = talaba_matni.split(", ")
#         print(talaba_ma_lumotlari)
#         if len(talaba_ma_lumotlari) != 4:
#             raise ValueError("Talaba ma'lumotlari yetishmayapti!")
#         else:
#             ism = talaba_ma_lumotlari[0]
#             familiya = talaba_ma_lumotlari[1]
#             yosh = talaba_ma_lumotlari[2]
#             fakultet = talaba_ma_lumotlari[3]
#         return cls(ism, familiya, yosh, fakultet)
#
#     @classmethod
#     def lugat(cls, ma_lumotlar_lugati: dict):
#         ism = ma_lumotlar_lugati["ism"]
#         familiya = ma_lumotlar_lugati["familiya"]
#         yosh = ma_lumotlar_lugati["yosh"]
#         fakultet = ma_lumotlar_lugati["fakultet"]
#         return cls(ism, familiya, yosh, fakultet)
#
#     @staticmethod
#     def yoshsh(yosh):
#         if isinstance(yosh, int):
#             if 15 < yosh < 26:
#                 return True
#             else:
#                 raise ValueError(f"{yosh} 16 dan katta va 25 dan kichik bo'lishi kerak!")
#         else:
#             raise ValueError(f"{yosh} butun son bo'lishi kerak!")
#
#     def maqol(self):
#         ism = self.ism
#         familiya = self.familiya
#         fakultet = self.fakultet
#         return f"{familiya} {ism }., {fakultet}"
#
#
# talaba1 = Talaba("Ali", "Valijonov", 45, "Fizika")


# from abc import ABC, abstractmethod
#
# class AsosiyKitob(ABC):
#     def __init__(self, kitob, muallif, nashr):
#         self.__kitob_nomi = kitob
#         self.__muallif = muallif
#         self.__nashr = nashr
#
#     @property
#     def kitob_nomi(self):
#         return self.__kitob
#
#     @kitob_nomi.setter
#     def kitob_nomi(self, yangi):
#         if isinstance(yangi_qiymat, str):
#             self.__kitob = yangi
#         else:
#             raise ValueError(f"{yangi} matn bo'lishi kerak!")
#
#     @property
#     def muallif(self):
#         return self.__muallif
#
#     @muallif.setter
#     def muallif(self, yangii):
#         if isinstance(yangii, str):
#             self.__muallif = yangii
#         else:
#             raise ValueError(f"{yangii} matn bo'lishi kerak!")
#
#     @property
#     def nashr(self):
#         return self.__nashr
#
#     @nashr.setter
#     def nashr(self, yangiii):
#         if type(yangiii) == str:
#             self.__nashr = yangiii
#         else:
#             raise ValueError(f"{yangiii} butun son bo'lishi kerak!")
#
#
# class Kitob(AsosiyKitob):
#     def __init__(self, kitobb, mualliff, nashrr):
#         super().__init__(kitobb, mualliff, nashrr)
#
#     def __str__(self):
#         return f"Kitob nomi: {self.kitobb}, Muallif: {self.mualliff}, Nashr yili: {self.nashrr}"
#
#     def __repr__(self):
#         return f"Kitob('{self.kitobb}', '{self.mualliff}', {self.nashrr})"
#
#
# class IlmiyKitob(Kitob):
#     def __init__(self, kitobbb, muallifff, nashrrr, fan):
#         super().__init__(kitobbb, muallifff, nashrrr)
#         self.__fan = fan
#
#     @property
#     def fan_nomi(self):
#         return self.__fan
#
#     def __str__(self):
#         return f"Kitob nomi: {self.kitobbb}, Muallif: {self.muallifff}, Nashr yili: {self.nashrrr}, Fan: {self.fan}"
#
# u1 = AsosiyKitob("oqi", "ozim", "bilmiman")
# u1.__setattr__("kitobbb", "oqigin")
# print(u1.__dict__)
# u1.__delattr__("kitobbb")
# print(u1.__dict__)



# from abc import ABC, abstractmethod
#
# class Asos(ABC):
#     def __init__(self, ism, baho):
#         self.__ism = ism
#         self.__baho = baho
#
#     @property
#     def ism(self):
#         return self.__ism
#
#     @ism.setter
#     def ism(self, yangi_qiymat):
#         if isinstance(yangi_qiymat, str):
#             self.__ism = yangi_qiymat
#         else:
#             raise ValueError(f"{yangi_qiymat} matn bo'lishi kerak!")
#
#     @property
#     def baho(self):
#         return self.__baho
#
#     @baho.setter
#     def baho(self, yangi_qiymat):
#         if isinstance(yangi_qiymat, (int, float)):
#             self.__baho = yangi_qiymat
#         else:
#             raise ValueError(f"{yangi_qiymat} butun son yoki o'nli son bo'lishi kerak!")
#
#
#
# class Oquvchi(Asos):
#     def __init__(self, ism, baho):
#         super().__init__(ism, baho)
#
#
#     def __str__(self):
#         return f"O'quvchi: {self.ism}, Baho: {self.baho}"
#
#
# class Oquvchi2(Oquvchi):
#     def __init__(self, ism, baho, dissertatsiya):
#         super().__init__(ism, baho)
#         self.__dissertatsiya = dissertatsiya
#
#     @property
#     def dissertatsiya(self):
#         return self.__dissertatsiya
#
#     @dissertatsiya.setter
#     def dissertatsiya(self, yangi_qiymat):
#         if isinstance(yangi_qiymat, str):
#             self.__dissertatsiya = yangi_qiymat
#         else:
#             raise ValueError(f"{yangi_qiymat} matn bo'lishi kerak!")
#
#
#     def __str__(self):
#         return f"O'quvchi2: {self.ism}, Baho: {self.baho}, Dissertatsiya: {self.dissertatsiya}"
# u1 = Asos("Otabek", 100)
# print(u1.__dict__)
# u1.__setattr__("ism", "Aziz")
# print(u1.__dict__)


# from abc import ABC, abstractmethod
#
# class Base(ABC):
#     def __init__(self, nomi, narxi):
#         self.__nomi = nomi
#         self.__narxi = narxi
#
#     @property
#     def nom(self):
#         return self.__nomi
#
#     @nom.setter
#     def nom(self, rp):
#         if type(rp) == str:
#             self.__nomi = rp
#         else:
#             raise ValueError(f"{rp} harf bolishi shart")
#
#     @property
#     def narx(self):
#         return self.__narxi
#
#     @narx.setter
#     def narx(self, rp):
#         if type(rp) == int or type(rp) == float:
#             self.__narxi = rp
#         else:
#             raise ValueError(f"{rp} son rqam bolishi kerak")
#
#     @abstractmethod
#     def __gt__(self, other):
#         pass
#
#     @abstractmethod
#     def __lt__(self, other):
#         pass
#
#
#
# class narsalar(Base):
#     def __init__(self, nomi, narxi):
#         super().__init__(nomi, narxi)
#
#     def __gt__(self, other):
#         return self.narxi > other.narxi
#
#     def __lt__(self, other):
#         return self.narxi < other.narxi
#
#
#
# class texnika(narsalar):
#     def __init__(self, nomi, narxi, brend):
#         super().__init__(nomi, narxi)
#         self.__brend = brend
#
#     @property
#     def brend(self):
#         return self.__brend
#
#     @brend.setter
#     def brend(self, rp):
#         if type(rp) == str:
#             self.__brend = value
#         else:
#             raise ValueError(f"{rp} str bo'lishi kerak!")
#
#     def __gt__(self, other):
#         return self.narxi > other.narxr
#
#     def __lt__(self, other):
#         return self.narxi < other.narxi
#
# u1 = narsalar("nom", 1200)
# print(u1.__dict__)
# u1.__setattr__("nomi", "iphone")
# print(u1.__dict__)
# u1.__delattr__("nomi")
# print(u1.__dict__)


# tayorlanish
# def vv( vl):
#     if type(vl) == int:
#         return vl * 100
#     else:
#         print("xatolik")
#         raise ValueError(f"xatolik{vl}emas son bolsin")
#
#
# class rpp:
#     def __init__(self, name, yoshi):
#         vv(yoshi)
#         self.name = name
#         self.yoshi = yoshi
# u1 = rpp("Otabek", 16)
# print(u1.yoshi )


# amaliy mashgulot
# from abc import ABC, abstractmethod
# class Employee(ABC):
#     def __init__(self, name, rate, hours):
#         self.__name = name
#         self.__rate = rate
#         self.__hours = hours
#
#     @property
#     def name(self):
#         return self.__name
#
#     @name.setter
#     def name(self, rp):
#         if type(rp) is str:
#             self.__name = rp
#
#     @name.deleter
#     def name(self):
#         del self.__name
#
#     @property
#     def rate(self):
#         return self.__rate
#
#     @rate.setter
#     def rate(self, rp):
#         if type(rp) is str:
#             self.__rate = rp
#
#     @rate.deleter
#     def rate(self):
#         del self.__rate
#
#     @property
#     def hours(self):
#         return self.__hours
#
#     @hours.setter
#     def hours(self, hr):
#         if type(hr) is str:
#             self.__hours = hr
#
#
#     @hours.deleter
#     def hours(self):
#         del self.__hours
#
#     @abstractmethod
#     def calculate_salary(self):
#         pass
#
# class FulTime(Employee):
#     def __init__(self, name, rate, hours, yoshi):
#         super().__init__(name, rate, hours)
#         self.yoshi = yoshi
#
#     def calculate_salary(self):
#         return self.rate * self.hours
#
#
# class PartTime(Employee):
#     def __init__(self, name, rate, hours, yoshi):
#         super().__init__(name, rate, hours,)
#         self.yoshi = yoshi
#     def calculate_salary(self):
#         return self.rate * self.hours
#
# a = PartTime("Otabek", 10, 12, 16)
# print(a.calculate_salary())
# b = FulTime("Azizbek", 5, 10, 17)
# print(b.calculate_salary())
# print(getattr(a, "yoshi"))
# print(getattr(b, "yoshi"))
# print(setattr(a, "yoshi", "18"))
# print(getattr(a, "yoshi"))
# print(delattr(a, "yoshi"))
# print(a.__dict__)
from abc import ABC, abstractmethod
class Accaunt(ABC):
    def __init__(self, onwer, balance):
        self.__onwer = onwer
        self.__balance = balance
    @property
    def onwer(self):
        return self.onwer

    @onwer.setter
    def onwer(self, rp):
        if type(rp) is str:
            self.onwer = rp

    @onwer.deleter
    def onwer(self):
        self.onwer = None

    @property
    def balance(self):
        return self.balance

    @balance.setter
    def balance(self, rp):
        if type(rp) is int:
            self.balance = rp

    @balance.deleter
    def balance(self):
        del self.balance

    @staticmethod
    def withdraw():
        pass

class SavingsAccount(Accaunt):
    def __init__(self, onwer, balance):
        super().__init__(onwer, balance)
    def withdraw(self):



class BusinessAccount(Accaunt):
    def __init__(self, onwer, balance):
        super().__init__(onwer, balance)
    def withdraw(self):

a = BusinessAccount("Otabek", 120000)
b = BusinessAccount("Azizbek", 100000)
print(a.__dict__)
