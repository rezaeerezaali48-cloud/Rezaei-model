from rezaei_model import CountryAssessment

# Illustrative scores only (0-5 per indicator). Replace with sourced evidence.
assessment = CountryAssessment(
    country="Example Country",
    scores={
        "coherent_international_law": [4,4,3,3,3,4,3,3],
        "precise_responsibility": [3,3,2,2],
        "infrastructure_development": [3,3,3,4],
        "communications_policymaking": [3,2,2,4,3],
        "starlink_challenges": [2,3,2,2,3,3,2,2,2],
        "regulation": [4,4,3,3,3,3,3,3],
        "globalisation_consequences": [4,4,5,4,5,3],
    },
    evidence={"regulation": "National regulator licence decision, checked 2026-12-26"},
)
print(assessment.report())
