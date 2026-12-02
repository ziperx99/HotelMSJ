const Usager = ({ usager }) => {
    return (
        <div className="container-fonct">
            <div className="header-fonct">
                <h2>{usager.prenom} {usager.nom}</h2>
            </div>

            <div className="form-fonct">
                <dl>
                    <dt>Identifiant</dt>
                    <dd>{usager.id_usager}</dd>

                    <dt>Adresse</dt>
                    <dd>{usager.adresse}</dd>

                    <dt>Téléphone</dt>
                    <dd>{usager.mobile}</dd>
                </dl>
            </div>
        </div>
    );
};

export default Usager;