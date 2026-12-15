import datetime as dt
import json
import os

ARQUIVO = "dados.json"

def ler_arquivo():

    # Se o arquivo não existe, ele cria
    if not os.path.exists(ARQUIVO):
        arquivo_inicial = {"clientes": [], "servicos": [], "veiculos": []}

        with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
            json.dump(arquivo_inicial, arquivo, indent=4)

        return arquivo_inicial
    else:
        # Abre o arquivo e "converte" para json
        with open(ARQUIVO, "r", encoding="utf-8") as file:
            dados = json.load(file)

        return dados

def escrever_arquivo(dicionario):
    #Certifica de que há o arquivo
    ler_arquivo()

    # Abre o arquivo em modo de escrita
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(dicionario, arquivo, indent=4)

def pega_dados(tipo):
    mensagem = {
        "nome": "Digite o nome do cliente: ",
        "telefone": "Digite o telefone do cliente: ",
        "cpf": "Digite o CPF do cliente: ",
        "marca": "Digite a marca do veículo: ",
        "modelo": "Digite o modelo do veículo: ",
        "ano": "Digite o ano do veículo: ",
        "placa": "Digite o placa do veículo: ",
        "id": "Digite o código:"
    }

    texto = ""

    while True:
        texto = input(mensagem[tipo]).strip()

        if len(texto) < 1:
            print("O campo não pode estar vazio")
            continue
        else:
            match tipo:
                case "telefone":
                    if len(texto) < 10 or len(texto) > 11 or not texto.isdecimal():
                        print("Telefone inválido\nDigite o telefone com DDD e sem símbolos")
                        continue
                case "cpf":
                    if not len(texto) == 11 or not texto.isdecimal():
                        print("CPF inválido\nDigite o CPF sem símbolos")
                        continue
                case "ano":
                    if not len(texto) == 4 or not texto.isdecimal():
                        print("Ano inválido\nDigite o ano com quatro dígitos numéricos")
                        continue
                    elif int(texto) > dt.date.today().year:
                        print(f"Ano inválido\nO ano precisa ser menor que {dt.date.today().year + 1}")
                        continue
                    elif int(texto) < 1856:
                        print("Ano inválido\nHaha, acho que alguém inventou o carro aqui")
                        continue
                case "placa":
                    if not len(texto) == 7:
                        print("Placa inválida\nA placa deve ter 7 dígitos")
                        continue
                case "id":
                    if not texto.isdecimal():
                        print("Código inválido\nO código deve ser um número")
                case _:
                    pass
            break

    return texto


def cadastrar_cliente(lista_cliente):
    print("\n CADASTRO DE CLIENTE ")

    # Busca se existe um cliente o cpf igual
    # do contrário gera um id sequencial para o cliente
    cpf = pega_dados("cpf")
    for i in lista_cliente:
        if i["cpf"] == cpf:
            print("CPF já existente!")
            return

    nome = pega_dados("nome")
    telefone = pega_dados("telefone")

    # Cria cliente
    cliente = {
        "id": len(lista_cliente) + 1,
        "nome": nome,
        "telefone": telefone,
        "cpf": cpf
    }

    # Adiciona a lista de cliente
    lista_cliente.append(cliente)

    print("Cliente cadastrado!")
    print(f"Código do cliente: {cliente["id"]}")

    return cliente


def cadastrar_veiculos(lista_veiculo, lista_cliente):

    # Confere se há clientes existentes, do contrário retorna
    print("\n CADASTRO DE VEICULOS")
    if len(lista_cliente) == 0:
        print("cadastre um cliente!!")
        return

    # Lista todos os clientes existentes
    print("\n CLIENTES CADASTRADOS ")
    for cliente in lista_cliente:
        print(cliente["id"], "-", cliente["nome"])

    # Pede um id, e confere se ele existe na lista de clientes
    id_cliente = int(pega_dados("id"))
    if id_cliente > len(lista_cliente) + 1 or id_cliente < 1:
        print("Cliente não existente!")
        return

    # Pede o número da placa, e verifica se já existe
    # um carro registrado com esta placa, se sim, retorna
    placa = pega_dados("placa").upper()
    for veiculo in lista_veiculo:
        if veiculo["placa"] == placa:
            print("placa já existente no cadastro!")
            return

    marca = pega_dados("marca")
    modelo = pega_dados("modelo")
    ano = pega_dados("ano")

    carro = {
        "codigo": len(lista_veiculo) + 1,
        "cliente": id_cliente,
        "marca": marca,
        "modelo": modelo,
        "ano": ano,
        "placa": placa
    }
    lista_veiculo.append(carro)

    print("\nVeículo cadastrado com sucesso!")
    print("Código do veículo:", carro["codigo"])


