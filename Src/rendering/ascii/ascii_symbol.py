from dataclasses import dataclass


@dataclass
class AsciiSymbol:
    """Dataclass to manage and modify Ascii symbols"""
    character: str = " "
    color_code: int = 0

    def as_string(self) -> str:
        if self.color_code != 0:
            return f"\033[{self.color_code}m{self.character}\033[0m"
        return self.character

    def fit_symbol(self, width: int) -> str:
        if len(self.character) >= width:
            return self.character[:width]
        return self.character.center(width)

    def adapt_to_terminal_width(self, selected_inner_width: int) -> None:
        self.character = self.fit_symbol(selected_inner_width)

    def change_color(self, new_color_code: int) -> None:
        self.color_code = new_color_code

    def change_character(self, new_character: str) -> None:
        self.character = new_character
