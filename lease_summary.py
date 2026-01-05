LEASE_FIELDS = {
    "lease_date": ["Lease Date"],
    "landlord": ["Landlord"],
    "tenant": ["Tenant"],
    "premises_address": ["ADDRESS"],
    "lease_term": ["LEASE TERM"],
    "rent_commencement": ["RENT COMMENCEMENT DATE"],
    "square_footage": ["Square Feet"],
    "permitted_use": ["PERMITTED USE"],
    "security_deposit": ["SECURITY DEPOSIT"]
}

def extract_summary(chunks):
    summary = {}

    for field, keywords in LEASE_FIELDS.items():
        summary[field] = {
            "value": None,
            "page": None
        }

        for c in chunks:
            if any(k.lower() in c["text"].lower() for k in keywords):
                summary[field]["value"] = c["text"]
                summary[field]["page"] = c["metadata"]["page"]
                break

    return summary
