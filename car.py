class Car:
    def __init__(self, name, color, price):
        self.n = name
        self.c = color
        self.p = price
    def show_car(self):
        print(f'This is {self.c} {self.n} and its price is {self.p}')
ferrari = Car('Ferrari', 'red' ,'$3,000,000' )
ferrari.p = '$5,000,000'
ferrari.show_car()