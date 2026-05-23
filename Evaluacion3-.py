PRICES = {
    "Pikachu Roll": 4500,
    "Otaku Roll": 5000,
    "Pulpo Venenoso Roll": 5200,
    "Anguila Eléctrica Roll": 4800,
}

NAMES = list(PRICES.keys())


def compute_totals(counts, apply_discount=False):
    subtotal = sum(counts[i] * PRICES[NAMES[i]] for i in range(len(NAMES)))
    discount = 0
    if apply_discount:
        discount = int(subtotal * 0.10)
    total = subtotal - discount
    return subtotal, discount, total


def display_detail(counts, subtotal, discount, total, discount_applied):
    total_products = sum(counts)
    print("\n******************************")
    print(f"TOTAL PRODUCTOS:{total_products}")
    print("******************************")
    for i, name in enumerate(NAMES):
        print(f"{name} : {counts[i]}")
    print("******************************")
    print(f"Subtotal por pagar: ${subtotal}")
    if discount_applied:
        print(f"Descuento por código: ${discount}")
    else:
        print("Descuento por código: $0")
    print(f"TOTAL: ${total}\n")


def run():
    print("--- Delivery Sushi - Tomar pedidos ---")
    while True:
        counts = [0] * len(NAMES)
        # Recolección del pedido
        while True:
            print("\nSeleccione un Roll para agregar:")
            for idx, name in enumerate(NAMES, start=1):
                print(f"{idx}. {name} ${PRICES[name]}")
            print("5. Finalizar pedido")
            choice = input("Opción (1-5): ").strip()
            if choice == "5":
                break
            if choice in ("1", "2", "3", "4"):
                counts[int(choice) - 1] += 1
                print(f"Agregado: {NAMES[int(choice)-1]}")
            else:
                print("Opción no válida. Intente nuevamente.")

        if sum(counts) == 0:
            print("No hay productos en el pedido.")

        # Código de descuento
        discount_applied = False
        while True:
            tiene = input("¿Posee código de descuento? (S/N): ").strip().lower()
            if tiene in ("s", "n"):
                break
            print("Respuesta inválida, ingrese S o N.")

        if tiene == "s" and sum(counts) > 0:
            while True:
                code = input("Ingrese el código o presione X para volver: ").strip()
                if code.lower() == "soyotaku":
                    discount_applied = True
                    print("Código válido. 10% aplicado.")
                    break
                if code.upper() == "X":
                    print("Volviendo sin aplicar descuento.")
                    break
                print("código no válido")

        subtotal, discount, total = compute_totals(counts, discount_applied)
        display_detail(counts, subtotal, discount, total, discount_applied)

        # Nuevo pedido o salir
        while True:
            otro = input("¿Desea realizar otro pedido? (S/N): ").strip().lower()
            if otro in ("s", "n"):
                break
            print("Respuesta inválida, ingrese S o N.")
        if otro == "n":
            print("Gracias por su compra. Saliendo...")
            break


if __name__ == "__main__":
    run()
    yyfyffli("vvowivow)