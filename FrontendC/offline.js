// A small copy of the API that runs in the browser when the server is offline.
// It matches keywords and uses the starting graph. There is no language model.

const HISTORY_KEY = "neuroguide_history";
let memoryHistory = [];     // used when the browser blocks storage

function readHistory() {
    try {
        return JSON.parse(localStorage.getItem(HISTORY_KEY)) || [];
    } catch {
        return memoryHistory;
    }
}

function saveFeedback(technique, liked) {
    memoryHistory = [...readHistory(), { technique, liked }];
    try {
        localStorage.setItem(HISTORY_KEY, JSON.stringify(memoryHistory));
    } catch { /* kept in memory only */ }
}

function plainText(text) {
    return text.replace(/['’‘`]/g, "").replace(/\s+/g, " ").trim();
}

const CRISIS = new RegExp(OFFLINE_DATA.crisisPatterns.join("|"), "i");
const isCrisis = text => CRISIS.test(plainText(text));

function follow(names, kinds, label) {
    const ends = OFFLINE_DATA.links
        .filter(([from, kind, to]) =>
            names.includes(from) && kinds.includes(kind) && OFFLINE_DATA.labels[to] === label)
        .map(([, , to]) => to);
    return [...new Set(ends)];
}

// Same paths and points as Backend/kg_engine.py
function scoreTechniques(concepts) {
    const symptoms = follow(concepts, ["CAUSES"], "Symptom");
    const behaviours = follow(symptoms, ["LEADS_TO"], "Behavior");
    const scores = {};
    const add = (techniques, points) =>
        techniques.forEach(t => { scores[t] = (scores[t] || 0) + points; });
    add(follow(concepts, ["IMPROVES", "TREATED_BY"], "Technique"), 3);
    add(follow(symptoms, ["TREATED_BY"], "Technique"), 2);
    add(follow(behaviours, ["MANAGED_BY"], "Technique"), 1);

    const history = readHistory();
    for (const technique of Object.keys(scores)) {
        const votes = history.filter(h => h.technique === technique).map(h => (h.liked ? 1 : -1));
        if (votes.length) scores[technique] += votes.reduce((a, b) => a + b) / votes.length;
    }
    return Object.entries(scores).sort((a, b) => b[1] - a[1]);
}

function recommendOffline(text) {
    if (isCrisis(text)) return { recommendations: [], fallback: false, ...OFFLINE_DATA.crisis };
    const concepts = Object.keys(OFFLINE_DATA.keywords)
        .filter(name => new RegExp(OFFLINE_DATA.keywords[name], "i").test(plainText(text)))
        .sort();
    const recommendations = scoreTechniques(concepts).map(([technique, score]) => ({
        technique,
        score: Math.round(score * 10) / 10,
        explanation: `${technique} is recommended based on your condition (${concepts.join(", ")}), ` +
            "as it is connected through psychological and behavioral pathways in the knowledge graph."
    }));
    return { recommendations, fallback: false, noMatch: !recommendations.length };
}

function countVotes(liked) {
    const counts = {};
    readHistory().filter(h => h.liked === liked)
        .forEach(h => { counts[h.technique] = (counts[h.technique] || 0) + 1; });
    return Object.entries(counts).map(([technique, count]) => ({ technique, count }));
}

function analyticsOffline() {
    const total = items => items.reduce((sum, item) => sum + item.count, 0);
    const liked = countVotes(true), disliked = countVotes(false);
    return { liked, disliked, total_liked: total(liked), total_disliked: total(disliked) };
}

function insightsOffline() {
    const { liked, disliked, total_liked, total_disliked } = analyticsOffline();
    const top = items => items.reduce((a, b) => (b.count > a.count ? b : a)).technique;
    if (!total_liked && !total_disliked) return { insights: ["No feedback yet."] };
    const insights = [`${total_liked} of ${total_liked + total_disliked} suggestions were marked helpful.`];
    if (liked.length) insights.push(`Most often marked helpful: ${top(liked)}.`);
    if (disliked.length) insights.push(`Most often marked not helpful: ${top(disliked)}.`);
    return { insights };
}

function offlineApi(path, body) {
    switch (path.split("?")[0]) {
        case "/recommend": return recommendOffline(body.texts.join(" "));
        case "/feedback": saveFeedback(body.technique, body.liked); return {};
        case "/analytics": return analyticsOffline();
        case "/insights": return insightsOffline();
        case "/graph-stats":
            return { nodes: Object.keys(OFFLINE_DATA.labels).length, relationships: OFFLINE_DATA.links.length };
        default: throw new Error(`${path} needs the server`);
    }
}
