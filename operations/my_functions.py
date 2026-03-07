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
from typing import List, Dict, Any


def salvare_date_angajati(lista, nume_fisier="angajati.json"):
    """
    Salveaza lista de angajati intr-un fisier JSON.
    """
    try:
        with open(nume_fisier, "w") as f:
            json.dump(lista, f, indent=4)
        print("Datele au fost salvate!")
    except Exception as e:
        print(f"Eroare la scrierea fisierului: {e}")


def incarcare_date_angajati(nume_fisier="angajati.json"):
    """
    Incarca datele din fisier la pornirea programului.
    """
    try:
        with open(nume_fisier, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        # Daca fisierul nu exista sau e gol, returnam o lista goala
        return []
    except Exception as e: 
        print(f"Eroare la incarcarea fisierului: {e}")
        return []
    
def validare_date_angajat(cnp: str, varsta: Any, salariu: Any) -> bool:
    """
        Verifica daca datele introduse respecta regulile.

        Args:
            cnp (str): CNP (cod numeric personal)
            varsta (Any): Varsta angajatorul (poate fi de tip int ssau str)
            salariu (Any): Salariul (poate fi de tip float sau str)
        
        Returns: 
            bool: True daca datele sunt valide, False in caz contrar.
    
    """
    #Verificare CNP - daca are lungimea 13 si daca contine doar cifre
    if len(cnp) != 13 or not cnp.isdigit():
        print("Eroare: CNP-ul trebuie sa aiba exact 13 cifre!")
        return False
    
    
    #Verificare varsta - trebuie sa fie minim 18 ani
    try:
        if int(varsta) < 18:
            print("Eroare: Angajatul trebuie sa aiba minim 18 ani!")
            return False
        
    except ValueError:
        print("Eroare: Varsta trebuie sa fie un numar intreg!")
        return False


    #Verificare Salariu - trebuie sa fie mai mare decat minimul pe economie (4050)
    try:
        if float(salariu) < 4050:
            print(f"Eroare: Salariul {salariu} RON este sub minimul pe economie (4050)!")
            return False
    except Exception as e:
        print(f"Eroare: Salariul trebuie sa fie un numar valid!")
        return False
    
    return True


def afiseaza_meniu() -> None:
    """
    Afiseaza meniul principal pentru utilizator. 
    Prezinta utilizatorul toate optiunile disponibile din aplicatie.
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


def adaugare_angajat(lista: List[Dict[str, Any]]) -> None:
    """
    Colecteaza datele pentru un nou angajat si le salveaza in baza de date.
    Solicita informatii de la tastatura, actualizeaza lista si salveaza in fisierul JSON.
    Trateaza erorile, daca salariul introdus nu este un numar valid. 

    Args:
        lista(List[Dict]): Lista curenta de angajati in care se va face adaugarea.
    
    """
    try:
        #colectam datele de la utilizator
        print("Adaugare Angajat Nou: ")
        cnp = input("CNP: ").strip()
        nume = input("Nume: ").strip()
        prenume = input("Prenume: ").strip()
        varsta = input("Varsta: ").strip()
        salariu = float(input("Salariu: "))  #conversie la float pentru calcule
        departament = input("Departament: ").strip()
        senioritate = input("Senioritate: ").strip()
        #validam datele colectate
        if validare_date_angajat(cnp, varsta, salariu):
            #verificam daca CNP-ul este unic
            for angajat in lista:
                if angajat["cnp"] == cnp:
                    print(f"Eroare: Exista deja un angajat cu CNP-ul {cnp}")
                    return 
            #cream dictionarul folosind variabilele deja citite
            angajat_nou = {
                "cnp": cnp,
                "nume": nume,
                "prenume": prenume,
                "varsta": int(varsta),  #convertim in int pentru calcule
                "salariu": salariu,  
                "departament": departament,
                "senioritate": senioritate
            }

            #adauga noul 'angajat' la finalul listei
            lista.append(angajat_nou)
            #scrie datele in fisierul JSON pentru a se pastra dupa inchiderea programului
            salvare_date_angajati(lista)
            print(f"Angajatul {nume} {prenume} a fost adaugat cu succes!")  
        else:
            print("Angajatul nu a putut fi adaugat!")
    
    except ValueError:
        print(f"Salariul trebuie sa fie un numar valid!")
    except Exception as e:
        print(f"A aparut o eroare la adaugare: {e}")


def cautare_angajat_dupa_cnp(lista: List[Dict[str, Any]], cnp_cautat: str) -> int:
    """
    Cauta un angajat in lista pe baza CNP-ului.

    Args: 
        lista(List[Dict]): Reprezinta baza de date a angajatilor
        cnp_cautat(str): String-ul reprezinta CNP-ul introdus de catre utilizatot

    Returns: 
        int: Indexul angajatului in lista
        None: Daca angajatul nu este gasit
    """
    try:
        #folosim enumerate pentru a obtine atat indexul, cat si datele angajatului
        for index_angajat, angajat in enumerate(lista):
            #verificam daca CNP-ul curent corespunde cu cel cautat
            if angajat["cnp"] == cnp_cautat:
                print(f"Angajatul gasit este: {angajat['nume']} {angajat['prenume']}")
                return index_angajat
    
    except TypeError as e:
        print(f"Formatul listei de angajati este invalid: {e}")
    except Exception as e:
        print(f"A aparut o eroare la cautare: {e}")
    #daca bucla se termina fara sa gasim nimic, returnam None
    return None

def modificare_angajat_dupa_CNP(lista: List[Dict[str, Any]]) -> None :
    """
    Identifica un angajat pe baza CNP-ului si permite actualizarea salariului, departamentului si a gradului de senioritate.
    Actualizeaza automat fisierul JSON.

    Args: 
        lista(List[Dict]): Reprezinta lista de dictionare care va fi modificata.
    
    """
    try:
        cnp = input("Introduceti CNP-ul angajatului de modificat: ").strip()
        index_angajat = cautare_angajat_dupa_cnp(lista, cnp)

        if index_angajat is not None:
            #preluam datele actuale pentru a le pastra pe care care nu se modifica
            angajat_curent = lista[index_angajat]
            print(f"Modificam datele pentru angajatul: {angajat_curent['nume']} {angajat_curent['prenume']}")

            #citim noile valori
            salariu_nou = float(input(f"Salariul nou este: {angajat_curent['salariu']}"))
            departament_nou = input(f"Departamentul nou este: {angajat_curent['departament']}")
            senioritate_noua = input(f"Gradul nou de senioritate este: {angajat_curent['senioritate']}")
            #validam datele
            if validare_date_angajat(cnp, angajat_curent['varsta'], salariu_nou):
                angajat_curent['salariu'] = salariu_nou
                angajat_curent['departament'] = departament_nou
                angajat_curent['senioritate'] = senioritate_noua
            
                salvare_date_angajati(lista)
                print("Date actualizate cu succes!")
            else:
                print("Nu s-a putut realiza modificare dorita!")
        else:
            print(f"Angajatul cu CNP-ul {cnp} nu a fost gasit.")
    except ValueError:
        print("Salariul ttrebuie sa fie un numar valid!")
    except Exception as e:
        print(f"A apparut o eroare la modificarea datelor: {e}")

def stergere_angajat_dupa_CNP(lista: List[Dict[str, Any]]) -> None:
    """
    Sterge un angajat din baza de date pe baza CNP-ului.

    Cauta indexul angajatului apeland functia de cautare,
    dupa care il sterge daca exista, utilizand metoda pop() si actualizeaza fisierul JSON.

    Args:
        lista(List[Dict]): Reprezinta lista de dictionare din care se va sterge angajatul.
    """
    try:
        cnp = input("Introduceti CNP-ul angajatului de sters: ")
        index_angajat = cautare_angajat_dupa_cnp(lista, cnp)

        if index_angajat is not None:
            #Metoda pop() elimina elementul de la indexul gasit
            lista.pop(index_angajat)
            #Salvam lista actualizata in fisier
            salvare_date_angajati(lista)
            print("Angajat sters cu succes!")
        else:
            print(f"Eroare: Angajatul cu CNP-UL {cnp} nu a fost gasit.")

    except Exception as e:
        print(f"A aparut o eroare la stergerea datelor:")

def afisare_angajati(lista: List[Dict[str, Any]]) -> None:
    """
    Parcurge lista de angajati si afiseaza datele complete pentru fiecare.
    Daca lista este goala, apare un mesaj pentru utilizator.

    Args: 
        lista(List[Dict]): Reprezinta lista de dictionare care contine toti angajatii curenti.
    """
    try:
        #verificam daca lista este goala
        if not lista:
            print("Nu exista angajati in baza de date.")
        else:
            for angajat in lista:
                print("CNP:", angajat['cnp'], "| Nume: ", angajat['nume'], "| Prenume: ", angajat['prenume'], "| Salariu: ", angajat['salariu'], "| Departament:", angajat['departament'], "| Senioritate: ", angajat['senioritate'])
    except Exception as e:
        print(f"A aparut o eroare la afisarea datelor: {e}")

def calcul_cost_total_salarii_companie(lista: List[Dict]) -> None:
    """
    Calculeaza si afiseaza suma totala a salariilor brute din companie.

    Args: 
        lista(List[Dict]): Reprezinta lista de dictionare care contine datele salariale ale angajatilor.
    
    Returns:
        None: Rezultatul este afisat direct in consola.
    
    """
    try:
        calcul_total = 0
        # Iteram prin fiecare angajat pentru a extrage valoarea salariului
        for angajat in lista:
            #ne asiguram ca salariul este un numar
            calcul_total = calcul_total + float(angajat['salariu'])
        print(f"Costul total al salariilor in companie este: {calcul_total} RON")
    except ValueError as e:
        print(f"Salariul trebuie sa fie un numar valid: {e}")
    except Exception as e:
        print(f"A aparut o eroare: {e}")

def calcul_cost_total_salarii_departament(lista: List[Dict]) -> None:
    """
    Calculeaza si afiseaza suma totala a salariilor brute pentru un departament specificat.
    Functia solicita utilizatorului numele departamentului si filtreaza angajatii.
    Include tratarea spațiilor goale accidentale prin metoda .strip(), 
    iar metoda .lower() este folosita pentru a transforma toate lirele in litere mici.

    Args:
        lista(List[Dict]): Reprezinta lista de dictionare care contine datele angajatilor si departamentele lor.
    
    Returns:
        None: Rezultatul este afisat direct in consola. 
    """
    #metoda strip() va elimina spatiile accidentale
    departament_cautat =input("Introduceti numele departamentului: ").strip().lower()
    try:
        calcul_total_departament = 0 
        for angajat in lista:
            if angajat['departament'].lower() == departament_cautat.lower():
                calcul_total_departament = calcul_total_departament + float(angajat['salariu'])
        print(f"Costul total pentru departamentul {departament_cautat} este {calcul_total_departament}")
    except ValueError: 
        print(f"Salariul trebuie sa fie un numar valid!")
    except Exception as e:
        print(f"A aparut o eroareL: {e}")

def calcul_fluturas_angajat_dupa_CNP(lista: List[Dict]) -> None:
    """
    Cauta un angajat dupa CNP si afiseaza fluturasul de salariu detaliat.

    Functia solicita introducerea unui CNP de la tastatura, calculeaza taxele (CAS, CASS, Impozit) si afiseaza salariul net. Include
    gestionarea erorilor pentru date numerice invalide.

    Args:
        lista (List[Dict]): Reprezinta lista de dictionare care contine datele angajatilor.
    
    Returns: 
        None: Functia doar afiseaza in consola.
    
    """
    cnp_cautat = input("Introduceti CNP-ul angajatului: ").strip()
    try:
        for angajat in lista:
            if angajat["cnp"] == cnp_cautat:
                salariu_brut = float(angajat['salariu'])
                #Calcule pentru taxe rotunjite la 2 zecimale
                cas = round(salariu_brut * 0.10, 2)
                cass = round(salariu_brut *0.25, 2)
                ramas_dupa_contributii = salariu_brut - cas - cass
                impozit = round(ramas_dupa_contributii * 0.10, 2)
                salariu_net =round(ramas_dupa_contributii - impozit, 2)
                #Afisare dupa calculare
                print(f"------- Fluturas Salariu -------")
                print(f"Salariu BRUT:    {salariu_brut} RON")
                print(f"CAS (10%):       {cas} RON")
                print(f"CASS (25%):      {cass} RON")
                print(f"Impozit (10%):   {impozit} RON (aplicat la {ramas_dupa_contributii})")
                print(f"Salariu NET:     {salariu_net} RON")
                return  #iesim din functie dupa ce am gasit si afisat angajatul
        print(f"Angajatul cu CNP-ul {cnp_cautat} nu a fost gasit.")
    except ValueError:
        print(f"Salariul angajatului gasit nu este o cifra valida!")
    except Exception as e:
        print(f"A aparut o eroare: {e}")


def afisarea_angajatilor_pe_baza_senioritatii(lista: List[Dict]) -> None:
    """
    Filtreaza si afiseaza toti angajatii dupa gradul de senioritate.
    Functia solicita un grad de senioritate (junior/mid/senior) si afiseaza numele complet al angajatilor dupa categoria respectiva.
    Include tratarea spațiilor goale accidentale prin metoda .strip(), 
    iar metoda .lower() este folosita pentru a transforma toate lirele in litere mici.

    Args:
        lista (List[Dict]): Reprezinta lista de dictionare care contine datele angajatilor.

    Returns:
        None: Afiseaza rezultatul direct in consola.
    """
    grad_senioritate = input("Introduceti senioritatea (junior/mid/senior): ").lower().strip()
    try:
        gasit = False
        for angajat in lista:
            if angajat['senioritate'].lower() == grad_senioritate: 
                print(f"{angajat['nume']} {angajat['prenume']} - {angajat['senioritate']}")
                gasit = True
        if not gasit:
            print(f"Nu au fost gasiti angajati cu acest grad: {grad_senioritate}")
    except KeyError:
        print("Eroare: Cheia 'senioritate', 'nume', 'prenume' lipseste din date.")


def afisarea_angajatilor_pe_baza_departamentului(lista: List[Dict]) -> None:
    """
    Afiseaza toti angajatii care fac parte dintr-un departament specific.
    Include tratarea spațiilor goale accidentale prin metoda .strip(), 
    iar metoda .lower() este folosita pentru a transforma toate lirele in litere mici.

    Args:
        lista (List[Dict]): Reprezinta lista de dictionare care contine datele angajatilor.
    
    Returns:
        None: Afiseaza rezultatul in consola.
    """
    dept = input("Introduceti numele departamentului: ").lower().strip()
    try:
        gasit = False
        for angajat in lista: 
            if angajat['departament'].lower() == dept:
                print(f"{angajat['nume']} {angajat['prenume']} - {angajat['departament']}")
                gasit = True
        if not gasit:
            print(f"Departamentul {dept} nu exista!")
    except KeyError:
        print("Eroare: Datele despre departament lipsesc! ")


    