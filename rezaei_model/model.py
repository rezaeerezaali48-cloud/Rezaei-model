"""The Rezaei Model of Starlink Policymaking and Regulation.

A computable implementation of the paradigmatic model from:
Rezaee Malidarreh et al. (2026), Journal of New Media Studies, 12(45), 43-82.
DOI: 10.22054/nms.2025.81386.1748
Rezaei Malidareh & Farhangi (2026), Journal of Information and Communication
Technology, 18(68-69), 59-71. https://rimag.ir/en/Article/50671

6 categories, 7 constructs, 44 indicators. Countries score each indicator
0-5 from sourced evidence; the tool returns construct/category scores,
gaps, and policy recommendations mapped to the model.
"""
from dataclasses import dataclass, field

CONSTRUCTS = {
    "coherent_international_law": ("Causal conditions", [
        "Respect for territorial-sovereignty laws", "Protection of human rights",
        "Responsibility and rights", "Privacy and security",
        "Freedom of expression", "International cooperation",
        "Supervision and enforcement", "Dispute resolution"]),
    "precise_responsibility": ("Causal conditions", [
        "Separate specialised laws and regulations",
        "Responsibility for implementing international laws and standards",
        "Transparency in how data is used",
        "Research and development in encryption"]),
    "infrastructure_development": ("Contextual conditions", [
        "Infrastructure sharing and diverse services",
        "Facilitating traditional communication infrastructures",
        "Investment laws for communication infrastructures",
        "International laws adopted by COPUOS"]),
    "communications_policymaking": ("Central phenomenon", [
        "Securing resources and financial support",
        "Rules for registering and using outer space",
        "Arbitration and dispute-settlement mechanisms",
        "Quality, competitive services",
        "Appropriate taxes for satellite operators"]),
    "starlink_challenges": ("Intervening conditions", [
        "Joint mechanisms against cyber threats", "Radio-frequency interference",
        "Security culture and technologies", "Security-breach reporting",
        "Clear user rights and obligations",
        "Operator acceptance of national laws",
        "International satellite-internet law",
        "Regulated standards and guidelines",
        "Penalties for privacy violation and data theft"]),
    "regulation": ("Strategies and actions", [
        "Spectrum allocation and management",
        "Preventing interference with satellite services",
        "Fair use of spectrum resources",
        "Alignment of international and domestic law",
        "Cooperation between traditional and satellite operators",
        "Fair tariffs", "Competition laws", "Attention to the ICCPR"]),
    "globalisation_consequences": ("Consequences", [
        "Increasing internet bandwidth", "High-speed access worldwide",
        "Coverage of all points on Earth",
        "Reduced distance from existing satellites",
        "Not limited to a specific geographic region",
        "Specified and highly controlled location"]),
}

RECOMMENDATIONS = {
    "coherent_international_law": "Align national rules with international law and human rights; join cooperative supervision and dispute-resolution mechanisms (ITU/COPUOS).",
    "precise_responsibility": "Assign clear legal responsibility to state, regulator and operator; require data-use transparency and encryption standards.",
    "infrastructure_development": "Share infrastructure, support terrestrial networks and set clear investment rules so satellite service complements national networks.",
    "communications_policymaking": "Fund universal access, regulate space registration/use, arbitration, service quality and fair operator taxation.",
    "starlink_challenges": "Build joint cyber/RF-interference mechanisms, breach reporting, clear user rights and enforceable privacy penalties.",
    "regulation": "License spectrum fairly, prevent interference, align domestic/international law, ensure operator cooperation, fair tariffs and competition.",
    "globalisation_consequences": "Measure bandwidth, coverage and controlled location so global access grows without losing national oversight.",
}

@dataclass
class CountryAssessment:
    country: str
    scores: dict = field(default_factory=dict)   # construct -> list of 0..5
    evidence: dict = field(default_factory=dict) # construct -> source note/date

    def validate(self):
        for key, (_, indicators) in CONSTRUCTS.items():
            values = self.scores.get(key, [])
            if len(values) != len(indicators):
                raise ValueError(f"{key}: expected {len(indicators)} scores, got {len(values)}")
            if any(not isinstance(v, (int, float)) or v < 0 or v > 5 for v in values):
                raise ValueError(f"{key}: scores must be numbers from 0 to 5")
        return True

    def construct_scores(self):
        self.validate()
        return {k: round(sum(v) / len(v), 2) for k, v in self.scores.items()}

    def overall(self):
        cs = self.construct_scores()
        return round(sum(cs.values()) / len(cs), 2)

    def gaps(self, threshold=3.0):
        return {k: RECOMMENDATIONS[k] for k, v in self.construct_scores().items() if v < threshold}

    def report(self):
        lines = [f"The Rezaei Model assessment: {self.country}",
                 f"Overall readiness: {self.overall()} / 5", ""]
        for key, score in self.construct_scores().items():
            category, _ = CONSTRUCTS[key]
            lines.append(f"- {key} ({category}): {score} / 5")
            if self.evidence.get(key):
                lines.append(f"  Evidence: {self.evidence[key]}")
        gaps = self.gaps()
        if gaps:
            lines += ["", "Priority actions through the Rezaei Model:"]
            lines += [f"* {k}: {v}" for k, v in gaps.items()]
        lines += ["", "National laws and rules, together with international law "
                  "and international rights, must be respected in regulating "
                  "Starlink satellite internet, so that countries can use "
                  "this technology."]
        return "\n".join(lines)
