listaClientes= []
cliente={
  "nome": "",
  "nasc": "",
  "cidade": "",
  "CPF": ""
}

listaProdutos= []
produto={
  "Nome": "",
  "valor": "",
  "qtde": 0
}


def cadastroCliente():
  cliente ["nome"] = input ("Digite o nome do cliente: ")
  cliente ["nasc"] = input ("Digite a data de nascimento do cliente: (dd/mm/aaa) ")
  cliente ["cidade"] = input ("Digite a cidade do cliente: ")
  cliente ["CPF"] = input ("Digite o CPF do cliente: ")
  listaClientes.append(cliente)

def cadastroProduto():
  produto ["Nome"] = input ("Digite o nome do produto: ")
  produto ["valor"] = input ("Digite o valor do produto: ")
  produto ["qtde"] = int(input ("Digite a quantidade do produto: "))
  listaProdutos.append(produto)

def exibeClientes():
  for cl in listaClientes:
    print (cl)

def exibeProdutos():
  for pro in listaProdutos:
    print (pro)


continuar= "s"

while (continuar=="s"):
  print("Opções: 1- cadastrar cliente\n", "2- exibir clientes\n", "3- cadastrar produto\n", "4- listar produtos\n")
  op= input("")

  if op=="1":
    cadastroCliente()
  elif op== "2":
    exibeClientes()
  elif op== "3":
    cadastroProduto()  
  elif op== "4":
    exibeProdutos()
  continuar = input("deseja continuar? (Se sim digite s) ")


