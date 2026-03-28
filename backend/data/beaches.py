from typing import List, Dict

BEACHES: List[Dict] = [
    {"id": "1", "name": "Bondi Beach", "country": "Australia", "lat": -33.8915, "lng": 151.2767, "windSpeed": 3.0, "waveHeight": 1.0, "temperature": 22},
    {"id": "2", "name": "Manly (North Bondi)", "country": "Australia", "lat": -33.7985, "lng": 151.2870, "windSpeed": 4.0, "waveHeight": 1.2, "temperature": 21},
    {"id": "3", "name": "Copacabana", "country": "Brazil", "lat": -22.9711, "lng": -43.1822, "windSpeed": 2.5, "waveHeight": 0.8, "temperature": 26},
    {"id": "4", "name": "Ipanema, Brazil", "lat": -22.9839, "lng": -43.2065, "windSpeed": 2.2, "waveHeight": 0.9, "temperature": 25},
    {"id": "5", "name": "Waikiki", "country": "United States", "lat": 21.2850, "lng": -157.8357, "windSpeed": 3.5, "waveHeight": 1.1, "temperature": 28},
    {"id": "6", "name": "Santa Monica", "country": "United States", "lat": 34.0195, "lng": -118.4912, "windSpeed": 4.0, "waveHeight": 0.7, "temperature": 20},
    {"id": "7", "name": "Malibu (Zuma)", "country": "United States", "lat": 34.0259, "lng": -118.7798, "windSpeed": 4.5, "waveHeight": 1.4, "temperature": 19},
    {"id": "8", "name": "Brighton Beach", "country": "United Kingdom", "lat": 50.8175, "lng": -0.1368, "windSpeed": 6.0, "waveHeight": 1.6, "temperature": 16},
    {"id": "9", "name": "Bournemouth", "country": "United Kingdom", "lat": 50.7209, "lng": -1.8795, "windSpeed": 5.5, "waveHeight": 1.2, "temperature": 17},
    {"id": "10", "name": "Playa de la Concha", "country": "Spain", "lat": 43.3183, "lng": -1.9812, "windSpeed": 3.0, "waveHeight": 0.6, "temperature": 18},
    {"id": "11", "name": "Nice (Promenade)", "country": "France", "lat": 43.6956, "lng": 7.2653, "windSpeed": 3.0, "waveHeight": 0.5, "temperature": 23},
    {"id": "12", "name": "Biarritz", "country": "France", "lat": 43.4810, "lng": -1.5586, "windSpeed": 5.0, "waveHeight": 2.0, "temperature": 19},
    {"id": "13", "name": "Praia da Rocha", "country": "Portugal", "lat": 37.1175, "lng": -8.5347, "windSpeed": 4.0, "waveHeight": 1.0, "temperature": 22},
    {"id": "14", "name": "Nazaré", "country": "Portugal", "lat": 39.6028, "lng": -9.0708, "windSpeed": 7.0, "waveHeight": 6.0, "temperature": 18},
    {"id": "15", "name": "Playa de las Americas (Tenerife)", "country": "Spain", "lat": 28.0576, "lng": -16.7211, "windSpeed": 4.0, "waveHeight": 1.1, "temperature": 24},
    {"id": "16", "name": "Playa Delfines (Cancún)", "country": "Mexico", "lat": 21.1619, "lng": -86.8515, "windSpeed": 3.0, "waveHeight": 1.2, "temperature": 29},
    {"id": "17", "name": "Tulum", "country": "Mexico", "lat": 20.2115, "lng": -87.4654, "windSpeed": 2.8, "waveHeight": 0.9, "temperature": 30},
    {"id": "18", "name": "Playa del Carmen", "country": "Mexico", "lat": 20.6296, "lng": -87.0739, "windSpeed": 2.7, "waveHeight": 0.8, "temperature": 29},
    {"id": "19", "name": "Miami Beach", "country": "United States", "lat": 25.7907, "lng": -80.1300, "windSpeed": 3.5, "waveHeight": 0.9, "temperature": 28},
    {"id": "20", "name": "Venice Beach", "country": "United States", "lat": 33.9850, "lng": -118.4695, "windSpeed": 4.0, "waveHeight": 0.8, "temperature": 20},
    {"id": "21", "name": "Myrtle Beach", "country": "United States", "lat": 33.6891, "lng": -78.8867, "windSpeed": 3.0, "waveHeight": 0.9, "temperature": 25},
    {"id": "22", "name": "Copacabana (Bolivia)", "country": "Bolivia", "lat": -16.1667, "lng": -69.1333, "windSpeed": 2.0, "waveHeight": 0.2, "temperature": 15},
    {"id": "23", "name": "Punta Cana", "country": "Dominican Republic", "lat": 18.5820, "lng": -68.4050, "windSpeed": 3.0, "waveHeight": 1.0, "temperature": 28},
    {"id": "24", "name": "Patong (Phuket)", "country": "Thailand", "lat": 7.8961, "lng": 98.2964, "windSpeed": 3.5, "waveHeight": 1.1, "temperature": 30},
    {"id": "25", "name": "Railay Beach", "country": "Thailand", "lat": 8.0122, "lng": 98.8378, "windSpeed": 2.6, "waveHeight": 0.7, "temperature": 29},
    {"id": "26", "name": "White Beach (Boracay)", "country": "Philippines", "lat": 11.9674, "lng": 121.9246, "windSpeed": 3.0, "waveHeight": 0.6, "temperature": 30},
    {"id": "27", "name": "Kuta (Bali)", "country": "Indonesia", "lat": -8.7176, "lng": 115.1680, "windSpeed": 4.0, "waveHeight": 1.2, "temperature": 29},
    {"id": "28", "name": "Legian (Bali)", "country": "Indonesia", "lat": -8.7156, "lng": 115.1685, "windSpeed": 3.8, "waveHeight": 1.0, "temperature": 29},
    {"id": "29", "name": "Haeundae Beach", "country": "South Korea", "lat": 35.1587, "lng": 129.1604, "windSpeed": 3.0, "waveHeight": 0.9, "temperature": 23},
    {"id": "30", "name": "Hamdeok (Jeju)", "country": "South Korea", "lat": 33.4936, "lng": 126.3988, "windSpeed": 3.5, "waveHeight": 1.1, "temperature": 22},
    {"id": "31", "name": "Camps Bay", "country": "South Africa", "lat": -33.9628, "lng": 18.3771, "windSpeed": 5.0, "waveHeight": 1.4, "temperature": 20},
    {"id": "32", "name": "Muizenberg", "country": "South Africa", "lat": -34.1053, "lng": 18.4703, "windSpeed": 4.2, "waveHeight": 1.2, "temperature": 18},
    {"id": "33", "name": "Zlatni Rat", "country": "Croatia", "lat": 43.2569, "lng": 16.6536, "windSpeed": 4.5, "waveHeight": 1.0, "temperature": 25},
    {"id": "34", "name": "Banje (Dubrovnik)", "country": "Croatia", "lat": 42.6872, "lng": 18.0934, "windSpeed": 3.2, "waveHeight": 0.6, "temperature": 24},
    {"id": "35", "name": "Playa Blanca", "country": "Colombia", "lat": 10.3538, "lng": -75.4984, "windSpeed": 2.8, "waveHeight": 0.9, "temperature": 28},
    {"id": "36", "name": "Pfeiffer Beach", "country": "United States", "lat": 36.2396, "lng": -121.7773, "windSpeed": 3.5, "waveHeight": 1.3, "temperature": 17},
    {"id": "37", "name": "Canggu", "country": "Indonesia", "lat": -8.6426, "lng": 115.1386, "windSpeed": 4.3, "waveHeight": 1.7, "temperature": 29},
    {"id": "38", "name": "El Nido (Palawan)", "country": "Philippines", "lat": 11.2028, "lng": 119.3816, "windSpeed": 2.5, "waveHeight": 0.6, "temperature": 30},
    {"id": "39", "name": "Anse Source d'Argent", "country": "Seychelles", "lat": -4.3570, "lng": 55.8294, "windSpeed": 3.0, "waveHeight": 0.5, "temperature": 29},
    {"id": "40", "name": "Grace Bay", "country": "Turks and Caicos Islands", "lat": 21.7750, "lng": -72.1650, "windSpeed": 3.2, "waveHeight": 0.7, "temperature": 28},
    {"id": "41", "name": "Seven Mile Beach", "country": "Cayman Islands", "lat": 19.3133, "lng": -81.3800, "windSpeed": 3.0, "waveHeight": 0.6, "temperature": 28},
    {"id": "42", "name": "Lanikai Beach", "country": "United States", "lat": 21.3936, "lng": -157.7120, "windSpeed": 3.5, "waveHeight": 0.8, "temperature": 27},
    {"id": "43", "name": "Playa Paraiso", "country": "Cuba", "lat": 22.6333, "lng": -78.9333, "windSpeed": 2.8, "waveHeight": 0.7, "temperature": 29},
    {"id": "44", "name": "Clifton Beaches", "country": "South Africa", "lat": -34.0104, "lng": 18.3838, "windSpeed": 5.5, "waveHeight": 1.5, "temperature": 19},
    {"id": "45", "name": "Elafonissi", "country": "Greece", "lat": 35.2600, "lng": 23.5300, "windSpeed": 3.0, "waveHeight": 0.6, "temperature": 24},
    {"id": "46", "name": "Navagio (Shipwreck)", "country": "Greece", "lat": 37.8596, "lng": 20.6243, "windSpeed": 3.2, "waveHeight": 0.7, "temperature": 25},
    {"id": "47", "name": "Sveti Stefan (Becici)", "country": "Montenegro", "lat": 42.2636, "lng": 18.9341, "windSpeed": 3.5, "waveHeight": 0.8, "temperature": 23},
    {"id": "48", "name": "Brighton Beach (Australia)", "country": "Australia", "lat": -37.9136, "lng": 144.9859, "windSpeed": 4.0, "waveHeight": 0.9, "temperature": 20},
    {"id": "49", "name": "Akumal (Riviera Maya)", "country": "Mexico", "lat": 20.3574, "lng": -87.3195, "windSpeed": 2.6, "waveHeight": 0.7, "temperature": 29},
    {"id": "50", "name": "Luskentyre Sands", "country": "United Kingdom", "lat": 57.9123, "lng": -6.5861, "windSpeed": 7.5, "waveHeight": 2.5, "temperature": 12},
]

