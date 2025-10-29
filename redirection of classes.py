import webbrowser
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# Armazenar as aulas
agenda = []

# Adicionar nova aula
def adicionar_aula():
    print("\n--- Adicionar Aula ---")
    disciplina = input("Nome da disciplina: ")
    dia = input("Dia da semana (ex: Segunda): ")
    horario = input("Horário (ex: 14:00): ")
    link = input("Link do Teams: ")

    if not disciplina or not dia or not horario or not link:
        print("Todos os campos são obrigatórios.")
        return

    aula = {
        "disciplina": disciplina,
        "dia": dia,
        "horario": horario,
        "link": link
    }
    agenda.append(aula)
    print("Aula adicionada com sucesso!")

# Exibir a agenda
def exibir_agenda():
    print("\n--- Agenda de Aulas ---")
    if not agenda:
        print("Nenhuma aula cadastrada.")
    else:
        for i, aula in enumerate(agenda):
            print(f"{i + 1}. {aula['disciplina']} - {aula['dia']} às {aula['horario']}")

# Abrir link da aula no navegador
def abrir_link():
    exibir_agenda()
    if not agenda:
        return
    try:
        escolha = int(input("\nDigite o número da aula para abrir o link: "))
        aula = agenda[escolha - 1]
        webbrowser.open(aula['link'])
        print("🔗 Redirecionando para o Teams...")
    except (IndexError, ValueError):
        print("Opção inválida.")

# Gerar PDF da agenda
def gerar_pdf():
    if not agenda:
        print("Não há aulas para exportar.")
        return

    filename = "Agenda_Aulas_Online.pdf"
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    y = height - 50

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, "Agenda de Aulas Online")
    y -= 30

    c.setFont("Helvetica", 12)
    for aula in agenda:
        texto = f"{aula['disciplina']} - {aula['dia']} às {aula['horario']}"
        c.drawString(50, y, texto)
        y -= 20
        c.drawString(70, y, f"Link: {aula['link']}")
        y -= 30
        if y < 100:
            c.showPage()
            y = height - 50
            c.setFont("Helvetica", 12)

    c.save()
    print(f"PDF gerado com sucesso: {filename}")

# Menu
def menu():
    while True:
        print("\n=== MENU ===")
        print("1. Adicionar aula")
        print("2. Ver agenda")
        print("3. Abrir link do Teams")
        print("4. Exportar agenda em PDF")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_aula()
        elif opcao == "2":
            exibir_agenda()
        elif opcao == "3":
            abrir_link()
        elif opcao == "4":
            gerar_pdf()
        elif opcao == "5":
            print("Encerrando...")
            break
        else:
            print("Opção inválida. Tente novamente.")

menu()