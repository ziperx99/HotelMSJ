/* import RechercheReservation from "./components/reservation/RechercheReservation";
import CreerReservation from "./components/reservation/CreerReservation";
import SupprimerReservation from "./components/reservation/SupprimerReservation";
import Admin from "./components/admin/admin";
import Menu from "./components/menu/menu";
import Chambre from "./components/chambre/Chambre";
import Login from "./components/login/Login";
import RechercheUsager from "./components/usager/RechercheUsager";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import logo from "./hotel_logo2.png";

function App() {
  return (    
     <BrowserRouter>        
        <ApplicationLogo/>
        <br/>
          <Routes>
            <Route path="/" element={<Menu />} >
              <Route path="/login" index element={<Login />} />
              <Route path="/rechercherReservation" element={<RechercheReservation />} />
              <Route path="/creerReservation" element={<CreerReservation />} />
              <Route path="/supprimerReservation" element={<SupprimerReservation />} />
              <Route path="/chambre" element={<Chambre />} />
              <Route path="/admin" element={<Admin />} />
              <Route path="/rechercherUsager" element={<RechercheUsager />} />
            </Route>
          </Routes>
      </BrowserRouter>
  );
}

function ApplicationLogo() {
  return <img src={logo} alt="Logo de l'hotel" className="centre" />
}

export default App; */

import RechercheReservation from "./components/reservation/RechercheReservation";
import CreerReservation from "./components/reservation/CreerReservation";
import SupprimerReservation from "./components/reservation/SupprimerReservation";
import Admin from "./components/admin/admin";
import Menu from "./components/menu/menu";
import Chambre from "./components/chambre/Chambre";
import Login from "./components/login/Login";
import RechercheUsager from "./components/usager/RechercheUsager";
import withAuthentication from "./components/login/withAuthentication";

import {
    BrowserRouter,
    Routes,
    Route,
    Navigate
} from "react-router-dom";


// Protège toutes les pages regroupées sous le menu.
const MenuAuthentifie = withAuthentication(Menu);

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

                {/* Pages accessibles après connexion, avec le menu commun. */}
                <Route element={<MenuAuthentifie />}>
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