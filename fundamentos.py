class Cat:
    def __init__(self, specie, color, name, age):
        self.specie = specie
        self.color = color
        self.name = name
        self.age = age


    def cats(self):
        return(f'Specie: {self.specie}'
               f'Color: {self.color}'
               f'Name: {self.name}'
               f'Age: {self.age}'
               )
    
# Criando Objeto da classe cat
cat1 = Cat('Siames', 'Marrom', 'Nina', 12)
