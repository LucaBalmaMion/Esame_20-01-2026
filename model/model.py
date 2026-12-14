import networkx as nx
from database.dao import DAO
from operator import itemgetter

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = None
        self._dict_artists = None
        self.load_all_artists()
        self.best_sequenza = None
        self.max_peso = 0

    def load_all_artists(self):
        if self._artists_list is None:
            self._artists_list = DAO.get_all_artists_album()
        if self._dict_artists is None:
            self._dict_artists = {}
            for el in self._artists_list:
                self._dict_artists[el.id] = el


    def load_artists_with_min_albums(self, min_albums):
        result = []
        for el in self._artists_list:
            if el.num_album >= min_albums:
                result.append(el)
        return result

    def get_artist_genres(self):
        lista_artisti_generi = DAO.get_artist_genres()
        diz_artisti_generi = {}
        for el in lista_artisti_generi:
            if el['artist_id'] not in diz_artisti_generi:
                diz_artisti_generi[el['artist_id']] = set()
            diz_artisti_generi[el['artist_id']].add(el['genre_id'])
        return diz_artisti_generi

    def build_graph(self, min_albums):
        self._graph.clear()
        artisti_minimi = self.load_artists_with_min_albums(min_albums=min_albums)
        for artista in artisti_minimi:
            self._graph.add_node(artista)
        diz_artisti_generi = self.get_artist_genres()
        for artista1 in artisti_minimi:
            for artista2 in artisti_minimi:
                if artista1 != artista2:
                    generi1 = diz_artisti_generi[artista1.id]
                    generi2 = diz_artisti_generi[artista2.id]
                    comuni = generi1.intersection(generi2)
                    if len(comuni) > 0:
                        self._graph.add_edge(self._dict_artists[artista1.id], self._dict_artists[artista2.id], weight=len(comuni))

    def get_num_nodes_edges(self):
        return self._graph.number_of_nodes(), self._graph.number_of_edges()

    def get_connected_artists(self, nodo):
        node = self._dict_artists[int(nodo)]
        result = []
        for el in self._graph.neighbors(node):
            result.append([el.id,el.name,self._graph[node][el]['weight'] ])
        result.sort(key=itemgetter(0))
        return result

    def artisti_d_min(self, d_min):
        millisecondi = d_min * 60 * 1000
        dizionario_artisti_durata = DAO.get_artist_songs()
        result = set()
        for el in dizionario_artisti_durata:
            if el['durata_massima'] >= millisecondi:
                result.add(el['artist_id'])
        return result


    def trova_cammino_massimo(self, lunghezza, d_min,  artista):
        self.best_sequenza = None
        self.max_peso = 0
        insieme_artisti_d_min = self.artisti_d_min(d_min)
        self.ricorsione(self._dict_artists[artista], lunghezza, insieme_artisti_d_min, [self._dict_artists[artista]], 0)
        return self.best_sequenza, self.max_peso




    def ricorsione(self, nodo, lunghezza, insieme_artisti_d_min, sequenza, peso_totale):
        if len(sequenza) >= lunghezza:
            if self.best_sequenza is None or peso_totale > self.max_peso:
                self.best_sequenza = list(sequenza)
                self.max_peso = peso_totale
            return

        for artista in self._graph.neighbors(nodo):
            if artista not in sequenza and artista.id in  insieme_artisti_d_min:
                sequenza.append(artista)
                self.ricorsione( artista, lunghezza, insieme_artisti_d_min, sequenza, int(peso_totale) + int(self._graph[nodo][artista]['weight']))
                sequenza.pop()





