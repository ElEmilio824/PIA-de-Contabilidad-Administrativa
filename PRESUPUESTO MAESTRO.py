def cedula_1_presupuestar_ventas():
    """
    PRESUPUESTO DE VENTAS
    - Pedimos al usuario las unidades a vender y los precios.
    - Calculamos el importe de ventas por producto, semestre y total.
    - Devolvemos los datos clave para las siguientes cédulas.
    """
    print("===========================================")
    print(" I. PRESUPUESTO DE OPERACIÓN")
    print("-------------------------------------------")
    print("-------------------------------------------") 
    print(" CÉDULA 1: PRESUPUESTO DE VENTAS")
    print("===========================================")
    print("Por favor, introduce los datos de ventas planeadas.\n")

    # --- Producto CL (Camisa Lisa) ---
    print("--- Producto CL (Camisas Lisas) ---")
    ventas_cl_sem1 = int(input("  Unidades a vender Sem 1: "))
    precio_cl_sem1 = float(input("  Precio de venta Sem 1: $"))
    ventas_cl_sem2 = int(input("  Unidades a vender Sem 2: "))
    precio_cl_sem2 = float(input("  Precio de venta Sem 2: $"))

    # --- Producto CE (Camisa Estampada) ---
    print("\n--- Producto CE (Camisas Estampadas) ---")
    ventas_ce_sem1 = int(input("  Unidades a vender Sem 1: "))
    precio_ce_sem1 = float(input("  Precio de venta Sem 1: $"))
    ventas_ce_sem2 = int(input("  Unidades a vender Sem 2: "))
    precio_ce_sem2 = float(input("  Precio de venta Sem 2: $"))

    # --- Producto CR (Camisa Rayada) ---
    print("\n--- Producto CR (Camisas Rayadas) ---")
    ventas_cr_sem1 = int(input("  Unidades a vender Sem 1: "))
    precio_cr_sem1 = float(input("  Precio de venta Sem 1: $"))
    ventas_cr_sem2 = int(input("  Unidades a vender Sem 2: "))
    precio_cr_sem2 = float(input("  Precio de venta Sem 2: $"))

    # --- Cálculos ---
    importe_cl_sem1 = ventas_cl_sem1 * precio_cl_sem1
    importe_cl_sem2 = ventas_cl_sem2 * precio_cl_sem2
    total_cl = importe_cl_sem1 + importe_cl_sem2

    importe_ce_sem1 = ventas_ce_sem1 * precio_ce_sem1
    importe_ce_sem2 = ventas_ce_sem2 * precio_ce_sem2
    total_ce = importe_ce_sem1 + importe_ce_sem2

    importe_cr_sem1 = ventas_cr_sem1 * precio_cr_sem1
    importe_cr_sem2 = ventas_cr_sem2 * precio_cr_sem2
    total_cr = importe_cr_sem1 + importe_cr_sem2

    total_ventas_sem1 = importe_cl_sem1 + importe_ce_sem1 + importe_cr_sem1
    total_ventas_sem2 = importe_cl_sem2 + importe_ce_sem2 + importe_cr_sem2
    total_ventas_2016 = total_ventas_sem1 + total_ventas_sem2

    # --- Resultados de la Cédula ---
    print("\n--- Resultados del Presupuesto de Ventas ---")
    print(f"Total Ventas Producto CL: ${total_cl:,.2f}")
    print(f"Total Ventas Producto CE: ${total_ce:,.2f}")
    print(f"Total Ventas Producto CR: ${total_cr:,.2f}")
    print("---------------------------------------------")
    print(f"Total Ventas Semestre 1: ${total_ventas_sem1:,.2f}")
    print(f"Total Ventas Semestre 2: ${total_ventas_sem2:,.2f}")
    print(f"GRAN TOTAL VENTAS 2016: ${total_ventas_2016:,.2f}")
    print("===========================================\n")

    # --- Devolvemos los resultados que se usarán después ---
    return {
        "total_ventas_2016": total_ventas_2016,
        "ventas_sem1": total_ventas_sem1,
        "ventas_sem2": total_ventas_sem2,
        "unidades_cl_s1": ventas_cl_sem1,
        "unidades_cl_s2": ventas_cl_sem2,
        "unidades_ce_s1": ventas_ce_sem1,
        "unidades_ce_s2": ventas_ce_sem2,
        "unidades_cr_s1": ventas_cr_sem1,
        "unidades_cr_s2": ventas_cr_sem2
    }


def cedula_2_flujo_entradas(total_ventas_anual):
    """
    DETERMINACIÓN DE SALDO DE CLIENTES Y FLUJO DE ENTRADAS
    - Pedimos el saldo inicial de clientes y las políticas de cobranza.
    - Calculamos la cobranza total (entradas de efectivo).
    - Calculamos el saldo final de clientes para el Balance General.
    - Recibe el total de ventas anual de la Cédula 1.
    """
    print("===========================================")
    print(" CÉDULA 2: SALDO CLIENTES Y FLUJO DE ENTRADAS")
    print("===========================================")
    print("Introduce los datos de la política de cobranza.\n")

    # --- Pedir Datos ---
    saldo_clientes_inicial = float(input("  Saldo de Clientes (del año anterior): $"))
    
    # Usamos los porcentajes en formato decimal.
    porc_cobranza_saldo_inicial = float(input("  % de cobranza del saldo inicial (ej. 1.0 para 100%): "))
    porc_cobranza_ventas_ano = float(input("  % de cobranza de las ventas del año (ej. 0.8 para 80%): "))

    # --- Cálculos ---
    
    # Cobranza del saldo del año pasado
    cobranza_saldo_inicial = saldo_clientes_inicial * porc_cobranza_saldo_inicial
    
    # Cobranza de las ventas de este año
    cobranza_ventas_ano = total_ventas_anual * porc_cobranza_ventas_ano
    
    # El total de entradas es la suma de ambas cobranzas
    total_entradas_efectivo = cobranza_saldo_inicial + cobranza_ventas_ano
    
    # El saldo final en clientes es lo que NO se cobró
    
    # Lo que quedó pendiente del saldo inicial
    saldo_final_de_inicial = saldo_clientes_inicial * (1 - porc_cobranza_saldo_inicial)
    
    # Lo que quedó pendiente de las ventas de este año
    saldo_final_de_ventas_ano = total_ventas_anual * (1 - porc_cobranza_ventas_ano)
    
    # El saldo final de clientes es la suma de ambas deudas
    saldo_clientes_final = saldo_final_de_inicial + saldo_final_de_ventas_ano

    # --- Resultados de la Cédula ---
    print("\n--- Resultados del Flujo de Entradas ---")
    print(f"Cobranza del saldo inicial: ${cobranza_saldo_inicial:,.2f}")
    print(f"Cobranza de ventas del año: ${cobranza_ventas_ano:,.2f}")
    print("---------------------------------------------")
    print(f"TOTAL DE ENTRADAS (Cobranza): ${total_entradas_efectivo:,.2f}")
    print(f"Saldo final en Clientes (para Balance): ${saldo_clientes_final:,.2f}")
    print("===========================================\n")

    # --- Devolvemos los resultados que se usarán después ---
    return {
        "total_entradas": total_entradas_efectivo,
        "saldo_clientes_final": saldo_clientes_final
    }


