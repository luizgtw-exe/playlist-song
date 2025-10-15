from src.models.entities.music import Music
class __MusicsRepository:
    def __init__(self):
        self.__music_list = []

    def insert_music(self, music: Music) -> None:
        self.__music_list.append(music)

    def find_music(self, music_tittle: str) -> Music:
        for music in self.__music_list: 
            if music.tittle == music_tittle:
                return music
        return None        

    def get_all_songs(self) -> list:
        return self.__music_list       

musics_repository = __MusicsRepository()        