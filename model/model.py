import copy

import networkx as nx
from database.DAO import DAO

class Model:
    def __init__(self):
        self._lista_nodi = []
        self._lista_archi = []
        self._dizionario_nodi = {}

        self.G = nx.Graph()

    def _popola_nodi(self, n_airports):
        self._lista_nodi.clear()
        self._dizionario_nodi.clear()
        self._lista_nodi = DAO.get_nodi(n_airports)
        for nodo in self._lista_nodi:
            self._dizionario_nodi[nodo.ID] = nodo

    def crea_grafo(self, n_airports):
        self.G.clear()

        self._popola_nodi(n_airports)
        self.G.add_nodes_from(self._lista_nodi)

        self._lista_archi.clear()
        self._lista_archi = DAO.get_archi()
        for arco in self._lista_archi:
            try:    # Va fatto questo perché altrimenti se ho un id di una compagnia che non è nei nodi mi da KeyError (e non devo creare l'arco con lei perché non è un nodo)
                self.G.add_edge(self._dizionario_nodi[arco.a_id1], self._dizionario_nodi[arco.a_id2], weight=arco.weight)
            except KeyError:
                pass


    def get_compagnie_concorrenti(self, id_comp):
        compagnia = self._dizionario_nodi[id_comp]
        return list(self.G.neighbors(compagnia))


    def calcola_percorso_massimo(self, nodo_sorgente, lunghezza):
        parziale = [nodo_sorgente]

        self._percorso_massimo = []
        self._peso_massimo = -1


        self.ricorsione(lunghezza, parziale, nodo_sorgente)
        return self._percorso_massimo, self._peso_massimo


    def ricorsione(self, lunghezza, parziale, nodo_sorgente):
        if len(parziale) == lunghezza:
            peso = self.calcola_peso_percorso(parziale)
            if peso > self._peso_massimo:
                self._peso_massimo = peso
                self._percorso_massimo = copy.deepcopy(parziale)
            return

        for vicino in self.G.neighbors(parziale[-1]):
            if vicino not in parziale:
                parziale.append(vicino)
                self.ricorsione(lunghezza, parziale, nodo_sorgente)
                parziale.pop()



    def calcola_peso_percorso(self, percorso):
        peso_totale = 0
        for i in range(len(percorso) - 1):
            u = percorso[i]
            v = percorso[i + 1]
            peso_totale += self.G[u][v]['weight']
        return peso_totale


