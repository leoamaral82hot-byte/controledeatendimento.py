atendimentos = []
while True: 
    nome = input("Digite o nome do paciente (ou 'sair' para encerrar): ")
    if nome.lower() == 'sair':
        print("Encerrando o registro de atendimentos.")
        break
    atendimento = input("Digite o tipo de atendimento (internação, consulta ou exame): ")
    while True:
        try:
            valor = float(input("Digite o valor do atendimento: "))
            if valor < 0:
                print("Valor não pode ser negativo. Tente novamente.")
                continue
            break
        except ValueError:
            print("Valor inválido. Por favor, digite um número.")
    atendimentos.append((nome, atendimento, valor))
total_arrecadado = sum(atendimento[2] for atendimento in atendimentos)
print(f"Total arrecadado no dia: R${total_arrecadado:.2f}")
print(f"Total de atendimentos realizados: {len(atendimentos)}")
tipos_atendimentos = {}
for atendimentos in atendimentos:
    tipo = atendimentos[1]
    if tipo in tipos_atendimentos:
        tipos_atendimentos[tipo] += 1
    else:
        tipos_atendimentos[tipo] = 1
if tipos_atendimentos:
    tipo_mais_realizado = max(tipos_atendimentos, key=tipos_atendimentos.get)
    print(f"Tipo de atendimento mais realizado: {tipo_mais_realizado} ({tipos_atendimentos[tipo_mais_realizado]} vezes)")
else:
    print("Nenhum atendimento registrado.")
    print("\nRelatório final de atendimentos:")
    for nome, atendimento, valor in atendimentos:
        print(f"Paciente: {nome}, Tipo de atendimento: {atendimento}, Valor: R${valor:.2f}")
