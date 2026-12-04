import { Link, NavLink, Outlet } from "react-router-dom";

const liens = [
    { chemin: "/chambre", libelle: "Chambres" },
    { chemin: "/client", libelle: "Clients" },
    { chemin: "/admin", libelle: "Administration" },
    { chemin: "/rechercherReservation", libelle: "Rechercher des réservations" },
    { chemin: "/creerReservation", libelle: "Créer une réservation" },
    { chemin: "/supprimerReservation", libelle: "Supprimer une réservation" },
    { chemin: "/login", libelle: "Connexion" }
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
    };

    return (
        <>
            <Link to="/chambre">Chambre</Link>
            <br />
            <Link to="/client">Client</Link>
            <br />
            <Link to="/admin">Administration</Link>
            <br />
            <Link to="/rechercherReservation">Rechercher Réservations</Link>
            <br />
            <Link to="/creerReservation">Créer Réservation</Link>
            <br />
            <Link to="/supprimerReservation">Supprimer Réservation</Link>
            <br />
            <Link to="/rechercherUsager">Rechercher des usagers</Link>
            <br />
            <Link to="/login">Connexion</Link>
            <br />
            <Link to="/login" onClick={logout}>Déconnexion</Link>
            <br />
            <br />
            <Outlet />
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
                        <Link to="/login" onClick={deconnecter} style={styleLien({ isActive: false })}>
                            Déconnexion
                        </Link>
                    </li>
                </ul>
            </nav>
            <main>
                <Outlet />
            </main>
        </>
    );
};

export default Menu;