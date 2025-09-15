from .schemas import POI, UserPrefs

TAG_MAP = {
    "landmark": ["landmark","historic","sight"],
    "art": ["museum","gallery","art"],
    "food": ["food","restaurant","cafe","coffee"],
    "spa": ["spa","bath","onsen","thermal"],
}

def tag_score(poi: POI, prefs: UserPrefs) -> float:
    score = 0.0
    for pref_tag, w in prefs.interests.items():
        synonyms = TAG_MAP.get(pref_tag, [pref_tag])
        overlap = any(t in poi.categories for t in synonyms)
        if overlap:
            score += w
    return score

def popularity_score(poi: POI) -> float:
    if poi.rating is None: return 0.5
    return max(0.0, min(1.0, poi.rating/5.0))

def score_poi(poi: POI, prefs: UserPrefs,
              w_pop=0.4, w_tag=0.6) -> float:
    return w_pop*popularity_score(poi) + w_tag*tag_score(poi, prefs)

def rank_pois(pois: list[POI], prefs: UserPrefs) -> list[tuple[POI, float]]:
    ranked = [(p, score_poi(p, prefs)) for p in pois if p.lat and p.lng]
    ranked.sort(key=lambda x: x[1], reverse=True)
    return ranked
