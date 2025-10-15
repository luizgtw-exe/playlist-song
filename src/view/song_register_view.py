import os

class SongRegisterView:
    def registry_song_initial(self) ->dict:
        self.__clear()
        print("Implementar Nova Musica\n\n")

        tittle = input("Determine o nome da musica: ")
        artist = input ("Determine o nome do artista: ")
        year = input ("Determine o ano de publicao: ")

        new_song_informations ={
            "tittle" : tittle,
            "artist" : artist,
            "year" : year
        }
        return new_song_informations

    def registry_song_success(self, controller_response: dict) -> None:
        self.__clear()
        
        message ='''
            Musica Cadastrada com Sucesso!

            * Titulo: {}
            * Quantidade:{}

        '''    .format(
            controller_response["attributes"]["tittle"],
            controller_response["count"]
        )
        print(message)

    def registry_song_fail(self, controller_response: dict) -> None:
        self.__clear()
        message ='''
            Falha ao registrar musica

            * Erro: {}

        '''    .format(
            controller_response["error"]
        )    
        print(message)

    def __clear(self):
        os.system("cls||clear")       

      

