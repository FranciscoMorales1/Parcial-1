def acepta_cadena(cadena):
    estado = 'q0'
    for simbolo in cadena:
        if simbolo not in ('a','b','c'):
            return False
        if estado == 'q0':
            if simbolo == 'a':   estado = 'q0'
            elif simbolo == 'b': estado = 'q1'
            elif simbolo == 'c': estado = 'q2'
        elif estado == 'q1':
            if simbolo == 'a':   estado = 'qx'
            elif simbolo == 'b': estado = 'q1'
            else:                estado = 'q2'
        elif estado == 'q2':
            if simbolo in ('a','b'): estado = 'qx'
            else:                    estado = 'q2'
        else:
            return False
    return estado in ('q0','q1','q2')

if __name__ == '__main__':
    pruebas = ["", "aaa", "bb", "ccc", "aaabbbc", "ab", "aabcca", "cba", "aabbcc", "bbbcccaaa"]
    for palabra in pruebas:
        print(f"{palabra!r} -> ", "ACEPTA" if acepta_cadena(palabra) else "RECHAZA")
