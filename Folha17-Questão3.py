import numpy as np


def eh_quadrado_magico(matriz):
    M = np.array(matriz)

    if M.shape[0] != M.shape[1]:
        print("A matriz não é quadrada.")
        return False

    soma_alvo = np.sum(M[0, :])

    if not np.all(np.sum(M, axis=1) == soma_alvo):
        print("As linhas não possuem a mesma soma.")
        return False

    if not np.all(np.sum(M, axis=0) == soma_alvo):
        print("As colunas não possuem a mesma soma.")
        return False

    if np.trace(M) != soma_alvo:
        print("A diagonal principal difere da soma alvo.")
        return False

    if np.trace(np.fliplr(M)) != soma_alvo:
        print("A diagonal secundária difere da soma alvo.")
        return False

    print("A matriz fornecida é um quadrado mágico!")
    return True


matriz_teste = np.array(
    [
        [17, 24, 1, 8, 15],
        [23, 5, 7, 14, 16],
        [4, 6, 13, 20, 22],
        [10, 12, 19, 21, 3],
        [11, 18, 25, 2, 9],
    ]
)

eh_quadrado_magico(matriz_teste)
