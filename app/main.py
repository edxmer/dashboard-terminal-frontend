from app.api.backend_api import get_boundled_responses

DB_TEXT = """
██████╗░░█████╗░░██████╗██╗░░██╗██████╗░░█████╗░░█████╗░██████╗░██████╗░
██╔══██╗██╔══██╗██╔════╝██║░░██║██╔══██╗██╔══██╗██╔══██╗██╔══██╗██╔══██╗
██║░░██║███████║╚█████╗░███████║██████╦╝██║░░██║███████║██████╔╝██║░░██║
██║░░██║██╔══██║░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██║██╔══██╗██║░░██║
██████╔╝██║░░██║██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║██║░░██║██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝╚═╝░░╚═╝╚═════╝░"""

ARTICLES_TEXT = """
█████████████████████████████████████████████████████████
█▄─▄████████▀▄─██▄─▄▄▀█─▄─▄─█▄─▄█─▄▄▄─█▄─▄███▄─▄▄─█─▄▄▄▄█
██─██░░█████─▀─███─▄─▄███─████─██─███▀██─██▀██─▄█▀█▄▄▄▄─█
▀▄▄▄▀▄▄▀▀▀▀▄▄▀▄▄▀▄▄▀▄▄▀▀▄▄▄▀▀▄▄▄▀▄▄▄▄▄▀▄▄▄▄▄▀▄▄▄▄▄▀▄▄▄▄▄▀"""

def main():
    responses = get_boundled_responses()
    
    print(DB_TEXT)
    
    # I. Articles
    
    print(ARTICLES_TEXT)
    
    for i, article in enumerate(responses.news, 1):
        print()
        print(f'{i}.\tCATEGORY\t{article.category}')
        print(f'\tTITLE\t\t{article.title}')
        print(f'\tDESCRIPTION\t{article.description}')
        print(f'\tSOURCE\t\t{article.source.name}')
        print(f'\tLINK\t\t{article.url}')


if __name__ == '__main__':
    main()