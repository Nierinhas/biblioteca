def cadastrar_livros(lista):
    print("\nCadastro de livros.")
    titulo = input("Digite o título do livro: ").strip()
    autor = input("Digite o autor do livro: ").strip()
    ano = int(input("Digite o ano do lançamento do livro: "))

    livro = {
        "titulo": titulo,
        "autor": autor,
        "ano": ano
    }

    lista.append(livro)
    print("Livro adicionado à biblioteca.")


def mostrar_livros(lista):
    if len(lista) == 0:
        return []

    return lista.copy()


def buscar_por_titulo(lista):
    if len(lista) == 0:
        return []

    buscar_titulo = input("Por qual título você deseja buscar? ").strip().lower()
    encontrados = []

    for livro in lista:
        if livro["titulo"].lower().strip() == buscar_titulo:
            encontrados.append(livro)

    return encontrados


def buscar_por_autor(lista):
    if len(lista) == 0:
        return []

    buscar_autor = input("Por qual autor você deseja buscar? ").strip().lower()
    encontrados = []

    for livro in lista:
        if livro["autor"].lower().strip() == buscar_autor:
            encontrados.append(livro)

    return encontrados


def buscar_por_ano(lista):
    if len(lista) == 0:
        return []

    buscar_ano = int(input("Por qual ano de lançamento você deseja buscar? ").strip())
    encontrados = []

    for livro in lista:
        if livro["ano"] == buscar_ano:
            encontrados.append(livro)

    return encontrados


biblioteca = []

while True:
    print("\nMenu Biblioteca:")
    print("1 - Cadastrar livro")
    print("2 - Mostrar biblioteca")
    print("3 - Buscar por título")
    print("4 - Buscar por autor")
    print("5 - Buscar por ano")
    print("0 - Sair")

    opcao = input("Digite uma opção: ")

    if opcao == "1":
        cadastrar_livros(biblioteca)

    elif opcao == "2":
        resultados = mostrar_livros(biblioteca)

        if len(resultados) == 0:
            print("A biblioteca está vazia.")
        else:
            print("\nBiblioteca de livros:")
            for livro in resultados:
                print("------------------")
                print("Título:", livro["titulo"])
                print("Autor:", livro["autor"])
                print("Ano:", livro["ano"])

    elif opcao == "3":
        resultados = buscar_por_titulo(biblioteca)

        if len(resultados) == 0:
            print("Título não encontrado.")
        else:
            for livro in resultados:
                print("------------------")
                print("Título:", livro["titulo"])
                print("Autor:", livro["autor"])
                print("Ano:", livro["ano"])

    elif opcao == "4":
        resultados = buscar_por_autor(biblioteca)

        if len(resultados) == 0:
            print("Autor não encontrado.")
        else:
            for livro in resultados:
                print("------------------")
                print("Título:", livro["titulo"])
                print("Autor:", livro["autor"])
                print("Ano:", livro["ano"])

    elif opcao == "5":
        resultados = buscar_por_ano(biblioteca)

        if len(resultados) == 0:
            print("Ano não encontrado.")
        else:
            for livro in resultados:
                print("------------------")
                print("Título:", livro["titulo"])
                print("Autor:", livro["autor"])
                print("Ano:", livro["ano"])

    elif opcao == "0":
        print("Fechando biblioteca.")
        break

    else:
        print("Opção inválida.")
