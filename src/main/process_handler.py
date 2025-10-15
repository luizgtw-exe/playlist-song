from src.view.first_view import  introduction_page
from src.main.constructor.song_register_constructor import song_register_process

def start() -> None:
    while True:

        command = introduction_page()

        if command == '1': song_register_process()
        elif command == '2': print("Criando playlist musica")
        elif command == '5': exit()
        else:print ("\n Comando não encontrado, tente novamente")