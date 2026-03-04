'''
Sa se scrie un program care tine evidenta angajatilor dintr-o companie.
Informatiile pe care trebuie sa le retinem despre un angajat sunt urmatoarele:
	1) CNP
	2) Nume
	3) Prenume
	4) Varsta
	5) Salar
	6) Departament
	7) Senioritate (junior, mid, senior)

Programul trebuie sa dispuna de un meniu care ne permite sa efectuam urmatoarele actiuni:
	1) Adaugare angajat
	2) Cautare angajat (dupa CNP)
	3) Modificare date angajat (dupa CNP)
	4) Stergere angajat (dupa CNP)
	5) Afisare angajati
	6) Calcul cost total salarii companie
	7) Calcul cost total salarii departament
	8) Calcul fluturas salar angajat (dupa CNP) (CAS - 10% din brut, CASS - 25% din brut, Impozit - 10% din ce a ramas)
	9) Afisarea angajatilor pe baza senioritatii
	10) Afisarea angajatilor pe baza departamentului
	11) Iesire

Informatiile despre angajati trebuie sa fie stocate intr-un fisier astfel incat sa poata fi accesate si modificate ulterior.

Criterii notare:
    - 0.5p  documentare cod (docstrings, comentarii)
    - 0.5p  type hints
    - 1p    modularitate (impartirea codului in functii, module, etc)
    - 1p    naming conventions (denumire variabile, denumire functii, etc)
    - 1p    error handling (try-except, validare integritate date *, etc)
    - 1p    salvarea datelor intr-un fisier (citire/scriere)
    - 0.5p  adaugare angajati
    - 0.5p  afisare angajati
    - 0.5p  cautare angajat
    - 0.5p  modificare date angajat
    - 0.5p  stergere angajat
    - 0.5p  calcul cost total salarii companie
    - 0.5p  calcul cost total salarii departament
    - 0.5p  calcul fluturas salarial
    - 0.5p  afisarea angajatilor pe baza senioritatii
    - 0.5p  afisarea angajatilor pe baza departamentului

	* Verificare integriatate date (parametrii introdusi sa fie corespunzatori)
		- Exemple:
			- CNP sa fie de lungime corespunzatoare si sa contina doar cifre
			- Varsta sa fie mai mare de 18 ani
			- Salarul sa fie mai mare decat minimul pe economie (4050)
			- etc

'''


import json


FILE_NAME = "angajati.json"

def salvare_date(lista):
    """Salveaza lista de angajati intr-un fisier JSON."""
    try:
        with open(FILE_NAME, "w") as f:
            json.dump(lista, f, indent=4)
    except IOError as e:
        print(f"Eroare la salvarea datelor: {e}")

def incarcare_date():
    """Incarca datele din fisier la pornirea programului."""
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def afiseaza_meniu():
    """
    Afiseaza meniul principal.
    """

    print("1) Adaugare angajat")
    print("2) Cautare angajat (dupa CNP)")
    print("3) Modificare date angajat (dupa CNP)")
    print("4) Stergere angajat (dupa CNP)")
    print("5) Afisare angajati")
    print("6) Calcul cost total salarii companie")
    print("7) Calcul cost total salarii departament")
    print("8) Calcul fluturas salar angajat (dupa CNP)")
    print("9) Afisarea angajatilor pe baza senioritatii")
    print("10) Afisarea angajatilor pe baza departamentului")
    print("11) Iesire")

def adaugare_angajat(lista):
    """Adauga de la tastatura datele unui angajat si il adauga in lista."""
    try:
        print("Adaugare Angajat: ") 
        angajat = {
            "cnp": input("CNP: "),
            "nume": input("Nume: "),
            "prenume": input("Prenume: "),
            "varsta": input("Varsta: "),
            "salariu": float(input("Salariu: ")),  #conversie la float pentru calcule
            "departament": input("Departament: "),
            "senioritate": input("Senioritate (junior, mid, senior): ")
        }
        lista.append(angajat)
        salvare_date(lista)   #salvam datele 
    except ValueError as e:
        print("Eroare: {e}")


def cautare_angajat_dupa_cnp(lista, cnp_cautat):
    """
    Cauta un angajat in lista pe baza CNP-ului.

    Args: 
        lista(list): Reprezinta baza de date
        cnp_cautat(str): Reprezinta CNP-ul introdus de catre utilizatot

    Returns: 
        int: Indexul angajatului in lista sau None daca angajatul nu este gasit.
    """
    for index_angajat, angajat in enumerate(lista):
        if angajat["cnp"] == cnp_cautat:
            print(f"Angajatul gasit este: {angajat['nume']} {angajat['prenume']}")
            return index_angajat
    return None

def modificare_angajat_dupa_CNP(lista):
    """
    Identifica un angajat pe baza CNP-ului si permite actualizarea salariului, departamentului si a gradului de senioritate.

    Args: 
        lista(list): Reprezinta lista de dictionare care contine toti angajatii curenti.
    
    """
    cnp = input("Introduceti CNP-ul angajatului de modificat: ")
    index_angajat = cautare_angajat_dupa_cnp(lista, cnp)

    if index_angajat is not None:
        try:
            lista[index_angajat]["salariu"] = float(input("Salariu nou: ")) 
            lista[index_angajat]["departament"] = input("Departament nou: ")
            lista[index_angajat]["senioritate"] = input("Grad nou senioritate: ")
            print("Date actualizate!")
        except ValueError as e:
            print(f"Eroare: {e}")
    else:
        print("Angajatul nu a fost gasit.")

