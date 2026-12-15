from pathlib import Path
import os
import json
from .exception import MudlError

class Config:
    def __init__(self):
        base: Path = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config")
        dir_config: Path = base / "mudl"
        dir_config.mkdir(parents=True, exist_ok=True)

        self.db_caminho: Path = dir_config / "mudl.db"
        config_caminho: Path = dir_config / "config.json"

        cookies_caminho: Path = dir_config / "cookies.txt"
        if cookies_caminho.is_file():
            self.cookies = str(cookies_caminho)
        else:
            self.cookies = None

        modo_opcoes: tuple[str] = ("banco", "id")
        capa_opcoes: tuple[bool] = (True, False)

        config_padrao: dict = {
            "modo": modo_opcoes[0],
            "pegar_capa": capa_opcoes[0],
            "dir_musicas": str(Path.home() / "Musicas")
        }

        config_json = json.dumps(config_padrao, indent=4)
        config_dict: dict = config_padrao

        try:
            with open(config_caminho, 'x') as arquivo:
                arquivo.write(config_json)
        except FileExistsError:
            with open(config_caminho, 'r') as arquivo:
                config_dict = json.load(arquivo)

                if not config_dict["modo"] in modo_opcoes:
                    raise MudlError(f"Modo '{config_dict['modo']}' inválido. Opções: {modo_opcoes}")

                if not config_dict["pegar_capa"] in capa_opcoes:
                    raise MudlError(f"Pegar capa '{config_dict['pegar_capa']}' inválido. Opções: {capa_opcoes}")

        config_dict["dir_musicas"] = Path(config_dict["dir_musicas"])

        self.dir_musicas: Path = config_dict["dir_musicas"]
        self.dir_musicas.mkdir(parents=True, exist_ok=True)

        self.modo = config_dict["modo"]
        self.pegar_capa = config_dict["pegar_capa"]
