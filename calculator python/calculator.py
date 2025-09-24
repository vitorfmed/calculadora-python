# importando a biblioteca
import tkinter 

# criando as listas
# valores dos botões
botoes_valores = [
   ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

# identificando os símbolos
simbolos_direita = ["÷", "×", "-", "+", "=", "√"]
simbolos_topo = ["AC", "+/-", "%"]

# controle de linhas e colunas
contagem_linhas = len(botoes_valores)
contagem_colunas = len(botoes_valores[0])

# cores
cor_cinza_claro = "#D4D4D2"
cor_preta = "#1C1C1C"
cor_cinza_escuro = "#505050"
cor_laranja = "#FF9500"
cor_branco = "#FFFFFF"

# criando a janela da calculadora
janela = tkinter.Tk()
janela.title("Calculadora")
janela.resizable(False, False) # o usuário não consegue redimensionar a janela

frame = tkinter.Frame(janela) # colocando um quadro dentro da janela
label = tkinter.Label(frame, text="0", font=("Arial", 45), background = cor_preta,
                       foreground = cor_branco, anchor = "e", width = contagem_colunas)

label.grid(row = 0, column = 0, columnspan = contagem_colunas, sticky = "we") # criando uma grade

for row in range(contagem_linhas):
    for column in range(contagem_colunas):
        value = botoes_valores[row][column]
        botao = tkinter.Button(frame, text = value, font = ("Arial", 30),
                               width = contagem_colunas - 1, height = 1,
                               command = lambda value = value: botao_click(value))
        botao.grid(row = row + 1, column = column)
        if value in simbolos_topo:
            botao.config(foreground = cor_preta, background = cor_cinza_claro)
        elif value in simbolos_direita:
            botao.config(foreground = cor_branco, background = cor_laranja)
            if value == "√":
                botao.config(foreground = cor_branco, background = cor_cinza_escuro)
        else:
            botao.config(foreground = cor_branco, background = cor_cinza_escuro)
frame.pack()

# criando as equações
A = "0"
operador = None
B = None

def limpar_tudo():
    global A, B, operador
    A = "0"
    operador = None
    B = None

def zero_decimal(num):
    if num % 1 == 0:
       num = int(num)
    return str(num)

# criando função do botão após o click
def botao_click(value):
    global simbolos_direita, simbolos_topo, label, A, B, operador # função global para qualquer variável sem ser local

    if value in simbolos_direita:
        if value == "=":
            if A is not None and operador is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)

                if operador == "+":
                    label["text"] = zero_decimal(numA + numB)
                elif operador == "-":
                    label["text"] = zero_decimal(numA - numB)
                elif operador == "×":
                    label["text"] = zero_decimal(numA * numB)
                elif operador == "÷":
                    label["text"] = zero_decimal(numA / numB)

                limpar_tudo()

        # fazendo a função da raiz quadrada            
        elif value == "√":
            numC = float(label["text"])
            label["text"] = zero_decimal(numC ** 0.5)

        elif value in "+-×÷":
            if operador is None:
                A = label["text"]
                label["text"] = "0"
                B = "0"
        
    elif value in simbolos_topo:
        if value == "AC":
            limpar_tudo()
            label["text"] = "0"
        elif value == "+/-":
            resultado = float(label["text"]) * -1
            label["text"] = zero_decimal(resultado)
        elif value == "%":
            resultado = float(label["text"]) / 100
            label["text"] = zero_decimal(resultado)

    else: # casa decimal ou digitos
        if value == ".":
            if value not in label ["text"]:
                label["text"] += value
        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value
            else:
                label["text"] += value

# centralizando a janela no meio do monitor
janela.update()
janela_width = janela.winfo_width()
janela_height = janela.winfo_height()
screen_width = janela.winfo_screenwidth()
screen_height = janela.winfo_screenheight()

janela_x = int((screen_width/2) - (janela_width/2))
janela_y = int((screen_height/2) - (janela_height/2))

# utilizando o seguinte formato:"(w)x(h)+(x)+(y)"
janela.geometry(f"{janela_width}x{janela_height}+{janela_x}+{janela_y}")

janela.mainloop()