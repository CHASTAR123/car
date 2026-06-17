class Fruit:
    def __init__(self, name, color, shape):
        self.n = name
        self.c = color
        self.s = shape
    def show_fruit(self):
        print(f'This is {self.c} {self.n} and the shape is {self.s}')
    def show_taste(self, t):
        print(f'It tastes like {t}')

apple = Fruit('apple', 'red' ,'round' )
apple.s = 'heart'
apple.show_fruit()
apple.show_taste('sweet')

class Mango(Fruit):
    def __init__(self, name, color, shape, type, taste):
        Fruit.__init__(self, name, color, shape)
        #super.__init__(name, color, shape)
        self.type = type
        self.taste = taste
        self.__king = True
    def show_fruit(self):
        # print(self.__king)
        print(f'This is {self.n} {self.type} Mango, The color is{self.c} The shape is {self.s}' )
alphanzo  = Mango('Alphanzo', 'Yellow', 'Oval', 'Alphanzo', 'Sweet')
alphanzo.show_fruit()
alphanzo.show_taste(alphanzo.taste)
print(alphanzo._Mango__king)