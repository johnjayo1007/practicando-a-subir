def ejer1():
    print ("En que Facultad Estudias")
    print ("1. Medicina")
    print ("2. Ingenieria")
    print ("3. Negocios")
    print ("4. Educacion")

    Facultad = int(input("Selecione su Facultad de estudios [1-4]: "))
    Creditos = int(input("Cuantos Creditos llevas: "))
    Nota = int(input("Ingrese el Promedio de Nota: "))

    if Nota < 1 or Nota > 20 :
        print("Nota no valida")
        return

    print ("Colegio de procedencia[1-2]")
    print("1. Colegio Nacional")
    print("2. Colegio Privado")
    Colegio = int(input("Selecione una opcion de pago: "))

    print("Como deseas pagar todo")
    print("1. Completo")
    print("2. Cuotas")
    pago = int(input("Seleccione una opcion de pago: "))

    pagcicfi = 0 
    pagcic = 0
    monpacre = 0
    monpano = 0
    pagcom = 0  
    pagcuo = 0  
    cuo = 0
    monpaco = 0
    
    if Facultad == 1: 
        print("Que carrera Estudias")
        print("1. MedicinaHu")
        print("2. Enfermeria")
        print("3. Psicologia")
        print("4. Nutricion")
        Carmed = int(input("Seleccione su carrera de estudios [1-4]: "))

        if Carmed == 1: 
            pagcic = 22500
        elif Carmed == 2: 
            pagcic = 15300
        elif Carmed == 3: 
            pagcic = 12000
        elif Carmed == 4: 
            pagcic = 10000
        else:
            print("Opcion Invalida")

    elif Facultad == 2: 
        print("Que Carrera Estudias")
        print("1. Electronica")
        print("2. Sistemas")
        print("3. Industrial")
        print("4. Mecatronica")
        CarIng = int(input("Seleccione su Carerra de estudios [1-4]: "))

        if CarIng == 1:
            pagcic = 17000
        elif CarIng == 2:
            pagcic = 17500
        elif CarIng == 3:
            pagcic = 17500
        elif CarIng == 4:
            pagcic = 20300
        else:
            print("Opcion Invalida")

    elif Facultad == 3:
        print ("Que carrera estudias")
        print("1. Administracion")
        print("2. Contabilidad")
        print("3. Marketing")
        CarNeg = int (input("Seleccione su Carrera de estudios [1-3]: "))

        if CarNeg == 1:
            pagcic = 13500
        elif CarNeg == 2:
            pagcic = 14000
        elif CarNeg == 3:
            pagcic = 16700
        else:
            print("Opcion Invalida")

    elif Facultad == 4:
        print("Que Carrera estudias")
        print("1. Inicial")
        print("2. Primaria")
        print("3. Secundaria")
        CarEdu = int(input("Seleccione su Carrera de estudios [1-3]: "))

        if CarEdu == 1:
            pagcic = 10000
        elif CarEdu == 2:
            pagcic = 12000
        elif CarEdu == 3:
            pagcic = 12000
        else:
            print("Opcion Invalida")

    else : 
        print("Opcion no valida")

    if Creditos >= 1 and Creditos <= 12:
        pagcicfi = pagcic * 0.75
        monpacre = pagcicfi / Creditos

    elif Creditos > 12 and Creditos <= 22:
        pagcicfi = pagcic * 1.15
        monpacre = pagcicfi / Creditos

    else:
        print("Datos Invalidos")

    if Nota >= 16 :
        pagcicfi = pagcicfi - (pagcic * 0.10)
        monpano = pagcic * 0.10

    if Colegio == 1:
        pagcicfi = pagcicfi - (pagcic * 0.15)
        monpaco = pagcic * 0.15

    elif Colegio == 2:
        monpaco = 0

    if pago == 1:
        pagcicfi = pagcicfi - (pagcic * 0.05)
        pagcom = pagcicfi * 0.05

    if pago == 2:
        pagcicfi = pagcicfi + (pagcic * 0.05)
        pagcuo = pagcicfi * 0.05
        cuo = pagcicfi/5

    print("Su pago del ciclo es de: ", pagcicfi)
    print("El monto a pagar de tu carrera es: ", pagcic)
    print("El total de creditos que llevaras es de: ", Creditos)
    print("El monto a Pagar por creditos es de: ", monpacre)
    print("El descuento que obtendras por tus notas es de: ", monpano)
    print("El descuento que obtendras por procedencia de Colegio (N/P) es de: ",monpaco )
    print("El Descuento por Pago completo es de: ", pagcom)
    print("El Incremento por Pago en cuotas es de: ", pagcuo)
    print("El pago por mes (5cuotas) es de: ", cuo)
    print("El monto total a pagar es de: ", pagcicfi)


ejer1()
