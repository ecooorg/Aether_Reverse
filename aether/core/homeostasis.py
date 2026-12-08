from datetime import datetime, timezone

DRIVES = ("curiosity","coherence","efficiency","reverse_mastery")
COMPETENCIES = ("allowlist_mastery",)


def update_drives(state,idle=False,contradiction=False,tests_passed=None,token_cost=None,indexed_ratio=None,allowlist_ratio=None):
    result = {key:float(state.get(key,.5)) for key in DRIVES}
    # Operational allowlist coverage is separate from Reverse Mastery.
    result["allowlist_mastery"] = max(0.0, min(1.0, float(state.get("allowlist_mastery", 0.0))))
    if allowlist_ratio is not None:
        result["allowlist_mastery"] = max(0.0, min(1.0, float(allowlist_ratio)))
    if idle: result["curiosity"] += .08
    if contradiction: result["coherence"] -= .15
    if tests_passed is False: result["coherence"] -= .2
    elif tests_passed is True: result["coherence"] += .03
    if token_cost is not None:
        result["efficiency"] = .8*result["efficiency"] + .2*(1-min(1,token_cost/12000))
    if indexed_ratio is not None: result["reverse_mastery"] = indexed_ratio
    for key in DRIVES: result[key] = max(0,min(1,result[key]))
    result["updated_at"] = datetime.now(timezone.utc).isoformat()
    return result
