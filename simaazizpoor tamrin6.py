# کلاسها واشیا پایتون
# تعریف یک کلاس به صورت کد زیر میباشد:
class MyClass:
 x = 5
p1 = MyClass()
print(p1.x)
print("...............................................................")
# ویژگی های کلاس در پایتون
class Person:
 def init(self, name, age):
  self.name = name
  self.age = age
p1 = Person("Emil", 36)
print(p1.name)
print(p1.age)
print("...............................................................")
# متد های کلاس پایتون
class Person:
 def init(self, name):
 self.name = name
def greet(self):
 print("Hello, my name is " + self.name)
p1 = Person("Emil")
p1.greet()
print("......................................")
# متد های دارای پارامتر
class Calculator:
 def add(self, a, b):
  return a + b
 def multiply(self, a, b):
  return a * b
calc = Calculator()
print(calc.add(5, 3))
print(calc.multiply(4, 7))
print("......................................")
# متدinit
class Person:
 def init(self, name, age):
  self.name = name
  self.age = age
p1 = Person("Emil", 36)
print(p1.name)
print(p1.age)
print("....................................")
# در متد پایتونselfپارامتر
class Person:
 def init(self, name):
  self.name = name
 def printname(self):
  print(self.name)
p1 = Person("Tobias")
p2 = Person("Linus")
p1.printname()
p2.printname()
print("......................................")
# دسترسی به ویژگی :این دسترسی با استفاده از نماد نقطه انجام میپذیرد
class Car:
 def init(self, brand, model):
  self.brand = brand
  self.model = model
car1 = Car("Toyota", "Corolla")
print(car1.brand)
print(car1.model)
print("......................................")
# روش تغییر ویژگی ها
class Person:
 def init(self, name, age):
  self.name = name
  self.age = age
def celebrate_birthday(self):
 self.age += 1
 print(f"Happy birthday! You are now {self.age}")
p1 = Person("Linus", 25)
p1.celebrate_birthday()
p1.celebrate_birthday()
print("......................................")
# strمتد 
class Person:
 def init(self, name, age):
  self.name = name
  self.age = age
def str(self):
 return f"{self.name} ({self.age})"
p1 = Person("Tobias", 36)
print(p1)
print("///////////")
# 2مثال 
class Person:
 def init(self, name, age):
  self.name = name
  self.age = age
def str(self):
 return f"{self.name} ({self.age})"
p1 = Person("Tobias", 36)
print(p1)
print("......................................")
# روش های چند گانه
class Playlist:
 def init(self, name):
  self.name = name
  self.songs = []
def add_song(self, song):
 self.songs.append(song)
 print(f"Added: {song}")
def remove_song(self, song):
 if song in self.songs:
   self.songs.remove(song)
   print(f"Removed: {song}")
def show_songs(self):
 print(f"Playlist '{self.name}':")
 for song in self.songs:
  print(f"- {song}")
my_playlist = Playlist("Favorites")
my_playlist.add_song("Bohemian Rhapsody")
my_playlist.add_song("Stairway to Heaven")
my_playlist.show_songs() 
print("......................................")
#   انجام میشود del که با استفاده از کلمه کلیدی
class Person:
 def init(self, name):
  self.name = name
def greet(self):
  print("Hello!")
p1 = Person("Emil")
del Person.greet
p1.greet() 
print("......................................")
# ایجاد کلاس وراثت
class Person:
 def init(self, fname, lname):
  self.firstname = fname
  self.lastname = lname
 def printname(self):
  print(self.firstname, self.lastname)
x = Person("John", "Doe")
x.printname()
print("......................................")
# ایجاد کلاس فرزند
class Student(Person):
 pass
print("/////////")
x = Student("Mike", "Olsen")
x.printname()
print("......................................")
# دسترسی به کلاس داخلی از بیرون
class outer :
 def init(self):
  self.name = "Outer Class"
class Inner:
 def init(self):
   self.name = "Inner Class"
def display(self):
   print("This is the inner class")
outer=outer()
print(outer.name)
print("......................................")
# دسترسی به کلاس بیرونی از کلاس درونی
class outer: 
 def init(self):
   self.name = "Emil"
class Inner:
  def init(self, outer):
   self.outer = outer
def display(self):
   print(f"Outer class name: {self.outer.name}")
outer=outer()
inner = outer.Inner(outer)
inner.display()
print("///////////")
# مثال عملی
class Car:
 def init(self, brand, model):
  self.brand = brand
  self.model = model
  self.engine = self.Engine()
class Engine:
  def init(self):
    self.status = "Off"
  def start(self):
    self.status = "Running"
print("Engine started")
def stop(self):
    self.status = "Off"
print("Engine stopped")
def drive(self):
 if self.engine.status == "Running":
  print(f"Driving the {self.brand} {self.model}")
 else:
  print("Start the engine first!")
car = Car("Toyota", "Corolla")
car.drive()
car.engine.start()
car.drive()
print("......................................")
# یک کلاس میتواند چندین کلاس داخلی داشته باشد همانند قطعه کد زیر
class Computer:
 def init(self):
  self.cpu = self.CPU()
  self.ram = self.RAM()
class CPU:
  def process(self):
    print("Processing data...")
class RAM:
   def store(self):
     print("Storing data...")
computer = Computer()
computer.cpu.process()
computer.ram.store
print("......................................")
# چند ریختی پایتون 
class vehicle:
 def init(self, brand, model):
  self.brand = brand
  self.model = model
 def move(self):
  print("drive!")
class Car(vehicle):
 pass
class Boat(vehicle):
  def move(self):
   print("Sail!")
class Plane(vehicle):
  def move(self):
   print("Fly!")
car1 = Car("Ford", "Mustang") 
boat1 = Boat("Ibiza", "Touring 20") 
plane1 = Plane("Boeing", "747") 
for x in (car1, boat1, plane1):
 print(x.brand)
print(x.model)
x.move()
print("......................................")
# چند ریختی کلاس وراثت
class vehicle:
 def init(self, brand, model):
  self.brand = brand
  self.model = model
 def move(self):
  print("Move!")
class Car(vehicle):
 pass
class Boat(vehicle):
  def move(self):
   print("Sail!")
class Plane(vehicle):
  def move(self):
   print("Fly!")
car1 = Car("Ford", "Mustang") 
boat1 = Boat("Ibiza", "Touring 20") 
plane1 = Plane("Boeing", "747") 
for x in (car1, boat1, plane1):
 print(x.brand)
print(x.model)
x.move()


































