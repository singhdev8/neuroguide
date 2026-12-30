def generate_explanation(inputs, technique):
    """One general sentence. It does not describe the path that was followed."""
    text = ", ".join(inputs)
    return (f"{technique} is recommended based on your condition ({text}), as it is connected "
            "through psychological and behavioral pathways in the knowledge graph.")
