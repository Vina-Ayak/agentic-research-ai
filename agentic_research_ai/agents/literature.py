def retrieve_paper():
    """
    Simulated structured paper retrieval.
    Designed to provide richer signals for meta-evaluation.
    """

    return {
        "text": (
            "This study introduces a novel transformer-based ML model "
            "evaluated across three benchmark datasets. Performance is "
            "compared against prior work with reported statistical validation."
        ),
        "citations": 127,
        "dataset_size": 12500,
        "has_statistical_testing": True,
        "has_control_group": True,
        "publication_year": 2023,
        "venue_quality": "journal"  # could be journal / workshop / preprint
    }