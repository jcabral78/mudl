import os
from pathlib import Path
import argparse
import sys
from core import api, banco as b, download

def registrar_metadados():
    metadados_registrados: dict = {
        "pegar_nome": input("Deseja usar o nome registrado nos metadados da música? [s/N] "),
        "pegar_artista": input("Deseja usar o artista registrado nos metadados da música? [s/N] "),
        "registrar_album": input("Escolha um nome de álbum para usar nos metadados (opcional): "),
        "registrar_data": input("Escolha uma data para usar nos metadados (opcional): "),
        "registrar_numero": input("Escolha número da música para usar nos metadados (opcional): ")
    }

    if metadados_registrados["pegar_nome"].upper() == "S":
        metadados_registrados["pegar_nome"] = 1
    else:
        metadados_registrados["pegar_nome"] = 0

    if metadados_registrados["pegar_artista"].upper() == "S":
        metadados_registrados["pegar_artista"] = 1
    else:
        metadados_registrados["pegar_artista"] = 0

    if metadados_registrados["registrar_numero"]:
        try:
            metadados_registrados["registrar_numero"] = int(metadados_registrados["registrar_numero"])
        except ValueError:
            sys.exit(f"Erro: valor incorreto")

    return metadados_registrados

def checar_musicas_mesmo_id(banco, media_id):
    musicas_mesmo_id = banco.pegar_musicas_mesmo_id(media_id)

    if len(musicas_mesmo_id) > 1:
        for musica in musicas_mesmo_id:
            print(
                f"{musica["ID_musica"]}) "
                f"{musica["nome_musica"]} - "
                f"{musica["nome_artista"]}"
            )
        try:
            musica_id: int = int(input("Escolha a música certa: "))
        except ValueError:
            sys.exit(f"Erro: valor incorreto")
    else:
        musica_id: int = musicas_mesmo_id[0]["ID_musica"]

    return musica_id

def main() -> None:
    parser = argparse.ArgumentParser()
    grupo = parser.add_mutually_exclusive_group()
    
    grupo.add_argument("-c", "--criar", action="store_true")
    grupo.add_argument("-l", "--ler", action="store_true")
    grupo.add_argument("-a", "--atualizar", action="store_true")
    grupo.add_argument("-r", "--remover", action="store_true")
    
    args = parser.parse_args()

    
    base = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config")
    dir_config = base / "mudl"
    dir_config.mkdir(parents=True, exist_ok=True)
    
    dir_musicas = Path.home() / "Músicas"
    dir_musicas.mkdir(parents=True, exist_ok=True)


    banco = b.Banco(dir_config / "mudl.db")
    
    if args.criar:
        media_id_c: str = input("ID da música (MusicBrainz): ")
        release_certa = input("ID da release (MusicBrainz): ")

        info_c: list = [
            input("Nome da música: "),
            input("Nome do artista/banda: "),
            media_id_c,
            release_certa,
            input("URL da música (Youtube): ")
        ]

        metadados_registrados_c = registrar_metadados()

        for _, metadados_c in metadados_registrados_c.items():
            info_c.append(metadados_c)

        info_c = tuple(info_c)
        print(info_c)

        banco.criar(info_c)
    
    elif args.ler:
        registros = banco.ler()
    
        for i, registro in enumerate(registros):
            print(
                f"{i + 1}) "
                f"{registro["nome_musica"]} - "
                f"{registro["nome_artista"]} | "
                f"ID: {registro["media_id"]} | "
                f"ID da release: {registro["release_certa"]} | "
                f"URL: {registro["url"]}"
            )

    elif args.atualizar:
        media_id_a: str = input("ID da música (MusicBrainz): ")

        musica_id_a = checar_musicas_mesmo_id(banco, media_id_a)

        media_id_a_novo: str = input("Novo ID da música (MusicBrainz): ")
        release_certa = input("ID da release (MusicBrainz): ")

        info_a: list = [
            input("Novo nome da música: "),
            input("Novo nome do artista: "),
            media_id_a_novo,
            release_certa,
            input("Novo URL da música (Youtube): "),
        ]

        metadados_registrados_a = registrar_metadados()

        for metadados_a in metadados_registrados_a:
            info_a.append(metadados_a)

        info_a.append(musica_id_a)

        info_a = tuple(info_a)

        banco.atualizar(info_a)
    
    elif args.remover:
        media_id_r: str = input("ID da música (MusicBrainz): ")

        musica_id_r = checar_musicas_mesmo_id(banco, media_id_r)

        banco.remover(musica_id_r)
    
    else: 
        res = banco.ler()
        
        for registros in res:
            nome_arquivo = f"{registros["nome_musica"]} - {registros["nome_artista"]}"

            metadados_registrados: dict = {
                "nome_musica": registros["nome_musica"] if registros["usar_nome"] else None,
                "nome_artista": registros["nome_artista"] if registros["usar_artista"] else None,
                "album": registros["album"],
                "data": registros["data"],
                "numero": registros["numero"]
            }

            print(metadados_registrados)

            if not (dir_musicas / f"{nome_arquivo}.mp3").is_file():
                print(f"Baixando: {nome_arquivo}")
                try:
                    download.baixar_musica(nome_arquivo, registros["url"], dir_musicas)
                except Exception as e:
                    sys.exit(f"Não foi possível fazer o download da música\n{e}")

                metadados = api.pegar_metadados(registros["media_id"], registros["release_certa"], metadados_registrados)
                download.inserir_metadados(nome_arquivo, dir_musicas, metadados)
    
    banco.fechar()

if __name__ == "__main__":
    main()
