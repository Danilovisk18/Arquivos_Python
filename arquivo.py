import PySimpleGUI as sg
desenho = [
[sg.Text('Digite suas informações')],
[sg.Text('Nome', size=(15,1)), sg.InputText('')],
[sg.Text('Endereço', size=(15,1)), sg.InputText('')],
[sg.Text('Telefone', size=(15,1)), sg.InputText('')],
[sg.Submit(), sg.Cancel()]
]
window = sg.Window('Janelinha', font=('Comic Sans',14)).Layout(desenho)
button, values = window.Read()
print(button, values[0],values[1],values[2])