"""Resolve the owner of a canonical path from directory claims."""


def owner_for(path, claims):
    matches = [(scope, owner) for scope, owner in claims.items()
               if path.startswith(scope)]
    if not matches:
        return None
    return max(matches, key=lambda claim: len(claim[0]))[1]
