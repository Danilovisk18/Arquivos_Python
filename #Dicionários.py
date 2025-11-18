import PySimpleGUI as sg
desenho = [

    [sg.Text('Conversor de Temperatura Celsius x Fahrenheit', font=('Helvetica'), size=(10,1))],
    [sg.Text('Valor'), sg.InputText(size=(6,1), key=('-VALOR-'), sg.Combo(['Celsius','Fahrehneit'],default_value='Celsius'))],
    [],
    []
]
janela = sg.Window('Calculador de ',desenho,font=('Comic Sans',10))
while True:
    evento,valor = janela.read()
    if evento == 'Sair':
        break
