try:
    acl_num = int(input("Ingrese el numero de ACL IPv4: "))
    if (1 <= acl_num <= 99) or (1300 <= acl_num <= 1999):
        print(f"La ACL {acl_num} es una ACL Estandar.")
    elif (100 <= acl_num <= 199) or (2000 <= acl_num <= 2699):
        print(f"La ACL {acl_num} es una ACL Extendida.")
    else:
        print("El numero no corresponde a una lista de acceso (ACL).")
except ValueError:
    print("Error: Por favor, ingrese un numero entero valido.")