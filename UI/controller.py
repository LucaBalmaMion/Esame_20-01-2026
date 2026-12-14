import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_create_graph(self, e):
        try:
            min_albums = int(self._view.txtNumAlbumMin.value)
            if min_albums < 0:
                self._view.show_alert('il numero di album deve essere maggiore di 0')
                return
            else:
                self._model.build_graph(min_albums)
                self._view.txt_result.controls.clear()
                n, a = self._model.get_num_nodes_edges()
                self._view.txt_result.controls.append(ft.Text(f"Grafo creato: {n} nodi (artisti), {a} archi"))
                self.popola_dropdown()
                self._view.update_page()

        except ValueError:
            self._view.show_alert('il numero di album deve essere un intero')
            return


    def popola_dropdown(self):
        dd = self._view.ddArtist
        dd.options.clear()
        for el in self._model._graph.nodes():
            dd.options.append(ft.DropdownOption(key = el.id, text = el.name))
        dd.disabled = False
        self._view.btnArtistsConnected.disabled = False
        self._view.txtMaxArtists.disabled = False
        self._view.txtMinDuration.disabled = False
        self._view.btnSearchArtists.disabled = False


    def handle_connected_artists(self, e):
        nodo = self._view.ddArtist.value
        lista_connessi = self._model.get_connected_artists(nodo)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Artisti direttamente collegati all'artista {nodo}, {self._model._dict_artists[int(nodo)].name} "))
        for el in lista_connessi:
            self._view.txt_result.controls.append(ft.Text(f"{el[0]}, {el[1]} - numero di generi in comune {el[2]}"))
        self._view.update_page()

    def handle_search_artists(self, e):
        try:
            lunghezza = int(self._view.txtMaxArtists.value)
            d_min = float(self._view.txtMinDuration.value)
            artista = int(self._view.ddArtist.value)
            if d_min <= 0:
                self._view.show_alert('la durata deve essere maggiore di 0')
                return
            if lunghezza < 1 or lunghezza > len(self._view.ddArtist.options):
                self._view.show_alert(f'valore del parametro Numero artisti non valido, deve essere compreso fra {1} e {len(self._view.ddArtist.options)}')
                return
            sequenza_migliore, peso = self._model.trova_cammino_massimo(lunghezza, d_min, artista)
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text(f"Cammino di peso massimo dell'artista {artista}, {self._model._dict_artists[artista].name} "))
            self._view.txt_result.controls.append(ft.Text(f"Lunghezza {lunghezza}"))
            for el in sequenza_migliore:
                self._view.txt_result.controls.append(ft.Text(f"{el.id}, {el.name}"))
            self._view.txt_result.controls.append(ft.Text(f"peso massimo {peso}"))
            self._view.update_page()
        except ValueError:
            self._view.show_alert('inserire valori numerici')
        except TypeError:
            self._view.show_alert('Inserire valori in tutti i campi')




