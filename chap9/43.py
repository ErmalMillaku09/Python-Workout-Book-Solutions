class Animal:

    def __init__(self, color, no_legs):
        self.species = self.__class__.__name__
        self.color = color
        self.no_legs = no_legs
    def make_noise(self):
        return 'Animal Noise'

    def __repr__(self) -> str:

        return f"{self.make_noise()}{self.color} {self.species}, {self.no_legs} legs."


# ZeroLeggedAnimal, TwoLeggedAnimal, and FourLeggedAnimal,

class ZeroLeggedAnimal(Animal):

    def __init__(self, color):
        super().__init__(color, 0)

class TwoLeggedAnimal(Animal):
    def __init__(self, color):
        super().__init__(color, 2)

class FourLeggedAnimal(Animal):
    def __init__(self, color):
        super().__init__(color, 4)

class Sheep(FourLeggedAnimal):
    def make_noise(self):
        return "Baa--"
    pass
class Snake(ZeroLeggedAnimal):
    def make_noise(self):
        return "Sss--"
    pass
class Parrot(TwoLeggedAnimal):
    def make_noise(self):
        return "chirp--"
    pass

class Wolf(FourLeggedAnimal):
    def make_noise(self):
        return "Howl--"
    pass


class Cage():
    limit = 2
    cage_id = 1
    def __init__(self):
        self.cage_id = Cage.cage_id
        self.residents = []

        Cage.cage_id += 1
    def add_animal(self, *animal_name):
        if len(self.residents)+ len(animal_name)<=self.limit:
            for i in animal_name:
                self.residents.append(i)
        else: print(f'Too many animals, limit is {self.limit}')

    def __repr__(self) -> str:

        return f"Cage {self.cage_id}: Contains {','.join(i.species for i in self.residents)}"

class SmallCage(Cage):
    limit = 2

class BigCage(Cage):
    limit = 4

wolf = Wolf('black')
sheep = Sheep('white')
snake = Snake('brown')
parrot = Parrot('green')


c1 = SmallCage()
c1.add_animal(wolf)
c1.add_animal(snake, parrot)




print(c1)
