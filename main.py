from entities.Gato import Gato
from entities.Lobo import Lobo

gato = Gato("Junin", 3)
lobo = Lobo("Jão", 5)

print(f"Gato: {gato.emitir_som()}, Mover: {gato.mover()}, Pode rugir: {gato.pode_rugir()}")
print(f"Lobo: {lobo.emitir_som()}, Mover: {lobo.mover()}, Vive em matilha: {lobo.vive_em_grupo()}")