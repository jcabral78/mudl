import sys
from ..core import api, download
from ..core.banco import Banco
from ..core.config import Config
from ..core.exception import MudlError

def inicializar_config() -> Config:
    try:
        config: Config = Config()
    except MudlError as e:
        sys.exit(f"Erro: houve algum problema na configuração\n{e}")

    return config

def info_musica(config: Config) -> tuple:
    info: list = [
        input("Nome da música: "),
        input("Nome do artista/banda: "),
        input("URL da música (Youtube): ")
    ]

    if config.modo == "id":
        info.append(input("ID da música (MusicBrainz): "))
    else:
        info.append("")

    if config.pegar_capa:
        info.append(input("ID da release (MusicBrainz): "))
    else:
        info.append("")

    if config.modo == "banco":
        metadados_registrados: dict = registrar_metadados()

        for _, metadados in metadados_registrados.items():
            info.append(metadados)

    else:
        for i in range(3):
            info.append("")

    return info

def cmd_criar() -> None:
    config: Config = inicializar_config()

    info = info_musica(config)

    with Banco(config.db_caminho) as banco:
        banco.criar(tuple(info))

def cmd_ler() -> None:
    config: Config = inicializar_config()

    with Banco(config.db_caminho) as banco:
        registros = banco.ler()

    for i, registro in enumerate(registros):
        print(f"{i + 1}) {registro["nome_musica"]} - {registro["nome_artista"]}", end="")
        print(f" | URL: {registro["url"]}", end="")

        if config.modo == "id":
            print(f" | ID: {registro["media_id"]}", end="")
        if config.pegar_capa:
            print(f" | ID da release: {registro["release_certa"]}", end="")

        if config.modo == "banco":
            print()
            print(f"     Album: {registro['album']}", end="")
            print(f" | Data: {registro['data']}", end="")
            print(f" | Nº da música: {registro['numero']}", end="")

        print()

def cmd_atualizar() -> None:
    config: Config = inicializar_config()

    musica_id: int = int(input("ID da música: "))

    info = info_musica(config)

    with Banco(config.db_caminho) as banco:
        musica_id = banco.ler()[musica_id - 1]["ID_musica"]
        info.append(musica_id)

        banco.atualizar(tuple(info))

def cmd_remover() -> None:
    config: Config = inicializar_config()

    musica_id: int = int(input("ID da música: "))

    with Banco(config.db_caminho) as banco:
        musica_id = banco.ler()[musica_id - 1]["ID_musica"]
        banco.remover(musica_id)

def cmd_baixar() -> None:
    config: Config = inicializar_config()

    with Banco(config.db_caminho) as banco:
        resposta: list[any] = banco.ler()
    
    for registros in resposta:
        nome_arquivo: str = f"{registros["nome_musica"]} - {registros["nome_artista"]}"
        nome_arquivo = limpar_nome_arquivo(nome_arquivo)

        metadados_registrados: dict = {
            "nome": registros["nome_musica"],
            "artista": registros["nome_artista"],
            "album": registros["album"],
            "data": registros["data"],
            "numero": registros["numero"]
        }

        if not (config.dir_musicas / f"{nome_arquivo}.mp3").is_file():
            try:
                metadados: dict= api.pegar_metadados(config, registros["media_id"], registros["release_certa"], metadados_registrados)
            except MudlError as e:
                sys.exit(f"Não foi possível fazer a requisição dos metadados\n{e}")

            print(f"Baixando: {nome_arquivo}")
            try:
                download.baixar_musica(nome_arquivo, registros["url"], config.dir_musicas)
            except MudlError as e:
                sys.exit(f"Não foi possível fazer o download da música\n{e}")

            download.inserir_metadados(config, nome_arquivo, config.dir_musicas, metadados)

def registrar_metadados() -> dict[str, any]:
    metadados_registrados: dict[str, any] = {
        "registrar_album": input("Escolha o nome do álbum para usar nos metadados: "),
        "registrar_data": input("Escolha uma data para usar nos metadados: "),
        "registrar_numero": int(input("Escolha o número da música para usar nos metadados: "))
    }

    return metadados_registrados

def limpar_nome_arquivo(nome_arquivo):
    return nome_arquivo
