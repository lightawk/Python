# ================ #
#    Numériques    #
# ================ #

num_1 = 3.1416
# Affiche le type de la variable
print(type(num_1))

# Operations sur les nombres
print(3 + 2)
print(3 % 2)
print(3 * 2 + 1)
num_2 = 2
num_2 = num_2 + 1
num_2+=1
print(num_2)

num = -3.14
print(abs(num))
print(round(num, 1))

# Comparaison
print(num1 == num2)

# Cast
var1="100"
var2="200"
print(int(var1) + int(var2))

# ================ #
#    Operateurs    #
# ================ #

print("Hello" + "World")

# Modulo
print(10 % 2)
# Division entiere
print(10 // 3)
# Puissance
print(2 ** 4)

# Listes
a = [1, 2, 3]
b = [1, 2, 3]
# Verifier l'egalite
print(a == b)
# L'objet "a" n'est pas egal a l'objet "b" en memoire (verifier l'objet)
print(id(a))
print(id(b))
print(a is b)
# Sauf pour les nombres de -5 a 256 (meme adresse memoire)