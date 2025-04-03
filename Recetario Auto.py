logo = r"""
 .--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--. 
/ .. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \
\ \/\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ \/ /
 \/ /`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'\/ / 
 / /\   ____  ____   ___  ____  ____   __   ____   __    __          / /\ 
/ /\ \ (  _ \(  __) / __)(  __)(_  _) / _\ (  _ \ (  )  /  \        / /\ \
\ \/ /  )   / ) _) ( (__  ) _)   )(  /    \ )   /  )(  (  O )       \ \/ /
 \/ /  (__\_)(____) \___)(____) (__) \_/\_/(__\_) (__)  \__/         \/ / 
 / /\    __   _  _  ____   __   _  _   __   ____   __    ___   __    / /\ 
/ /\ \  / _\ / )( \(_  _) /  \ ( \/ ) / _\ (_  _) (  )  / __) /  \  / /\ \
\ \/ / /    \) \/ (  )(  (  O )/ \/ \/    \  )(    )(  ( (__ (  O ) \ \/ /
 \/ /  \_/\_/\____/ (__)  \__/ \_)(_/\_/\_/ (__)  (__)  \___) \__/   \/ / 
 / /\.--..--..--..--..--..--..--..--..--..--..--..--..--..--..--..--./ /\ 
/ /\ \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \.. \/\ \
\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `'\ `' /
 `--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'`--'
 """
todas_recetas = ["Pizza","Empanada","Focaccia","Pan de Molde"]
recetas = {
    "Pizza(000)": {"Harina gr": 500, "Agua tibia ml": 325, "Sal gr": 12, "Azucar gr": 10, "Levadura gr": 10,
               "Aceita oliva cda": 2},
    "Empanada(000)": {"Harina gr": 500, "Agua tibia ml": 150, "Manteca gr": 100, "Huevo u": 1, "Sal cdta": 1},
    "Focaccia(0000)": {"Harina gr": 500, "Agua tibia ml": 325, "Sal gr": 12, "Azucar cdta": 1, "Levadura gr": 10,
                 "Aceita oliva cda": 3},
    "Pan de Molde(000)": {"Harina gr": 500, "Leche tibia ml": 325, "Sal gr": 12, "Azucar cdta": 1, "Levadura gr": 10,
                 "Manteca cda": 1}
}




print(logo)
print("Bienvenid@s al Recetario Automatico!\n")
eleccion = input("Quieres leer una receta o calcular receta? Escribe 'leer'/'calcular' ").lower()

if eleccion == "leer":
    print(todas_recetas)
    receta = input("Que receta deseas leer?").lower()




