import Usager from "./Usager";

const ListeUsager = ({ usagers }) => {
    return (
        <div>
            {usagers.map((usager) => (
                <Usager key={usager.id_usager} usager={usager} />
            ))}
        </div>
    );
};

export default ListeUsager;