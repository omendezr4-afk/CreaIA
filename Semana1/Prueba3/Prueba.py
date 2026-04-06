edad = input ("Es mayor de edad?" + "\n1.Si" + "\n2.No ")
membresia = input ("Tiene membresia?" + "\n1.Si" + "\n2.No ")

mayorEdad = edad == 1
siMembresia = membresia = 1

print ("Tiene permitido entra", mayorEdad and siMembresia)