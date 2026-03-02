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
'''

angajati = []

def afiseaza_meniu():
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

def adauga_angajat():
    print("Adaugare Angajat: ")
    angajat = {
        "cnp": input("CNP: "),
        "nume": input("Nume: "),
        "prenume": input("Prenume: "),
        "varsta": input("Varsta: "),
        "salariu": input("Salariu: "),
        "departament": input("Departament: "),
        "senerioritate": input("Senerioritate (junior, mid, senior): ")
    }
    print(angajat)
    angajati.append(angajat)


adauga_angajat() 

def cautare_angajat():
    cnp = input("Introduceti CNP-ul cautat: ")
    for angajat in angajati:
        if angajat["cnp"] == cnp:
            print(f"Angajatul gasit este: {angajat['nume']} {angajat['prenume']}")
            return angajat
    
cautare_angajat()

def modificare_angajat():
    cnp = input("Introduceti CNP-ul cautat: ")
    modifica_angajat = cautare_angajat(cnp)
    if modifica_angajat:
        modifica_angajat['salariu'] = input(f"Salariul nou este {modifica_angajat['salariu']}")
        modifica_angajat['departament'] = input(f"Departamentul nou este {modifica_angajat['departament']}")
        modifica_angajat['senerioritate'] = input(f"Senerioritatea noua este {modifica_angajat['senerioritate']}")
        print("Date modificate!")


modificare_angajat()
        
