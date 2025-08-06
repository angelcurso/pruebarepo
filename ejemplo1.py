edad = int(input("Ingresa tú edad:"))

if edad == 4:
    print("Entrada gratis")

elif edad > 4 and edad <= 12:
    print("paga boleto infantil de $40")

elif edad >= 13 and edad <=59:
    print("paga un boleto general de $70")
else:
    print("paga un boleto de adulto mayor con descuento del 35%")

    
    