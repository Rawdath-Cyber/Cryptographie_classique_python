def cesar(texte, cle, mode):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    resultat = ""
    if mode == "c":
        decalage = cle
    elif mode == "d":
        decalage = -cle
    else:
        raise ValueError("Mode invalide : utilise 'c' pour le chiffrement ou 'd' pour le déchiffrement.")
    for caractere in texte:
        if caractere in alphabet:
            position = alphabet.index(caractere)
            nouvelle_position = (position + decalage) % 26
            resultat += alphabet[nouvelle_position]
        elif caractere.lower() in alphabet:
            position = alphabet.index(caractere.lower())
            nouvelle_position = (position + decalage) % 26
            resultat += alphabet[nouvelle_position].upper()
        else:
            resultat += caractere
    return resultat

def inverse_modulaire (a, m=26):
    for i in range(1, m):
        if (a * i) % m == 1:
            return i
    return None

def affine(texte, a, b, mode):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    resultat = ""
    a_inv = inverse_modulaire(a, 26)
    if a_inv is None:
        raise ValueError(
            f"Clé 'a' ({a}) invalide : elle doit être première avec 26 pour permettre le déchiffrement."
        )
    if mode not in ("c", "d"):
        raise ValueError("Mode invalide : utilise 'c' pour chiffrer ou 'd' pour déchiffrer.")
    for caractere in texte:
        if caractere in alphabet:
            position = alphabet.index(caractere)
            if mode == "c":
                nouvelle_position = (a * position + b) % 26
            else:
                nouvelle_position = (a_inv * (position - b)) % 26
            resultat += alphabet[nouvelle_position]
        elif caractere.lower() in alphabet:
            position = alphabet.index(caractere.lower())
            if mode == "c":
                nouvelle_position = (a * position + b) % 26
            else:
                nouvelle_position = (a_inv * (position - b)) % 26
            resultat += alphabet[nouvelle_position].upper()
        else:
            resultat += caractere
    return resultat

def vigenere(texte, cle, mode):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    resultat = ""
    cle_propre = "".join(c.lower() for c in cle if c.lower() in alphabet)
    if not cle_propre:
        raise ValueError("La clé de Vigenère doit contenir au moins une lettre de l'alphabet.")
    if mode not in ("c", "d"):
        raise ValueError("Mode invalide : utilise 'c' pour chiffrer ou 'd' pour déchiffrer.")
    index_cle = 0
    for caractere in texte:
        if caractere.lower() in alphabet:
            position = alphabet.index(caractere.lower())
            lettre_cle = cle_propre[index_cle % len(cle_propre)]
            decalage = alphabet.index(lettre_cle)
            if mode == "c":
                nouvelle_position = (position + decalage) % 26
            else:
                nouvelle_position = (position - decalage) % 26
            nouvelle_lettre = alphabet[nouvelle_position]
            if caractere.isupper():
                resultat += nouvelle_lettre.upper()
            else:
                resultat += nouvelle_lettre
            index_cle += 1
        else:
            resultat += caractere
    return resultat

def main():
    print("=== CHIFFREMENT / DECHIFFREMENT (CESAR & AFFINE) ===")
    print("1 - Algorithme de César")
    print("2 - Algorithme Affine")
    print("3 - Algorithme de Vigenère")
    algo = input("Choisis l'algorithme (1, 2 ou 3) : ").strip()
    if algo not in ("1", "2", "3"):
        print("Choix d'algorithme invalide. Entre 1, 2 ou 3.")
        return
    mode = input("Choisis 'c' pour chiffrer ou 'd' pour déchiffrer : ").strip().lower()
    if mode not in ("c", "d"):
        print("Mode invalide. Entre 'c' ou 'd'.")
        return
    message = input("Entre ton message : ")
    try:
        if algo == "1":
            cle = int(input("Entre la clé de César (ex: 3) : "))
            resultat = cesar(message, cle, mode)
        elif algo == "2":
            a = int(input("Entre la clé 'a' (premier avec 26, ex: 5) : "))
            b = int(input("Entre la clé 'b' (ex: 8) : "))
            resultat = affine(message, a, b, mode)
        else:
            cle = input("Entre la clé de Vigenère : ")
            resultat = vigenere(message, cle, mode)
    except ValueError as e:
        print("Erreur :", e)
        return
    if mode == "c":
        print("Résultat du chiffrement :", resultat)
    else:
        print("Résultat du déchiffrement :", resultat)
if __name__ == "__main__":
    main()