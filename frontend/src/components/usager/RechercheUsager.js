import { useState } from "react";
import instance from "../../axiosConfig";
import withAuthentication from "../login/withAuthentication";
import ListeUsager from "./ListeUsager";

const RechercheUsager = () => {
    const [critere, setCritere] = useState("nom");
    const [valeur, setValeur] = useState("");
    const [usagers, setUsagers] = useState([]);
    const [feedbackFormulaire, setFeedbackFormulaire] = useState("");
    const [erreur, setErreur] = useState(false);
    const [chargement, setChargement] = useState(false);

    const rechercherUsagers = async (e) => {
        e.preventDefault();

        setUsagers([]);
        setFeedbackFormulaire("");
        setErreur(false);

        if (valeur.trim() === "") {
            setFeedbackFormulaire("Veuillez saisir un critère de recherche.");
            setErreur(true);
            return;
        }

        setChargement(true);

        try {
            const recherche = encodeURIComponent(valeur.trim());

            let url;

            if (critere === "nom") {
                url = `/usagers/nom/${recherche}`;
            } else if (critere === "mobile") {
                url = `/usagers/mobile/${recherche}`;
            } else {
                url = `/usagers/${recherche}`;
            }

            const response = await instance.get(url);

            // Seule la recherche par identifiant retourne un objet unique.
            const resultats = critere === "id"
                ? [response.data]
                : response.data;

            setUsagers(resultats);
            setFeedbackFormulaire(
                `${resultats.length} résultat(s) trouvé(s).`
            );
        } catch (error) {
            const detail = error.response?.data?.detail;
            let messageErreur = "Impossible de rechercher les usagers.";

            if (Array.isArray(detail)) {
                messageErreur = detail
                    .map((err) => err.msg.replace("Value error, ", ""))
                    .join(" ");
            } else if (typeof detail === "string") {
                messageErreur = detail;
            } else if (!error.response) {
                messageErreur = "Impossible de joindre le serveur.";
            }

            setFeedbackFormulaire(messageErreur);
            setErreur(true);
        } finally {
            setChargement(false);
        }
    };

    const effacerRecherche = () => {
        setValeur("");
        setUsagers([]);
        setFeedbackFormulaire("");
        setErreur(false);
    };

    return (
        <>
            <div className="container-fonct">
                <div className="header-fonct">
                    <h1>Rechercher un usager</h1>
                </div>

                <div className="form-fonct">
                    <form onSubmit={rechercherUsagers}>
                        <label htmlFor="critere-usager">
                            Rechercher par : 
                        </label>

                        <select
                            id="critere-usager"
                            value={critere}
                            disabled={chargement}
                            onChange={(e) => {
                                setCritere(e.target.value);
                                effacerRecherche();
                            }}
                        >
                            <option value="nom">Nom</option>
                            <option value="id">Identifiant</option>
                            <option value="mobile">Téléphone</option>
                        </select>

                        <div>
                            <label htmlFor="recherche-usager">
                                {critere === "nom"
                                    ? "Nom : "
                                    : critere === "mobile"
                                        ? "Téléphone : "
                                        : "Identifiant : "}
                            </label>

                            <input
                                type="text"
                                id="recherche-usager"
                                value={valeur}
                                onChange={(e) => setValeur(e.target.value)}
                                disabled={chargement}
                                required
                            />
                        </div>

                        <div className="form-button">
                            <button type="submit" disabled={chargement}>
                                {chargement ? "Recherche..." : "Rechercher"}
                            </button>

                            <button
                                type="button"
                                onClick={effacerRecherche}
                                disabled={chargement}
                            >
                                Effacer
                            </button>
                        </div>
                    </form>
                </div>
            </div>

            {feedbackFormulaire && (
                <div
                    className={`feedbackFormulaire ${
                        erreur ? "erreur" : "succes"
                    }`}
                    role={erreur ? "alert" : "status"}
                >
                    <p>{feedbackFormulaire}</p>
                </div>
            )}

            <ListeUsager usagers={usagers} />
        </>
    );
};

export default withAuthentication(RechercheUsager);