# Additional Middle East, Russia and nearby beaches
BEACHES.extend([
    {"id": "51", "name": "Jumeirah Beach (JBR)", "country": "United Arab Emirates", "lat": 25.0780, "lng": 55.1376, "windSpeed": 3.5, "waveHeight": 0.8, "temperature": 32},
    {"id": "52", "name": "Kite Beach", "country": "United Arab Emirates", "lat": 25.2000, "lng": 55.2636, "windSpeed": 4.5, "waveHeight": 1.0, "temperature": 33},
    {"id": "53", "name": "Saadiyat Beach", "country": "United Arab Emirates", "lat": 24.5333, "lng": 54.4209, "windSpeed": 3.0, "waveHeight": 0.7, "temperature": 31},
    {"id": "54", "name": "Corniche Beach", "country": "United Arab Emirates", "lat": 24.4667, "lng": 54.3667, "windSpeed": 3.2, "waveHeight": 0.6, "temperature": 31},
    {"id": "55", "name": "Katara Beach", "country": "Qatar", "lat": 25.3087, "lng": 51.5310, "windSpeed": 3.1, "waveHeight": 0.6, "temperature": 34},
    {"id": "56", "name": "The Pearl / West Bay beach", "country": "Qatar", "lat": 25.3568, "lng": 51.4766, "windSpeed": 2.8, "waveHeight": 0.5, "temperature": 33},
    {"id": "57", "name": "Qurum Beach", "country": "Oman", "lat": 23.6084, "lng": 58.5539, "windSpeed": 2.6, "waveHeight": 0.6, "temperature": 31},
    {"id": "58", "name": "Kish Island Beach", "country": "Iran", "lat": 26.5325, "lng": 53.9800, "windSpeed": 3.0, "waveHeight": 0.7, "temperature": 30},
    {"id": "59", "name": "Bandar-e Anzali (Caspian)", "country": "Iran", "lat": 37.4716, "lng": 49.4464, "windSpeed": 4.0, "waveHeight": 0.5, "temperature": 22},
    {"id": "60", "name": "Gordon (Tel Aviv)", "country": "Israel", "lat": 32.0808, "lng": 34.7735, "windSpeed": 3.0, "waveHeight": 0.7, "temperature": 27},
    {"id": "61", "name": "Herzliya Beach", "country": "Israel", "lat": 32.1667, "lng": 34.8403, "windSpeed": 3.1, "waveHeight": 0.7, "temperature": 26},
    {"id": "62", "name": "Eilat North Beach", "country": "Israel", "lat": 29.5580, "lng": 34.9482, "windSpeed": 2.0, "waveHeight": 0.3, "temperature": 30},
    {"id": "63", "name": "Sidon (Saida)", "country": "Lebanon", "lat": 33.5600, "lng": 35.3750, "windSpeed": 3.5, "waveHeight": 0.9, "temperature": 25},
    {"id": "64", "name": "Ramlet al-Baida (Beirut)", "country": "Lebanon", "lat": 33.8886, "lng": 35.4786, "windSpeed": 3.2, "waveHeight": 0.6, "temperature": 26},
    {"id": "65", "name": "Konyaaltı (Antalya)", "country": "Turkey", "lat": 36.8841, "lng": 30.6896, "windSpeed": 3.5, "waveHeight": 0.9, "temperature": 28},
    {"id": "66", "name": "Gumbet (Bodrum)", "country": "Turkey", "lat": 37.0369, "lng": 27.4238, "windSpeed": 3.8, "waveHeight": 0.8, "temperature": 27},
    {"id": "67", "name": "Oludeniz (Blue Lagoon)", "country": "Turkey", "lat": 36.5489, "lng": 29.1246, "windSpeed": 3.0, "waveHeight": 0.4, "temperature": 26},
    {"id": "68", "name": "Shikhov (Baku)", "country": "Azerbaijan", "lat": 40.3669, "lng": 49.8093, "windSpeed": 4.5, "waveHeight": 0.8, "temperature": 24},
    {"id": "69", "name": "Riviera (Sochi)", "country": "Russia", "lat": 43.5854, "lng": 39.7231, "windSpeed": 3.8, "waveHeight": 0.9, "temperature": 23},
    {"id": "70", "name": "Adler Beach", "country": "Russia", "lat": 43.4333, "lng": 39.9236, "windSpeed": 3.6, "waveHeight": 0.8, "temperature": 22},
    {"id": "71", "name": "Anapa Beach", "country": "Russia", "lat": 44.8956, "lng": 37.3164, "windSpeed": 4.0, "waveHeight": 1.0, "temperature": 24},
    {"id": "72", "name": "Gelendzhik Beach", "country": "Russia", "lat": 44.5619, "lng": 38.0761, "windSpeed": 4.2, "waveHeight": 1.1, "temperature": 23},
    {"id": "73", "name": "Yeysk (Azov Sea)", "country": "Russia", "lat": 46.7122, "lng": 38.2697, "windSpeed": 4.5, "waveHeight": 0.9, "temperature": 25},
    {"id": "74", "name": "Yalta (Crimea)", "country": "Crimea", "lat": 44.5034, "lng": 34.1628, "windSpeed": 3.5, "waveHeight": 0.7, "temperature": 24},
    {"id": "75", "name": "Eagle's Nest (Vladivostok)", "country": "Russia", "lat": 43.1539, "lng": 131.9213, "windSpeed": 5.0, "waveHeight": 1.3, "temperature": 19},
    {"id": "76", "name": "Kish / Qeshm alternate beaches", "country": "Iran", "lat": 26.5777, "lng": 53.9603, "windSpeed": 3.0, "waveHeight": 0.6, "temperature": 31},
])

