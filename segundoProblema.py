"""
A turma da faculdade está organizando uma viagem e decidiram ir de onibus.
porém ainda não se sabe quantas pessoas de fato vão.
o veículo que pensaram em alugar possui uma quantidade limitada de lugares.
cada viagem tem que possuir pelo menos 1 professor acompanhando a turma.
"""
numero_de_estudantes = int(input("Número de pessoas:"))
numero_de_professores = int(input("Número de professores:"))
resposta_positiva = "1 ônibus"
total=numero_de_estudantes + numero_de_professores
onibus = 1500.00
van = 500
vanonibus = van+onibus
dois_bus = onibus+onibus
quantidade_pessoas_a_mais = total-50

print(f"quantidade total de pessoas: {total}")
print(f"pessoas a mais que o limite de um veículo:{quantidade_pessoas_a_mais}")

if total <= 50 and quantidade_pessoas_a_mais<0:
    print(f"{resposta_positiva} O valor é de R$1500")
    print(f"Ficaria:{(1500)//(total)} Reais para cada pessoa")
else:
  if quantidade_pessoas_a_mais<=10:
    print("vai precisar de só mais uma van")
  else:
    print("mais um ônibus da conta?")
  while True:
    pergunta = input("Vai querer mais um ônibus ou uma van?").strip().lower()
    if pergunta == "van":
      print(f"Valor é de R${vanonibus}")
      print(f"Ficaria:{(vanonibus)//(total)} Reais para cada pessoa")
      break
    elif pergunta == "ônibus" or pergunta == "onibus":
      print(f"Valor é de R${dois_bus}")
      print(f"Ficaria:{(dois_bus)//(total)} Reais para cada pessoa")
      break
    else:
      print("Resposta inválida! Por favor, digite apenas 'van' ou 'ônibus'.")

