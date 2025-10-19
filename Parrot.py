class parrot:
    species = "Bird"
    def __init__(self,name,age):
        self.name = name
        self.age = age
obj = parrot("Macaw",21)
print("The Name Of My Parrot is", obj.name,"The Age Of My Parrot is", obj.age,"And it is a", obj.species)
obj1 = parrot("Black Macaw",12)
print("The Name Of My Parrot is", obj1.name,"The Age Of My Parrot is", obj1.age,"And it is a", obj1.species)
        