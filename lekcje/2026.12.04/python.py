import ctypes
user32 = ctypes.windll.user32
screensize = user32.GetSystemMetrics(0), user32.GetSystemMetrics(1)
#te rzeczy u gory to wziety z neta (nie chata!!!) kod ktory daje do zmiennej screensize uzywana rozdzielczosc monitora

#tutaj generalnie jesli by trzeba bylo z systemu wziac jakas zmienna to pozmnieniajcie, 10 minut zmarnowalem na szukaniu czego jest nie tak bo myslalem ze ten kod u gory to w stringu oddawal
if screensize == (1600, 900):
    with open("pliczek.css", "w") as css:
        #tutaj poprostu if z podanymi wymaganiami z tablicy
        css_text = """
            p{
                border: solid, black, 5px;
                border-radius: 5px;
                opacity: 50%;
            }
        """
        
        css.write(css_text)
        
elif screensize == (1440, 900):
    with open("pliczek.css", "w") as css:
        #tutaj chodzi o to ze sie daje ten img (kot.png) na prawa strone ekranu i obraca ten .png
        css_text = """
            div{
                display: flex;
                justify-content: end;
            }
            
            img{
                opacity: 50%;
                transform:rotate(90deg);
            }
        """
    
        css.write(css_text)
        