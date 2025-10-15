import os

class SongRegisterView:
    def registry_song_initial(self) ->dict:
        self.__clear()
        print("Implementar Nova Musica\n\n")

        tittle = input("Determine o nome da musoca: ")
        artist = input ("Determine o nome do artista: ")
        year = input ("Determine o ano de publicao: ")

        new_song_informations ={
            "tittle" : tittle,
            "artist" : artist,
            "year" : year
        }
        return new_song_informations

    def __clear(self):
        os.system("cls||clear")    

