## Topic Encaptulatin??

class state:
    def __init__(self,name,_capital,__population):
        self.name=name
        self._capital=_capital
        self.__population=__population


    def display(self):
        print("=="*15)
        print(f"State/UT Name:{self.name}")
        print(f"capital:{self._capital}")
        print(f"population:{self.__population}")

    @property
    def population(self):
        return self.__population

    @population.setter
    def population(self,population):
        if population<0:
            print("population cannot be Negative:")

        else:
            self.__population=population

class UnionTerritory(state):
    def __init__(self, name, _capital, __population,administrator):
        super().__init__(name, _capital, __population)
        self.administrator=administrator


    def display_ut_details(self):
        print(f"UT:{self.name}  | Capital:{self._capital} | Administrator:{self.administrator}")




up=state("UttarPradesh","Lucknow",20000000)
up.name="UP"


up._capital="Kasganj"

up.population=-20
up.display()

dl=UnionTerritory("Delhi","New Delhi",1900000,"Lieutenant Governor")
dl.display_ut_details()