def cedula_3_presupuesto_produccion(datos_ventas):
    """
    PRESUPUESTO DE PRODUCCIÓN
    - Pedimos los inventarios iniciales y finales deseados de producto terminado.
    - Calculamos las unidades a producir para cada producto y semestre.
    - Recibe el diccionario completo de 'datos_ventas' de la Cédula 1.
    """
    print("===========================================")
    print(" CÉDULA 3: PRESUPUESTO DE PRODUCCIÓN")
    print("===========================================")
    print("Introduce las políticas de inventario de Producto Terminado.\n")
    print("Nota: El Inventario Inicial del Sem 2 es siempre igual")
    print("      al Inventario Final del Sem 1.\n")

    # --- Producto CL (Camisa Lisa) ---
    print("--- Producto CL (Camisas Lisas) ---")
    inv_inicial_cl_sem1 = int(input("  Inventario Inicial (unidades al 1 de Enero): "))
    inv_final_cl_sem1   = int(input("  Inventario Final deseado (unidades al fin de Sem 1): "))
    inv_final_cl_sem2   = int(input("  Inventario Final deseado (unidades al fin de Sem 2): "))
    inv_inicial_cl_sem2 = inv_final_cl_sem1

    # --- Producto CE (Camisa Estampada) ---
    print("\n--- Producto CE (Camisas Estampadas) ---")
    inv_inicial_ce_sem1 = int(input("  Inventario Inicial (unidades al 1 de Enero): "))
    inv_final_ce_sem1   = int(input("  Inventario Final deseado (unidades al fin de Sem 1): "))
    inv_final_ce_sem2   = int(input("  Inventario Final deseado (unidades al fin de Sem 2): "))
    inv_inicial_ce_sem2 = inv_final_ce_sem1

    # --- Producto CR (Camisa Rayada) ---
    print("\n--- Producto CR (Camisas Rayadas) ---")
    inv_inicial_cr_sem1 = int(input("  Inventario Inicial (unidades al 1 de Enero): "))
    inv_final_cr_sem1   = int(input("  Inventario Final deseado (unidades al fin de Sem 1): "))
    inv_final_cr_sem2   = int(input("  Inventario Final deseado (unidades al fin de Sem 2): "))
    inv_inicial_cr_sem2 = inv_final_cr_sem1

    # --- Cálculos Fórmula = Ventas + Inv. Final - Inv. Inicial) ---
    
    # CL
    unidades_a_producir_cl_sem1 = datos_ventas['unidades_cl_s1'] + inv_final_cl_sem1 - inv_inicial_cl_sem1
    unidades_a_producir_cl_sem2 = datos_ventas['unidades_cl_s2'] + inv_final_cl_sem2 - inv_inicial_cl_sem2
    total_a_producir_cl = unidades_a_producir_cl_sem1 + unidades_a_producir_cl_sem2

    # CE
    unidades_a_producir_ce_sem1 = datos_ventas['unidades_ce_s1'] + inv_final_ce_sem1 - inv_inicial_ce_sem1
    unidades_a_producir_ce_sem2 = datos_ventas['unidades_ce_s2'] + inv_final_ce_sem2 - inv_inicial_ce_sem2
    total_a_producir_ce = unidades_a_producir_ce_sem1 + unidades_a_producir_ce_sem2

    # CR
    unidades_a_producir_cr_sem1 = datos_ventas['unidades_cr_s1'] + inv_final_cr_sem1 - inv_inicial_cr_sem1
    unidades_a_producir_cr_sem2 = datos_ventas['unidades_cr_s2'] + inv_final_cr_sem2 - inv_inicial_cr_sem2
    total_a_producir_cr = unidades_a_producir_cr_sem1 + unidades_a_producir_cr_sem2

    # --- Resultados de la Cédula ---
    print("\n--- Resultados del Presupuesto de Producción (Unidades) ---")
    print("Producto CL:")
    print(f"  Sem 1: {unidades_a_producir_cl_sem1:>} unidades a producir")
    print(f"  Sem 2: {unidades_a_producir_cl_sem2:>} unidades a producir")
    print(f"  Total: {total_a_producir_cl:>} unidades")
    
    print("\nProducto CE:")
    print(f"  Sem 1: {unidades_a_producir_ce_sem1:>} unidades a producir")
    print(f"  Sem 2: {unidades_a_producir_ce_sem2:>} unidades a producir")
    print(f"  Total: {total_a_producir_ce:>} unidades")

    print("\nProducto CR:")
    print(f"  Sem 1: {unidades_a_producir_cr_sem1:>} unidades a producir")
    print(f"  Sem 2: {unidades_a_producir_cr_sem2:>} unidades a producir")
    print(f"  Total: {total_a_producir_cr:>} unidades")
    print("===========================================\n")

    # --- Devolvemos los resultados para las siguientes cédulas ---
    return {
        # Unidades a producir (para Cédulas 4 y 7)
        "prod_cl_s1": unidades_a_producir_cl_sem1,
        "prod_cl_s2": unidades_a_producir_cl_sem2,
        "prod_ce_s1": unidades_a_producir_ce_sem1,
        "prod_ce_s2": unidades_a_producir_ce_sem2,
        "prod_cr_s1": unidades_a_producir_cr_sem1,
        "prod_cr_s2": unidades_a_producir_cr_sem2,
        
        # Inventarios para los estados financieros
        "inv_final_unidades_cl": inv_final_cl_sem2,
        "inv_final_unidades_ce": inv_final_ce_sem2,
        "inv_final_unidades_cr": inv_final_cr_sem2,
    }


def cedula_4_requerimiento_materiales(datos_produccion):
    """
    PRESUPUESTO DE REQUERIMIENTO DE MATERIALES
    - Pedimos la "receta" (requerimiento por unidad) de cada material para cada producto.
    - Calculamos el total de materiales necesarios para la producción.
    - Recibimos el diccionario 'datos_produccion' de la Cédula 3.
    """
    print("===========================================")
    print(" CÉDULA 4: REQUERIMIENTO DE MATERIALES")
    print("===========================================")
    print("Introduce la 'receta' o requerimientos por unidad de producto.\n")

    # --- Pedimos los Requerimientos de Materiales ---
    print("--- Por cada UNIDAD de Producto CL (Lisas) ---")
    req_A_cl = float(input("  ¿Cuántas unidades de Material A se lleva? "))
    req_B_cl = float(input("  ¿Cuántas unidades de Material B se lleva? "))
    req_C_cl = float(input("  ¿Cuántas unidades de Material C se lleva? "))

    print("\n--- Por cada UNIDAD de Producto CE (Estampadas) ---")
    req_A_ce = float(input("  ¿Cuántas unidades de Material A se lleva? "))
    req_B_ce = float(input("  ¿Cuántas unidades de Material B se lleva? "))
    req_C_ce = float(input("  ¿Cuántas unidades de Material C se lleva? "))

    print("\n--- Por cada UNIDAD de Producto CR (Rayadas) ---")
    req_A_cr = float(input("  ¿Cuántas unidades de Material A se lleva? "))
    req_B_cr = float(input("  ¿Cuántas unidades de Material B se lleva? "))
    req_C_cr = float(input("  ¿Cuántas unidades de Material C se lleva? "))

    # --- Cálculos ---
    # Material A
    total_req_mat_A_s1 = (datos_produccion['prod_cl_s1'] * req_A_cl) + \
                         (datos_produccion['prod_ce_s1'] * req_A_ce) + \
                         (datos_produccion['prod_cr_s1'] * req_A_cr)
    total_req_mat_A_s2 = (datos_produccion['prod_cl_s2'] * req_A_cl) + \
                         (datos_produccion['prod_ce_s2'] * req_A_ce) + \
                         (datos_produccion['prod_cr_s2'] * req_A_cr)
    
    # Material B
    total_req_mat_B_s1 = (datos_produccion['prod_cl_s1'] * req_B_cl) + \
                         (datos_produccion['prod_ce_s1'] * req_B_ce) + \
                         (datos_produccion['prod_cr_s1'] * req_B_cr)
    total_req_mat_B_s2 = (datos_produccion['prod_cl_s2'] * req_B_cl) + \
                         (datos_produccion['prod_ce_s2'] * req_B_ce) + \
                         (datos_produccion['prod_cr_s2'] * req_B_cr)
    
    # Material C
    total_req_mat_C_s1 = (datos_produccion['prod_cl_s1'] * req_C_cl) + \
                         (datos_produccion['prod_ce_s1'] * req_C_ce) + \
                         (datos_produccion['prod_cr_s1'] * req_C_cr)
    total_req_mat_C_s2 = (datos_produccion['prod_cl_s2'] * req_C_cl) + \
                         (datos_produccion['prod_ce_s2'] * req_C_ce) + \
                         (datos_produccion['prod_cr_s2'] * req_C_cr)

    print("\n--- Resultados: Total de Materiales Requeridos (en unidades) ---")
    print("Material A:")
    print(f"  Total: {(total_req_mat_A_s1 + total_req_mat_A_s2):,.2f} unidades")
    print("\nMaterial B:")
    print(f"  Total: {(total_req_mat_B_s1 + total_req_mat_B_s2):,.2f} unidades")
    print("\nMaterial C:")
    print(f"  Total: {(total_req_mat_C_s1 + total_req_mat_C_s2):,.2f} unidades")
    print("===========================================\n")

    return {
        # Totales (para Cédula 5)
        "req_mat_A_s1": total_req_mat_A_s1,
        "req_mat_A_s2": total_req_mat_A_s2,
        "req_mat_B_s1": total_req_mat_B_s1,
        "req_mat_B_s2": total_req_mat_B_s2,
        "req_mat_C_s1": total_req_mat_C_s1,
        "req_mat_C_s2": total_req_mat_C_s2,
        
        # Recetas (para Cédula 10)
        "receta_A_cl": req_A_cl,
        "receta_B_cl": req_B_cl,
        "receta_C_cl": req_C_cl,
        "receta_A_ce": req_A_ce,
        "receta_B_ce": req_B_ce,
        "receta_C_ce": req_C_ce,
        "receta_A_cr": req_A_cr,
        "receta_B_cr": req_B_cr,
        "receta_C_cr": req_C_cr,
    }


