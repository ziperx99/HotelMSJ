import Reservation from "./Reservation";

const ListeReservation = ({ reservations, onModification }) => {

    const listeReservation = reservations.map(
        (reservation) => (
            <Reservation
                key={reservation.id_reservation}
                reservation={reservation}
                onModification={onModification}
            />
        )
    );

    return (
        <>
            {listeReservation}
        </>
    );
};

export default ListeReservation;