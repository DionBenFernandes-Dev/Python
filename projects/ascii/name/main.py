from pyfiglet import Figlet

def main():
    text = "Dion Ben Fernandes"
    f = Figlet(font='big', justify='center', width=100)
    print(f.renderText(text))

def main2():
    import pyfiglet
    f = pyfiglet.figlet_format("text to render", font="slant")
    print(f)

if __name__ == "__main__":
    main()
    main2()