# Add Jordan sample so clicking Jordan will show at least one beach
BEACHES.append({
    "id": "143",
    "name": "Aqaba Beach",
    "country": "Jordan",
    "lat": 29.5260,
    "lng": 35.0070,
    "windSpeed": 2.8,
    "waveHeight": 0.5,
    "temperature": 31,
})


# Deduplicate BEACHES by (country, name) and by close coordinates, preserving first occurrence.
def _dedupe_beaches(beaches):
    seen_names = set()
    seen_coords = set()
    unique = []
    for b in beaches:
        name = (b.get('name') or '').strip().lower()
        country = (b.get('country') or '').strip().lower()
        # round coordinates to 4 decimal places for near-duplicate detection
        try:
            lat = round(float(b.get('lat', 0.0)), 4)
            lng = round(float(b.get('lng', 0.0)), 4)
        except Exception:
            lat = 0.0
            lng = 0.0
        name_key = (country, name) if country or name else None
        coord_key = (lat, lng)
        duplicate = False
        if name_key and name_key in seen_names:
            duplicate = True
        if coord_key in seen_coords:
            duplicate = True
        if not duplicate:
            unique.append(b)
            if name_key:
                seen_names.add(name_key)
            seen_coords.add(coord_key)
    # ensure unique numeric ids
    for idx, b in enumerate(unique, start=1):
        b['id'] = str(idx)
    return unique

