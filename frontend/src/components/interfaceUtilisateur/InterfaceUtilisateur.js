import { Link } from "react-router-dom";
import "./interfaceUtilisateur.css";

const InterfaceUtilisateur = () => {
    return (
        <section className="accueil-gestion">
            <h1>Interface utilisateur de l’hôtel MJS</h1>
            <p>Sélectionnez une section pour commencer.</p>

            <div className="gestion-sections">
                <Link to="/creerReservationUtilisateur" className="gestion-section">
                    <h2>Créer une réservation</h2>
                    <p>Créer une réservation.</p>
                    <span>Créer une réservation →</span>
                </Link>

                <Link
                    to="/rechercherReservationUtilisateur"
                    className="gestion-section"
                >
                    <h2>Rechercher une réservation</h2>
                    <p>Rechercher et modifier mes réservations.</p>
                    <span>Accéder aux réservations →</span>
                </Link>

                <Link
                    to="/informationsPersonnelles"
                    className="gestion-section"
                >
                    <h2>Informations personnelles</h2>
                    <p>Modifier ses informations personnelles.</p>
                    <span>Accéder aux informations →</span>
                </Link>
            </div>
        </section>
    );
};

export default InterfaceUtilisateur;