def cedula_5_compra_materiales(datos_requerimiento):
    """
    PRESUPUESTO DE COMPRA DE MATERIALES
    - Pedimos políticas de inventario de material y precios de compra.
    - Calculamos las unidades a comprar y el costo total de compras.
    - Calculamos el valor del inventario inicial y final de materiales.
    - Recibimos el diccionario 'datos_requerimiento' de la Cédula 4.
    """
    print("===========================================")
    print(" CÉDULA 5: PRESUPUESTO DE COMPRA DE MATERIALES")
    print("===========================================")
    print("Introduce políticas de inventario y costos de Materiales.\n")
    print("Nota: El Inventario Inicial del Sem 2 es siempre igual")
    print("      al Inventario Final del Sem 1.\n")

    # --- Material A ---
    print("--- Material A ---")
    inv_inicial_unidades_A = int(input("  Inv. Inicial (unidades al 1 de Enero): "))
    costo_inicial_unitario_A = float(input("  Costo unitario de ese Inv. Inicial: $"))
    inv_final_unidades_A_s1 = int(input("  Inv. Final deseado (unidades al fin de Sem 1): "))
    inv_final_unidades_A_s2 = int(input("  Inv. Final deseado (unidades al fin de Sem 2): "))
    precio_compra_A_s1 = float(input("  Precio de Compra Sem 1: $"))
    precio_compra_A_s2 = float(input("  Precio de Compra Sem 2: $"))
    
    # Cálculos Material A
    valor_inv_inicial_A = inv_inicial_unidades_A * costo_inicial_unitario_A
    inv_inicial_unidades_A_s2 = inv_final_unidades_A_s1
    
    unidades_a_comprar_A_s1 = datos_requerimiento['req_mat_A_s1'] + inv_final_unidades_A_s1 - inv_inicial_unidades_A
    unidades_a_comprar_A_s2 = datos_requerimiento['req_mat_A_s2'] + inv_final_unidades_A_s2 - inv_inicial_unidades_A_s2
    
    costo_compras_A_s1 = unidades_a_comprar_A_s1 * precio_compra_A_s1
    costo_compras_A_s2 = unidades_a_comprar_A_s2 * precio_compra_A_s2
    total_costo_compras_A = costo_compras_A_s1 + costo_compras_A_s2
    
    # El inventario final se valúa al costo del último semestre
    valor_inv_final_A = inv_final_unidades_A_s2 * precio_compra_A_s2

    # --- Material B ---
    print("\n--- Material B ---")
    inv_inicial_unidades_B = int(input("  Inv. Inicial (unidades al 1 de Enero): "))
    costo_inicial_unitario_B = float(input("  Costo unitario de ese Inv. Inicial: $"))
    inv_final_unidades_B_s1 = int(input("  Inv. Final deseado (unidades al fin de Sem 1): "))
    inv_final_unidades_B_s2 = int(input("  Inv. Final deseado (unidades al fin de Sem 2): "))
    precio_compra_B_s1 = float(input("  Precio de Compra Sem 1: $"))
    precio_compra_B_s2 = float(input("  Precio de Compra Sem 2: $"))

    # Cálculos Material B
    valor_inv_inicial_B = inv_inicial_unidades_B * costo_inicial_unitario_B
    inv_inicial_unidades_B_s2 = inv_final_unidades_B_s1
    
    unidades_a_comprar_B_s1 = datos_requerimiento['req_mat_B_s1'] + inv_final_unidades_B_s1 - inv_inicial_unidades_B
    unidades_a_comprar_B_s2 = datos_requerimiento['req_mat_B_s2'] + inv_final_unidades_B_s2 - inv_inicial_unidades_B_s2
    
    costo_compras_B_s1 = unidades_a_comprar_B_s1 * precio_compra_B_s1
    costo_compras_B_s2 = unidades_a_comprar_B_s2 * precio_compra_B_s2
    total_costo_compras_B = costo_compras_B_s1 + costo_compras_B_s2
    valor_inv_final_B = inv_final_unidades_B_s2 * precio_compra_B_s2

    # --- Material C ---
    print("\n--- Material C ---")
    inv_inicial_unidades_C = int(input("  Inv. Inicial (unidades al 1 de Enero): "))
    costo_inicial_unitario_C = float(input("  Costo unitario de ese Inv. Inicial: $"))
    inv_final_unidades_C_s1 = int(input("  Inv. Final deseado (unidades al fin de Sem 1): "))
    inv_final_unidades_C_s2 = int(input("  Inv. Final deseado (unidades al fin de Sem 2): "))
    precio_compra_C_s1 = float(input("  Precio de Compra Sem 1: $"))
    precio_compra_C_s2 = float(input("  Precio de Compra Sem 2: $"))

    # Cálculos Material C
    valor_inv_inicial_C = inv_inicial_unidades_C * costo_inicial_unitario_C
    inv_inicial_unidades_C_s2 = inv_final_unidades_C_s1
    
    unidades_a_comprar_C_s1 = datos_requerimiento['req_mat_C_s1'] + inv_final_unidades_C_s1 - inv_inicial_unidades_C
    unidades_a_comprar_C_s2 = datos_requerimiento['req_mat_C_s2'] + inv_final_unidades_C_s2 - inv_inicial_unidades_C_s2
    
    costo_compras_C_s1 = unidades_a_comprar_C_s1 * precio_compra_C_s1
    costo_compras_C_s2 = unidades_a_comprar_C_s2 * precio_compra_C_s2
    total_costo_compras_C = costo_compras_C_s1 + costo_compras_C_s2
    valor_inv_final_C = inv_final_unidades_C_s2 * precio_compra_C_s2

    # --- Totales ---
    total_valor_inv_inicial_mat = valor_inv_inicial_A + valor_inv_inicial_B + valor_inv_inicial_C
    total_compras_s1 = costo_compras_A_s1 + costo_compras_B_s1 + costo_compras_C_s1
    total_compras_s2 = costo_compras_A_s2 + costo_compras_B_s2 + costo_compras_C_s2
    total_compras_2016 = total_compras_s1 + total_compras_s2
    valor_inv_final_materiales = valor_inv_final_A + valor_inv_final_B + valor_inv_final_C
    
    # --- Resultados de la Cédula ---
    print("\n--- Resultados: Presupuesto de Compras ($) ---")
    print(f"Valor Total Inv. Inicial de Materiales: ${total_valor_inv_inicial_mat:,.2f}")
    print(f"Total Compras Semestre 1: ${total_compras_s1:,.2f}")
    print(f"Total Compras Semestre 2: ${total_compras_s2:,.2f}")
    print("---------------------------------------------")
    print(f"TOTAL COMPRAS 2016: ${total_compras_2016:,.2f}")
    print(f"Valor Total Inv. Final de Materiales: ${valor_inv_final_materiales:,.2f}")
    print("===========================================\n")

    # --- Devolvemos los resultados ---
    return {
        "total_compras_2016": total_compras_2016,
        "valor_inv_inicial_materiales": total_valor_inv_inicial_mat,
        "valor_inv_final_materiales": valor_inv_final_materiales,

        # Costos del 2do semestre para Cédula 10 (Costo Unitario)
        "costo_s2_mat_A": precio_compra_A_s2,
        "costo_s2_mat_B": precio_compra_B_s2,
        "costo_s2_mat_C": precio_compra_C_s2,
    }


