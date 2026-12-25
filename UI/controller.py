import flet as ft


class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handle_creaGrafo(self, e):
        n_airports = self._view.txtNumAeroporti.value
        try:
            n_airports = int(n_airports)

            if n_airports <= 0:
                self._view.create_alert("Inserire un numero maggiore di zero")
                return

            self._model.crea_grafo(n_airports)

            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text(f"Grafo creato: {len(self._model.G.nodes)} nodi, {len(self._model.G.edges)} archi"))

            self._view.ddCompagnia.disabled = False
            self._view.btnCompagnieConcorrenti.disabled = False
            self._view.txtNumCompagnie.disabled = False
            self._view.btnCercaSequenza.disabled = False

            self._view.ddCompagnia.options.clear()
            for compagnia in self._model.G.nodes:
                self._view.ddCompagnia.options.append(ft.dropdown.Option(key=compagnia.ID, text=compagnia))

            self._view.update_page()

        except ValueError:
            self._view.create_alert("Inserire un numero")

    def handle_compagnieConcorrenti(self, e):
        if self._view.ddCompagnia.value is None:
            self._view.create_alert("Prima selezionare una compagnia")
            return

        id_comp = int(self._view.ddCompagnia.value)
        comp_concorrenti = self._model.get_compagnie_concorrenti(id_comp)
        componenti_ordinate = sorted(comp_concorrenti, key=lambda c: self._model.G[self._model._dizionario_nodi[id_comp]][c]['weight'], reverse=True)

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Compagnie concorrenti di {self._model._dizionario_nodi[id_comp]}"))
        for compagnia in componenti_ordinate:
            self._view.txt_result.controls.append(ft.Text(f"{compagnia}: {self._model.G[self._model._dizionario_nodi[id_comp]][compagnia]['weight']} rotte in comune"))

        self._view.update_page()


    def handle_cercaSequenza(self, e):
        if self._view.ddCompagnia.value is None:
            self._view.create_alert("Prima selezionare una compagnia")
            return

        id_comp = int(self._view.ddCompagnia.value)
        nodo_sorgente = self._model._dizionario_nodi[id_comp]

        try:
            k = int(self._view.txtNumCompagnie.value)

            if k < 2 or k > 6 or k > len(self._model.G.nodes):
                self._view.create_alert(f"Il numero inserito deve essere in [2, 6] e non può superare {len(self._model.G.nodes)}")
                return

            percorso_massimo, peso_massimo = self._model.calcola_percorso_massimo(nodo_sorgente, k)
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Sequenza ottima di compagnie:"))
            for i in range(len(percorso_massimo) - 1):
                self._view.txt_result.controls.append(ft.Text(f"{percorso_massimo[i]} -> {percorso_massimo[i+1]}: {self._model.G[percorso_massimo[i]][percorso_massimo[i+1]]['weight']} rotte operate in comune"))

            self._view.txt_result.controls.append(ft.Text(f"Punteggio complessivo: {peso_massimo}"))

            self._view.update_page()

        except ValueError:
            self._view.create_alert("Inserire un numero")

