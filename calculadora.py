def soma(x, y):
    return x + y

def subtracao(x, y):
    return x - y

def multiplicacao(x, y):
    return x * y

def divisao(x, y):
    return x / y
def menu () :
   print("1 - soma")
   print("2 - subtração")
   print("3 - multiplicação")
   print("4 - divisão")
while True : # faz com que assim que o tudo oq estiver dentro rodar e volta para p inicio 
  menu()
  Op = int(input("--- Qual operacao numerica deseja realizar? ---\n")) 
  a =int(input("Informe o primeiro numero :\n"))
  b =int(input("Informe o segundo numero :\n"))

  while a > 0 and b > 0 :
   if Op == 1 :
      print(f"O resultado e {soma(a,b)}")
      break
   elif Op == 2 :
     print(f"O resultado e {subtracao(a,b)}" )
     break
   elif Op == 3 : 
     print(f"O resultado e {multiplicacao(a,b)}" )
     break
   elif Op == 4 :
     print(f"O resultado e {divisao(a,b): .2f}" )
     break
   else : 
     print("Operacao Invalida\n Tente Novamente..")
     break    

  continuar = input("Deseja continuar? s / n\n")
  if continuar.lower() == "n" : #LOWER transforma todo texto em minusculo
         print("ate mais!")
         break
   



          


   

  

