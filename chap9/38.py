import gc

class Scoop():

    def __init__(self, flavor):
        self.flavor = flavor

    def __repr__(self) -> str:
        return f"Scoop of {self.flavor}"

    def fall(self):
        print(f"{self.flavor} fell down")



def create_scoops():
    scoops = []
    while True:
        flavor = input("Enter a Flavour:")
        if flavor == '':
            break
        scoops.append(Scoop(flavor))

    return scoops



class Beverage:
    def __init__(self, name, temperature = 75):
        self.name = name
        self.temperature = temperature


ll =  [Beverage(desc[0],temperature) if(temperature := desc[1])!="" else Beverage(desc[0])
        for desc in (("Heineken", 32), ("Tuborg", ""), ("Corona", 27))
        ]

class LogFile:
    def __init__(self, filename):
        self.file = open(filename, 'a')

################### Exercise 38

class Bowl():
    max_scoops = 3
    def __init__(self):
        self.scoops = []
    def add_scoops(self, *new_scoops):
        for i in new_scoops:
            if len(self.scoops) < self.max_scoops:
                self.scoops.append(i)
    def __repr__(self) -> str:
        return '\n'.join(s.flavor for s in self.scoops)

class BigBowl(Bowl):
    def __init__(self):
        self.max_scoops = 5
        super().__init__()



s1 = Scoop('choco')
s2 = Scoop('vanilla')
s3 = Scoop('coco')
s4 = Scoop('coco')
s5 = Scoop('coco')


b = Bowl()
b2 = BigBowl()
b.add_scoops(s1,s2, s4,s5)
b.add_scoops(s3)
b2.add_scoops(s1,s2, s4,s5)
b2.add_scoops(s3)


class Book():
    def __init__(self, title, author, price, width):
        self.title = title
        self.author = author
        self.price = price
        self.width = width
    def __repr__(self) -> str:
        return f"{self.title}, {self.author},  {self.price}"

class Shelf():
    def __init__(self, shelf_width):
        self.books = []
        self.shelf_width = shelf_width

    def add_books(self, bookl):
        bookl = list(bookl)
        if(sum(book.width for book in bookl))>self.shelf_width:
            raise ValueError("Books exceed shelf width")
        self.books.extend(bookl)



    def total_price(self):
        return sum(book.price for  book in self.books)

    def has_book(self, title):
        return any(book.title == title for book in self.books)

    def __repr__(self):
        return '\n'.join(f"{book.title}, {book.author},  {book.price}" for book in self.books)

data =[    ('George Orwell', '1984', 15.99, 20),
    ('J.R.R. Tolkien', 'The Hobbit', 12.50, 45),
    ('Frank Herbert', 'Dune', 18.99, 60),
    ('Stephen King', 'The Shining', 14.75, 50),
    ('J.K. Rowling', 'Harry Potter', 22.00, 125),
    ('Agatha Christie', 'Murder on the Orient Express', 11.99, 50),
    ('Ernest Hemingway', 'The Old Man and the Sea', 9.99, 60),
    ('Jane Austen', 'Pride and Prejudice', 10.50, 90)]



# shelf  = Shelf(900)
#
# shelf.add_books(Book(title, author, price, width) for author, title, price, width in data)
#
# print(shelf.has_book('1984'))

class Person():
    population = 0
    def __init__(self, name):
        self.name = name
        Person.population +=1
    def __del__(self):
        if Person.population>0:
            Person.population -= 1

#
# p1 = Person('p1')
# p2 = Person('p2')
# p3 = Person('p3')
# p4 = Person('p4')
# p5 = Person('p5')
#
#
# del(p1)
# print(p5.population)
# del(p2)
# print(Person.population)
# del(p3)
# print(p4.population)

class Transaction():
    balance = 10000
    def __init__(self,type, amount):
        if type == 'D':
            Transaction.balance += amount
        else:
            Transaction.balance -= amount


t1 = Transaction('D', 1000)
t2 = Transaction('D', 1000)
t3 = Transaction('W', 500)

# print(t1.balance)
# print(t2.balance)
# print(t3.balance)
# print(Transaction.balance)

class Person():
    def __init__(self, name):
        self.name = name
    def greet(self):
        return f'Hello, {self.name}'

class Employee(Person):
    def __init__(self, name, id_number):

        self.name = name
        self.id_number = id_number


class Envelope():
    def __init__(self, weight:float, sent : bool = False) -> None:
        self.weight = weight
        self.sent = sent
        self.postage = 0
        self.postage_coefficient = 10
    def send(self):
        self.add_postage()
        self.sent = True

    def add_postage(self):
         self.postage += self.postage_needed()

    def postage_needed(self):
        return self.weight*self.postage_coefficient


class BigEnvelope(Envelope):
    def __init__(self, weight, sent = False):
        super().__init__(weight, sent)
        self.postage_coefficient = 15

e2 = Envelope(4.5)
e1 = Envelope(3.5)
e2.send()



e3 = BigEnvelope(100)
e4 = BigEnvelope(200)

e3.send()

class Phone():
    out1 = 'Dialing...'
    out2 = f"Dialing"
    def __init__(self, phone_num):
        self.phone_num = phone_num

    def dial(self, num_to_call):
        return [self.out1, f"{self.out2} {num_to_call}"]

    def __repr__(self) -> str:
        return f"{self.out1}\n{self.out2}"



class SmartPhone(Phone):
    def __init__(self, phone_num):
        super().__init__(phone_num)
    def run_app(self, num_to_call):
        self.dial(num_to_call)

class Iphone(Phone):
    def __init__(self, phone_num):
        super().__init__(phone_num)
    def run_app(self, num_to_call):
        print("opening phone")
        self.dial(num_to_call)
    def dial(self, num_to_call):
       rt = super().dial(num_to_call)
       print(f"{rt[0].lower()}\n{rt[1].lower()}")


class Bread():
    inf = {'kcal':50, 'carbs':10, 'fat':2, 'sodium':0.3}
    def get_nutrition(self, slices):
        return {key : value*slices for key, value in self.inf.items()}


class WholeWheat(Bread):
    inf = {'kcal':45, 'carbs':8, 'fat':2, 'sodium':0.1}

class RyeBread(Bread):
    inf = {'kcal': 40, 'carbs': 8, 'fat': 1, 'sodium': 0.2}




b2 = WholeWheat()
print(b2.get_nutrition(5))
