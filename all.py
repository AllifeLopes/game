import tkinter as tk
from tkinter import ttk, messagebox
import random
from collections import Counter


class SimuladorProbabilidade:
    def __init__(self, root):
        self.root = root
        self.root.title("ProbLab - Simulador de Probabilidade")
        self.root.geometry("900x650")
        self.root.configure(bg="#f4f6f8")

        titulo = tk.Label(
            root,
            text="ProbLab - Simulador de Probabilidade",
            font=("Arial", 20, "bold"),
            bg="#f4f6f8",
            fg="#1f3b57"
        )
        titulo.pack(pady=15)

        subtitulo = tk.Label(
            root,
            text="Escolha um módulo para estudar probabilidade na prática",
            font=("Arial", 11),
            bg="#f4f6f8",
            fg="#555"
        )
        subtitulo.pack()

        botoes_frame = tk.Frame(root, bg="#f4f6f8")
        botoes_frame.pack(pady=20)

        tk.Button(
            botoes_frame, text="Moeda / Dado", width=18, height=2,
            command=self.abrir_moeda_dado, bg="#4caf50", fg="white", font=("Arial", 11, "bold")
        ).grid(row=0, column=0, padx=10, pady=10)

        tk.Button(
            botoes_frame, text="Urna", width=18, height=2,
            command=self.abrir_urna, bg="#2196f3", fg="white", font=("Arial", 11, "bold")
        ).grid(row=0, column=1, padx=10, pady=10)

        tk.Button(
            botoes_frame, text="Baralho", width=18, height=2,
            command=self.abrir_baralho, bg="#ff9800", fg="white", font=("Arial", 11, "bold")
        ).grid(row=0, column=2, padx=10, pady=10)

        tk.Button(
            botoes_frame, text="Eventos Personalizados", width=20, height=2,
            command=self.abrir_eventos, bg="#9c27b0", fg="white", font=("Arial", 11, "bold")
        ).grid(row=0, column=3, padx=10, pady=10)

        self.area_resultado = tk.Text(root, width=100, height=25, font=("Consolas", 11))
        self.area_resultado.pack(pady=10)

        self.escrever_resultado(
            "Bem-vindo ao ProbLab!\n\n"
            "Clique em um dos módulos acima para começar.\n"
            "Você poderá simular experimentos aleatórios e observar as frequências dos resultados."
        )

    def escrever_resultado(self, texto):
        self.area_resultado.delete("1.0", tk.END)
        self.area_resultado.insert(tk.END, texto)

    def abrir_moeda_dado(self):
        janela = tk.Toplevel(self.root)
        janela.title("Moeda / Dado")
        janela.geometry("450x350")

        tk.Label(janela, text="Escolha o experimento:", font=("Arial", 12, "bold")).pack(pady=10)

        tipo_var = tk.StringVar(value="Moeda")
        ttk.Combobox(
            janela,
            textvariable=tipo_var,
            values=["Moeda", "Dado"],
            state="readonly"
        ).pack(pady=5)

        tk.Label(janela, text="Quantidade de lançamentos:").pack(pady=5)
        qtd_entry = tk.Entry(janela)
        qtd_entry.pack()
        qtd_entry.insert(0, "10")

        def simular():
            try:
                qtd = int(qtd_entry.get())
                if qtd <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Erro", "Digite uma quantidade válida.")
                return

            if tipo_var.get() == "Moeda":
                resultados = [random.choice(["Cara", "Coroa"]) for _ in range(qtd)]
            else:
                resultados = [random.randint(1, 6) for _ in range(qtd)]

            contagem = Counter(resultados)

            texto = f"=== {tipo_var.get()} ===\n\n"
            texto += f"Quantidade de lançamentos: {qtd}\n\n"
            texto += "Resultados:\n"
            texto += ", ".join(map(str, resultados)) + "\n\n"
            texto += "Frequência:\n"

            for chave, valor in sorted(contagem.items(), key=lambda x: str(x[0])):
                porcentagem = (valor / qtd) * 100
                texto += f"- {chave}: {valor} vez(es) ({porcentagem:.2f}%)\n"

            self.escrever_resultado(texto)

        tk.Button(janela, text="Simular", command=simular, bg="#4caf50", fg="white", width=15).pack(pady=20)

    def abrir_urna(self):
        janela = tk.Toplevel(self.root)
        janela.title("Urna com Bolas Coloridas")
        janela.geometry("500x430")

        tk.Label(janela, text="Informe a quantidade de bolas de cada cor", font=("Arial", 12, "bold")).pack(pady=10)

        frame = tk.Frame(janela)
        frame.pack(pady=10)

        tk.Label(frame, text="Vermelhas:").grid(row=0, column=0, padx=5, pady=5)
        verm_entry = tk.Entry(frame)
        verm_entry.grid(row=0, column=1)
        verm_entry.insert(0, "5")

        tk.Label(frame, text="Azuis:").grid(row=1, column=0, padx=5, pady=5)
        azul_entry = tk.Entry(frame)
        azul_entry.grid(row=1, column=1)
        azul_entry.insert(0, "3")

        tk.Label(frame, text="Verdes:").grid(row=2, column=0, padx=5, pady=5)
        verde_entry = tk.Entry(frame)
        verde_entry.grid(row=2, column=1)
        verde_entry.insert(0, "2")

        tk.Label(frame, text="Quantidade de sorteios:").grid(row=3, column=0, padx=5, pady=5)
        sorteios_entry = tk.Entry(frame)
        sorteios_entry.grid(row=3, column=1)
        sorteios_entry.insert(0, "1")

        reposicao_var = tk.BooleanVar(value=True)
        tk.Checkbutton(janela, text="Com reposição", variable=reposicao_var).pack(pady=10)

        def simular():
            try:
                verm = int(verm_entry.get())
                azul = int(azul_entry.get())
                verde = int(verde_entry.get())
                sorteios = int(sorteios_entry.get())

                if verm < 0 or azul < 0 or verde < 0 or sorteios <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Erro", "Digite valores válidos.")
                return

            urna = (["Vermelha"] * verm) + (["Azul"] * azul) + (["Verde"] * verde)

            if len(urna) == 0:
                messagebox.showerror("Erro", "A urna está vazia.")
                return

            if not reposicao_var.get() and sorteios > len(urna):
                messagebox.showerror("Erro", "Sem reposição, os sorteios não podem ser maiores que a quantidade de bolas.")
                return

            urna_temp = urna[:]
            retiradas = []

            for _ in range(sorteios):
                escolha = random.choice(urna_temp)
                retiradas.append(escolha)
                if not reposicao_var.get():
                    urna_temp.remove(escolha)

            contagem_total = Counter(urna)
            total_bolas = len(urna)

            texto = "=== URNA COM BOLAS COLORIDAS ===\n\n"
            texto += f"Composição da urna:\n"
            for cor, qtd in contagem_total.items():
                texto += f"- {cor}: {qtd}\n"

            texto += f"\nTotal de bolas: {total_bolas}\n"
            texto += f"Sorteios realizados: {sorteios}\n"
            texto += f"Modo: {'Com reposição' if reposicao_var.get() else 'Sem reposição'}\n\n"
            texto += "Resultados do sorteio:\n"
            texto += ", ".join(retiradas) + "\n\n"
            texto += "Probabilidade teórica de sair cada cor em 1 sorteio:\n"

            for cor, qtd in contagem_total.items():
                prob = (qtd / total_bolas) * 100
                texto += f"- {cor}: {prob:.2f}%\n"

            self.escrever_resultado(texto)

        tk.Button(janela, text="Simular", command=simular, bg="#2196f3", fg="white", width=15).pack(pady=20)

    def abrir_baralho(self):
        janela = tk.Toplevel(self.root)
        janela.title("Cartas de Baralho")
        janela.geometry("500x380")

        tk.Label(janela, text="Simulação com baralho padrão (52 cartas)", font=("Arial", 12, "bold")).pack(pady=10)

        tk.Label(janela, text="Quantidade de cartas para retirar:").pack(pady=5)
        qtd_entry = tk.Entry(janela)
        qtd_entry.pack()
        qtd_entry.insert(0, "1")

        sem_reposicao_var = tk.BooleanVar(value=True)
        tk.Checkbutton(janela, text="Retirar sem reposição", variable=sem_reposicao_var).pack(pady=10)

        def criar_baralho():
            naipes = ["Copas", "Ouros", "Espadas", "Paus"]
            valores = ["Ás", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Valete", "Dama", "Rei"]
            return [f"{valor} de {naipe}" for naipe in naipes for valor in valores]

        def simular():
            try:
                qtd = int(qtd_entry.get())
                if qtd <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Erro", "Digite uma quantidade válida.")
                return

            baralho = criar_baralho()

            if sem_reposicao_var.get():
                if qtd > len(baralho):
                    messagebox.showerror("Erro", "Não é possível retirar mais de 52 cartas sem reposição.")
                    return
                retiradas = random.sample(baralho, qtd)
            else:
                retiradas = [random.choice(baralho) for _ in range(qtd)]

            ases = sum(1 for c in retiradas if c.startswith("Ás"))
            copas = sum(1 for c in retiradas if c.endswith("Copas"))
            figuras = sum(1 for c in retiradas if c.startswith(("Valete", "Dama", "Rei")))

            texto = "=== BARALHO ===\n\n"
            texto += f"Quantidade de cartas retiradas: {qtd}\n"
            texto += f"Modo: {'Sem reposição' if sem_reposicao_var.get() else 'Com reposição'}\n\n"
            texto += "Cartas sorteadas:\n"
            texto += "\n".join(f"- {carta}" for carta in retiradas) + "\n\n"
            texto += "Análise:\n"
            texto += f"- Áses sorteados: {ases}\n"
            texto += f"- Cartas de Copas: {copas}\n"
            texto += f"- Figuras (Valete, Dama, Rei): {figuras}\n\n"
            texto += "Probabilidades teóricas em 1 retirada:\n"
            texto += "- Ás: 4/52 = 7.69%\n"
            texto += "- Copas: 13/52 = 25.00%\n"
            texto += "- Figura: 12/52 = 23.08%\n"

            self.escrever_resultado(texto)

        tk.Button(janela, text="Simular", command=simular, bg="#ff9800", fg="white", width=15).pack(pady=20)

    def abrir_eventos(self):
        janela = tk.Toplevel(self.root)
        janela.title("Eventos Personalizados")
        janela.geometry("550x450")

        tk.Label(janela, text="Crie um evento com probabilidades", font=("Arial", 12, "bold")).pack(pady=10)

        instrucao = (
            "Digite os eventos e suas probabilidades.\n"
            "Exemplo:\n"
            "Vitória Time A = 60\n"
            "Empate = 15\n"
            "Vitória Time B = 25"
        )
        tk.Label(janela, text=instrucao, justify="left").pack(pady=5)

        eventos_text = tk.Text(janela, width=45, height=10)
        eventos_text.pack(pady=10)
        eventos_text.insert("1.0", "Vitória Time A = 60\nEmpate = 15\nVitória Time B = 25")

        tk.Label(janela, text="Número de simulações:").pack(pady=5)
        qtd_entry = tk.Entry(janela)
        qtd_entry.pack()
        qtd_entry.insert(0, "100")

        def simular():
            linhas = eventos_text.get("1.0", tk.END).strip().split("\n")

            eventos = []
            pesos = []

            try:
                for linha in linhas:
                    if "=" not in linha:
                        raise ValueError
                    nome, prob = linha.split("=")
                    nome = nome.strip()
                    prob = float(prob.strip())

                    if prob < 0:
                        raise ValueError

                    eventos.append(nome)
                    pesos.append(prob)

                qtd = int(qtd_entry.get())
                if qtd <= 0:
                    raise ValueError

                soma = sum(pesos)
                if soma <= 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror("Erro", "Confira os eventos, probabilidades e quantidade de simulações.")
                return

            resultados = random.choices(eventos, weights=pesos, k=qtd)
            contagem = Counter(resultados)

            texto = "=== EVENTOS PERSONALIZADOS ===\n\n"
            texto += f"Quantidade de simulações: {qtd}\n\n"
            texto += "Probabilidades informadas:\n"
            for evento, peso in zip(eventos, pesos):
                texto += f"- {evento}: {peso:.2f}\n"

            texto += f"\nSoma dos pesos: {soma:.2f}\n\n"
            texto += "Resultados das simulações:\n"
            for evento in eventos:
                valor = contagem.get(evento, 0)
                porcentagem = (valor / qtd) * 100
                texto += f"- {evento}: {valor} vez(es) ({porcentagem:.2f}%)\n"

            self.escrever_resultado(texto)

        tk.Button(janela, text="Simular", command=simular, bg="#9c27b0", fg="white", width=15).pack(pady=20)


if __name__ == "__main__":
    root = tk.Tk()
    app = SimuladorProbabilidade(root)
    root.mainloop()