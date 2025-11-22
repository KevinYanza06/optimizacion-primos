import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Tiempos reales
tiempo_original = 23.6830
tiempo_optimizado = 0.1110

# Carpeta actual del proyecto
ruta = os.path.dirname(os.path.abspath(__file__))

labels = ['Original', 'Optimizado']
tiempos = [tiempo_original, tiempo_optimizado]

plt.figure()
plt.bar(labels, tiempos)
plt.ylabel('Segundos')
plt.title('Comparación de tiempos: Código original vs Optimizado')

# Guardar con ruta ABSOLUTA (esto siempre funciona)
ruta_imagen = os.path.join(ruta, "comparativa_tiempos.png")
plt.savefig(ruta_imagen, dpi=300, bbox_inches='tight')

print("Imagen generada aquí:")
print(ruta_imagen)
