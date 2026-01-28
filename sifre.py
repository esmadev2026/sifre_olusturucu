import random


karakterler="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

uzunluk= int(input("Istediyiniz parola uzunlugunu yaziniz."))

parola=""

for i in range (uzunluk):

    secilenkarakter=random.choice(karakterler)

    parola += secilenkarakter

print(parola)