def cedula_6_flujo_salidas(total_compras_anual):
    """
    DETERMINACIÓN DE SALDO DE PROVEEDORES Y FLUJO DE SALIDAS
    - Pedimos el saldo inicial de proveedores y las políticas de pago.
    - Calculamos los pagos totales (salidas de efectivo).
    - Calculamos el saldo final de proveedores para el Balance General.
    - Recibe el total de compras anual de la Cédula 5.
    """
    print("===========================================")
    print(" CÉDULA 6: SALDO PROVEEDORES Y FLUJO DE SALIDAS")
    print("===========================================")
    print("Introduce los datos de la política de pagos a proveedores.\n")

    # --- Pedimos Datos ---
    saldo_proveedores_inicial = float(input("  Saldo de Proveedores (del año anterior): $"))
    porc_pago_saldo_inicial = float(input("  % de pago del saldo inicial (ej. 1.0 para 100%): "))
    porc_pago_compras_ano = float(input("  % de pago de las compras del año (ej. 0.5 para 50%): "))

    # --- Cálculos ---
    
    # Pago del saldo del año pasado
    pago_saldo_inicial = saldo_proveedores_inicial * porc_pago_saldo_inicial
    
    # Pago de las compras de este año
    pago_compras_ano = total_compras_anual * porc_pago_compras_ano
    
    # El total de salidas por proveedores es la suma de ambos pagos
    total_salidas_proveedores = pago_saldo_inicial + pago_compras_ano
    
    # El saldo final en proveedores es lo que NO se pagó
    
    # Lo que quedó pendiente del saldo inicial
    saldo_final_de_inicial = saldo_proveedores_inicial * (1 - porc_pago_saldo_inicial)
    
    # Lo que quedó pendiente de las compras de este año
    saldo_final_de_compras_ano = total_compras_anual * (1 - porc_pago_compras_ano)
    
    # El saldo final de proveedores es la suma de ambas deudas
    saldo_proveedores_final = saldo_final_de_inicial + saldo_final_de_compras_ano

    # --- Resultados de la Cédula ---
    print("\n--- Resultados del Flujo de Salidas (Proveedores) ---")
    print(f"Pago del saldo inicial: ${pago_saldo_inicial:,.2f}")
    print(f"Pago de compras del año: ${pago_compras_ano:,.2f}")
    print("---------------------------------------------")
    print(f"TOTAL DE SALIDAS (por Proveedores): ${total_salidas_proveedores:,.2f}")
    print(f"Saldo final en Proveedores (para Balance): ${saldo_proveedores_final:,.2f}")
    print("===========================================\n")

    # --- Devolvemos los resultados que se usarán después ---
    return {
        "total_salidas_proveedores": total_salidas_proveedores,
        "saldo_proveedores_final": saldo_proveedores_final
    }


def cedula_7_mano_obra_directa(datos_produccion):
    """
    PRESUPUESTO DE MANO DE OBRA DIRECTA (M.O.D.)
    - Pedimos las horas de M.O.D. requeridas por producto y el costo por hora.
    - Calculamos el total de horas requeridas y el costo total de M.O.D.
    - Recibe el diccionario 'datos_produccion' de la Cédula 3.
    """
    print("===========================================")
    print(" CÉDULA 7: PRESUPUESTO DE MANO DE OBRA DIRECTA")
    print("===========================================")
    print("Introduce las horas requeridas por unidad y el costo.\n")

    # --- Pedimos Horas Requeridas (la "receta" de tiempo) ---
    print("--- Horas de M.O.D. por UNIDAD de producto ---")
    horas_mod_cl = float(input("  Horas por unidad de Producto CL: "))
    horas_mod_ce = float(input("  Horas por unidad de Producto CE: "))
    horas_mod_cr = float(input("  Horas por unidad de Producto CR: "))

    # --- Pedimos Costos de M.O.D. ---
    print("\n--- Costo por hora de M.O.D. ---")
    costo_hora_s1 = float(input("  Costo por hora Semestre 1: $"))
    costo_hora_s2 = float(input("  Costo por hora Semestre 2: $"))

    # --- Cálculos ---
    
    # 1. Calcular Horas Totales Requeridas
    # (Prod_CL_S1 * Horas_CL) + (Prod_CE_S1 * Horas_CE) + ...
    total_horas_s1 = (datos_produccion['prod_cl_s1'] * horas_mod_cl) + \
                     (datos_produccion['prod_ce_s1'] * horas_mod_ce) + \
                     (datos_produccion['prod_cr_s1'] * horas_mod_cr)
    
    total_horas_s2 = (datos_produccion['prod_cl_s2'] * horas_mod_cl) + \
                     (datos_produccion['prod_ce_s2'] * horas_mod_ce) + \
                     (datos_produccion['prod_cr_s2'] * horas_mod_cr)
    
    total_horas_anual = total_horas_s1 + total_horas_s2

    # 2. Calcular Importe Total (Costo)
    importe_mod_s1 = total_horas_s1 * costo_hora_s1
    importe_mod_s2 = total_horas_s2 * costo_hora_s2
    total_mod_anual = importe_mod_s1 + importe_mod_s2

    # --- Resultados de la Cédula ---
    print("\n--- Resultados del Presupuesto de M.O.D. ---")
    print("Horas Requeridas:")
    print(f"  Total Horas Semestre 1: {total_horas_s1:,.2f} horas")
    print(f"  Total Horas Semestre 2: {total_horas_s2:,.2f} horas")
    print(f"  Total Horas Anual: {total_horas_anual:,.2f} horas")
    
    print("\nImporte de M.O.D. ($):")
    print(f"  Costo Total Semestre 1: ${importe_mod_s1:,.2f}")
    print(f"  Costo Total Semestre 2: ${importe_mod_s2:,.2f}")
    print("---------------------------------------------")
    print(f"TOTAL M.O.D. 2016: ${total_mod_anual:,.2f}")
    print("===========================================\n")

    # --- Devolvemos los resultados ---
    return {
        "total_mod_anual": total_mod_anual, # Para Costo de Prod. y Flujo de Efectivo
        "total_horas_anual": total_horas_anual, # Para Cédula 8 (Tasa GIF)
        "costo_hora_s2": costo_hora_s2, # Para Cédula 10 (Costo Unitario)
        # Recetas para Cédula 10
        "horas_mod_cl": horas_mod_cl, 
        "horas_mod_ce": horas_mod_ce,
        "horas_mod_cr": horas_mod_cr
    }


def cedula_8_gastos_indirectos(total_horas_mod_anual):
    """
    PRESUPUESTO DE GASTOS INDIRECTOS DE FABRICACIÓN (GIF)
    - Pedimos todos los gastos de fábrica (variables y fijos).
    - Separamos los gastos erogables (salida de $ ) de los no erogables (Depreciación).
    - Calculamos la Tasa GIF (Total GIF / Total Horas M.O.D.).
    - Recibe el total de horas anual de la Cédula 7.
    """
    print("===========================================")
    print(" CÉDULA 8: GASTOS INDIRECTOS DE FABRICACIÓN (GIF)")
    print("===========================================")
    print("Introduce los gastos de fábrica. Separa por semestre o anual.\n")

    # --- Pedimos Datos ---
    print("--- Gastos Anuales (el programa los dividirá en 2) ---")
    gif_depreciacion_anual = float(input("  Depreciación de fábrica (Anual): $"))
    gif_seguros_anual = float(input("  Seguros de fábrica (Anual): $"))
    gif_varios_anual = float(input("  Varios de fábrica (Anual): $"))

    print("\n--- Gastos Semestrales ---")
    gif_mantenimiento_s1 = float(input("  Mantenimiento Sem 1: $"))
    gif_mantenimiento_s2 = float(input("  Mantenimiento Sem 2: $"))
    gif_energeticos_s1 = float(input("  Energéticos Sem 1: $"))
    gif_energeticos_s2 = float(input("  Energéticos Sem 2: $"))

    # --- Cálculos ---
    # 1. Distribuimos gastos anuales en semestres
    gif_depreciacion_s1 = gif_depreciacion_anual / 2
    gif_depreciacion_s2 = gif_depreciacion_anual / 2
    gif_seguros_s1 = gif_seguros_anual / 2
    gif_seguros_s2 = gif_seguros_anual / 2
    gif_varios_s1 = gif_varios_anual / 2
    gif_varios_s2 = gif_varios_anual / 2

    # 2. Calculamos Totales por Semestre
    total_gif_s1 = gif_depreciacion_s1 + gif_seguros_s1 + gif_varios_s1 + \
                   gif_mantenimiento_s1 + gif_energeticos_s1
                   
    total_gif_s2 = gif_depreciacion_s2 + gif_seguros_s2 + gif_varios_s2 + \
                   gif_mantenimiento_s2 + gif_energeticos_s2

    total_gif_anual = total_gif_s1 + total_gif_s2

    # 3. Calcular Tasa GIF
    # Tasa GIF = Total GIF Anual / Total Horas M.O.D. Anual
    if total_horas_mod_anual == 0:
        tasa_gif = 0
        print("\nADVERTENCIA: Total de horas M.O.D. es 0. Tasa GIF se establece en 0.")
    else:
        tasa_gif = total_gif_anual / total_horas_mod_anual

    # 4. Calcular Gasto Erogable (para Flujo de Efectivo)
    #    Es el total MENOS los gastos que no son salida de dinero (Depreciación)
    
    total_gif_erogable_anual = total_gif_anual - gif_depreciacion_anual

    # --- Resultados de la Cédula ---
    print("\n--- Resultados del Presupuesto de GIF ---")
    print(f"Total GIF Anual (Costo): ${total_gif_anual:,.2f}")
    print(f"Total Horas M.O.D. (Base): {total_horas_mod_anual:,.2f} horas")
    print("---------------------------------------------")
    print(f"TASA GIF (Costo por hora M.O.D.): ${tasa_gif:,.6f}")
    print("---------------------------------------------")
    print(f"Total GIF Erogable (Salida de $): ${total_gif_erogable_anual:,.2f}")
    print("===========================================\n")

    # --- Devolvemos los resultados ---
    return {
        "tasa_gif": tasa_gif,                  # Para Cédula 10 (Costo Unitario)
        "total_gif_anual": total_gif_anual,    # Para Cédula de Costo de Prod.
        "total_gif_erogable_anual": total_gif_erogable_anual, # Para Flujo de Efectivo
        "depreciacion_fabrica_anual": gif_depreciacion_anual # Para Balance General
    }


