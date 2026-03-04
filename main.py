import operations.my_functions as my_functions

def main():
    angajati = my_functions.incarcare_date()
    
    while True:
        
        my_functions.afiseaza_meniu()
        optiune = input("Alegeti o optiune: ")

        if optiune == '11': 
            break
        if optiune == '1': 
            my_functions.adaugare_angajat(angajati)
        elif optiune == '2':
            idx = my_functions.cautare_angajat_dupa_cnp(angajati, input("CNP: "))
            if idx is not None: 
                print(angajati[idx])
            else: 
                print("Nu exista.")
        elif optiune == '3':
            my_functions.modificare_angajat_dupa_CNP(angajati)
        elif optiune == '4':
            my_functions.stergere_angajat_dupa_CNP(angajati)
        elif optiune =='5':
            my_functions.afisare_angajati(angajati)
        elif optiune == '6':
            my_functions.calcul_cost_total_salarii_companie(angajati)
        elif optiune == '7':
            my_functions.calcul_cost_total_salarii_departament(angajati)
        elif optiune == '8':
            my_functions.calcul_fluturas_angajat_dupa_CNP(angajati)
        elif optiune == '9':
            my_functions.afisarea_angajatilor_pe_baza_senioritatii(angajati)
        elif optiune == '10':
            my_functions.afisarea_angajatilor_pe_baza_departamentului(angajati)
        else: 
            print("Optiune invalida.")

if __name__ == "__main__":
    main()

        