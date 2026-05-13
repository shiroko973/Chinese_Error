from .crap import enable, disable, register_translation, load_custom_translations
from .crap import get_unknown_exceptions, clear_unknown_exceptions
from .crap import get_learned_translations, clear_learned_translations
from .crap import is_enabled

from .you_are_individual_carp import you_are_individual_carp_def

def chh():
    enable()

__version__ = "1.4.2"

__all__ = [
    "enable", "disable", "is_enabled",
    "chh",
    "register_translation", "load_custom_translations",
    "get_unknown_exceptions", "clear_unknown_exceptions",
    "get_learned_translations", "clear_learned_translations",
    "you_are_individual_carp_def",
    "main_egg_input", "Chinese_Error_py",
]