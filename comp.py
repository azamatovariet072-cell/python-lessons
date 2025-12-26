a = input("Ведите свой айпи:")
b = input("Ведите айпи получателя:")
c = input("Ведите сообщения которое хочете отпровить:")

print(f"Отпрвитель: {a}")
print(f"Получатель: {b}")

print(f"Сообщение: {c}")

d = []

print("Побайтовое представление:")

for char in c:
    code = ord(char)            
    binary = bin(code)[2:]     
    binary = binary.zfill(8)      
    d.append(binary)
    print(f"{char} → {binary}")

print("Отправка...")
for i in range(1, 4):
    print(f"{i}...")

decoded = ""
for b in d:
    number = int(b, 2)        
    char = chr(number)        
    decoded += char

print(f'Получено сообщение: "{decoded}"')