def cadastrar_servico(veiculos, lista_servicos):
    print("\n REGISTRAR SERVIÇO ")
    if len(veiculos) == 0:
        print("Não existem veículos cadastrados!")
        return
    placa = input("Digite a placa do veículo: ").strip().upper()
    encontrado = False

    codigo = len(lista_servicos) + 1
    servico = {
        "codigo": codigo,
        "valor": "",
        "placa": "",
        "tipo": "",
        "data": dt.date.today().strftime('%d/%m/%Y'),
        "status": "Em andamento",
    }

    # Verificação da Placa
    while not encontrado:

        # Varre a lista de carros buscando a placa digitada
        for carro in veiculos:
            if placa == carro["placa"]:
                print("Carro encontrado")
                servico["placa"] = carro["placa"]
                encontrado = True
                break
            else:
                pass

        if encontrado:
            print("Carro encontrado com sucesso")
        else:
            print("Carro não encontrado, tente novamente")
            placa = input("Digite a placa do veículo").strip()

    # Mostrar serviços
    print('''
        Serviço                         Valor
    1 - Troca de óleo:                   R$180,00
    2 - Alinhamento:                     R$100,00
    3 - Balanceamento:                   R$80,00
    4 - Revisão completa:                R$450,00
    5 - Troca de pastilhas de freio:     R$250,00
    6 - Diagnóstico eletrônico:          R$120,00
    ''')
    opcao = input("Digite o serviço desejado usando o menu numérico: ")

    while True:
        try:
            opcao_numero = int(opcao)

            if opcao_numero >= 1 and opcao_numero <= 6:
                break
            else:
                print("Opção inválida!")

        except ValueError:
            print("Digite apenas números!")
        opcao = input("Digite o serviço desejado usando o menu numérico: ").strip()

    match str(opcao):
        case "1":
            servico["tipo"] = "Troca de óleo"
            servico["valor"] = 180
        case "2":
            servico["tipo"] = "Alinhamento"
            servico["valor"] = 100
        case "3":
            servico["tipo"] = "Balanceamento"
            servico["valor"] = 80
        case "4":
            servico["tipo"] = "Revisão completa"
            servico["valor"] = 450
        case "5":
            servico["tipo"] = "Troca de pastilhas de freio"
            servico["valor"] = 250
        case "6":
            servico["tipo"] = "Diagnóstico eletrônico"
            servico["valor"] = 120

    lista_servicos.append(servico)

    print("\nServiço registrado com sucesso!")
    print("Código do serviço: ", codigo)


def listar_veiculos(cliente, veiculos):
    print("\n VEICULOS CADASTRADOS")
    if len(veiculos) == 0:
        print("Não existem veiculos cadastrados!")
        return
    for i in veiculos:
        nome_cliente = ""
        for j in cliente:
            if j["id"] == i["cliente"]:
                nome_cliente = j["nome"]
    print("\n codigo: ", i["codigo"])
    print("Proprietario: ", nome_cliente)
    print("Marca: ", i["marca"])
    print("Modelo: ", i["modelo"])
    print("Placa: ", i["placa"])
    print("Ano: ", i["ano"])


