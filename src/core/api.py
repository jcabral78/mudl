import requests
import time
from .exception import MudlError

def fazer_requisicao(media_id: str):
    url: str = f"https://musicbrainz.org/ws/2/recording/{media_id}"
    params: dict = {"inc": "artists+releases+media+release-groups", "fmt": "json"}
    headers: dict = {"User-Agent": "mudl ( https://github.com/jcabral78/mudl )"}

    for i in range(5):
        try:
            time.sleep(2 * i)
            resposta: requests.models.Response = requests.get(url, params=params, headers=headers, timeout=30)
            resposta.raise_for_status()
            dados = resposta.json()
        except requests.RequestException as e:
            if i == 4:
                raise MudlError(e)
        else:
            return dados

def fazer_requisicao_capa(release: str) -> requests.models.Response:
    headers: dict = {"User-Agent": "mudl ( https://github.com/jcabral78/mudl )"}

    for i in range(5):
        try:
            time.sleep(2 * i)
            capa = requests.get(f"https://coverartarchive.org/release/{release}/front", headers=headers)
            capa.raise_for_status()
        except requests.RequestException as e:
            if i == 4:
                raise MudlError(e)
        else:
            return capa

def pegar_metadados(config, media_id: str, release_id: str, metadados_registrados: list) -> dict:
    release: dict
    faixas: dict
    capa: requests.models.Response
    
    if config.modo == "id":
        dados = fazer_requisicao(media_id)

        for releases in dados["releases"]:
            if releases["id"] == release_id:
                release = releases
                break

        faixas = release["media"][0].get("track") or release["media"][0].get("tracks")

    metadados: dict[any] = {
        "nome": metadados_registrados["nome"],
        "artista": metadados_registrados["artista"],
        "album": metadados_registrados["album"] or release.get("title"),
        "data": metadados_registrados["data"] or release.get("date"),
        "numero": metadados_registrados["numero"] or faixas[0].get("position"),
    }

    if config.pegar_capa:
        capa = fazer_requisicao_capa(release_id)
        metadados["capa"] = capa.content

    return metadados
