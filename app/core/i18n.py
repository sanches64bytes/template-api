import gettext as gettext_lib

from pathlib import Path

from .settings import settings


# Define os idiomas suportados pela aplicação.

LANGUAGES = {
    "pt-br": "Português",
    "en": "English"
}

# Carrega e valida o código do idioma configurado.

LANGUAGE_CODE = settings.language_code.lower()
if LANGUAGE_CODE not in LANGUAGES:
    raise ValueError(f"O código de idioma '{LANGUAGE_CODE}' não é suportado.")

# Define o diretório onde os arquivos de tradução são armazenados.

LOCALE_PATH = Path(__name__).resolve().parents[1] / "locales"

# Inicializa o sistema de tradução com as configurações de idioma da aplicação.

translation = gettext_lib.translation(
    domain="messages",
    localedir=LOCALE_PATH,
    languages=[LANGUAGE_CODE.replace("-", "_")],
    fallback=True
)

# Define as funções de tradução da aplicação.
# Embora seja possível utilizar diretamente os métodos de `translation`,
# optamos por encapsulá-los em funções próprias para fornecer uma
# documentação mais clara, parâmetros mais descritivos e uma interface
# mais intuitiva durante o desenvolvimento.

def gettext(message: str) -> str:
    """
    Traduz a mensagem para o idioma configurado na aplicação.

    Args:
        message (str): Mensagem original a ser traduzida.

    Returns:
        str: Mensagem traduzida ou a mensagem original caso não exista
            uma tradução disponível.
    """
    return translation.gettext(message)


def ngettext(
    singular: str,
    plural: str,
    count: int
) -> str:
    """
    Traduz a mensagem para o idioma configurado na aplicação,
    selecionando a forma singular ou plural conforme a quantidade
    informada e as regras gramaticais do idioma.

    Args:
        singular (str): Mensagem original no singular.
        plural (str): Mensagem original no plural.
        count (int): Quantidade de itens utilizada para determinar
            a forma de pluralização adequada.

    Returns:
        str: Mensagem traduzida com a forma de pluralização adequada
            ou a mensagem original correspondente caso não exista
            uma tradução disponível.
    """
    return translation.ngettext(
        singular,
        plural,
        count
    )


def pgettext(context: str, message: str) -> str:
    """
    Traduz a mensagem para o idioma configurado na aplicação,
    considerando o contexto em que ela é utilizada.

    Args:
        context (str): Identificador do contexto utilizado para
            distinguir mensagens iguais com significados diferentes.
        message (str): Mensagem original a ser traduzida.

    Returns:
        str: Mensagem traduzida de acordo com o contexto informado
            ou a mensagem original caso não exista uma tradução
            disponível para esse contexto.
    """
    return translation.pgettext(context, message)


def npgettext(
    context: str,
    singular: str,
    plural: str,
    count: int
) -> str:
    """
    Traduz a mensagem para o idioma configurado na aplicação,
    considerando o contexto em que ela é utilizada e as regras
    de pluralização do idioma.

    Args:
        context (str): Identificador do contexto utilizado para
            distinguir mensagens iguais com significados diferentes.
        singular (str): Mensagem original no singular.
        plural (str): Mensagem original no plural.
        count (int): Quantidade de itens utilizada para determinar
            a forma de pluralização adequada.

    Returns:
        str: Mensagem traduzida de acordo com o contexto e a forma
            de pluralização adequada ou a mensagem original
            correspondente caso não exista uma tradução disponível.
    """
    return translation.npgettext(
        context,
        singular,
        plural,
        count
    )