def es_letra(x):
    return ('a' <= x <= 'z') or ('A' <= x <= 'Z')

def es_digito(x):
    return '0' <= x <= '9'

def AFD_ID(cadena):
    estadoActual = 0
    for ch in cadena:
        if estadoActual == 0:
            if es_letra(ch): estadoActual = 1
            else:            return False
        elif estadoActual == 1:
            if es_letra(ch) or es_digito(ch): estadoActual = 1
            else: return False
    return estadoActual == 1

if __name__ == "__main__":
    casos = [
        "dato", "X2", "valor_9",
        "9abc", "A0B1c2", "A-B", "", "z"
    ]
    for w in casos:
        print(f"{w!r}:", "ACEPTE" if AFD_ID(w) else "NO ACEPTE")
