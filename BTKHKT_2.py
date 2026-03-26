# Bài 1: Số lẻ từ 1 đến 20
odds = [x for x in range(1, 21) if x % 2 != 0]
print(f"Số lẻ: {odds}")

# Bài 2: Chuỗi 'Hello' lặp 5 lần
hellos = ["Hello" for _ in range(5)]
print(f"Danh sách: {hellos}")

# Bài 1: Số chia hết cho 3 từ 0 đến 15
gen = (x for x in range(16) if x % 3 == 0)
print(f"Danh sách từ Generator: {list(gen)}")

# Bài 2: Dùng next() lấy 2 giá trị đầu tiên
gen = (x for x in range(16) if x % 3 == 0)
first = next(gen)
second = next(gen)
print(f"Giá trị 1: {first}, Giá trị 2: {second}")

#khacs
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 42]

plt.plot(x, y)
plt.title("Đồ thị đơn giản")
plt.xlabel("Trục X")
plt.ylabel("Trục Y")
plt.show()

numbers = [x for x in range(1, 101) if x % 3 == 0 and x % 5 == 0]
print(f"Số chia hết cho cả 3 và 5: {numbers}")

def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True

# Tạo Generator Expression
prime_gen = (x for x in range(1, 21) if is_prime(x))

# In từng số bằng next()
try:
    while True:
        print(next(prime_gen))
except StopIteration:
    pass # Kết thúc khi hết số