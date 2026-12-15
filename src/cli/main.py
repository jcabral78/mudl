import argparse
from . import lib

def main() -> None:
    parser = argparse.ArgumentParser()
    subparser = parser.add_subparsers(dest='cmd')
    
    subparser.add_parser("criar")
    subparser.add_parser("ler")
    subparser.add_parser("atualizar")
    subparser.add_parser("remover")
    
    args = parser.parse_args()

    match args.cmd:
        case "criar":
            lib.cmd_criar()
        case "ler":
            lib.cmd_ler()
        case "atualizar":
            lib.cmd_atualizar()
        case "remover":
            lib.cmd_remover()
        case _:
            lib.cmd_baixar()

if __name__ == "__main__":
    main()