def cedula_9_gastos_operacion(datos_ventas):
    """
    PRESUPUESTO DE GASTOS DE OPERACIÓN (ADMINISTRACIÓN Y VENTA)
    - Pedimos los gastos de admin. y venta (fijos y variables).
    - Separamos los gastos erogables (salida de $) de los no erogables (Depreciación).
    - Calculamos las comisiones con base en las ventas de la Cédula 1.
    - Recibe el diccionario 'datos_ventas' de la Cédula 1.
    """
    print("===========================================")
    print(" CÉDULA 9: PRESUPUESTO DE GASTOS DE OPERACIÓN")
    print("===========================================")
    print("Introduce los gastos de Administración y Venta.\n")

    # --- Pedimos Datos ---
    print("--- Gastos Anuales (el programa los dividirá en 2) ---")
    ga_depreciacion_anual = float(input("  Depreciación (Oficina/Admin) (Anual): $"))
    ga_sueldos_anual = float(input("  Sueldos y Salarios (Admin/Venta) (Anual): $"))
    ga_intereses_anual = float(input("  Intereses por Préstamos (Anual): $"))
    
    print("\n--- Gastos Semestrales ---")
    ga_varios_s1 = float(input("  Gastos Varios (Admin/Venta) Sem 1: $"))
    ga_varios_s2 = float(input("  Gastos Varios (Admin/Venta) Sem 2: $"))
    
    print("\n--- Gastos Variables (Comisiones) ---")
    porc_comisiones = float(input("  % de Comisión sobre ventas (ej. 0.01 para 1%): "))

    # --- Cálculos ---

    # 1. Distribuir gastos anuales en semestres
    ga_depreciacion_s1 = ga_depreciacion_anual / 2
    ga_depreciacion_s2 = ga_depreciacion_anual / 2
    ga_sueldos_s1 = ga_sueldos_anual / 2
    ga_sueldos_s2 = ga_sueldos_anual / 2
    ga_intereses_s1 = ga_intereses_anual / 2
    ga_intereses_s2 = ga_intereses_anual / 2
    
    # 2. Calcular Comisiones (gasto variable)
    ga_comisiones_s1 = datos_ventas['ventas_sem1'] * porc_comisiones
    ga_comisiones_s2 = datos_ventas['ventas_sem2'] * porc_comisiones
    total_comisiones_anual = ga_comisiones_s1 + ga_comisiones_s2
    
    # 3. Calcular Totales por Semestre
    total_ga_s1 = ga_depreciacion_s1 + ga_sueldos_s1 + ga_intereses_s1 + \
                  ga_varios_s1 + ga_comisiones_s1
                   
    total_ga_s2 = ga_depreciacion_s2 + ga_sueldos_s2 + ga_intereses_s2 + \
                  ga_varios_s2 + ga_comisiones_s2

    total_ga_anual = total_ga_s1 + total_ga_s2

    # 4. Calcular Gasto Erogable (para Flujo de Efectivo)
    #    Es el total MENOS los gastos que no son salida de dinero (Depreciación)
    
    total_ga_erogable_anual = total_ga_anual - ga_depreciacion_anual

    # --- Resultados de la Cédula ---
    print("\n--- Resultados del Presupuesto de Gastos de Operación ---")
    print(f"Total Comisiones (calculadas): ${total_comisiones_anual:,.2f}")
    print(f"Total Gastos Operación Anual (Costo): ${total_ga_anual:,.2f}")
    print("---------------------------------------------")
    print(f"Total G. Op. Erogable (Salida de $): ${total_ga_erogable_anual:,.2f}")
    print("===========================================\n")

    # --- Devolvemos los resultados ---
    return {
        "total_ga_anual": total_ga_anual,            # Para Estado de Resultados
        "total_ga_erogable_anual": total_ga_erogable_anual, # Para Flujo de Efectivo
        "depreciacion_admin_anual": ga_depreciacion_anual # Para Balance General
    }


def cedula_10_costo_unitario(datos_compras, datos_mod, datos_gif, datos_requerimiento):
    """
    DETERMINACIÓN DEL COSTO UNITARIO DE PRODUCTOS TERMINADOS
    - NO pide datos. Usa los resultados de cédulas anteriores.
    - Calculamos el costo unitario de cada producto (CL, CE, CR).
    - Se basa en los costos del último semestre (política estándar).
    - Recibe datos de Cédulas 5 (Compras), 7 (MOD), 8 (GIF) y 4 (Req.).
    """
    print("===========================================")
    print(" CÉDULA 10: COSTO UNITARIO DE PRODUCTO TERMINADO")
    print("===========================================")

    # --- Cálculos ---
    # 1. Costo Unitario de CL (Camisa Lisa)
    costo_mat_A_cl = datos_requerimiento['receta_A_cl'] * datos_compras['costo_s2_mat_A']
    costo_mat_B_cl = datos_requerimiento['receta_B_cl'] * datos_compras['costo_s2_mat_B']
    costo_mat_C_cl = datos_requerimiento['receta_C_cl'] * datos_compras['costo_s2_mat_C']
    costo_mod_cl   = datos_mod['horas_mod_cl'] * datos_mod['costo_hora_s2']
    costo_gif_cl   = datos_mod['horas_mod_cl'] * datos_gif['tasa_gif']
    
    costo_unitario_cl = costo_mat_A_cl + costo_mat_B_cl + costo_mat_C_cl + \
                        costo_mod_cl + costo_gif_cl

    # 2. Costo Unitario de CE (Camisa Estampada)
    costo_mat_A_ce = datos_requerimiento['receta_A_ce'] * datos_compras['costo_s2_mat_A']
    costo_mat_B_ce = datos_requerimiento['receta_B_ce'] * datos_compras['costo_s2_mat_B']
    costo_mat_C_ce = datos_requerimiento['receta_C_ce'] * datos_compras['costo_s2_mat_C']
    costo_mod_ce   = datos_mod['horas_mod_ce'] * datos_mod['costo_hora_s2']
    costo_gif_ce   = datos_mod['horas_mod_ce'] * datos_gif['tasa_gif']
    
    costo_unitario_ce = costo_mat_A_ce + costo_mat_B_ce + costo_mat_C_ce + \
                        costo_mod_ce + costo_gif_ce

    # 3. Costo Unitario de CR (Camisa Rayada)
    costo_mat_A_cr = datos_requerimiento['receta_A_cr'] * datos_compras['costo_s2_mat_A']
    costo_mat_B_cr = datos_requerimiento['receta_B_cr'] * datos_compras['costo_s2_mat_B']
    costo_mat_C_cr = datos_requerimiento['receta_C_cr'] * datos_compras['costo_s2_mat_C']
    costo_mod_cr   = datos_mod['horas_mod_cr'] * datos_mod['costo_hora_s2']
    costo_gif_cr   = datos_mod['horas_mod_cr'] * datos_gif['tasa_gif']
    
    costo_unitario_cr = costo_mat_A_cr + costo_mat_B_cr + costo_mat_C_cr + \
                        costo_mod_cr + costo_gif_cr

    # --- Resultados de la Cédula ---
    print(f"Costo Unitario Producto CL: ${costo_unitario_cl:,.6f}")
    print(f"  Materiales: ${costo_mat_A_cl + costo_mat_B_cl + costo_mat_C_cl:,.2f}")
    print(f"  Mano de Obra: ${costo_mod_cl:,.2f}")
    print(f"  GIF Aplicado: ${costo_gif_cl:,.2f}")
    
    print(f"\nCosto Unitario Producto CE: ${costo_unitario_ce:,.6f}")
    print(f"  Materiales: ${costo_mat_A_ce + costo_mat_B_ce + costo_mat_C_ce:,.2f}")
    print(f"  Mano de Obra: ${costo_mod_ce:,.2f}")
    print(f"  GIF Aplicado: ${costo_gif_ce:,.2f}")

    print(f"\nCosto Unitario Producto CR: ${costo_unitario_cr:,.6f}")
    print(f"  Materiales: ${costo_mat_A_cr + costo_mat_B_cr + costo_mat_C_cr:,.2f}")
    print(f"  Mano de Obra: ${costo_mod_cr:,.2f}")
    print(f"  GIF Aplicado: ${costo_gif_cr:,.2f}")
    print("===========================================\n")

    # --- Devolvemos los resultados ---
    return {
        "costo_unitario_cl": costo_unitario_cl,
        "costo_unitario_ce": costo_unitario_ce,
        "costo_unitario_cr": costo_unitario_cr
    }


