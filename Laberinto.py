def imprimir(mat):
    for f in mat:
        print(f)
    print()

def validar(lab, res, f, c, vidas):
    """Filas y columnas"""
    if f < 0 or f >= len(lab):
        return False
    if c < 0 or c >= len(lab[0]):
        return False
    """Paredes"""
    if lab[f][c] == 0:
        return False
    """No regresar"""
    if res[f][c] == 1:
        return False
        
    """Verificar si el costo de la celda nos deja sin vidas"""
    costo = 0
    if lab[f][c] == -1:
        costo = 1
    elif lab[f][c] == -2:
        costo = 2
        
    if vidas - costo <= 0:
        return False
        
    return True

def laberinto(lab, res, f, c, vidas):
   
    if validar(lab, res, f, c, vidas):
        
    
        if lab[f][c] == -1:
            vidas -= 1
        elif lab[f][c] == -2:
            vidas -= 2

     
        res[f][c] = 1

       
        if f == 0 and c == 0:
            return True
        else:
         
            if laberinto(lab, res, f + 1, c, vidas): 
                return True
            elif laberinto(lab, res, f, c + 1, vidas):
                return True
            elif laberinto(lab, res, f - 1, c, vidas): 
                return True
            elif laberinto(lab, res, f, c - 1, vidas): 
                return True
            else:
           
                res[f][c] = 0
                return False
    else:
        return False


lab = [
    [1,  1, -1,  1,  0,  1,  1,  1,  1],
    [-2, 0,  0, -1,  0,  1,  0,  1,  0],
    [1,  1,  0,  1,  1,  1,  0,  1,  0],
    [0,  1,  0, -1,  0,  0,  0, -1,  0],
    [1,  1,  1,  1,  1,  1,  1,  1,  0],
    [-1, 0,  0,  0,  0,  0,  0,  1,  1],
    [1,  1,  1,  1, -1,  1,  1,  1,  0],
    [1,  0,  0,  1,  0,  1,  0,  1,  0],
    [1,  1, -1,  1,  1,  1,  0,  1,  1]  
]


print("*** LABERINTO ORIGINAL ***")
imprimir(lab)

res = [[0 for _ in range(9)] for _ in range(9)]


if laberinto(lab, res, 8, 0, 3):
    print("¡EL RATÓN LOGRÓ ESCAPAR!")
    print("MATRIZ DE LA SALIDA:")
    imprimir(res)
else:
    print("No existe una salida con solo 3 vidas.")
    print("MATRIZ DE RESULTADO:")
    imprimir(res)