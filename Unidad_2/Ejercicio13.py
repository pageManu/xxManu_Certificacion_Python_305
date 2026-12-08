def crear_perfil(nombre,**datos):
    return{"nombre":nombre, **datos}
perfil=crear_perfil("xxVane",ciudad="Carmona",nivel="kinder")
print(perfil["nombre"],perfil["ciudad"], perfil["nivel"])