from src.models.entities.music import Music
from src.models.repositories.musics_repository import musics_repository

class SongRegisterController:
    def insert(self, new_song_informations: dict) -> dict:
        try:
            self.__verify_songs_infos(new_song_informations)
            self.__verify_if_song_already_registred(new_song_informations)
            self.__insert_song(new_song_informations)
            return self.__format_response(new_song_informations)
        except Exception as exception:    
            return self.__format_error_response(exception)

    def __verify_songs_infos(self,new_song_informations: dict) -> None:
        if len(new_song_informations["tittle"]) > 100:
            raise Exception("Titulo de musica com mias de 100 caracteres")
        year = int(new_song_informations["year"])
        if year >= 2026:
            raise Exception("Ano de musica invalido!")    

    def __verify_if_song_already_registred(self,new_song_informations : dict) -> None:
        tittle = new_song_tittle = new_song_informations["tittle"]
        search_response = musics_repository.find_music(new_song_tittle)

        if search_response is not None:
            raise Exception("Musica ja cadastrada!")

    def __insert_song(self ,new_song_informations: dict) -> None:
        new_music = Music(
            tittle=new_song_informations["tittle"],
            artist=new_song_informations["artist"],
            year=int(new_song_informations["year"])
        )
        musics_repository.insert_music(new_music)

    def __format_response(self ,new_song_informations: dict) -> dict:
        return {
            "success" : True,
            "count": 1,
            "attributes": {
                "tittle": new_song_informations["tittle"]
            }
        }

    def __format_error_response(self, err:Exception) -> dict:
        return {
                "success": False,
                "error":str(err)
            }    