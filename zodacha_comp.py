sender_ip = input("Введите IP отправителя: ")
receiver_ip = input("Введите IP получателя: ")
message = input("Введите сообщение: ")

print(f"\nОтправитель: {sender_ip}")
print(f"Получатель: {receiver_ip}")

print(f'\nИсходное сообщение: "{message}"')

binary_bytes = []
print("\nПобайтовое представление:")

for char in message:
    code = ord(char)            
    binary = bin(code)[2:]     
    binary = binary.zfill(8)      
    binary_bytes.append(binary)
    print(f"{char} → {binary}")

print("\nОтправка...")
for i in range(1, 4):
    print(f"{i}...")

decoded = ""
for b in binary_bytes:
    number = int(b, 2)        
    char = chr(number)        
    decoded += char

print(f'\nПолучено сообщение: "{decoded}"')