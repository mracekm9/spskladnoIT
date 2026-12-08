vek = int(input("tvuj vek"))
obcan = input("jsi obcan cr? (ano - ne): ")

if vek > 18 and obcan == "ano":
    print("Muzes jit volit.")
else:
    print("Nemas pravo jit volit.")
