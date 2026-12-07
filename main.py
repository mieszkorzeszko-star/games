import pygame
import subprocess
import sys

try:
    import tkinter as tk
except ImportError:
    print("Brak biblioteki pygame. Trwa pobieranie...")
    # Użycie polecenia pip bezpośrednio lub wskazanie standardowego pythona
    subprocess.check_call([sys.executable.replace("pythonw.exe", "python.exe"), "-m", "pip", "install", "tk"])
    import tkinter as tk

from tkinter import messagebox, simpledialog, ttk

# Tworzymy instancję głównego okna aplikacji
okno = tk.Tk()
okno.withdraw()  # Ukrywamy główne okno na czas logowania
okno.title("Menu Główne")
okno.geometry("300x200")

path = "logihasy.txt"

def rejestracja(login):
    messagebox.showinfo("gry-logowanie", "Rejestrujesz się. Podaj hasło. Wpisz 'logowanie' jako hasło, aby powrócić do logowania.")
    if login and login[0] != " ":
        haslo = simpledialog.askstring('gry-logowanie', "Podaj hasło: ", show='•')
        if haslo == "logowanie":
            return logowanie()
        else:
            haslotest = simpledialog.askstring('gry-logowanie', "Powtórz hasło: ", show='•')
            if haslo == haslotest:
                try:
                    lh = open(path, "a")
                    lh.write(f' {login}\n')
                    lh.write(f'  {haslo}\n')
                    lh.close()
                except FileNotFoundError:
                    pass
                messagebox.showinfo('gry-logowanie', "Rejestracja przebiegła pomyślnie. Zaloguj się przy użyciu tych samych danych.")
                
                # Zapis pliku użytkownika
                user = open(login, 'w')
                user.write('daj liczbe\n0\n')
                user.close()
                
                return logowanie()
            else:
                messagebox.showwarning('gry-logowanie', "Nieprawidłowe hasło")
                return logowanie()

def logowanie():
    login = simpledialog.askstring('gry-logowanie', "Podaj login: ")
    
    # Jeśli użytkownik kliknie "Anuluj", zwracamy None
    if not login:
        return None

    try:
        lh = open(path, "r")
        linie = lh.readlines()
        lh.close()
    except FileNotFoundError:
        linie = []

    szukany_login = f' {login}\n'
    if szukany_login in linie:
        idx = linie.index(szukany_login)
        haslo = simpledialog.askstring('gry-logowanie', "Podaj hasło: ", show='•')
        if idx + 1 < len(linie) and linie[idx + 1] == f'  {haslo}\n':
            messagebox.showinfo('gry-logowanie', "Logowanie poszło pomyślnie")
            return login
        elif haslo == "logowanie":
            messagebox.showinfo('gry-logowanie', "Rejestracja")
            return rejestracja(login)
        else:
            messagebox.showwarning('gry-logowanie', "Hasło błędne")
            return None
    else:
        return rejestracja(login)

def graT(jaka):
    if jaka == 'Zgaduj liczby':
        import zgaduzgadu
    else:
        messagebox.showerror('blad', 'wystąpił błąd')

def gra(jaka):
    if jaka == 'Block By Block':
        import mc
        mc.rozpoczecie()
    elif jaka == "Mini RPG":
        pass
    elif jaka == "Mini Web Studio":
        pass
    elif jaka == "PyPaint":
        pass
    else:
        graT(jaka)

# Główna sekcja logowania
zalogowany_user = None
try:
    zalogowany_user = logowanie()
    if zalogowany_user:
        # Sprawdzamy/tworzymy plik użytkownika
        try:
            user = open(f'{zalogowany_user}.txt', 'r')
            usin = user.readlines()
            user.close()
        except FileNotFoundError:
            user = open(f'{zalogowany_user}.txt', 'w')
            user.write('daj liczbe\n0\n')
            user.close()
except Exception as e:
    messagebox.showerror('blad', f'Błąd: {e}')

# Jeśli logowanie się powiodło, pokazujemy główne okno z wyborem gry
if zalogowany_user:
    okno.deiconify()  # Odsłaniamy główne okno

    # Etykieta informacyjna
    etykieta = tk.Label(okno, text="Wybierz grę")
    etykieta.pack(pady=10)

    # Lista dostępnych opcji
    opcje = ["Block By Block", "Mini RPG", "Mini Web Studio", "PyPaint",  "Zgaduj liczby"]

    # Tworzenie rozwijanego menu (Combobox)
    wybor_combo = ttk.Combobox(okno, values=opcje, state="readonly", width=20)
    wybor_combo.pack(pady=5)
    wybor_combo.set("Wybierz Grę")

    # Funkcja odczytująca wybrany element
    def zatwierdz():
        wybrana = wybor_combo.get()
        if wybrana == "Wybierz Grę":
            messagebox.showwarning("Uwaga", "Musisz coś wybrać!")
        else:
            messagebox.showinfo("Sukces", f"Wybrałeś opcję: {wybrana}")
            okno.destroy()  # Zamknięcie okna po wyborze
            gra(wybrana)

    # Przycisk zatwierdzający wybór
    przycisk = tk.Button(okno, text="Zatwierdź", command=zatwierdz)
    przycisk.pack(pady=15)

    # Uruchomienie pętli głównej okna, żeby aplikacja nie zniknęła
    okno.mainloop()
else:
    okno.destroy()

input("\nNaciśnij Enter, aby zakończyć program...")
