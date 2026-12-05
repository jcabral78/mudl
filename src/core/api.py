import requests
import time

def fazer_requisicao(media_id: str):
    url = f"https://musicbrainz.org/ws/2/recording/{media_id}"
    params = {"inc": "artists+releases+media+release-groups", "fmt": "json"}
    headers = {"User-Agent": "mudl ( https://github.com/jcabral78/mudl )"}

    for i in range(5):
        try:
            time.sleep(2 * i)
            resposta = requests.get(url, params=params, headers=headers, timeout=30)
            resposta.raise_for_status()
            dados = resposta.json()
        except requests.RequestException as e:
            if i == 4:
                raise Exception from e
        else:
            return dados

def fazer_requisicao_capa(release):
    headers = {"User-Agent": "mudl ( https://github.com/jcabral78/mudl )"}

    for i in range(5):
        try:
            time.sleep(2 * i)
            capa = requests.get(f"https://coverartarchive.org/release/{release}/front", headers=headers)
            capa.raise_for_status()
        except requests.RequestException as e:
            if i == 4:
                raise Exception from e
        else:
            return capa

def pegar_metadados(media_id: str, release_certa: str, metadados_registrados: list):
    
    dados = fazer_requisicao(media_id)

    for releases in dados["releases"]:
        if releases["id"] == release_certa:
            release = releases
            break

    faixas = release["media"][0].get("track") or release["media"][0].get("tracks")

    capa = fazer_requisicao_capa(release["id"])
    
    metadados: dict = {
        "nome": metadados_registrados["nome_musica"] or dados["title"],
        "artista": metadados_registrados["nome_artista"] or dados["artist-credit"][0]["name"],
        "album": metadados_registrados["album"] or release["title"],
        "data": metadados_registrados["data"] or release.get("date"),
        "numero": metadados_registrados["numero"] or faixas[0]["position"],
        "capa": capa.content
    }

    return metadados
