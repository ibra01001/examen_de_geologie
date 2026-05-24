# question 1 creation de la list avec trois valeurs floats
magnitude = [2.5,3.1,4.6]
print(magnitude)

# question 2 adding 5.2 a la fin using functions


def adding_magnitude():
 global magnitude  
 magnitude += [5.2]
 print(magnitude)
adding_magnitude()

# question 3 taille de list
print(len(magnitude))

# question 4 list par order croissant (la list est deja par order)
print(sorted(magnitude))

# question 5 if condition


if len(magnitude) == 4: print("L` enregisterment des magnitude est complete!")




