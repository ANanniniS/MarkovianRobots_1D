# Simulation of Markovian Robots (MR) Swarm

Este repositorio contiene una implementación eficiente y totalmente vectorizada en Python para simular la dinámica estocástica de un enjambre de **Robots Markovianos (MR)** en una dimensión. El modelo está basado en las estrategias mínimas de navegación descritas en el paper *"Markovian robots: Minimal navigation strategies for active particles"*.

El sistema acopla la cinemática espacial de los agentes —gobernada por advección constante y fluctuaciones térmicas (difusión)— con un sistema de control de navegación (NCS) dictado por una cadena de Markov interna de dos estados booleanos.

## Características del Diseño

* **Dinámica Acoplada:** Simulación temporal mediante el método de integración numérica de Euler-Maruyama.
* **Modularidad para Motifs:** El código conmuta automáticamente entre el **Motif 1** y el **Motif 2** analizando la presencia del parámetro `gamma`.
* **Alto Rendimiento:** Implementación optimizada con NumPy mediante operaciones vectoriales para permitir la simulación de miles de agentes de manera eficiente y en tiempos cortos.

## Estructura del Proyecto

```text
├── .gitignore          # Archivos excluidos del control de versiones
├── README.md           # Presentación y documentación del proyecto
├── requirements.txt    # Dependencias del proyecto (NumPy y Matplotlib)
├── ejemplos.ipynb      # Cuaderno de Jupyter con simulaciones y gráficos de ejemplo
└── mr_swarm/           # Paquete principal del simulador
    ├── __init__.py     # Inicializador del módulo
    └── swarm_class.py  # Clase MRSwarm y lógica de evolución temporal