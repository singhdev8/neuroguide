const LOCAL = ["localhost", "127.0.0.1"].includes(location.hostname);
const API_BASE = LOCAL ? "http://localhost:8000" : "https://neuroguide-production.up.railway.app";

// A random id for this browser, so that feedback only changes your own suggestions.
function getUserId() {
    try {
        let id = localStorage.getItem("neuroguide_user");
        if (!id) {
            id = Array.from(crypto.getRandomValues(new Uint8Array(16)), b => b.toString(16).padStart(2, "0")).join("");
            localStorage.setItem("neuroguide_user", id);
        }
        return id;
    } catch {
        return "guest";     // storage is blocked in this browser
    }
}

const USER_ID = getUserId();
