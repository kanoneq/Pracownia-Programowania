with open('ceeses.css',"r") as plik:

    plik = plik.read()

    hash_miejsce = plik.find("#")
    px_miejsce = plik.find('px')

    poprzedni_kolor = plik[hash_miejsce : hash_miejsce+7]
    poprzedni_font_size = plik[px_miejsce-2 : px_miejsce]

    pierwsza_mod_pliku = plik.replace("color: " + poprzedni_kolor, "color: #" + input("Podaj kolor: "))
    print("stary kolor: " + poprzedni_kolor)

    druga_mod_pliku = pierwsza_mod_pliku.replace("font-size: " + poprzedni_font_size, "font-size: " + input("Podaj wielkosc: "))
    print("stary rozmiar czcionki: " + poprzedni_font_size)

    with open('ceeses.css',"w") as plik:
        plik.write(druga_mod_pliku)