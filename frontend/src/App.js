import RechercheReservation from "./components/reservation/RechercheReservation";
import CreerReservation from "./components/reservation/CreerReservation";
import SupprimerReservation from "./components/reservation/SupprimerReservation";
import CreerReservationUtilisateur from "./components/reservation/CreerReservationUtilisateur";
import RechercheReservationUtilisateur from "./components/reservation/RechercheReservationUtilisateur";
import Admin from "./components/admin/admin";
import Menu from "./components/menu/menu";
import Chambre from "./components/chambre/Chambre";
import Login from "./components/login/Login";
import RechercheUsager from "./components/usager/RechercheUsager";
import withAuthentication from "./components/login/withAuthentication";
import MenuUtilisateur from "./components/menuUtilisateur/MenuUtilisateur";
import InterfaceUtilisateur from "./components/interfaceUtilisateur/InterfaceUtilisateur";
import InformationsPersonnelles from "./components/usager/InformationsPersonnelles";

import {
    BrowserRouter,
    Routes,
    Route,
    Navigate
} from "react-router-dom";


// Protège toutes les pages regroupées sous les menus.
const MenuAdminAuthentifie = withAuthentication(Menu, true);
const MenuUtilisateurAuthentifie = withAuthentication(MenuUtilisateur, false);

function App() {
    return (
        <BrowserRouter>

            <Routes>
                {/* L’ouverture du site mène à la connexion. */}
                <Route
                    path="/"
                    element={<Navigate to="/login" replace />}
                />

                {/* Connexion sans le menu de gestion. */}
                <Route path="/login" element={<Login />} />

                {/* Admin */}
                <Route element={<MenuAdminAuthentifie />}>
                    <Route path="/gestion" element={<Admin />} />

                    <Route
                        path="/admin"
                        element={<Navigate to="/gestion" replace />}
                    />

                    <Route
                        path="/rechercherReservation"
                        element={<RechercheReservation />}
                    />

                    <Route
                        path="/creerReservation"
                        element={<CreerReservation />}
                    />

                    <Route
                        path="/supprimerReservation"
                        element={<SupprimerReservation />}
                    />

                    <Route path="/chambre" element={<Chambre />} />

                    <Route
                        path="/rechercherUsager"
                        element={<RechercheUsager />}
                    />
                </Route>

                {/* Utilisateur */}
                <Route element={<MenuUtilisateurAuthentifie />}>

                    <Route
                        path="/interfaceUtilisateur"
                        element={<InterfaceUtilisateur />}
                    />

                    <Route
                        path="/creerReservationUtilisateur"
                        element={<CreerReservationUtilisateur />}
                    />

                    <Route
                        path="/rechercherReservationUtilisateur"
                        element={<RechercheReservationUtilisateur />}
                    />

                    <Route
                        path="/informationsPersonnelles"
                        element={<InformationsPersonnelles />}
                    />

                </Route>

                {/* Adresse inconnue : retour à l’accueil. */}
                <Route
                    path="*"
                    element={<Navigate to="/" replace />}
                />
            </Routes>
        </BrowserRouter>
    );
}

export default App;