# Run dedupe now that all beaches (manual + generated) are present
BEACHES = _dedupe_beaches(BEACHES)


# More countries - add one or two representative beaches per country
BEACHES.extend([
    {"id": "89", "name": "Yalong Bay, Sanya", "country": "China", "lat": 18.2430, "lng": 109.7480, "windSpeed": 3.0, "waveHeight": 0.8, "temperature": 29},
    {"id": "90", "name": "Shirahama Beach", "country": "Japan", "lat": 33.6786, "lng": 135.3447, "windSpeed": 4.0, "waveHeight": 1.1, "temperature": 24},
    {"id": "91", "name": "Calangute Beach (Goa)", "country": "India", "lat": 15.4909, "lng": 73.8165, "windSpeed": 3.5, "waveHeight": 0.9, "temperature": 30},
    {"id": "92", "name": "Clifton Beach (Karachi)", "country": "Pakistan", "lat": 24.8200, "lng": 67.0369, "windSpeed": 4.0, "waveHeight": 0.7, "temperature": 28},
    {"id": "93", "name": "Unawatuna Beach", "country": "Sri Lanka", "lat": 6.0167, "lng": 80.2497, "windSpeed": 3.2, "waveHeight": 0.9, "temperature": 29},
    {"id": "94", "name": "Hulhumalé Beach", "country": "Maldives", "lat": 4.1916, "lng": 73.5361, "windSpeed": 3.0, "waveHeight": 0.6, "temperature": 30},
    {"id": "95", "name": "Huk, Oslo", "country": "Norway", "lat": 59.9084, "lng": 10.7083, "windSpeed": 5.0, "waveHeight": 0.8, "temperature": 14},
    {"id": "96", "name": "Skanör Beach", "country": "Sweden", "lat": 55.4046, "lng": 12.8409, "windSpeed": 4.5, "waveHeight": 0.7, "temperature": 16},
    {"id": "97", "name": "Amager Strandpark", "country": "Denmark", "lat": 55.6540, "lng": 12.6417, "windSpeed": 4.3, "waveHeight": 0.6, "temperature": 15},
    {"id": "98", "name": "Sylt (Westerland)", "country": "Germany", "lat": 51.0014, "lng": 8.4272, "windSpeed": 5.5, "waveHeight": 1.2, "temperature": 13},
    {"id": "99", "name": "Agadir Beach", "country": "Morocco", "lat": 30.4278, "lng": -9.5980, "windSpeed": 4.0, "waveHeight": 1.0, "temperature": 25},
    {"id": "100", "name": "Hammamet Beach", "country": "Tunisia", "lat": 36.4000, "lng": 10.6167, "windSpeed": 3.5, "waveHeight": 0.8, "temperature": 26},
    {"id": "101", "name": "Tipasa Coast", "country": "Algeria", "lat": 36.5900, "lng": 2.4500, "windSpeed": 3.8, "waveHeight": 0.9, "temperature": 23},
    {"id": "102", "name": "Sharm el Sheikh", "country": "Egypt", "lat": 27.9158, "lng": 34.3299, "windSpeed": 3.2, "waveHeight": 0.5, "temperature": 28},
    {"id": "103", "name": "Mar del Plata", "country": "Argentina", "lat": -38.0055, "lng": -57.5426, "windSpeed": 4.0, "waveHeight": 1.1, "temperature": 18},
    {"id": "104", "name": "Viña del Mar", "country": "Chile", "lat": -33.0153, "lng": -71.5516, "windSpeed": 4.2, "waveHeight": 0.9, "temperature": 17},
    {"id": "105", "name": "Máncora", "country": "Peru", "lat": -4.1036, "lng": -81.0711, "windSpeed": 3.5, "waveHeight": 1.0, "temperature": 27},
    {"id": "106", "name": "Punta del Este", "country": "Uruguay", "lat": -34.9671, "lng": -54.9589, "windSpeed": 4.5, "waveHeight": 1.2, "temperature": 20},
    {"id": "107", "name": "Playa Venao", "country": "Panama", "lat": 7.8019, "lng": -80.5633, "windSpeed": 3.0, "waveHeight": 1.1, "temperature": 28},
    {"id": "108", "name": "Tamarindo", "country": "Costa Rica", "lat": 10.2998, "lng": -85.8389, "windSpeed": 3.8, "waveHeight": 1.0, "temperature": 28},
    {"id": "109", "name": "Seven Mile (Negril)", "country": "Jamaica", "lat": 18.2683, "lng": -78.3470, "windSpeed": 3.2, "waveHeight": 0.8, "temperature": 29},
    {"id": "110", "name": "Maracas Bay", "country": "Trinidad and Tobago", "lat": 10.6858, "lng": -61.5301, "windSpeed": 4.0, "waveHeight": 1.1, "temperature": 28},
    {"id": "111", "name": "Nha Trang", "country": "Vietnam", "lat": 12.2388, "lng": 109.1967, "windSpeed": 3.0, "waveHeight": 0.7, "temperature": 30},
    {"id": "112", "name": "Piha Beach", "country": "New Zealand", "lat": -36.9833, "lng": 174.5600, "windSpeed": 5.0, "waveHeight": 1.5, "temperature": 16},
])