def consultar_servicos(servicos, veiculos):
    placa = pega_dados("placa")
    encontrado = False
    veiculo = ""
    while not encontrado:

        # Varre a lista de carros buscando a placa digitada
        for carro in veiculos:
            if placa == carro["placa"]:
                print("Carro encontrado")
                veiculo = carro
                encontrado = True
                break

        if encontrado == False:
            print("Carro não encontrado, tente novamente")
            return
            placa = pega_dados("placa")

    encontrou_servico = False

    for i in servicos:
        if i["placa"] == veiculo["placa"]:
            encontrou_servico = True
            print("\n SERVIÇO")
            print("Codigo do servico: ", i["codigo"])
            print("Tipo do servico: ", i["tipo"])
            print("Data do servico: ", i["data"])
            print("Valor do servico: ", i["valor"])
            print("Status do servico: ", i["status"])
            print("Marca do veiculo: ", veiculo["marca"])
            print("Modelo do veiculo: ", veiculo["modelo"])
            print("Ano do veiculo: ", veiculo["ano"])

    if encontrou_servico == False:
        print("Serviço não encontrado!")


def finalizar_servico(servicos):
    print("\n FINALIZAR SERVIÇO")
    try:
        codigo = int(input("Digite o código do serviço: "))
    except ValueError:
        print("Código inválido!")
        return
    encontrado = False
    for i in servicos:
        if i["codigo"] == codigo:
            encontrado = True
            if i["status"] == "Finalizado":
                print("Serviço finalizado!")
                return
            else:
                i["status"] = "Finalizado"
                i["conclusao"] = dt.date.today().strftime('%d/%m/%Y')
    if encontrado == False:
        print("Serviço não encontrado!")

# Quantidade total de serviços registrados.
# Quantidade de serviços em andamento.
# Quantidade de serviços finalizados.
# Valor total dos serviços finalizados.
# Valor total dos serviços em andamento.
# Faturamento geral da oficina.

def faturamento(servicos):
    print("\n FATURAMENTO DA OFICINA ")

    total_servicos = len(servicos)

    servicos_andamento = 0
    servicos_finalizados = 0

    valor_andamento = 0
    valor_finalizados = 0

    for servico in servicos:
        valor = float(servico["valor"])

        if servico["status"] == "Em andamento":
            servicos_andamento += 1
            valor_andamento += valor

        elif servico["status"] == "Finalizado":
            servicos_finalizados += 1
            valor_finalizados += valor
            
    faturamento_geral = valor_andamento + valor_finalizados

    print("\nQuantidade total de serviços:", total_servicos)

    print("Serviços em andamento:", servicos_andamento)

    print("Serviços finalizados:", servicos_finalizados)

    print("\nValor dos serviços finalizados: R$ ", valor_finalizados)

    print("Valor dos serviços em andamento: R$ ", valor_andamento)

    print("--------------------------------------------")
    print("Faturamento geral: R$ ", faturamento_geral)
    print("============================================")

# def salvar_dados():

# def importar_dados():

def main():
    arquivo = ler_arquivo()
    veiculos = arquivo["veiculos"]
    cliente = arquivo["clientes"]
    servicos = arquivo["servicos"]

    while True:

        print('''
================================================
    OFICINA DO JOÃO
================================================
1 - Cadastro de Cliente:
2 - Cadastro de Veículo:
3 - Registrar Serviço:
4 - Listar Veículos:
5 - Consultar Serviços:
6 - Finalizar Serviço:
7 – Faturamento:
0 - Sair do Programa!
=================================================
''')
        opcao = int(input("Escolha uma opção: "))

        match opcao:

            case 1:
                cadastrar_cliente(cliente)

            case 2:
                cadastrar_veiculos(veiculos, cliente)

            case 3:
                cadastrar_servico(veiculos, servicos)

            case 4:
                listar_veiculos(cliente, veiculos)

            case 5:
                consultar_servicos(servicos, veiculos)

            case 6:
                finalizar_servico(servicos)

            case 7:
                faturamento(servicos)

            # case 8:
            #    salvar_dados(salvar dados)

            # case 9:
            #    importar_dados(importar dados)

            case 0:
                escrever_arquivo({"clientes":cliente, "servicos":servicos,"veiculos":veiculos})
                print("encerrado")
                break


if __name__ == "__main__":
    main()
