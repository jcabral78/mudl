import yt_dlp
from yt_dlp.utils import DownloadError
from mutagen.id3 import ID3, TIT2, TPE1, TALB, TDRC, TRCK, APIC
import os
import random
import time
from .exception import MudlError

def baixar_musica(nome_arquivo, url_youtube: str, dir_musicas, cookies) -> None:
    ydl_opts = {
        'cookiefile': cookies,
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '0'
            }],
        'paths': {'home': os.fspath(dir_musicas)},
        'outtmpl': f'{nome_arquivo}.%(ext)s',
        'quiet': 'true'
    }

    for i in range(5):
        time.sleep(random.uniform(5, 10))
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url_youtube])
        except DownloadError as e:
            if i == 4:
                raise MudlError(e)
        else:
            break
        
def inserir_metadados(config, nome_arquivo: str, dir_musicas: str, metadados: dict) -> None:
    audio: ID3 = ID3(dir_musicas / f"{nome_arquivo}.mp3")
    audio.add(TIT2(encoding = 3, text = metadados['nome']))
    audio.add(TPE1(encoding = 3, text = metadados['artista']))
    audio.add(TALB(encoding = 3, text = metadados['album']))
    audio.add(TDRC(encoding = 3, text = metadados['data']))
    audio.add(TRCK(encoding = 3, text = str(metadados['numero'])))
    if config.pegar_capa:
        audio.add(APIC(encoding = 3, mime = 'image/jpeg', type = 3, data = metadados['capa']))
    audio.save()
