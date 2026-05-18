import numpy as np
from typing import Callable, Optional, Union

class MRSwarm:
    """
    Simulación de un enjambre de Robots Markovianos (MR) en una dimensión.
    Soporta configuraciones para el Motif 1 y Motif 2 según el NCS descrito en el paper.
    """
    def __init__(
        self,
        alpha: Callable[[np.ndarray],np.ndarray],
        beta: Callable[[np.ndarray],np.ndarray],
        gamma: Optional[Callable[[np.ndarray],np.ndarray]] = None,
        v0: float = 1.0,
        D0: float = 1.0,
        dt: float = 0.01,
        n: int = 1000,
        x: Optional[np.ndarray] = None,
        directions: Optional[np.ndarray] = None,
        internal_state: Optional[np.ndarray] = None
    ):
        self.n = n
        self.alpha = alpha
        self.beta = beta
        self.gamma = gamma
        self.v0 = v0
        self.D0 = D0
        self.dt = dt
        
        
        self.x = np.zeros(n) if x is None else np.copy(x)
        self.directions = np.random.choice([-1,1],n) if directions is None else np.copy(directions)
        self.internal_state = np.random.choice([True,False],n) if internal_state is None else np.copy(internal_state)

    def evolve(self,total_time: float) -> np.ndarray:
        """
        Evoluciona el enjambre durante el tiempo especificado utilizando el método Euler-Maruyama.
        Devuelve una matriz con el histórico de posiciones de todos los agentes.
        """
        N = round(total_time/self.dt)
        xs = np.zeros((self.n,N))
        xs[:,0] = self.x

        c = np.sqrt(2*self.D0*self.dt)
        v0dt = self.v0*self.dt
        for i in range(1,N):
            #avance de posicion
            self.x += self.directions*v0dt + c*np.random.normal(0,1,self.n)
            rand_step = np.random.random(self.n)
            #transiciones 0 -> 1
            changing_mk1 = (~self.internal_state) & (rand_step < self.alpha(self.x)*self.dt)
            #transiciones 1 -> 0
            changing_mk2 = self.internal_state & (rand_step < self.beta(self.x)*self.dt)
            #se actualizan los estados internos
            self.internal_state[changing_mk1] = True
            self.internal_state[changing_mk2] = False
            #se actualiza la direccion
            if self.gamma is None: #motif 1
                self.directions[changing_mk2] *= -1
            else: #motif 2
                invert_direction =  np.random.random(self.n) < self.gamma(self.x)
                self.directions[changing_mk2 & invert_direction] *= -1
            xs[:,i] = self.x

        return xs