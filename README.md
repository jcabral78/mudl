# mudl

Uma ferramenta do terminal que instala músicas e adiciona metadados.

## Como Usar

    # Adicionar uma música
    mudl criar

    # Ver todas as músicas registradas
    mudl ler

    # Atualizar o registro de uma música
    mudl atualizar

    # Remover o registro de uma música
    mudl remover

    # Instalar as músicas registradas
    mudl

## Configuração

O arquivo de configuração é criado automaticamente quando o programa roda (se já não existir), mas ele pode ser criado e editado manualmente.
O arquivo `config.json` pode ser encontrado no diretório `$XDG_CONFIG_HOME/mudl/` ou `~/.config/mudl/`.

### Opções

- modo:
    - banco: registra e pega os metadados do banco de dados local (menos a capa).
    - id: pega os metadados do musicbraiz.
- pegar_capa: pode ser `true` ou `false` e controla se a capa é inserida na música.
- dir_musicas: o caminho em que as músicas serão instaladas.

### Exemplo de configuração

    {
        "modo": "banco",
        "pegar_capa": true,
        "dir_musicas": "/home/{usuario}/Musicas"
    }

## Instalação

### Dependências

- ffmpeg
***

É possível instalar a ferramenta com um gerenciador de pacotes em python de sua preferência.

Exemplo de instalação usando o uv:

    uv tool install git+https://github.com/jcabral78/mudl

## ID

O ID das músicas e releases pode ser achado [aqui](https://musicbrainz.org/).
