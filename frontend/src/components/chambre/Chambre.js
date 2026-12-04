import { useState } from "react";
import "./Chambre.css";
import instance from "../../axiosConfig";
import withAuthentication from "../login/withAuthentication";

const numeroValide = (saisie) => /^\d+$/.test(saisie) && Number(saisie) <= 2147483647;

const messageErreurApi = ({ status, data }, messageParDefaut) => {
    const detail = data?.detail;
    let message = messageParDefaut;

    if (typeof detail === "string" && detail.trim()) {
        message = detail;
    } else if (Array.isArray(detail)) {
        const messages = detail.flatMap((validation) => {
            if (typeof validation?.msg !== "string") return [];
            const champ = Array.isArray(validation.loc) ? validation.loc.slice(1).join(".") : "";
            return [champ ? `${champ} : ${validation.msg}` : validation.msg];
        });
        if (messages.length) message = messages.join(" · ");
    }

    return status ? `Erreur ${status} — ${message}` : message;
};

const Chambre = () => {
    const [numero, setNumero] = useState("");
    const [chambre, setChambre] = useState(null);
    const [message, setMessage] = useState("");
    const [erreur, setErreur] = useState(false);
    const [rechercheEnCours, setRechercheEnCours] = useState(false);

    const [modification, setModification] = useState(null);
    const [enregistrementEnCours, setEnregistrementEnCours] = useState(false);

    const ouvrirModification = () => {
        setMessage("");
        setErreur(false);
        setModification({
            numero: String(chambre.numero_chambre),
            disponible: chambre.disponible_reservation,
            notes: chambre.autre_informations ?? ""
        });
    };

    const enregistrerChambre = async (event) => {
        event.preventDefault();
        if (enregistrementEnCours) return;

        const saisie = modification.numero.trim();
        const numeroChambre = Number(saisie);
        if (!numeroValide(saisie)) {
            setMessage("Entre un numéro de chambre entier valide.");
            setErreur(true);
            return;
        }

        const chambreModifiee = {
            ...chambre,
            numero_chambre: numeroChambre,
            disponible_reservation: modification.disponible,
            autre_informations: modification.notes
        };

        setMessage("");
        setErreur(false);
        setEnregistrementEnCours(true);
        try {
            const { data } = await instance.post("/modifierChambre", chambreModifiee);
            if (typeof data?.detail === "string") {
                setMessage(messageErreurApi({ status: data.status_code, data }, "Enregistrement impossible."));
                setErreur(true);
                return;
            }
            setChambre(chambreModifiee);
            setNumero(String(numeroChambre));
            setModification(null);
            setMessage("Chambre modifiée avec succès.");
        } catch (error) {
            setMessage(messageErreurApi(error.response ?? {}, "Enregistrement impossible."));
            setErreur(true);
        } finally {
            setEnregistrementEnCours(false);
        }
    };


    const rechercherChambre = async (event) => {
        event.preventDefault();
        if (rechercheEnCours || modification) return;

        setChambre(null);
        setMessage("");
        setErreur(false);

        const saisie = numero.trim();
        const numeroChambre = Number(saisie);
        if (!numeroValide(saisie)) {
            setMessage("Entre un numéro de chambre entier valide.");
            setErreur(true);
            return;
        }

        setRechercheEnCours(true);
        try {
            const { data } = await instance.get(`/chambres/${numeroChambre}`);
            if (typeof data?.numero_chambre === "number") {
                setChambre(data);
            } else if (data === null) {
                setMessage("Aucune chambre trouvée pour ce numéro.");
            } else {
                setMessage(messageErreurApi({ status: data?.status_code, data }, "Recherche impossible."));
                setErreur(true);
            }
        } catch (error) {
            const messageParDefaut = error.response?.status === 404
                ? "Aucune chambre trouvée pour ce numéro."
                : "Impossible de récupérer la chambre. Réessaie plus tard.";
            setMessage(messageErreurApi(error.response ?? {}, messageParDefaut));
            setErreur(true);
        } finally {
            setRechercheEnCours(false);
        }
    };

    return (
        <div className="page-chambres">
            <section className="chambre-carte chambre-recherche" aria-labelledby="titre-recherche-chambre">
                <h1 id="titre-recherche-chambre">Rechercher une chambre</h1>
                <form onSubmit={rechercherChambre}>
                    <label htmlFor="numero">Numéro de chambre</label>
                    <div className="chambre-champ-recherche">
                        <input
                            id="numero"
                            type="text"
                            inputMode="numeric"
                            value={numero}
                            onChange={(event) => setNumero(event.target.value)}
                            disabled={rechercheEnCours || modification !== null}
                        />
                        <button type="submit" disabled={rechercheEnCours || modification !== null}>
                            {rechercheEnCours ? "Recherche en cours…" : "Rechercher"}
                        </button>
                    </div>
                </form>
            </section>
            <div role="status" className={message ? `feedbackFormulaire ${erreur ? "erreur" : "succes"}` : undefined}>
                {message && <p>{message}</p>}
            </div>
            {chambre && (
                <section className="chambre-carte chambre-resultat" aria-labelledby="resultat-chambre">
                    <h2 id="resultat-chambre">Chambre {chambre.numero_chambre}</h2>
                    <dl>
                        <div className="chambre-detail">
                            <dt>Type</dt>
                            <dd>{chambre.type_chambre?.nom_type ?? "Non indiqué"}</dd>
                        </div>
                        <div className="chambre-detail">
                            <dt>Disponibilité à la réservation</dt>
                            <dd className={`chambre-disponibilite${chambre.disponible_reservation ? " est-disponible" : ""}`}>
                                {chambre.disponible_reservation ? "Disponible" : "Indisponible"}
                            </dd>
                        </div>
                        <div className="chambre-detail chambre-notes">
                            <dt>Informations complémentaires</dt>
                            <dd>{chambre.autre_informations || "Aucune"}</dd>
                        </div>
                    </dl>
                    {modification ? (
                        <form onSubmit={enregistrerChambre}>
                            <fieldset disabled={enregistrementEnCours}>
                                <legend>Modifier la chambre</legend>
                                <p>
                                    <label htmlFor="numero-modification">Numéro de chambre</label>{" "}
                                    <input
                                        id="numero-modification"
                                        inputMode="numeric"
                                        value={modification.numero}
                                        onChange={(event) => setModification({
                                            ...modification, numero: event.target.value
                                        })}
                                    />
                                </p>
                                <p>
                                    <label>
                                        <input
                                            type="checkbox"
                                            checked={modification.disponible}
                                            onChange={(event) => setModification({
                                                ...modification, disponible: event.target.checked
                                            })}
                                        />{" "}
                                        Disponible à la réservation
                                    </label>
                                </p>
                                <p>
                                    <label htmlFor="notes-modification">Informations complémentaires</label>{" "}
                                    <textarea
                                        id="notes-modification"
                                        value={modification.notes}
                                        onChange={(event) => setModification({
                                            ...modification, notes: event.target.value
                                        })}
                                    />
                                </p>
                                <button type="submit">
                                    {enregistrementEnCours ? "Enregistrement…" : "Enregistrer"}
                                </button>{" "}
                                <button type="button" className="chambre-secondaire" onClick={() => {
                                    setMessage("");
                                    setErreur(false);
                                    setModification(null);
                                }}>Annuler</button>
                            </fieldset>
                        </form>
                    ) : (
                        <button type="button" onClick={ouvrirModification}>Modifier</button>
                    )}

                </section>
            )}
        </div>
    );
};

export default withAuthentication(Chambre);
