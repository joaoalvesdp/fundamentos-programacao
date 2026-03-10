# programa calculadora com if-elif-else
# março 2026

op = input("digite 1 para soma, 2 para subtração, 3 para multiplicação, 4 para divisão, 5 para potenciação, 6 para radiciação")
op = int(op)

a = input("DIGITE O 1° NÚMERO: ")
a = int(a)

b = input("DIGITE O 2° NÚMERO: ")
b = int(b)

if(op == 1):
	print (a + b)
	
elif(op == 2):
	print (a - b)
	
elif(op == 3):
	print (a * b)
    
elif(op == 4):
    print (a / b)
    
elif(op == 5):
    print (a ** b)
    
elif(op == 6):
    print (a ** (0.5))
    
else:
    print("Digite uma opção valida")
    
input()