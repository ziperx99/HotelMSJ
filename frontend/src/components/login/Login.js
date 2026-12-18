import { useNavigate } from "react-router-dom";
import instance from "../../axiosConfig";
import logo from "../../assets/Logo.png";
import "./Login.css";
import { useEffect, useRef, useState } from "react";


const Login = () => {
    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const navigate = useNavigate();
    const [erreur, setErreur] = useState("");
    const [chargement, setChargement] = useState(false);
    const [transition, setTransition] = useState(false);
    const minuterie = useRef(null);

    useEffect(() => {
        return () => clearTimeout(minuterie.current);
    }, []);

    const getToken = async (e) => {
        e.preventDefault();
        setErreur("");
        setChargement(true);

        try {
            const formulaire = new URLSearchParams();
            formulaire.set("username", username);
            formulaire.set("password", password);

            const response = await instance.post("/token", formulaire, {
                headers: {
                    "Content-Type": "application/x-www-form-urlencoded"
                }
            });

            localStorage.setItem(
                "AUTH_TOKEN",
                `${response.data.token_type} ${response.data.access_token}`
            );

            localStorage.setItem("ADMIN", String(response.data.admin));

            const estAdmin = response.data.admin === true;

            const redirectAdmin = estAdmin ? "/gestion" : "/interfaceUtilisateur";

            const reduireAnimations = window.matchMedia(
                "(prefers-reduced-motion: reduce)"
            ).matches;

            if (reduireAnimations) {
                navigate(redirectAdmin, { replace: true });
            } else {
                setTransition(true);

                minuterie.current = setTimeout(() => {
                    navigate(redirectAdmin, { replace: true });
                }, 850);
            }
        } catch (error) {
            const detail = error.response?.data?.detail;

            if (!error.response) {
                setErreur("Impossible de joindre le serveur. Veuillez réessayer.");
            } else if (typeof detail === "string") {
                setErreur(
                    detail === "Incorrect username or password"
                        ? "Nom d’utilisateur ou mot de passe incorrect."
                        : detail
                );
            } else if (Array.isArray(detail)) {
                setErreur(detail.map((element) => element.msg).join(" "));
            } else {
                setErreur("La connexion a échoué. Veuillez réessayer.");
            }
        } finally {
            setChargement(false);
        }
    };

    return (
        <main className={`page-connexion ${ transition ? "connexion-transition" : "" }`} aria-busy={chargement || transition}>
            <div className="connexion-ensemble">
                <div className="connexion-logo-animation">
                    <img src={logo} alt="Hotel MJS" className="connexion-logo"/>
                    <div className="connexion-porte-ouverture" aria-hidden="true">
                        <div className="connexion-porte" />
                    </div>
                </div>
                {transition && (
                    <span className="connexion-statut" role="status">
                        Connexion réussie. Ouverture du site.
                    </span>
                )}
                <section className="connexion-carte" aria-labelledby="titre-connexion">
                    <div className="connexion-entete">
                        <h1 id="titre-connexion">Connexion</h1>
                        <p>Accédez à l’espace de gestion de l’hôtel.</p>
                    </div>
                    <form onSubmit={getToken} className="connexion-formulaire">
                        <div className="connexion-champ">
                            <label htmlFor="username">
                                Nom d’utilisateur
                            </label>
                            <input type="text" id="username" value={username} onChange={(e) => setUsername(e.target.value)} autoComplete="username" disabled={chargement || transition} required/>
                        </div>
                        <div className="connexion-champ">
                            <label htmlFor="password">
                                Mot de passe
                            </label>
                            <input type="password" id="password" value={password} onChange={(e) => setPassword(e.target.value)} autoComplete="current-password" disabled={chargement || transition} required/>
                        </div>

                        {erreur && (
                            <p className="connexion-erreur" role="alert">
                                {erreur}
                            </p>
                        )}

                        <button type="submit" disabled={chargement}>
                            {chargement ? "Connexion..." : "Se connecter"}
                        </button>
                    </form>
                </section>
                <p className="connexion-mention">
                    Hotel MJS — Espace réservé au personnel
                </p>
            </div>
        </main>
    );
};

export default Login;