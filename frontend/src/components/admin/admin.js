import { Link } from "react-router-dom";
import withAuthentication from "../login/withAuthentication";
import "./admin.css";

const Admin = () => {
    return (
        <section className="accueil-gestion">
            <h1>Gestion de l’hôtel MJS</h1>
            <p>Sélectionnez une section pour commencer.</p>

            <div className="gestion-sections">
                <Link to="/chambre" className="gestion-section">
                    <h2>Chambres</h2>
                    <p>Consulter et gérer les chambres de l’hôtel.</p>
                    <span>Accéder aux chambres →</span>
                </Link>

                <Link
                    to="/rechercherReservation"
                    className="gestion-section"
                >
                    <h2>Réservations</h2>
                    <p>Rechercher et modifier les réservations.</p>
                    <span>Accéder aux réservations →</span>
                </Link>

                <Link
                    to="/rechercherUsager"
                    className="gestion-section"
                >
                    <h2>Usagers</h2>
                    <p>Rechercher et modifier les informations des usagers.</p>
                    <span>Accéder aux usagers →</span>
                </Link>
            </div>

            <Link
                to="/creerReservation"
                className="gestion-creer-reservation"
            >
                Créer une réservation
            </Link>
        </section>
    );
};

export default withAuthentication(Admin);