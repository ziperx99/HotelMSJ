import { Link, NavLink, Outlet } from "react-router-dom";
import logo from "../../assets/MJSHotelLogo.png";
import "./menu.css";

const liens = [
    { chemin: "/gestion", libelle: "Accueil" },
    { chemin: "/chambre", libelle: "Chambres" },
    { chemin: "/rechercherReservation", libelle: "Rechercher des réservations" },
    { chemin: "/creerReservation", libelle: "Créer une réservation" },
    { chemin: "/supprimerReservation", libelle: "Supprimer une réservation" },
    { chemin: "/rechercherUsager", libelle: "Rechercher des usagers" },
];

const styleNavigation = {
    width: "fit-content",
    maxWidth: "calc(100% - 2rem)",
    boxSizing: "border-box",
    padding: "0.4rem",
    margin: "0 auto 1.75rem",
    backgroundColor: "#EFE7F3",
    border: "1px solid #d9c8e1",
    borderRadius: "0.75rem"
};

const styleListe = {
    display: "flex",
    flexWrap: "wrap",
    justifyContent: "center",
    gap: "0.25rem",
    listStyle: "none",
    padding: 0,
    margin: 0
};

const styleLien = ({ isActive }) => ({
    display: "block",
    padding: "0.55rem 0.75rem",
    borderRadius: "0.45rem",
    backgroundColor: isActive ? "#5B3568" : "transparent",
    color: isActive ? "#fff" : "#45274f",
    fontWeight: 600,
    textDecoration: "none"
});

const Menu = () => {
    const deconnecter = () => {
        localStorage.removeItem("AUTH_TOKEN");
        localStorage.removeItem("ADMIN");
    };

    return (
        <div className="site-gestion">
            <header className="entete-site">
                <Link to="/gestion" aria-label="Accueil de gestion">
                    <img src={logo} alt="Hotel MJS" className="logo-site"/>
                </Link>
            </header>

            <nav aria-label="Navigation principale" style={styleNavigation}>
                <ul style={styleListe}>
                    {liens.map(({ chemin, libelle }) => (
                        <li key={chemin}>
                            <NavLink to={chemin} end style={styleLien}>
                                {libelle}
                            </NavLink>
                        </li>
                    ))}

                    <li>
                        <Link
                            to="/login"
                            onClick={deconnecter}
                            style={styleLien({ isActive: false })}
                        >
                            Déconnexion
                        </Link>
                    </li>
                </ul>
            </nav>

            <main className="contenu-site">
                <Outlet />
            </main>

            <footer className="pied-site">
                <span>Hotel MJS</span>
                <span>Interface de gestion de l’hôtel</span>
            </footer>
        </div>
    );
};

export default Menu;
