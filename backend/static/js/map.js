(function(){
  const center = [20.0, 0.0];

  const map = L.map('map').setView(center, 2);
  // Use Carto Voyager tiles (English labels) for more consistent English UI
  L.tileLayer('https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}.png', {
    attribution: '&copy; OpenStreetMap contributors & Carto',
    subdomains: 'abcd'
  }).addTo(map);

  function colorForRisk(r){
    if(r === 'Low') return '#10b981';
    if(r === 'Medium') return '#f59e0b';
    return '#ef4444';
  }

  function radiusForRisk(r){
    // reduced marker sizes for less visual clutter
    return r === 'High' ? 8 : r === 'Medium' ? 6 : 4;
  }

  const infoPanel = document.getElementById('info-panel');
  const infoClose = document.getElementById('info-close');
  const infoName = document.getElementById('info-name');
  const infoExplanation = document.getElementById('info-explanation');
  const infoWind = document.getElementById('info-wind');
  const infoWaves = document.getElementById('info-waves');
  const infoTemp = document.getElementById('info-temp');
  const infoSafety = document.getElementById('info-safety');
  const infoSafetyText = document.getElementById('info-safety-text');
  const selectedCountryEl = document.getElementById('selected-country');
  const selectedCountryName = document.getElementById('selected-country-name');
  const clearSelectionBtn = document.getElementById('clear-selection');

  function showInfo(b){
    infoName.textContent = b.name;
    infoExplanation.textContent = b.explanation || '';
    infoWind.textContent = b.windSpeed;
    infoWaves.textContent = b.waveHeight;
    infoTemp.textContent = b.temperature;
    infoSafety.style.width = (b.safetyScore || 0) + '%';
    infoSafetyText.textContent = (b.safetyScore || 0) + '/100';
    infoPanel.classList.remove('hidden');
  }

  infoClose.addEventListener('click', function(){ infoPanel.classList.add('hidden'); });

  function clearSelection(){
    markersLayer.clearLayers();
    try{ if(countryLayer) countryLayer.eachLayer(l => countryLayer.resetStyle(l)); }catch(e){}
    if(selectedCountryEl){ selectedCountryEl.classList.add('hidden'); }
    window.__lastSelectedCountry = null;
    window.__lastSelectedBBox = null;
  }
  clearSelectionBtn && clearSelectionBtn.addEventListener('click', clearSelection);

  let markersLayer = L.layerGroup().addTo(map);

  // small vertical allowance used when locking
  // increase pad so users can still move a bit vertically without snapping
  const latPad = 0.5; // degrees latitude

  // allow vertical movement when zoomed in beyond this threshold
  const ZOOM_UNLOCK_THRESHOLD = 6;

  function updateVerticalLock(){
    const z = map.getZoom();
    if(z >= ZOOM_UNLOCK_THRESHOLD){
      // unlock vertical movement
      try{ map.setMaxBounds(null); }catch(e){}
    }else{
      // lock to narrow latitude band around the current center latitude
      const c = map.getCenter();
      const lockedBounds = [[c.lat - latPad, -180], [c.lat + latPad, 180]];
      try{ map.setMaxBounds(lockedBounds); }catch(e){}
    }
  }


  // Fetch beaches for a specific country and render markers
  async function fetchBeachesByCountry(country){
    const bboxParam = arguments.length > 1 && arguments[1] ? arguments[1] : null;
    try{
      let url = `/api/beaches?country=${encodeURIComponent(country)}`;
      if(bboxParam){ url += `&bbox=${encodeURIComponent(bboxParam)}`; }
      // remember last selection for auto-refresh
      window.__lastSelectedCountry = country;
      window.__lastSelectedBBox = bboxParam || null;
      const res = await fetch(url);
      if(!res.ok) throw new Error('Fetch failed');
      const list = await res.json();
      markersLayer.clearLayers();
      if(list.length === 0){
        // no beaches found for country
      }
      const boundsArr = [];
      list.forEach(b => {
        const marker = L.circleMarker([b.lat, b.lng], { color: colorForRisk(b.risk), radius: radiusForRisk(b.risk), fillOpacity: 0.85 });
        marker.on('click', () => showInfo(b));
        // richer popup with risk badge and safety bar
        const badgeClass = b.risk === 'Low' ? 'badge-low' : b.risk === 'Medium' ? 'badge-med' : 'badge-high';
        const popupHtml = `<span class="popup-badge ${badgeClass}">${b.risk}</span><strong>${b.name}</strong><br/>Wind: ${b.windSpeed} m/s — Waves: ${b.waveHeight} m<br/><div class="popup-safety"><div class="popup-safety-fill" style="width:${(b.safetyScore||0)}%"></div></div> <small> ${(b.safetyScore||0)}/100</small>`;
        marker.bindPopup(popupHtml);
        marker.on('mouseover', function(){ this.openPopup(); });
        marker.on('mouseout', function(){ this.closePopup(); });
        marker.addTo(markersLayer);
        boundsArr.push([b.lat, b.lng]);
      });
      // fit map to markers if we have any
      if(boundsArr.length){
        try{
          // temporarily clear maxBounds so fitBounds can set view normally
          try{ map.setMaxBounds(null); }catch(e){}
          map.fitBounds(boundsArr, { padding: [50,50] });
          // reapply vertical-lock after a short delay to avoid snapping during fit
          setTimeout(updateVerticalLock, 700);
        }catch(e){}
      }
      // update last-updated timestamp
      const tsEl = document.getElementById('last-updated');
      if(tsEl){
        const now = new Date();
        tsEl.textContent = 'Last update: ' + now.toLocaleString();
      }

      // update selected-country UI
      if(selectedCountryEl){
        selectedCountryName.textContent = `${country} — ${list.length} beaches`;
        selectedCountryEl.classList.remove('hidden');
      }
    }catch(e){
      console.error('Error loading beaches by country', e);
    }
  }

  // Only update vertical lock on zoom; do not auto-fetch by movement.
  map.on('zoomend', updateVerticalLock);

  // automatic refresh every 20 minutes when a selection exists
  const AUTO_REFRESH_MS = 20 * 60 * 1000;
  setInterval(function(){
    // if a country was previously selected, refresh it
    if(window.__lastSelectedCountry){ fetchBeachesByCountry(window.__lastSelectedCountry, window.__lastSelectedBBox); }
  }, AUTO_REFRESH_MS);

  // Load a GeoJSON country layer and make countries clickable on the map
  let countryLayer = null;
  async function loadCountryGeoJSON(){
    try{
      // using a public GeoJSON of countries (small/medium size)
      const url = 'https://raw.githubusercontent.com/datasets/geo-countries/master/data/countries.geojson';
      const res = await fetch(url);
      if(!res.ok) throw new Error('Failed to fetch country geojson');
      const gj = await res.json();
      countryLayer = L.geoJSON(gj, {
        style: function(){ return { color: '#1e40af', weight: 1, fillOpacity: 0.0 }; },
        onEachFeature: function(feature, layer){
          const name = feature.properties.ADMIN || feature.properties.NAME || feature.properties.name;
          // hover highlight (no tooltip box)
          layer.on('mouseover', function(){
            layer.setStyle({ fillOpacity: 0.06, weight: 1 });
          });
          layer.on('mouseout', function(){
            try{ countryLayer.resetStyle(layer); }catch(e){}
          });
          layer.on('click', function(e){
            // clear styles from previous selection
            try{ countryLayer.eachLayer(l => countryLayer.resetStyle(l)); }catch(e){}
            // visually highlight selected country with a subtle fill
            layer.setStyle({ fillColor: '#1e40af', fillOpacity: 0.12, weight: 1 });
            const countryName = name;
            // clear max bounds so fitBounds works, then reapply
            try{ map.setMaxBounds(null); }catch(e){}
            const b = layer.getBounds();
            const bboxParam = `${b.getWest()},${b.getSouth()},${b.getEast()},${b.getNorth()}`;
            try{ map.fitBounds(b, { padding: [40,40] }); }catch(e){}
            updateVerticalLock();
            // fetch beaches for this country
            fetchBeachesByCountry(countryName, bboxParam);
          });
        }
      }).addTo(map);
    }catch(e){ console.error('Error loading country GeoJSON', e); }
  }

  // initial vertical lock setup and load clickable country layer
  updateVerticalLock();
  loadCountryGeoJSON();
})();
