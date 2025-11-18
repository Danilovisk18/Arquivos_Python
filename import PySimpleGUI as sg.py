import PySimpleGUI as sg

# Defina o layout da janela, colocando o caminho da sua imagem
layout = [
    [sg.Image(filename=r'c:\Users\user\Downloads\khat.gif')]
]

# Crie a janela
window = sg.Window('Exemplo de Imagem', layout)

# Loop de eventos
while True:
    event, values = window.read()
    
    if event == sg.WIN_CLOSED:
        break

# Fechar a janela
window.close()