def cedula_11_valuacion_inventarios_finales(datos_costo_unitario, datos_produccion, datos_compras):
    """
    VALUACIÓN DE INVENTARIOS FINALES
    - NO pide datos. Usa los resultados de cédulas anteriores.
    - Calculamos el valor ($) del Inventario Final de Producto Terminado.
    - Obtenemos el valor ($) del Inventario Final de Materiales (calculado en Cédula 5).
    - Recibe datos de Cédulas 10 (Costos), 3 (Producción) y 5 (Compras).
    """
    print("===========================================")
    print(" CÉDULA 11: VALUACIÓN DE INVENTARIOS FINALES")
    print("===========================================")

    # --- Cálculos ---

    # 1. Valor del Inventario Final de Producto Terminado
    # (Unidades Finales (Céd 3) * Costo Unitario (Céd 10))
    valor_inv_final_cl = datos_produccion['inv_final_unidades_cl'] * \
                         datos_costo_unitario['costo_unitario_cl']
    
    valor_inv_final_ce = datos_produccion['inv_final_unidades_ce'] * \
                         datos_costo_unitario['costo_unitario_ce']
                         
    valor_inv_final_cr = datos_produccion['inv_final_unidades_cr'] * \
                         datos_costo_unitario['costo_unitario_cr']

    total_valor_inv_final_pt = valor_inv_final_cl + valor_inv_final_ce + valor_inv_final_cr

    # 2. Valor del Inventario Final de Materiales
    # (Este ya se calculó en la Cédula 5, solo lo traemos)
    total_valor_inv_final_mat = datos_compras['valor_inv_final_materiales']

    # --- Resultados de la Cédula ---
    print(f"Valor Inv. Final de Materiales: ${total_valor_inv_final_mat:,.2f}")
    print("---------------------------------------------")
    print("Valor Inv. Final de Producto Terminado:")
    print(f"  Producto CL: ${valor_inv_final_cl:,.2f} ({datos_produccion['inv_final_unidades_cl']} unidades)")
    print(f"  Producto CE: ${valor_inv_final_ce:,.2f} ({datos_produccion['inv_final_unidades_ce']} unidades)")
    print(f"  Producto CR: ${valor_inv_final_cr:,.2f} ({datos_produccion['inv_final_unidades_cr']} unidades)")
    print("---------------------------------------------")
    print(f"Total Valor Inv. Final P.T.: ${total_valor_inv_final_pt:,.2f}")
    print("===========================================\n")

    # --- Devolvemos los resultados (para Balance y Costo de Ventas) ---
    return {
        "valor_inv_final_pt": total_valor_inv_final_pt,
        "valor_inv_final_materiales": total_valor_inv_final_mat
    }


def estado_costo_produccion_ventas(datos_compras, datos_mod, datos_gif, datos_inv_finales):
    """
    1. ESTADO DE COSTO DE PRODUCCIÓN Y VENTAS
    - Pedimos el valor ($) del Inventario Inicial de Producto Terminado.
    - Utilizamos los resultados de cédulas anteriores para calcular el Costo de Ventas.
    - Recibimos datos de Compras(5), MOD(7), GIF(8) e Inv. Finales(11).
    """
    print("===========================================")
    print(" II. PRESUPUESTO FINANCIERO")
    print("-------------------------------------------")
    print("-------------------------------------------")  
    print(" 1. ESTADO DE COSTO DE PRODUCCIÓN Y VENTAS")
    print("===========================================")
    print("Calculando el costo de la mercancía vendida...\n")

    valor_inv_inicial_pt = float(input("  Valor ($) del Inv. Inicial de Producto Terminado (del Balance inicial): $"))

    # --- Cálculos (Fórmula del Costo de Ventas) ---

    # 1. Materiales Utilizados
    # (Inv. Inicial Mat + Compras Netas - Inv. Final Mat)
    materiales_utilizados = datos_compras['valor_inv_inicial_materiales'] + \
                            datos_compras['total_compras_2016'] - \
                            datos_inv_finales['valor_inv_final_materiales']

    # 2. Costo de Producción
    # (Materiales Utilizados + M.O.D. + G.I.F.)
    costo_produccion = materiales_utilizados + \
                       datos_mod['total_mod_anual'] + \
                       datos_gif['total_gif_anual']

    # 3. Total de Producción Disponible
    # (Costo de Producción + Inv. Inicial P.T.)
    total_produccion_disponible = costo_produccion + valor_inv_inicial_pt

    # 4. Costo de Ventas
    # (Total Producción Disponible - Inv. Final P.T.)
    costo_de_ventas = total_produccion_disponible - \
                      datos_inv_finales['valor_inv_final_pt']

    # --- Resultados del Estado Financiero ---
    print("\n--- Estado de Costo de Producción y Ventas ---")
    print(f"  (+) Inv. Inicial de Materiales: ${datos_compras['valor_inv_inicial_materiales']:,.2f}")
    print(f"  (+) Compras de Materiales: ${datos_compras['total_compras_2016']:,.2f}")
    print(f"  (-) Inv. Final de Materiales: ${datos_inv_finales['valor_inv_final_materiales']:,.2f}")
    print(f"  (=) Materiales Utilizados: ${materiales_utilizados:,.2f}")
    print(f"  (+) Mano de Obra Directa: ${datos_mod['total_mod_anual']:,.2f}")
    print(f"  (+) Gastos Indirectos (GIF): ${datos_gif['total_gif_anual']:,.2f}")
    print(f"  (=) Costo de Producción: ${costo_produccion:,.2f}")
    print(f"  (+) Inv. Inicial de Prod. Terminado: ${valor_inv_inicial_pt:,.2f}")
    print(f"  (=) Producción Disponible: ${total_produccion_disponible:,.2f}")
    print(f"  (-) Inv. Final de Prod. Terminado: ${datos_inv_finales['valor_inv_final_pt']:,.2f}")
    print("---------------------------------------------")
    print(f"  (=) COSTO DE VENTAS: ${costo_de_ventas:,.2f}")
    print("===========================================\n")

    # --- Devolvemos el resultado (para Estado de Resultados) ---
    return {
        "costo_de_ventas": costo_de_ventas,
    }


