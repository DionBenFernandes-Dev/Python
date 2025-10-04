from pyfiglet import Figlet

class Text_to_ascii:

    text: str = None
    font: str = None
    justify: str = None
    width: int = None
    
    def __init__(self, text, font, justify, width):
        self.text = text
        self.font = font
        self.justify = justify
        self.width = width

    def display_format(self):
        print("Text:", self.text)
        print("Font:", self.font)
        print("Justify:", self.justify)
        print("Width:", self.width)

    def display_ascii(self):
        ascii_format = Figlet(font=self.font, justify=self.justify, width=self.width)
        ascii_text = ascii_format.renderText(self.text)
        print(ascii_text)

def main():
    text = "Dion Ben Fernandes"
    font = "big"
    justify = "center"
    width = 100
    a = Text_to_ascii(text, font, justify, width)
    a.display_format()
    a.display_ascii()

if __name__ == "__main__":
    main()