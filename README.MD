# Simulation of Markovian Robots (MR) Swarm

Este repositorio contiene una implementación eficiente y totalmente vectorizada en Python para simular la dinámica estocástica de un enjambre de **Robots Markovianos (MR)** en una dimensión. El modelo está basado en las estrategias mínimas de navegación descritas en el paper *"Markovian robots: Minimal navigation strategies for active particles"*.

El sistema acopla la cinemática espacial de los agentes —gobernada por advección constante y fluctuaciones térmicas (difusión)— con un sistema de control de navegación (NCS) dictado por una cadena de Markov interna de dos estados booleanos.

## Características del Diseño

* **Dinámica Acoplada:** Simulación temporal mediante el método de integración numérica de Euler-Maruyama.
* **Modularidad para Motifs:** El código conmuta automáticamente entre el **Motif 1** y el **Motif 2** analizando la presencia del parámetro `gamma`.
* **Alto Rendimiento:** Implementación optimizada con NumPy mediante operaciones vectoriales para permitir la simulación de miles de agentes simultáneos en tiempos cortos.

## Parámetros del Constructor (`MRSwarm`)

La clase principal acepta las siguientes variables para configurar el enjambre:

* `alpha`: Función dependiente de la posición para la tasa de transición del Estado 1 al Estado 2.
* `beta`: Función dependiente de la posición para la tasa de transición del Estado 2 al Estado 1.
* `gamma` *(Opcional)*: Función para la tasa de reorientación en el espacio. Si se omite (`None`), el sistema decanta automáticamente en un **Motif tipo 1**.
* `v0`: Velocidad de propulsión constante de los robots.
* `D0`: Coeficiente de difusión térmica del entorno.
* `dt`: Paso temporal de la integración.
* `n`: Número total de agentes individuales en el enjambre.

## Estructura del Proyecto

```text
├── .gitignore          # Archivos excluidos del control de versiones
├── README.md           # Presentación y documentación del proyecto
├── requirements.txt    # Dependencias del proyecto (NumPy)
└── mr_swarm/           # Paquete principal del simulador
    ├── __init__.py     # Inicializador del módulo
    └── simulation.py   # Clase MRSwarm y lógica de evolución