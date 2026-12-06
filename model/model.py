from collections import deque
import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        # 1. Puliamo il grafo da eventuali esecuzioni precedenti
        self.G.clear()

        # 2. Carichiamo la mappa {id: Stazione} e le tratte filtrate per anno
        self._stazioni_map = DAO.get_all_stazioni()
        tratte = DAO.get_tratte_by_year(year)

        if self._stazioni_map is None or tratte is None:
            return

        # 3. Aggiungendo gli archi direttamente, NetworkX crea in automatico
        #    solo i nodi che partecipano ad almeno una tratta
        for id_s1, id_s2 in tratte:
            if id_s1 in self._stazioni_map and id_s2 in self._stazioni_map:
                s1 = self._stazioni_map[id_s1]
                s2 = self._stazioni_map[id_s2]
                self.G.add_edge(s1, s2)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
        # Tecnica 1: Metodo pronto di NetworkX (albero di visita in ampiezza)
        raggiungibili_nx = self._get_reachable_bfs_tree(start)

        # Tecnica 2: Algoritmo iterativo manuale con coda (deque)
        raggiungibili_iter = self._get_reachable_iterative(start)

        # Verifichiamo in console che entrambe le tecniche trovino lo stesso numero di stazioni
        print(f"Confronto tecniche -> NetworkX: {len(raggiungibili_nx)} | Iterativo: {len(raggiungibili_iter)}")

        return raggiungibili_nx

    def _get_reachable_bfs_tree(self, start):
        """ Tecnica 1: Usa nx.bfs_tree() per trovare tutti i nodi raggiungibili da start """
        # bfs_tree restituisce un grafo orientato (albero) con tutti i nodi visitati a partire da start
        albero_visita = nx.bfs_tree(self.G, start)
        nodi = list(albero_visita.nodes())
        # Rimuoviamo la stazione di partenza come richiesto dalla consegna
        nodi.remove(start)
        return nodi

    def _get_reachable_iterative(self, start):
        """ Tecnica 2: Algoritmo iterativo di visita con lista visitati e coda da_visitare """
        visitati = []
        da_visitare = deque([start])

        while da_visitare:
            # Estraiamo il primo nodo in coda
            nodo_corrente = da_visitare.popleft()

            # Esploriamo tutti i suoi vicini diretti nel grafo
            for vicino in self.G.neighbors(nodo_corrente):
                if vicino != start and vicino not in visitati and vicino not in da_visitare:
                    visitati.append(vicino)
                    da_visitare.append(vicino)

        return visitati
