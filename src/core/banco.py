import sqlite3

class Banco:
    def __init__(self, caminho) -> None:
        self.conexao = sqlite3.connect(caminho)
        self.conexao.row_factory = sqlite3.Row
        self.cursor = self.conexao.cursor()

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS musicas(
                ID_musica INTEGER PRIMARY KEY AUTOINCREMENT,
                nome_musica TEXT NOT NULL,
                nome_artista TEXT NOT NULL,
                media_id TEXT NOT NULL,
                release_certa INTEGER NOT NULL,
                url TEXT NOT NULL,
                usar_nome INTEGER,
                usar_artista INTEGER,
                album TEXT,
                data TEXT,
                numero TEXT
            )
        ''')
        # release_certa TEXT
        # recomeçar banco
        # pegar metadados do musicbrainz opcional

    def criar(self, info: tuple) -> None:
        self.cursor.execute("""INSERT INTO musicas (
                                nome_musica,
                                nome_artista,
                                media_id,
                                release_certa,
                                url,
                                usar_nome,
                                usar_artista,
                                album,
                                data,
                                numero
                            ) VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""", info)
        self.conexao.commit()

    def ler(self):
        resposta = self.cursor.execute("SELECT * FROM musicas")
        return resposta.fetchall()

    def atualizar(self, info: tuple) -> None:
        self.cursor.execute(f"""UPDATE musicas SET
                                    nome_musica = ?,
                                    nome_artista = ?,
                                    media_id = ?,
                                    release_certa = ?,
                                    url = ?,
                                    usar_nome = ?,
                                    usar_artista = ?,
                                    album = ?,
                                    data = ?,
                                    numero = ?
                                WHERE ID_musica = ?""", info)
        self.conexao.commit()

    def remover(self, musica_id: str) -> None:
        self.cursor.execute(f"DELETE FROM musicas WHERE ID_musica = ?", (musica_id,))
        self.conexao.commit()

    def pegar_musicas_mesmo_id(self, media_id: str) -> list[list[str]]:
        registros_id: list[dict[str]] = []

        resposta = self.cursor.execute("SELECT * FROM musicas WHERE media_id = ?", (media_id,))
        registros = resposta.fetchall()
    
        for i, registro in enumerate(registros):
            registros_dict = {
                "ID_musica": registro["ID_musica"],
                "nome_musica": registro["nome_musica"], 
                "nome_artista": registro["nome_artista"]
            }

            registros_id.append(registros_dict)
    
        return registros_id

    def fechar(self):
        self.conexao.close()
