from typing import List, Tuple, Dict, Any


def knapsack_vm_allocation(capacidad: int, vms: List[Tuple[str, int, int]]) -> Dict[str, Any]:
    if capacidad < 0:
        raise ValueError("La capacidad no puede ser negativa.")

    n = len(vms)

    for nombre, memoria, valor in vms:
        if memoria < 0 or valor < 0:
            raise ValueError(f"La VM '{nombre}' tiene memoria o valor negativo.")

    # dp[i][c] = valor máximo usando las primeras i VMs con capacidad c
    dp = [[0 for _ in range(capacidad + 1)] for _ in range(n + 1)]

    # Construcción de la tabla DP
    for i in range(1, n + 1):
        nombre, memoria, valor = vms[i - 1]

        for c in range(capacidad + 1):
            if memoria > c:
                # No cabe la VM i
                dp[i][c] = dp[i - 1][c]
            else:
                # Máximo entre no incluirla o incluirla
                dp[i][c] = max(
                    dp[i - 1][c],
                    valor + dp[i - 1][c - memoria]
                )

    # Reconstrucción de las VMs seleccionadas
    vms_seleccionadas = []
    c = capacidad

    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            nombre, memoria, valor = vms[i - 1]
            vms_seleccionadas.append((nombre, memoria, valor))
            c -= memoria

    vms_seleccionadas.reverse()

    memoria_usada = sum(vm[1] for vm in vms_seleccionadas)

    return {
        "valor_maximo": dp[n][capacidad],
        "memoria_usada": memoria_usada,
        "vms_seleccionadas": vms_seleccionadas,
        "tabla_dp": dp
    }


if __name__ == "__main__":
    capacidad = 50
    vms = [
        ("A", 10, 60),
        ("B", 20, 100),
        ("C", 30, 120)
    ]

    resultado = knapsack_vm_allocation(capacidad, vms)

    print("Valor máximo:", resultado["valor_maximo"])
    print("Memoria usada:", resultado["memoria_usada"])
    print("VMs seleccionadas:")
    for nombre, memoria, valor in resultado["vms_seleccionadas"]:
        print(f"  - {nombre}: memoria={memoria}, valor={valor}")