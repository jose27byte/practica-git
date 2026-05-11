import numpy as np
print ("hola esta es mi primera actualizacion") 
print ("hola esta es mi segunda actualizacion") 

print("=" * 50)
print("RED NEURONAL: CELSIUS A FAHRENHEIT")
print("=" * 50)

# Datos de entrenamiento
celsius = np.array([-40, -10, 0, 8, 15, 22, 38, 50, 75, 100], dtype=float)
fahrenheit = np.array([-40, 14, 32, 46.4, 59, 71.6, 100.4, 122, 167, 212], dtype=float)

print("\n📊 Datos de entrenamiento:")
print("-" * 50)
for c, f in zip(celsius, fahrenheit):
    print(f"{c:6.1f}°C = {f:6.1f}°F")

# Clase Red Neuronal Simple
class RedNeuronalSimple:
    def __init__(self, tasa_aprendizaje=0.1):
        # Inicializar peso y sesgo con valores aleatorios
        self.peso = np.random.randn()
        self.sesgo = np.random.randn()
        self.tasa_aprendizaje = tasa_aprendizaje
        self.historial_perdida = []
    
    def predecir(self, x):
        # f(x) = peso * x + sesgo
        return self.peso * x + self.sesgo
    
    def calcular_perdida(self, y_pred, y_real):
        # Error cuadrático medio
        return np.mean((y_pred - y_real) ** 2)
    
    def entrenar(self, X, y, epocas=1000):
        n = len(X)
        
        for epoca in range(epocas):
            # Forward pass: hacer predicción
            y_pred = self.predecir(X)
            
            # Calcular pérdida
            perdida = self.calcular_perdida(y_pred, y)
            self.historial_perdida.append(perdida)
            
            # Backward pass: calcular gradientes
            # d_perdida/d_peso = 2/n * sum((y_pred - y_real) * x)
            d_peso = (2/n) * np.sum((y_pred - y) * X)
            # d_perdida/d_sesgo = 2/n * sum(y_pred - y_real)
            d_sesgo = (2/n) * np.sum(y_pred - y)
            
            # Actualizar parámetros (descenso del gradiente)
            self.peso -= self.tasa_aprendizaje * d_peso
            self.sesgo -= self.tasa_aprendizaje * d_sesgo
            
            # Mostrar progreso cada 1000 épocas
            if (epoca + 1) % 1000 == 0:
                print(f"Época {epoca + 1}/{epocas} - Pérdida: {perdida:.4f}")

# Crear y entrenar la red
print("\n🧠 Entrenando la red neuronal...")
print("-" * 50)

modelo = RedNeuronalSimple(tasa_aprendizaje=0.0001)
modelo.entrenar(celsius, fahrenheit, epocas=10000)

print("\n✅ Entrenamiento completado!")
print(f"📉 Pérdida final: {modelo.historial_perdida[-1]:.4f}")

# Hacer predicciones
print("\n🔮 Probando predicciones:")
print("-" * 50)

valores_prueba = [0, 10, 25, 37, 100]
for temp_celsius in valores_prueba:
    temp_fahrenheit = modelo.predecir(temp_celsius)
    real = temp_celsius * 1.8 + 32
    error = abs(temp_fahrenheit - real)
    print(f"{temp_celsius:5.0f}°C → {temp_fahrenheit:7.2f}°F (Real: {real:7.2f}°F, Error: {error:.2f})")

# Mostrar los pesos aprendidos
print("\n⚙️  Parámetros aprendidos por la red:")
print("-" * 50)
print(f"Peso (debe estar cerca de 1.8): {modelo.peso:.4f}")
print(f"Sesgo (debe estar cerca de 32): {modelo.sesgo:.4f}")
print("\n📐 Fórmula real:      F = C × 1.8 + 32")
print(f"📐 Fórmula aprendida: F = C × {modelo.peso:.4f} + {modelo.sesgo:.4f}")

# Prueba interactiva
print("\n" + "=" * 50)
print("💡 PRUEBA TU PROPIA CONVERSIÓN")
print("=" * 50)

while True:
    try:
        entrada = input("\nIngresa temperatura en Celsius (o 'salir' para terminar): ")
        if entrada.strip().lower() in ['salir', 'exit', 'quit', '']:
            break
        temp_c = float(entrada)
        temp_f = modelo.predecir(temp_c)
        real = temp_c * 1.8 + 32
        print(f"\n🌡️  Predicción de la red: {temp_c}°C = {temp_f:.2f}°F")
        print(f"    Valor real:          {temp_c}°C = {real:.2f}°F")
        print(f"    Error:               {abs(temp_f - real):.2f}°F")
    except ValueError:
        print("❌ Por favor ingresa un número válido")
    except KeyboardInterrupt:
        break

print("\n¡Gracias por usar la red neuronal! 🚀\n")