import argparse
from . import lib

def main() -> None:
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    grupo: argparse._MutuallyExclusiveGroup = parser.add_mutually_exclusive_group()
    
    grupo.add_argument("-c", "--criar", action="store_true")
    grupo.add_argument("-l", "--ler", action="store_true")
    grupo.add_argument("-a", "--atualizar", action="store_true")
    grupo.add_argument("-r", "--remover", action="store_true")
    
    args: argparse.Namespace = parser.parse_args()

    if args.criar:
        lib.cmd_criar()
    
    elif args.ler:
        lib.cmd_ler()

    elif args.atualizar:
        lib.cmd_atualizar()
    
    elif args.remover:
        lib.cmd_remover()
    
    else: 
        lib.cmd_baixar()

if __name__ == "__main__":
    main()