# Batch add more beaches (widen country coverage and add multiple per country)
BEACHES.extend([
    {"id": "113", "name": "Venice (Lido)", "country": "Italy", "lat": 45.4333, "lng": 12.3667, "windSpeed": 3.0, "waveHeight": 0.5, "temperature": 22},
    {"id": "114", "name": "Amalfi Coast (Marina Grande)", "country": "Italy", "lat": 40.6333, "lng": 14.6020, "windSpeed": 3.2, "waveHeight": 0.6, "temperature": 24},
    {"id": "115", "name": "Rimini", "country": "Italy", "lat": 44.0600, "lng": 12.5690, "windSpeed": 4.0, "waveHeight": 0.9, "temperature": 21},
    {"id": "116", "name": "Barceloneta", "country": "Spain", "lat": 41.3781, "lng": 2.1896, "windSpeed": 3.5, "waveHeight": 0.7, "temperature": 23},
    {"id": "117", "name": "Zandvoort", "country": "Netherlands", "lat": 52.3860, "lng": 4.5336, "windSpeed": 5.0, "waveHeight": 0.8, "temperature": 16},
    {"id": "118", "name": "De Panne", "country": "Belgium", "lat": 51.0778, "lng": 2.5883, "windSpeed": 4.8, "waveHeight": 0.7, "temperature": 15},
    {"id": "119", "name": "Langkawi (Pantai Cenang)", "country": "Malaysia", "lat": 6.3500, "lng": 99.8500, "windSpeed": 3.0, "waveHeight": 0.6, "temperature": 29},
    {"id": "120", "name": "Perhentian Kecil", "country": "Malaysia", "lat": 5.9147, "lng": 102.7189, "windSpeed": 3.2, "waveHeight": 0.5, "temperature": 28},
    {"id": "121", "name": "Sentosa (Palawan Beach)", "country": "Singapore", "lat": 1.2494, "lng": 103.8303, "windSpeed": 3.0, "waveHeight": 0.4, "temperature": 30},
    {"id": "122", "name": "Mirissa", "country": "Sri Lanka", "lat": 5.9484, "lng": 80.4540, "windSpeed": 3.4, "waveHeight": 0.9, "temperature": 29},
    {"id": "123", "name": "Boracay (White Beach)", "country": "Philippines", "lat": 11.9674, "lng": 121.9246, "windSpeed": 3.0, "waveHeight": 0.6, "temperature": 30},
    {"id": "124", "name": "Coney Island Beach", "country": "United States", "lat": 40.5749, "lng": -73.9850, "windSpeed": 4.0, "waveHeight": 0.8, "temperature": 20},
    {"id": "125", "name": "Rehoboth Beach", "country": "United States", "lat": 38.7086, "lng": -75.0760, "windSpeed": 3.6, "waveHeight": 0.7, "temperature": 22},
    {"id": "126", "name": "Outer Banks (Nags Head)", "country": "United States", "lat": 35.9368, "lng": -75.6110, "windSpeed": 5.0, "waveHeight": 1.5, "temperature": 19},
    {"id": "127", "name": "Byron Bay", "country": "Australia", "lat": -28.6474, "lng": 153.6020, "windSpeed": 4.5, "waveHeight": 1.2, "temperature": 22},
    {"id": "128", "name": "Noosa Main Beach", "country": "Australia", "lat": -26.3964, "lng": 153.0918, "windSpeed": 3.8, "waveHeight": 0.9, "temperature": 23},
    {"id": "129", "name": "Plage de la Baule", "country": "France", "lat": 47.2925, "lng": -2.3946, "windSpeed": 3.5, "waveHeight": 0.6, "temperature": 19},
    {"id": "130", "name": "Biarritz (Grande Plage)", "country": "France", "lat": 43.4800, "lng": -1.5586, "windSpeed": 5.0, "waveHeight": 1.8, "temperature": 20},
    {"id": "131", "name": "Diani Beach", "country": "Kenya", "lat": -4.2986, "lng": 39.5718, "windSpeed": 4.0, "waveHeight": 0.9, "temperature": 27},
    {"id": "132", "name": "Zanzibar (Nungwi)", "country": "Tanzania", "lat": -5.7890, "lng": 39.3566, "windSpeed": 3.5, "waveHeight": 0.8, "temperature": 28},
    {"id": "133", "name": "Tofo Beach", "country": "Mozambique", "lat": -23.8600, "lng": 35.5430, "windSpeed": 4.5, "waveHeight": 1.3, "temperature": 25},
    {"id": "134", "name": "Lagos (Barra Beach)", "country": "Nigeria", "lat": 6.4597, "lng": 3.3872, "windSpeed": 3.2, "waveHeight": 0.6, "temperature": 27},
    {"id": "135", "name": "Jumeirah (additional)", "country": "United Arab Emirates", "lat": 25.1800, "lng": 55.2100, "windSpeed": 3.3, "waveHeight": 0.7, "temperature": 33},
    {"id": "136", "name": "Alexandria (Mamoura)", "country": "Egypt", "lat": 31.2001, "lng": 29.9187, "windSpeed": 3.0, "waveHeight": 0.6, "temperature": 24},
    {"id": "137", "name": "Haulover Beach", "country": "United States", "lat": 25.9023, "lng": -80.1235, "windSpeed": 3.6, "waveHeight": 0.9, "temperature": 28},
    {"id": "138", "name": "Playa Blanca (Aruba)", "country": "Aruba", "lat": 12.5094, "lng": -70.0420, "windSpeed": 3.0, "waveHeight": 0.5, "temperature": 29},
    {"id": "139", "name": "Elafonissi (additional)", "country": "Greece", "lat": 35.2560, "lng": 23.5330, "windSpeed": 3.0, "waveHeight": 0.5, "temperature": 24},
    {"id": "140", "name": "Okitipupa Shore", "country": "Nigeria", "lat": 5.0244, "lng": 5.1737, "windSpeed": 3.1, "waveHeight": 0.6, "temperature": 27},
    {"id": "141", "name": "Santa Catarina (Floripa)", "country": "Brazil", "lat": -27.5949, "lng": -48.5477, "windSpeed": 4.2, "waveHeight": 1.1, "temperature": 22},
    {"id": "142", "name": "Sihanoukville (Ochheuteal)", "country": "Cambodia", "lat": 10.6222, "lng": 103.5230, "windSpeed": 3.2, "waveHeight": 0.6, "temperature": 29},
])