def estado_de_resultados(datos_ventas, datos_costo_ventas, datos_ga):
    """
    2. ESTADO DE RESULTADOS
    - Pedimos las tasas de impuestos (ISR y PTU).
    - Calculamos la Utilidad Neta del ejercicio.
    - Recibimos datos de Ventas(1), Costo de Ventas(1) y Gastos de Operación(9).
    """
    print("===========================================")
    print(" 2. ESTADO DE RESULTADOS")
    print("===========================================")
    print("Calculando la utilidad del ejercicio...\n")

    # --- Pedir Datos (Solo tasas) ---
    tasa_isr = float(input("  Tasa de ISR (ej. 0.30 para 30%): "))
    tasa_ptu = float(input("  Tasa de PTU (ej. 0.10 para 10%): "))

    # --- Cálculos ---
    # 1. Utilidad Bruta
    total_ventas = datos_ventas['total_ventas_2016']
    costo_de_ventas = datos_costo_ventas['costo_de_ventas']
    utilidad_bruta = total_ventas - costo_de_ventas
    
    # 2. Utilidad de Operación
    gastos_operacion = datos_ga['total_ga_anual']
    utilidad_operacion = utilidad_bruta - gastos_operacion

    # 3. Impuestos
    isr_por_pagar = utilidad_operacion * tasa_isr
    ptu_por_pagar = utilidad_operacion * tasa_ptu
    
    # Manejar caso de pérdida (utilidad < 0)
    if utilidad_operacion < 0:
        isr_por_pagar = 0
        ptu_por_pagar = 0

    # 4. Utilidad Neta
    utilidad_neta = utilidad_operacion - isr_por_pagar - ptu_por_pagar

    # --- Resultados del Estado Financiero ---
    print("\n--- Estado de Resultados Proyectado ---")
    print(f"  (+) Ventas Netas: ${total_ventas:,.2f}")
    print(f"  (-) Costo de Ventas: ${costo_de_ventas:,.2f}")
    print("---------------------------------------------")
    print(f"  (=) Utilidad Bruta: ${utilidad_bruta:,.2f}")
    print(f"  (-) Gastos de Operación: ${gastos_operacion:,.2f}")
    print("---------------------------------------------")
    print(f"  (=) Utilidad de Operación: ${utilidad_operacion:,.2f}")
    print(f"  (-) ISR ({tasa_isr*100}%): ${isr_por_pagar:,.2f}")
    print(f"  (-) PTU ({tasa_ptu*100}%): ${ptu_por_pagar:,.2f}")
    print("---------------------------------------------")
    print(f"  (=) UTILIDAD NETA: ${utilidad_neta:,.2f}")
    print("===========================================\n")

    # --- Devolvemos los resultados (para Flujo y Balance) ---
    return {
        "utilidad_neta": utilidad_neta,
        "isr_por_pagar": isr_por_pagar,
        "ptu_por_pagar": ptu_por_pagar
    }


def estado_flujo_efectivo(datos_entradas, datos_salidas, datos_mod, datos_gif, datos_ga):
    """
    3. ESTADO DE FLUJO DE EFECTIVO
    - Pedimos el saldo inicial de efectivo y otras salidas de dinero.
    - Juntamos todas las entradas (cobranza) y todas las salidas (pagos).
    - Calculamos el Saldo Final de Efectivo.
    - Recibe datos de Entradas(2), Salidas(6), MOD(7), GIF(8) y G.Op(9).
    """
    print("===========================================")
    print(" 3. ESTADO DE FLUJO DE EFECTIVO")
    print("===========================================")
    print("Calculando el saldo final de efectivo...\n")

    # --- Pedir Datos ---
    saldo_inicial_efectivo = float(input("  Saldo Inicial de Efectivo (del Balance inicial): $"))
    print("\n--- Introduce otras Salidas de Efectivo (Pagos no operativos) ---")
    pago_isr_anterior = float(input("  Pago de ISR (del año anterior): $"))
    pago_ptu_anterior = float(input("  Pago de PTU (del año anterior): $"))
    compra_activos = float(input("  Compra de Activos Fijos (maquinaria, etc.): $"))
    pago_prestamos = float(input("  Pago a Préstamos / Documentos por Pagar: $"))

    # --- Cálculos ---

    # 1. Total Entradas (fácil, ya lo tenemos de la Cédula 2)
    total_entradas = datos_entradas['total_entradas']

    # 2. Total Salidas
    total_salidas_operativas = (
        datos_salidas['total_salidas_proveedores'] + # Pago a proveedores
        datos_mod['total_mod_anual'] +               # Pago de M.O.D.
        datos_gif['total_gif_erogable_anual'] +      # Pago de GIF (¡solo lo erogable!)
        datos_ga['total_ga_erogable_anual']          # Pago de G.Op. (¡solo lo erogable!)
    )
    
    total_otras_salidas = (
        pago_isr_anterior +
        pago_ptu_anterior +
        compra_activos +
        pago_prestamos
    )
    
    total_salidas = total_salidas_operativas + total_otras_salidas

    # 3. Flujo y Saldos
    efectivo_disponible = saldo_inicial_efectivo + total_entradas
    flujo_neto_efectivo = total_entradas - total_salidas
    saldo_final_efectivo = saldo_inicial_efectivo + flujo_neto_efectivo

    # --- Resultados del Estado Financiero ---
    print("\n--- Estado de Flujo de Efectivo Proyectado ---")
    print(f"  (+) Saldo Inicial de Efectivo: ${saldo_inicial_efectivo:,.2f}")
    print(f"  (+) Total de Entradas (Cobranza): ${total_entradas:,.2f}")
    print(f"  (=) Efectivo Disponible: ${efectivo_disponible:,.2f}")
    print("\n  (-) Salidas de Efectivo:")
    print(f"      Pago a Proveedores: ${datos_salidas['total_salidas_proveedores']:,.2f}")
    print(f"      Pago de M.O.D.: ${datos_mod['total_mod_anual']:,.2f}")
    print(f"      Pago de GIF Erogable: ${datos_gif['total_gif_erogable_anual']:,.2f}")
    print(f"      Pago de G. Op. Erogable: ${datos_ga['total_ga_erogable_anual']:,.2f}")
    print(f"      Pago Impuestos (año anterior): ${pago_isr_anterior + pago_ptu_anterior:,.2f}")
    print(f"      Compra de Activos: ${compra_activos:,.2f}")
    print(f"      Pago de Préstamos: ${pago_prestamos:,.2f}")
    print("---------------------------------------------")
    print(f"  (=) Total de Salidas: ${total_salidas:,.2f}")
    print("---------------------------------------------")
    print(f"  (=) Flujo Neto de Efectivo: ${flujo_neto_efectivo:,.2f}")
    print("---------------------------------------------")
    print(f"  (=) SALDO FINAL DE EFECTIVO: ${saldo_final_efectivo:,.2f}")
    print("===========================================\n")

    # --- Devolvemos los resultados (para el Balance General) ---
    return {
    "saldo_final_efectivo": saldo_final_efectivo,
    "compra_activos": compra_activos,
    "pago_prestamos": pago_prestamos
    }


