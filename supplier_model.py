def score_suppliers(suppliers):
    suppliers['score'] = (
        0.5 * (1 / suppliers['cost']) +
        0.3 * (1 / suppliers['lead_time']) +
        0.2 * suppliers['reliability']
    )

    return suppliers.sort_values(by='score', ascending=False)