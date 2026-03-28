from flask import Flask, render_template, jsonify, request
from data.beaches import BEACHES
from utils.risk import calculate_risk, safety_score, generate_explanation
import math

app = Flask(__name__, static_folder='static', template_folder='templates')


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/beaches')
def api_beaches():
    # Accept bbox parameter as minLng,minLat,maxLng,maxLat or country param
    country = request.args.get('country')
    bbox = request.args.get('bbox')
    bbox_vals = None
    if bbox:
        try:
            min_lng, min_lat, max_lng, max_lat = map(float, bbox.split(','))
            bbox_vals = (min_lng, min_lat, max_lng, max_lat)
        except Exception:
            return jsonify({'error': 'invalid bbox'}), 400

    if country:
        c = country.strip().lower()
        def country_matches(bc):
            bc = (bc or '').strip().lower()
            return (c and bc and (c in bc or bc in c))
        # If bbox provided, restrict country results to items inside the bbox
        if bbox_vals:
            min_lng, min_lat, max_lng, max_lat = bbox_vals
            selection = [b for b in BEACHES if country_matches(b.get('country')) and (min_lat <= b['lat'] <= max_lat and min_lng <= b['lng'] <= max_lng)]
        else:
            selection = [b for b in BEACHES if country_matches(b.get('country'))]
    elif not bbox_vals:
        # Return all (limited) if no bbox provided
        selection = BEACHES
    else:
        min_lng, min_lat, max_lng, max_lat = bbox_vals
        selection = [b for b in BEACHES if (min_lat <= b['lat'] <= max_lat and min_lng <= b['lng'] <= max_lng)]

    # If country requested but fewer than MIN_BEACHES, do not add beaches from other countries.
    # Only use additional beaches that are annotated with the same country (if any within bbox).
    MIN_BEACHES = 5
    if country and len(selection) < MIN_BEACHES:
        supplements = []
        if bbox_vals:
            min_lng, min_lat, max_lng, max_lat = bbox_vals
            # only consider beaches inside bbox that also match the country (tolerant match)
            def country_matches(bc):
                bc = (bc or '').strip().lower()
                c = country.strip().lower()
                return (c and bc and (c in bc or bc in c))
            supplements = [b for b in BEACHES if (min_lat <= b['lat'] <= max_lat and min_lng <= b['lng'] <= max_lng) and country_matches(b.get('country')) and b not in selection]
        # append up to MIN_BEACHES but only from same-country supplements
        needed = MIN_BEACHES - len(selection)
        if supplements:
            selection = selection + supplements[:needed]
        # otherwise, leave selection as-is (do not pull from adjacent countries)

    beaches_out = []
    for b in selection:
        risk = calculate_risk(b['windSpeed'], b['waveHeight'])
        score = safety_score(b['windSpeed'], b['waveHeight'])
        explanation = generate_explanation(risk, b['windSpeed'], b['waveHeight'])
        out = dict(b)
        out.update({'risk': risk, 'safetyScore': score, 'explanation': explanation})
        beaches_out.append(out)

    return jsonify(beaches_out)


@app.route('/api/countries')
def api_countries():
    # return unique country list from BEACHES
    countries = sorted({(b.get('country') or '').strip() for b in BEACHES if b.get('country')})
    return jsonify(countries)


if __name__ == '__main__':
    app.run(debug=True)
