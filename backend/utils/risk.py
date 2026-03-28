from typing import Literal

RiskLevel = Literal['Low', 'Medium', 'High']


def calculate_risk(wind_speed: float, wave_height: float) -> RiskLevel:
    score = wind_speed * 0.4 + wave_height * 0.6
    if score < 3:
        return 'Low'
    if score < 6:
        return 'Medium'
    return 'High'


def safety_score(wind_speed: float, wave_height: float) -> int:
    # Map score (0-10 roughly) to 0-100
    score = wind_speed * 0.4 + wave_height * 0.6
    normalized = max(0, min(10, 10 - score)) / 10
    return round(normalized * 100)


def insurance_risk_level(score: int) -> RiskLevel:
    if score >= 70:
        return 'Low'
    if score >= 40:
        return 'Medium'
    return 'High'


def generate_explanation(risk: RiskLevel, wind_speed: float, wave_height: float) -> str:
    if risk == 'Low':
        return 'Low risk due to calm winds and small waves.'
    if risk == 'Medium':
        return 'Moderate risk due to increasing wave activity and moderate winds.'
    return 'High risk due to strong winds and elevated wave height.'