# Auto-generate deterministic placeholder beaches until we have 1000 total entries.
# Place generated beaches near existing same-country samples when available,
# otherwise fall back to a deterministic global distribution.
if len(BEACHES) < 1000:
    extra_countries = [
        "United States","United Kingdom","Canada","Australia","Brazil","Mexico","France","Spain","Italy","Germany",
        "India","China","Japan","Russia","South Africa","Egypt","Turkey","Greece","Norway","Sweden",
        "Denmark","Netherlands","Portugal","Ireland","Poland","Chile","Peru","Argentina","Colombia","Venezuela",
        "Nigeria","Kenya","Morocco","Tunisia","Algeria","Israel","Iran","Saudi Arabia","United Arab Emirates","Qatar",
        "Oman","Indonesia","Philippines","Malaysia","Thailand","Vietnam","New Zealand","Finland","Iceland","Estonia",
        "Latvia","Lithuania","Belgium","Austria","Czech Republic","Hungary","Romania","Bulgaria","Croatia","Slovenia",
        "Serbia","Montenegro","Bosnia and Herzegovina","Albania","North Macedonia","Kosovo","Ukraine","Belarus","Kazakhstan","Cambodia"
    ]

    # build a mapping of country -> sample coordinates from existing beaches
    country_samples = {}
    for b in BEACHES:
        c = b.get('country')
        if c and 'lat' in b and 'lng' in b:
            country_samples.setdefault(c, []).append((b['lat'], b['lng']))

    start = len(BEACHES) + 1
    for i in range(start, 1001):
        country = extra_countries[(i - 1) % len(extra_countries)]

        if country in country_samples and country_samples[country]:
            # pick a deterministic sample location for this country
            samples = country_samples[country]
            base_lat, base_lng = samples[(i - 1) % len(samples)]
            # create a small deterministic jitter around base
            jitter_lat = (((i * 17) % 100) / 10000.0) * (1 if ((i // 3) % 2 == 0) else -1) * 0.5
            jitter_lng = (((i * 29) % 100) / 10000.0) * (1 if ((i // 5) % 2 == 0) else -1) * 0.5
            lat = base_lat + jitter_lat
            lng = base_lng + jitter_lng
        else:
            # deterministic lat/lng spread across globe as fallback
            lat = ((i * 37) % 180) - 90 + (((i % 10) - 5) / 100.0)
            lng = ((i * 97) % 360) - 180 + (((i % 7) - 3) / 100.0)

        wind = round(2.0 + ((i * 3) % 6) * 0.5, 1)
        wave = round(0.2 + ((i * 7) % 15) * 0.1, 1)
        temp = 10 + ((i * 5) % 30)
        BEACHES.append({
            "id": str(i),
            "name": f"Generated Beach {i}",
            "country": country,
            "lat": lat,
            "lng": lng,
            "windSpeed": wind,
            "waveHeight": wave,
            "temperature": temp,
        })

# Finnish beaches
BEACHES.extend([
    {"id": "77", "name": "Hietaniemi (Hietsu), Helsinki, Finland", "lat": 60.1695, "lng": 24.9504, "windSpeed": 3.0, "waveHeight": 0.4, "temperature": 16},
    {"id": "78", "name": "Aurinkolahti, Helsinki, Finland", "country": "Finland", "lat": 60.1699, "lng": 25.0644, "windSpeed": 3.2, "waveHeight": 0.5, "temperature": 16},
    {"id": "79", "name": "Pihlajasaari, Helsinki, Finland", "country": "Finland", "lat": 60.1406, "lng": 25.0244, "windSpeed": 2.8, "waveHeight": 0.3, "temperature": 15},
    {"id": "80", "name": "Yyteri Beach, Pori, Finland", "country": "Finland", "lat": 61.5633, "lng": 21.5170, "windSpeed": 4.0, "waveHeight": 1.0, "temperature": 17},
    {"id": "81", "name": "Kalajoki Sand Dunes, Finland", "country": "Finland", "lat": 64.2493, "lng": 23.9250, "windSpeed": 5.0, "waveHeight": 1.2, "temperature": 14},
    {"id": "82", "name": "Hanko (Tulliniemi) Beach, Finland", "country": "Finland", "lat": 59.8297, "lng": 22.9566, "windSpeed": 4.0, "waveHeight": 0.9, "temperature": 18},
    {"id": "83", "name": "Naantali / Ruissalo, Finland", "country": "Finland", "lat": 60.4556, "lng": 21.9603, "windSpeed": 3.1, "waveHeight": 0.5, "temperature": 17},
    # Canadian beaches
    {"id": "84", "name": "Kitsilano Beach", "country": "Canada", "lat": 49.2756, "lng": -123.1558, "windSpeed": 3.5, "waveHeight": 0.7, "temperature": 18},
    {"id": "85", "name": "English Bay", "country": "Canada", "lat": 49.2886, "lng": -123.1400, "windSpeed": 3.8, "waveHeight": 0.6, "temperature": 17},
    {"id": "86", "name": "Wasaga Beach", "country": "Canada", "lat": 44.5178, "lng": -80.0203, "windSpeed": 3.0, "waveHeight": 0.5, "temperature": 20},
    {"id": "87", "name": "Long Beach (Tofino)", "country": "Canada", "lat": 49.1520, "lng": -125.9095, "windSpeed": 5.0, "waveHeight": 1.8, "temperature": 15},
    {"id": "88", "name": "Parlee Beach", "country": "Canada", "lat": 46.1083, "lng": -64.7833, "windSpeed": 3.2, "waveHeight": 0.6, "temperature": 22},
])
