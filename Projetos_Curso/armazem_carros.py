# SIMULADOR DE BANCO DE DADOS

# Bibliotecas Importadas: 
import os
import time 

# Variaveis 
carros = []
proximo_id = 1
while True: # MENU
    print("============ MENU ===========")
    print("1. Cadastrar carro")
    print("2. Listar carros")
    print("3. editar carro")
    print("4. Excluir carro")
    print("0. Sair")
    opcao = input("Digite a opção desejada: ")


    #CRIAR
    if opcao == "1":
        marca = input("Digite a marca do carro: ").title()
        preco = float(input("Digite o preço do carro: "))
        modelo = input("Digite o modelo do carro: ").title()

        carro = {
            "id": proximo_id,
            "marca": marca,
            "preco": preco,
            "modelo": modelo
        }
        carros.append(carro)
        proximo_id += 1
        with open("carros.txt", "w") as arquivo:
            for carro in carros:
                arquivo.write(str(carro) + "\n")
        print("Carro cadastrado com sucesso!")


    # READ
    elif opcao == "2":
        if not carros:
            print("Nenhum carro cadastrado.")
        else:
            print("Carros cadastrados:")
            for carro in carros:
                print(f"ID: {carro['id']}, Marca: {carro['marca']}, Preço: R${carro['preco']:.2f}, Modelo: {carro['modelo']}")
    
   # ATUALIZAR 
    elif opcao == '3':
        os.system('cls')
        print('\n Lista de carros: ')
        for carro in carros:
            print(f'ID: {carro['id']} | Modelo: {carro['modelo']} | Preço: {carro['preco']} | Marca: {carro['marca']}')
        id_busca = int(input('Digite o id do carro para Atualizar: '))

        encontrado = False

        for carro in carros:
            if carro['id'] == id_busca:
                novo_modelo =input('Digite o novo modelo: ').title()
                novo_preco = float(input('Digite o novo Preço: ').replace(',','.'))
                nova_marca = input('Digite a nova marca: ').title()

                carro['modelo'] = novo_modelo
                carro['preco'] = novo_preco
                carro['marca'] = nova_marca

                print('Carro atualizado com sucesso!')
                encontrado = True
                break
        if not encontrado:
            print('Carro não encontrado')
     


    # DELETE
    elif opcao == "4":
         print('\n Lista de carros')
         for carro in carros:
             print(f"ID: {carro['id']} | Modelo: {carro['modelo']} | Preço: {carro['preco']} | Marca: {carro['marca']}")

     
     # SAIR
    elif opcao == "0":
     total = 20
     barra = ""
     print('Saindo do sistema...')
     for i in range(1, total+1):
        barra += '🟩'
        porcentagem = int((i/total)*100)
        vazio ='🔳'*(total - i)
        print(f'\r[{barra}{vazio}] {porcentagem}%', end="")
        time.sleep(0.3)
     break

    else:
        print("Invalido!")
