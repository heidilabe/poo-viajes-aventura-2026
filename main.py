from model.usuario import Usuario

u = Usuario("Heidi", "heidi@mail.com", "1234")
print(u.mostrar_datos())
print(u.autenticar("heidi@mail.com", "1234"))
print(u.autenticar("heidi@mail.com", "9999"))