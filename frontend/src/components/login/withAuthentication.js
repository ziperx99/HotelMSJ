import { Navigate, useLocation } from "react-router-dom";

const withAuthentication = (Component, adminRequis = false) => {
    const Wrapper = (props) => {
        const location = useLocation();

        const token = localStorage.getItem("AUTH_TOKEN");
        const estAdmin = localStorage.getItem("ADMIN") === "true";

        if (!token) {
            return <Navigate to="/login" replace />;
        }

        if (adminRequis && !estAdmin) {
            return <Navigate to="/interfaceUtilisateur" replace />;
        }

        if (!adminRequis && estAdmin) {
            return <Navigate to="/gestion" replace />;
        }

        return <Component {...props} />;
    };

    return Wrapper;
};

export default withAuthentication;