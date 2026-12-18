import { useEffect, useState } from "react";
import instance from "../../axiosConfig";
import Usager from "./Usager";

const InformationsPersonnelles = () => {

    const [usager, setUsager] = useState(null);
    const [chargement, setChargement] = useState(true);
    const [erreur, setErreur] = useState("");

    useEffect(() => {

        const chargerProfil = async () => {
            try {
                const response = await instance.get("/usagers/moi");

                setUsager(response.data);

            } catch (error) {
                const detail = error.response?.data?.detail;

                setErreur(
                    typeof detail === "string"
                        ? detail
                        : "Impossible de récupérer vos informations."
                );

            } finally {
                setChargement(false);
            }
        };

        chargerProfil();

    }, []);

    if (chargement) {
        return <p>Chargement de vos informations...</p>;
    }

    if (erreur) {
        return (
            <div className="feedbackFormulaire erreur" role="alert">
                <p>{erreur}</p>
            </div>
        );
    }

    return (
        <section>
            <h1>Mes informations personnelles</h1>

            {usager && (
                <Usager usager={usager} profilPersonnel={true} />
            )}
        </section>
    );
};

export default InformationsPersonnelles;