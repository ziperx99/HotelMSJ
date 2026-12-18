import { useState } from "react";
import instance from "../../axiosConfig";

const ModifierUsager = ({usager, profilPersonnel = false, onEnregistrer, onAnnuler}) => {
    const [prenom, setPrenom] = useState(usager.prenom);
    const [nom, setNom] = useState(usager.nom);
    const [adresse, setAdresse] = useState(usager.adresse);
    const [mobile, setMobile] = useState(usager.mobile);
    const [motDePasse, setMotDePasse] = useState("");
    const [feedbackFormulaire, setFeedbackFormulaire] = useState("");
    const [enregistrement, setEnregistrement] = useState(false);

    const modifierUsager = async (e) => {
        e.preventDefault();
        setFeedbackFormulaire("");
        setEnregistrement(true);

        // Informations communes aux deux formulaires
        const usagerModifie = {
            prenom: prenom.trim(),
            nom: nom.trim(),
            adresse: adresse.trim(),
            mobile: mobile.trim(),
            mot_de_passe: motDePasse === "" ? null : motDePasse
        };

        // Informations supplémentaires pour la gestion administrative
        if (!profilPersonnel) {
            usagerModifie.id_usager = usager.id_usager;
            usagerModifie.username = usager.username;
            usagerModifie.admin = usager.admin;

            if (motDePasse === "") {
                usagerModifie.mot_de_passe = usager.mot_de_passe;
            }
        }

        try {
            let response;

            // Modification des informations personnelles du client
            if (profilPersonnel) {
                response = await instance.put("/usagers/moi", usagerModifie);
            } else {
                // Modification d'un usager par un administrateur
                response = await instance.post("/modifierUsager", usagerModifie);
            }

            onEnregistrer(response.data);

        } catch (error) {
            const detail = error.response?.data?.detail;
            let messageErreur = "Impossible de modifier cet usager.";

            if (Array.isArray(detail)) {
                messageErreur = detail.map((err) => err.msg.replace("Value error, ", "")).join(" ");
            } else if (typeof detail === "string") {
                messageErreur = detail;
            } else if (!error.response) {
                messageErreur = "Impossible de joindre le serveur.";
            }

            setFeedbackFormulaire(messageErreur);
        } finally {
            setEnregistrement(false);
        }
    };

    // Des identifiants uniques si plusieurs fiches sont ouvertes.
    const prefixe = `usager-${usager.id_usager}`;

    return (
        <>
            <div className="header-fonct">
                <h2>
                    {profilPersonnel
                        ? "Modifier mes informations"
                        : "Modifier un usager"}
                </h2>
            </div>
            <div className="form-fonct">
                <form onSubmit={modifierUsager}>
                    <fieldset disabled={enregistrement}>
                        <legend>Informations de l’usager</legend>
                        <div>
                            <label htmlFor={`${prefixe}-prenom`}>
                                Prénom :
                            </label>
                            <input type="text" id={`${prefixe}-prenom`} value={prenom} onChange={(e) => setPrenom(e.target.value)} maxLength={50} required/>
                        </div>
                        <div>
                            <label htmlFor={`${prefixe}-nom`}>
                                Nom :
                            </label>
                            <input type="text" id={`${prefixe}-nom`} value={nom} onChange={(e) => setNom(e.target.value)} maxLength={50} required/>
                        </div>
                        <div>
                            <label htmlFor={`${prefixe}-adresse`}>
                                Adresse :
                            </label>
                            <input type="text" id={`${prefixe}-adresse`} value={adresse} onChange={(e) => setAdresse(e.target.value)} maxLength={100} required/>
                        </div>
                        <div>
                            <label htmlFor={`${prefixe}-mobile`}>
                                Téléphone :
                            </label>
                            <input type="tel" id={`${prefixe}-mobile`} value={mobile} onChange={(e) => setMobile(e.target.value)} placeholder="514 123-7548" maxLength={15} required/>
                        </div>
                        <div>
                            <label htmlFor={`${prefixe}-motdepasse`}>
                                Nouveau mot de passe :
                            </label>
                            <input type="password" id={`${prefixe}-motdepasse`} value={motDePasse} onChange={(e) => setMotDePasse(e.target.value)} maxLength={60} autoComplete="new-password" aria-describedby={`${prefixe}-aide`}/>
                            <p id={`${prefixe}-aide`}>
                                Laisser vide pour conserver le mot de passe actuel.
                            </p>
                        </div>
                        <div className="form-button">
                            <button type="submit">
                                {enregistrement ? "Enregistrement..." : "Enregistrer"}
                            </button>
                            <button type="button" onClick={onAnnuler}>
                                Annuler
                            </button>
                        </div>
                    </fieldset>
                </form>
            </div>

            {feedbackFormulaire && (
                <div className="feedbackFormulaire erreur" role="alert">
                    <p>{feedbackFormulaire}</p>
                </div>
            )}
        </>
    );
};

export default ModifierUsager;