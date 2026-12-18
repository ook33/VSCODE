def läs_int(prompt = "Ange ett heltal: "):
    while True:
        try:
            return int(input(prompt))
        except:
            print("Det är inte ett heltal. Försök igen.")



tal = läs_int(input)
print(tal)