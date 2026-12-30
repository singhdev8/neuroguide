from collections import Counter

from database import get_session

# Points for a technique, by how directly it is linked to what the user feels.
PATH_POINTS = {"direct": 3, "symptom_path": 2, "behavior_path": 1}

FIND_TECHNIQUES = """
MATCH (start)
WHERE start.name IN $inputs
OR ANY(alias IN coalesce(start.aliases, []) WHERE alias IN $inputs)

OPTIONAL MATCH (start)-[:IMPROVES|TREATED_BY]->(t1:Technique)

OPTIONAL MATCH (start)-[:CAUSES]->(s:Symptom)
               -[:TREATED_BY]->(t2:Technique)

OPTIONAL MATCH (start)-[:CAUSES]->(s2:Symptom)
               -[:LEADS_TO]->(b:Behavior)
               -[:MANAGED_BY]->(t3:Technique)

WITH
    collect(DISTINCT t1.name) AS direct,
    collect(DISTINCT t2.name) AS symptom_path,
    collect(DISTINCT t3.name) AS behavior_path

RETURN direct, symptom_path, behavior_path
"""

SAVE_TECHNIQUE = """
MERGE (s:Symptom {name: $symptom})
MERGE (t:Technique {name: $technique})
ON CREATE SET t.added_by = "language model"
MERGE (s)-[:TREATED_BY]->(t)
"""


def get_techniques(inputs):
    """Techniques linked to the inputs. One reached by several paths adds up the points."""
    with get_session() as session:
        paths = session.run(FIND_TECHNIQUES, inputs=inputs).single()
        scores = Counter()
        for path, points in PATH_POINTS.items():
            for name in paths[path]:
                scores[name] += points
    return [{"name": name, "score": score} for name, score in scores.items()]


def save_techniques(symptom, techniques):
    with get_session() as session:
        for technique in techniques:
            session.run(SAVE_TECHNIQUE, symptom=symptom, technique=technique)


def add_alias(name, phrase):
    """Remember a user's phrase, so that the graph can answer it next time."""
    phrase = phrase.lower().strip()
    with get_session() as session:
        record = session.run(
            "MATCH (n {name: $name}) RETURN coalesce(n.aliases, []) AS aliases LIMIT 1",
            name=name,
        ).single()
        aliases = list(record["aliases"]) if record else []
        if phrase and phrase not in aliases:
            session.run("MATCH (n) WHERE n.name = $name SET n.aliases = $aliases",
                        name=name, aliases=aliases + [phrase])


def count_graph():
    with get_session() as session:
        nodes = session.run("MATCH (n) RETURN count(n) AS count").single()["count"]
        links = session.run("MATCH ()-[r]->() RETURN count(r) AS count").single()["count"]
    return nodes, links
