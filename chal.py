from abc import ABC, abstractmethod


class digitalschol(ABC):
    def __init__(self, ime, grad, drzava, kursevi):
        self.__ime = ime
        self.__grad = grad
        self.__drzava = drzava
        self.__kursevi = kursevi

    @property 
    def ime(self):
        return self.__ime

    @ime.setter
    def ime(self, ime):
        self.__ime = ime

    @property
    def grad(self):
        return self.__grad

    @grad.setter
    def grad(self, grad):
        self.__grad = grad

    @property
    def drzava(self):
        return self.__drzava

    @drzava.setter
    def drzava(self, drzava):
        self.__drzava = drzava

    @property
    def kursevi(self):
        return self.__kursevi

    @kursevi.setter
    def kursevi(self, kursevi):
        self.__kursevi = kursevi

    def showschoolinfo(self):
        print(f"School Name: {self.__ime}")
        print(f"City: {self.__grad}")
        print(f"Country: {self.__drzava}")
        print(f"Courses Offered: {', '.join(self.__kursevi)}")

    @abstractmethod
    def organize_hackathon(self):
        pass

class dssarajevo(digitalschol):
    def __init__(self, ime, grad, drzava, kursevi, broj_studenata):
       super().__init__(ime, grad, drzava, kursevi)
       self.__broj_studenata = broj_studenata

    @property
    def broj_studenata(self):
        return self.__broj_studenata

    @broj_studenata.setter
    def broj_studenata(self, broj_studenata):
        self.__broj_studenata = broj_studenata

    def SCF(self):
        print(f"{self.ime} has invited you to the spring code fest")

    def organize_hackathon(self):
            print(f"{self.ime} is organizing a hackathon in {self.grad}, {self.drzava}.")
            print("hackaton is organized by dssarajevo it is a coding competition lasting 2 days")
            raise NotImplementedError("metoda nije implementirana")


school1 = dssarajevo("Digital School Sarajevo", "Sarajevo", "Bosnia and Herzegovina", ["Python", "JavaScript", "Data Science"], 500)
school1.showschoolinfo()
school1.SCF()
school1.organize_hackathon()