def stergere_angajat_dupa_CNP(lista):
    """
    Sterge un angajat din lista pe baza CNP-ului.

    Cauta indexul angajatului apeland functia de cautare, dupa care il sterge daca exista.

    Args:
        lista(list): Reprezinta lista de dictionare care contine toti angajatii curenti.
    """
    cnp = input("Introduceti CNP-ul angajatului de sters: ")
    index_angajat = cautare_angajat_dupa_cnp(lista, cnp)

    if index_angajat is not None:
        #Metoda pop() elimina elementul de la indexul gasit
        lista.pop(index_angajat)
        print("Angajat sters cu succes!")
    else:
        print(f"Eroare: Angajatul cu CNP-UL {cnp} nu a fost gasit.")

def afisare_angajati(lista):
    """
    Parcurge lista de angajati si afiseaza datele complete pentru fiecare.
    Daca lista este goala, apare un mesaj pentru utilizator.

    Args: 
        lista(list): Reprezinta lista de dictionare care contine toti angajatii curenti.
    """

    if len(lista) == 0:
        print("Nu exista angajati in baza de date.")
    else:
        for angajat in lista:
            print("CNP:", angajat['cnp'], "| Nume: ", angajat['nume'], "| Prenume: ", angajat['prenume'], "| Salariu: ", angajat['salariu'], "| Departament:", angajat['departament'], "| Senioritate: ", angajat['senioritate'])

def calcul_cost_total_salarii_companie(lista):
    """
    Calculeaza si afiseaza suma totala a salariilor brute din companie.

    Args: 
        lista(list): Reprezinta lista de dictionare care contine datele salariale ale angajatilor.
    
    """
    calcul_total = 0
    # Iteram prin fiecare angajat pentru a extrage valoarea salariului
    for angajat in lista:
        calcul_total = calcul_total + angajat['salariu']
    print(f"Costul total al salariilor in companie este: {calcul_total} RON")

def calcul_cost_total_salarii_departament(lista):
    """
    Calculeaza si afiseaza suma totala a salariilor brute pentru un departament specificat.
    Functia solicita utilizatorului numele departamentului si filtreaza angajatii.

    Args:
        lista(list): Reprezinta lista de dictionare care contine datele angajatilor si departamentele lor.
    """
    departament_cautat =input("Introduceti numele departamentului: ")
    calcul_total_departament = 0 
    for angajat in lista:
        if angajat['departament'] == departament_cautat:
            calcul_total_departament = calcul_total_departament + angajat['salariu']
    print(f"Costul total pentru departamentul {departament_cautat} este {calcul_total_departament}")

def calcul_fluturas_angajat_dupa_CNP(lista):
    cnp_cautat = input("Introduceti CNP-ul angajatului: ")
    for angajat in lista:
        if angajat["cnp"] == cnp_cautat:
            salariu_brut = angajat["salariu"]
            cas = salariu_brut * 0.10
            cass = salariu_brut *0.25
            ramas_dupa_contributii = salariu_brut - cas - cass
            impozit = ramas_dupa_contributii * 0.10
            salariu_net =ramas_dupa_contributii - impozit

            print(f"Salariu BRUT:    {salariu_brut} RON")
            print(f"CAS (10%):       {cas} RON")
            print(f"CASS (25%):      {cass} RON")
            print(f"Impozit (10%):   {impozit} RON (aplicat la {ramas_dupa_contributii})")
            print(f"Salariu NET:     {salariu_net} RON")
            break
    print(f"Angajatul cu CNP-ul {cnp_cautat} nu a fost gasit.")

def afisarea_angajatilor_pe_baza_senioritatii(lista):
    """
    Filtreaza si afiseaza toti angajatii dupa gradul de senioritate.

    Args:
        lista (list): Reprezinta lista de dictionare care contine datele angajatilor.
    """
    grad_senioritate = input("Introduceti senioritatea (junior/mid/senior): ")
    for angajat in lista:
        if angajat['senioritate'] == grad_senioritate: 
            print(f"{angajat['nume']} {angajat['prenume']} - {angajat['senioritate']}")

def afisarea_angajatilor_pe_baza_departamentului(lista):
    """
    Afiseaza toti angajatii care fac parte dintr-un departament specific.

    Args:
        lista (list): Reprezinta lista de dictionare care contine datele angajatilor.
    """
    dept = input("Introduceti numele departamentului: ")
    for angajat in lista: 
        if angajat['departament'] == dept:
            print(f"{angajat['nume']} {angajat['prenume']} - {angajat['departament']}")


def main():
    angajati = incarcare_date()
    
    while True:
        
        afiseaza_meniu()
        optiune = input("Alegeti o optiune: ")

        if optiune == '11': 
            break
        if optiune == '1': 
            adaugare_angajat(angajati)
        elif optiune == '2':
            idx = cautare_angajat_dupa_cnp(angajati, input("CNP: "))
            if idx is not None: 
                print(angajati[idx])
            else: 
                print("Nu exista.")
        elif optiune == '3':
            modificare_angajat_dupa_CNP(angajati)
        elif optiune == '4':
            stergere_angajat_dupa_CNP(angajati)
        elif optiune =='5':
            afisare_angajati(angajati)
        elif optiune == '6':
            calcul_cost_total_salarii_companie(angajati)
        elif optiune == '7':
            calcul_cost_total_salarii_departament(angajati)
        elif optiune == '8':
            calcul_fluturas_angajat_dupa_CNP(angajati)
        elif optiune == '9':
            afisarea_angajatilor_pe_baza_senioritatii(angajati)
        elif optiune == '10':
            afisarea_angajatilor_pe_baza_departamentului(angajati)
        else: 
            print("Optiune invalida.")

if __name__ == "__main__":
    main()

        