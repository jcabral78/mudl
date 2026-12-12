import sqlite3

class Banco:
    def __init__(self, caminho) -> None:
        self.caminho = caminho

    def __enter__(self):
        self.conexao = sqlite3.connect(self.caminho)
        self.conexao.row_factory = sqlite3.Row
        self.cursor = self.conexao.cursor()

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS musicas(
                ID_musica INTEGER PRIMARY KEY AUTOINCREMENT,
                nome_musica TEXT NOT NULL,
                nome_artista TEXT NOT NULL,
                media_id TEXT,
                release_certa TEXT,
                url TEXT NOT NULL,
                album TEXT,
                data TEXT,
                numero TEXT
            )
        ''')

        return self

    def __exit__(self, tipo, valor, traceback) -> None:
        self.conexao.close()

    def criar(self, info: tuple[any]) -> None:
        self.cursor.execute("""INSERT INTO musicas (
                                nome_musica,
                                nome_artista,
                                url,
                                media_id,
                                release_certa,
                                album,
                                data,
                                numero
                            ) VALUES(?, ?, ?, ?, ?, ?, ?, ?)""", info)
        self.conexao.commit()

    def ler(self) -> list[any]:
        resposta = self.cursor.execute("SELECT * FROM musicas")
        return resposta.fetchall()

    def atualizar(self, info: tuple[any]) -> None:
        self.cursor.execute(f"""UPDATE musicas SET
                                    nome_musica = ?,
                                    nome_artista = ?,
                                    url = ?,
                                    media_id = ?,
                                    release_certa = ?,
                                    album = ?,
                                    data = ?,
                                    numero = ?
                                WHERE ID_musica = ?""", info)
        self.conexao.commit()

    def remover(self, musica_id: int) -> None:
        self.cursor.execute(f"DELETE FROM musicas WHERE ID_musica = ?", (musica_id,))
        self.conexao.commit()
