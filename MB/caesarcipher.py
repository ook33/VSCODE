



alfabet = "abcdefghijklmnopqrstuvwxyzåäö"
key = 1

def kryptera(meddelande):
    while True:
        try:
            for bokstav in meddelande.lower():
                if bokstav in alfabet:
                    index = alfabet.index(bokstav)
                    ny_index = (index + key) % len(alfabet)
                    print(alfabet[ny_index], end="")
                else:
                    print(bokstav, end="")
            print()
            break
        except ValueError:
            print("nono stupid try again")
            kryptera(input("What u want to encrypt? "))

kryptera(input("What you want to encrypt? "))