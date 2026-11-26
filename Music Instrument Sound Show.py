from abc import ABC, abstractmethod
import inspect

class Instrument(ABC):
    def __init__(self, name):
        self.name = name

    def display(self):
        print(f"Instrument: {self.name}")
        
    @abstractmethod
    def play_sound(self):
        pass



class Guitar(Instrument):
    def __init__(self, name, type):
        super().__init__(name)
        self.type = type

    def play_sound(self):
        print(f"{self.name} ({self.type}) plays: Strum! Stum!")



class Tabla(Instrument):
    def __init__(self, name, type):
        super().__init__(name)
        self.type = type

    def play_sound(self):
        print(f"{self.name} ({self.type}) plays: Dha! Dha! Dha!")

def run_show(instruments):
    if len(instruments) == 0:
        print("No instruments in the show yet.")
    for instrument in instruments:
        instrument.display()
        instrument.play_sound()


guitar_name = input("Name of the guitar? ")
show = [Guitar(guitar_name, "Acoustic"), Tabla("Tabla", "Indian Percussion")]

print("=== Music Instrument Sound Show ===")
run_show(show)
run_show([])

print("Is Instrument abstract?", inspect.isabstract(Instrument))
print("Guitar is an Instrument: ", isinstance(show[0], Instrument),"| a Tabla: ", isinstance(show[0], Tabla))
print("Lookup order for Tabla: ", [c.__name__ for c in Tabla.__mro__])