def balance_general_final(
    datos_flujo, datos_entradas, datos_inv_finales, datos_salidas, 
    datos_resultados, datos_gif, datos_ga):
    """
    4. BALANCE GENERAL PROYECTADO
    - Pidimos los saldos iniciales de las cuentas de balance no afectadas.
    - Juntamos todos los saldos finales calculados en las cédulas anteriores.
    - Comprueba si Total Activo == Total Pasivo + Capital.
    """
    print("===========================================")
    print(" 4. BALANCE GENERAL PROYECTADO")
    print("===========================================")
    print("Introduce los saldos iniciales (del Balance anterior)\n"
          "de las cuentas que NO hemos calculado:\n")

    # --- Pedir Datos Iniciales ---
    print("--- Saldos de Activo (Inicial) ---")
    deudores_diversos = float(input("  Deudores Diversos: $"))
    funcionarios_empleados = float(input("  Funcionarios y Empleados: $"))
    terreno = float(input("  Terreno: $"))
    planta_equipo_inicial = float(input("  Planta y Equipo (Inicial): $"))
    dep_acum_inicial = float(input("  Depreciación Acumulada (Inicial, poner como positivo): $"))
    
    print("\n--- Saldos de Pasivo (Inicial) ---")
    doc_por_pagar_inicial = float(input("  Documentos por Pagar (Inicial): $"))
    prestamos_bancarios_lp = float(input("  Préstamos Bancarios Largo Plazo (Inicial): $"))

    print("\n--- Saldos de Capital (Inicial) ---")
    capital_contribuido = float(input("  Capital Contribuido (Social): $"))
    capital_ganado_inicial = float(input("  Capital Ganado (Utilidades Retenidas): $"))

    # --- Cálculos (Ensamblaje de todas las cédulas) ---

    print("\n--- Ensamblando Reporte Final... ---")
    
    # --- ACTIVOS --

    # Activo Circulante (Puros saldos finales que YA calculamos)
    efectivo_final = datos_flujo['saldo_final_efectivo']
    clientes_final = datos_entradas['saldo_clientes_final']
    inv_materiales_final = datos_inv_finales['valor_inv_final_materiales']
    inv_pt_final = datos_inv_finales['valor_inv_final_pt']
    # (Sumamos las cuentas que no se movieron)
    total_activo_circulante = (
        efectivo_final + clientes_final + inv_materiales_final + 
        inv_pt_final + deudores_diversos + funcionarios_empleados
    )
    
    # Activo No Circulante (Valores iniciales + cambios)
    planta_equipo_final = planta_equipo_inicial + datos_flujo['compra_activos']
    dep_acum_final = dep_acum_inicial + datos_gif['depreciacion_fabrica_anual'] + \
                     datos_ga['depreciacion_admin_anual']
    
    total_activo_no_circulante = terreno + planta_equipo_final - dep_acum_final
    
    # TOTAL ACTIVO
    total_activo = total_activo_circulante + total_activo_no_circulante

    # --- PASIVOS Y CAPITAL ---

    # Pasivo Corto Plazo
    proveedores_final = datos_salidas['saldo_proveedores_final']
    doc_por_pagar_final = doc_por_pagar_inicial - datos_flujo['pago_prestamos']
    isr_por_pagar_final = datos_resultados['isr_por_pagar']
    ptu_por_pagar_final = datos_resultados['ptu_por_pagar']
    
    total_pasivo_cp = (
        proveedores_final + doc_por_pagar_final + 
        isr_por_pagar_final + ptu_por_pagar_final
    )
    
    # Pasivo Largo Plazo
    total_pasivo_lp = prestamos_bancarios_lp # Asumimos que no se movió

    # Total Pasivo
    total_pasivo = total_pasivo_cp + total_pasivo_lp

    # Capital Contable
    utilidad_neta_final = datos_resultados['utilidad_neta']
    total_capital_contable = (
        capital_contribuido + capital_ganado_inicial + utilidad_neta_final
    )
    
    # TOTAL PASIVO + CAPITAL
    total_pasivo_capital = total_pasivo + total_capital_contable
    
    # --- Resultados del Estado Financiero ---
    print("\n--- BALANCE GENERAL PROYECTADO ---")
    print("---------------------------------------------")
    print("--- ACTIVOS ---")
    print("  Circulante:")
    print(f"    Efectivo: ${efectivo_final:,.2f}")
    print(f"    Clientes: ${clientes_final:,.2f}")
    print(f"    Inv. Materiales: ${inv_materiales_final:,.2f}")
    print(f"    Inv. Producto Terminado: ${inv_pt_final:,.2f}")
    print(f"    Deudores Diversos: ${deudores_diversos:,.2f}")
    print(f"    Funcionarios y Empleados: ${funcionarios_empleados:,.2f}")
    print(f"  Total Activo Circulante: ${total_activo_circulante:,.2f}")
    print("\n  No Circulante:")
    print(f"    Terreno: ${terreno:,.2f}")
    print(f"    Planta y Equipo (Neto): ${(planta_equipo_final - dep_acum_final):,.2f}")
    print(f"      (Bruto: ${planta_equipo_final:,.2f})")
    print(f"      (Dep. Acum.: ${dep_acum_final:,.2f})")
    print(f"  Total Activo No Circulante: ${total_activo_no_circulante:,.2f}")
    print("---------------------------------------------")
    print(f"  TOTAL ACTIVO: ${total_activo:,.2f}")
    print("=============================================")
    
    print("\n--- PASIVO Y CAPITAL ---")
    print("  Pasivo Corto Plazo:")
    print(f"    Proveedores: ${proveedores_final:,.2f}")
    print(f"    Documentos por Pagar: ${doc_por_pagar_final:,.2f}")
    print(f"    ISR por Pagar: ${isr_por_pagar_final:,.2f}")
    print(f"    PTU por Pagar: ${ptu_por_pagar_final:,.2f}")
    print(f"  Total Pasivo Corto Plazo: ${total_pasivo_cp:,.2f}")
    print("\n  Pasivo Largo Plazo:")
    print(f"    Préstamos Bancarios: ${total_pasivo_lp:,.2f}")
    print(f"  Total Pasivo: ${total_pasivo:,.2f}")
    print("\n  Capital Contable:")
    print(f"    Capital Contribuido: ${capital_contribuido:,.2f}")
    print(f"    Capital Ganado (Inicial): ${capital_ganado_inicial:,.2f}")
    print(f"    Utilidad del Ejercicio: ${utilidad_neta_final:,.2f}")
    print(f"  Total Capital Contable: ${total_capital_contable:,.2f}")
    print("---------------------------------------------")
    print(f"  TOTAL PASIVO + CAPITAL: ${total_pasivo_capital:,.2f}")
    print("=============================================")

    print("\n--- VERIFICACIÓN CUADRE DEL BALANCE ---")
    diferencia = total_activo - total_pasivo_capital
    print(f"  Total Activo: ${total_activo:,.2f}")
    print(f"  Total Pasivo + Capital: ${total_pasivo_capital:,.2f}")
    print(f"  Diferencia: ${diferencia:,.2f}")
    
    # Usamos abs() (valor absoluto) para comparar, por si da -0.001
    if abs(diferencia) < 0.01:
        print("\n   ¡¡¡ FELICIDADES !!!")
        print("   ¡EL BALANCE CUADRÓ PERFECTAMENTE!")
    else:
        print("\n   ¡¡¡ ERROR !!!")
        print(f"   El balance no cuadró por ${diferencia:,.2f}. Revisa los datos iniciales.")
    print("=============================================")
    



# --- SCRIPT PRINCIPAL ---

print("*******************************************")
print(" INICIO DEL PRESUPUESTO MAESTRO INTERACTIVO")
print("*******************************************\n")

# --- I. PRESUPUESTO DE OPERACIÓN (Cédulas 1-11) ---
datos_ventas = cedula_1_presupuestar_ventas()
datos_entradas = cedula_2_flujo_entradas(datos_ventas["total_ventas_2016"])
datos_produccion = cedula_3_presupuesto_produccion(datos_ventas)
datos_requerimiento = cedula_4_requerimiento_materiales(datos_produccion) # ¡Recordar usar la versión actualizada!
datos_compras = cedula_5_compra_materiales(datos_requerimiento)
datos_salidas = cedula_6_flujo_salidas(datos_compras["total_compras_2016"])
datos_mod = cedula_7_mano_obra_directa(datos_produccion)
datos_gif = cedula_8_gastos_indirectos(datos_mod["total_horas_anual"])
datos_ga = cedula_9_gastos_operacion(datos_ventas)
datos_costo_unitario = cedula_10_costo_unitario(
    datos_compras, datos_mod, datos_gif, datos_requerimiento
)
datos_inventarios_finales = cedula_11_valuacion_inventarios_finales(
    datos_costo_unitario, datos_produccion, datos_compras
)

# --- II. PRESUPUESTO FINANCIERO ---
print("\n*******************************************")
print(" INICIO DEL PRESUPUESTO FINANCIERO")
print("*******************************************\n")

# 1. Estado de Costo de Producción y Ventas
datos_costo_ventas = estado_costo_produccion_ventas(
    datos_compras,
    datos_mod,
    datos_gif,
    datos_inventarios_finales
)

# 2. Estado de Resultados
datos_resultados = estado_de_resultados(
    datos_ventas,
    datos_costo_ventas,
    datos_ga
)

# 3. Estado de Flujo de Efectivo
datos_flujo_efectivo = estado_flujo_efectivo(
    datos_entradas,
    datos_salidas,
    datos_mod,
    datos_gif,
    datos_ga
)

# 4. Balance General (¡El Gran Final!)
# Esta función no devuelve nada, solo imprime
balance_general_final(
    datos_flujo_efectivo,
    datos_entradas,
    datos_inventarios_finales,
    datos_salidas,
    datos_resultados,
    datos_gif,
    datos_ga
)

print("\n*******************************************")
print(" FIN DEL PRESUPUESTO MAESTRO")
print("*******************************************\n")