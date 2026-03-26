# Bai 1: quan ly sach
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def display_info(self):
        print(f"Sách: {self.title} | Tác giả: {self.author} | Năm XB: {self.year}")

# Tạo 2 đối tượng Book
book1 = Book("Dế Mèn Phiêu Lưu Ký", "Tô Hoài", 1941)
book2 = Book("Lão Hạc", "Nam Cao", 1943)

# Hiển thị thông tin
book1.display_info()
book2.display_info()

#Bai 2: tai khoan ngan hang
class BankAccount:
    def __init__(self, account_number, balance=0):
        self.__account_number = account_number # Private attribute
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Đã nạp {amount:,} VNĐ.")
        else:
            print("Số tiền nạp không hợp lệ.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Đã rút {amount:,} VNĐ.")
        else:
            print("Số dư không đủ hoặc số tiền không hợp lệ.")

    def get_balance(self):
        return self.__balance

# Thực hiện giao dịch
acc = BankAccount("123456789", 1000000)
acc.deposit(500000)
acc.withdraw(200000)
print(f"Số dư hiện tại: {acc.get_balance():,} VNĐ")
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

#Bai 3: 
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age) # Gọi hàm khởi tạo của lớp cha
        self.student_id = student_id

    def study(self):
        print(f"Sinh viên {self.name} (ID: {self.student_id}) đang học bài.")

# Tạo đối tượng sinh viên
sv = Student("Minh", 20, "VJU123")
sv.study()
class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"{self.year} {self.brand} {self.model}")

class Car(Vehicle):
    def __init__(self, brand, model, year, num_doors):
        super().__init__(brand, model, year)
        self.num_doors = num_doors

    def display_info(self): # Ghi đè phương thức (Polymorphism)
        print(f"Ô tô: {self.year} {self.brand} {self.model}, Số cửa: {self.num_doors}")

class Bike(Vehicle):
    def __init__(self, brand, model, year, bike_type):
        super().__init__(brand, model, year)
        self.bike_type = bike_type

    def display_info(self):
        print(f"Xe đạp: {self.year} {self.brand} {self.model}, Loại: {self.bike_type}")

# Tạo đối tượng và gọi hàm
my_car = Car("Toyota", "Camry", 2024, 4)
my_bike = Bike("Giant", "Escape 3", 2023, "Road")

my_car.display_info()
my_bike.display_info()

# Bai 4: Vehicle
class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"{self.year} {self.brand} {self.model}")

class Car(Vehicle):
    def __init__(self, brand, model, year, num_doors):
        super().__init__(brand, model, year)
        self.num_doors = num_doors

    def display_info(self): # Ghi đè phương thức (Polymorphism)
        print(f"Ô tô: {self.year} {self.brand} {self.model}, Số cửa: {self.num_doors}")

class Bike(Vehicle):
    def __init__(self, brand, model, year, bike_type):
        super().__init__(brand, model, year)
        self.bike_type = bike_type

    def display_info(self):
        print(f"Xe đạp: {self.year} {self.brand} {self.model}, Loại: {self.bike_type}")

# Tạo đối tượng và gọi hàm
my_car = Car("Toyota", "Camry", 2024, 4)
my_bike = Bike("Giant", "Escape 3", 2023, "Road")

my_car.display_info()
my_bike.display_info()