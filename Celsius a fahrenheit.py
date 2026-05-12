import numpy as np
import matplotlib.pyplot as plt  # <--- Nueva biblioteca para gráficas

print ("es para subier mi rama")
print("=" * 50)
print("RED NEURONAL: CELSIUS A FAHRENHEIT")
print("=" * 50)

# Datos de entrenamiento
celsius = np.array([-40, -10, 0, 8, 15, 22, 38, 50, 75, 100], dtype=float)
fahrenheit = np.array([-40, 14, 32, 46.4, 59, 71.6, 100.4, 122, 167, 212], dtype=float)

class RedNeuronalSimple:
    def __init__(self, tasa_aprendizaje=0.1):
        self.peso = np.random.randn()
        self.sesgo = np.random.randn()
        self.tasa_aprendizaje = tasa_aprendizaje
        self.historial_perdida = []
    
    def predecir(self, x):
        return self.peso * x + self.sesgo
    
    def calcular_perdida(self, y_pred, y_real):
        return np.mean((y_pred - y_real) ** 2)
    
    def entrenar(self, X, y, epocas=1000):
        n = len(X)
        for epoca in range(epocas):
            y_pred = self.predecir(X)
            perdida = self.calcular_perdida(y_pred, y)
            self.historial_perdida.append(perdida)
            
            d_peso = (2/n) * np.sum((y_pred - y) * X)
            d_sesgo = (2/n) * np.sum(y_pred - y)
            
            self.peso -= self.tasa_aprendizaje * d_peso
            self.sesgo -= self.tasa_aprendizaje * d_sesgo
            
            if (epoca + 1) % 1000 == 0:
                print(f"Época {epoca + 1}/{epocas} - Pérdida: {perdida:.4f}")

# Entrenamiento
modelo = RedNeuronalSimple(tasa_aprendizaje=0.0001)
modelo.entrenar(celsius, fahrenheit, epocas=10000)

# --- SECCIÓN DE GRÁFICAS ---
print("\n📊 Generando gráficas...")

# Crear una figura con dos subgráficas (1 fila, 2 columnas)
plt.figure(figsize=(12, 5))

# Gráfica 1: Historial de Pérdida
plt.subplot(1, 2, 1)
plt.plot(modelo.historial_perdida, color='red')
plt.title('Curva de Aprendizaje (Pérdida)')
plt.xlabel('Época')
plt.ylabel('Error Cuadrático Medio')
plt.grid(True)

# Gráfica 2: Comparación Predicción vs Real
plt.subplot(1, 2, 2)
plt.scatter(celsius, fahrenheit, color='blue', label='Datos Reales') # Puntos reales
x_rango = np.linspace(-50, 110, 100)
y_predicho = modelo.predecir(x_rango)
plt.plot(x_rango, y_predicho, color='orange', label='Predicción Red') # Línea aprendida
plt.title('Comparación: Real vs Aprendido')
plt.xlabel('Celsius')
plt.ylabel('Fahrenheit')
plt.legend()
plt.grid(True)

# Mostrar las ventanas de las gráficas
plt.tight_layout()
plt.show()

# --- PRUEBA INTERACTIVA (Después de cerrar la gráfica) ---
print("\n⚙️  Peso: ", modelo.peso)
print("⚙️  Sesgo: ", modelo.sesgo)
print("\n" + "=" * 50)
print("💡 PRUEBA TU PROPIA CONVERSIÓN")
print("=" * 50)

while True:
    try:
        entrada = input("\nIngresa temperatura en Celsius (o 'salir'): ")
        if entrada.strip().lower() in ['salir', 'exit', '']: break
        temp_c = float(entrada)
        print(f"🌡️  Predicción: {modelo.predecir(temp_c):.2f}°F")
    except ValueError:
        print("❌ Ingresa un número válido")