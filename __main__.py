from funcoes import menu, leia, salvar_planilha, formatar
from models import *
from openpyxl import load_workbook
from openpyxl.utils.exceptions import InvalidFileException
from rich import print
from rich.panel import Panel

# Programa principal

estoque_produtos = BancoDeProdutos()

# Carregando produtos
print('[italic red]OBS: [bold yellow]Feche o Excel antes de executar o programa e cole a planilha de produtos [bold purple].xlsx [bold yellow]nesta pasta.[/]\n')

while True:
    try:
        nome_arq = str(input('Nome do arquivo: ').strip())

        if not nome_arq.endswith(".xlsx"):
            nome_arq += ".xlsx"

        arquivo = load_workbook(nome_arq)
        planilha = arquivo.active
    except (InvalidFileException, OSError):
        print('[bold red]<Arquivo não encontrado>[/]')
    else:
        tem_dados = False

        for linha in planilha.iter_rows(min_row=2, values_only=True):
            if any(celula is not None for celula in linha):
                tem_dados = True
                break
        if not tem_dados:
            print("[bold red]Erro. Planilha vazia.[/]")
            exit()
        print("[bold green]<PASTA ENCONTRADA>[/]")

        for linha in planilha.iter_rows(min_row=2, values_only=True):
            try:
                if linha[1] is None or linha[2] is None:
                    raise ValueError
                produto = Produto(
                        int(linha[0]),
                        str(linha[1]),
                        str(linha[2]),
                        float(linha[3]),
                        int(linha[4])
                    )
            except (ValueError, TypeError):
                print(f'[bold red]Erro. Falha ao carregar produtos\n[bold yellow]Certifique-se de estar com a planilha corretamente estruturada')
                conteudo =  'ID=Numero inteiro | Nome=Texto | Categoria=Texto | Valor=Valor | Estoque=Numero inteiro'
                painel = Panel.fit(
                    conteudo,
                    title="Estrutura esperada da planilha"
                )
                print(painel)
                exit()
            else:
                estoque_produtos.inserir_produtos(produto)
        print("[bold yellow]PRODUTOS CARREGADOS.[/]")
        break
    
# Fluxo principal

while True:
    opcao = menu("Comprar produto", "Ver produtos")
    if opcao == 1:
        nome_do_produto = str(input("Nome do produto que deseja comprar: ").strip())
        if produto := estoque_produtos.buscar_produto(nome_do_produto):
            try:
                produto.comprar()
            except ValueError as e:
                print(f'[bold red]Erro. {e}[/]')
            else:
                print('[bold green]Compra realizada.[/]')
                salvar_planilha(arquivo, nome_arq, planilha, estoque_produtos.produtos)
        else:
            print(f'[bold red]Erro. Produto "{nome_do_produto}" não existe em nosso estoque.[/]')
    elif opcao == 2:
        opcao = menu('Ver todos', 'Ver categoria')

        if opcao == 1:
            for produto in estoque_produtos.produtos:
                print(f'- ID: {produto.id:<4} | Nome: {produto.nome:<25} | Categoria: {produto.categoria:<15} | Preço: {formatar(produto.preco):<10} | Quantidade em estoque: {produto.estoque}')
        
        elif opcao == 2:
            categorias = sorted(
                {produto.categoria for produto in estoque_produtos.produtos}
            )

            print("[bold purple]Qual categoria?[/]".center(40, '-'))
            for categoria in categorias:
                print(f'- {categoria}')
            print('-' * 30)

            nome_categoria = str(input("Nome da categoria: ").strip())

            if estoque_produtos.buscar_categoria(nome_categoria):
                print(f'[bold blue]PRODUTOS DA CATEGORIA {nome_categoria.upper()}[/]'.center(150, '-'))
                print()
                for produto in estoque_produtos.produtos:
                    if produto.categoria.upper() == nome_categoria.upper():
                        print(f'- ID: {produto.id:<4} | Nome: {produto.nome:<25} | Categoria: {produto.categoria:<15} | Preço: {formatar(produto.preco):<10} | Quantidade em estoque: {produto.estoque}')
            else:
                print(f"[bold red]Erro. Não temos produtos da categoria '{nome_categoria}'[/]")
        

