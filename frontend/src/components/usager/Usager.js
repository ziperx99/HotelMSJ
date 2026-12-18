import { useState } from "react";
import ModifierUsager from "./ModifierUsager";

const Usager = ({ usager, profilPersonnel = false }) => {
    const [usagerActuel, setUsagerActuel] = useState(usager);
    const [modeEdition, setModeEdition] = useState(false);
    const [messageSucces, setMessageSucces] = useState("");

    const terminerModification = (usagerModifie) => {
        setUsagerActuel(usagerModifie);
        setModeEdition(false);
        setMessageSucces(
            profilPersonnel
                ? "Vos informations ont été modifiées avec succès."
                : "Les informations de l’usager ont été modifiées."
        );
    };

    return (
        <div className="container-fonct">
            {modeEdition ? (
                <ModifierUsager
                    usager={usagerActuel}
                    profilPersonnel={profilPersonnel}
                    onEnregistrer={terminerModification}
                    onAnnuler={() => setModeEdition(false)}
                />
            ) : (
                <>
                    <div className="header-fonct">
                        <h2>
                            {usagerActuel.prenom} {usagerActuel.nom}
                        </h2>
                    </div>
                    <div className="form-fonct">
                        <dl>
                            {!profilPersonnel && (
                                <>
                                    <dt>Identifiant</dt>
                                    <dd>{usagerActuel.id_usager}</dd>
                                </>
                            )}

                            <dt>Nom d'utilisateur</dt>
                            <dd>{usagerActuel.username}</dd>
                            <dt>Adresse</dt>
                            <dd>{usagerActuel.adresse}</dd>
                            <dt>Téléphone</dt>
                            <dd>{usagerActuel.mobile}</dd>
                        </dl>
                        <div className="form-button">
                            <button type="button" onClick={() => {setMessageSucces(""); setModeEdition(true);}}>
                                Modifier
                            </button>
                        </div>
                    </div>
                    {messageSucces && (
                        <div className="feedbackFormulaire succes" role="status">
                            <p>{messageSucces}</p>
                        </div>
                    )}
                </>
            )}
        </div>
    );
};

export default Usager;