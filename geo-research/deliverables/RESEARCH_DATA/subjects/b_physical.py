# -*- coding: utf-8 -*-
"""Division B - Physical Geography subject data for
"The Complete Geography Knowledge & University Curriculum" (Indonesian geography education).

Follows the schema contract in data/SCHEMA.md exactly:
one list variable SUBJECTS, each dict with the fixed key set.
"""

SUBJECTS = [
    # ------------------------------------------------------------------ B-01
    {
        "code": "B-01",
        "division": "Physical Geography",
        "title": "Geomorphology (Geomorfologi)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 2-3",
        "credits": "3 SKS",
        "description": (
            "Geomorphology examines the origin, development and spatial arrangement of Earth's landforms "
            "and the endogenic and exogenic processes that shape them across tectonic to Holocene timescales. "
            "The course traces the field's evolution from the Davis cycle of erosion through Penck's "
            "morphological analysis and Hack's dynamic equilibrium to modern quantitative process geomorphology. "
            "Systematic units cover weathering, mass wasting, the fluvial, karst, volcanic, coastal and "
            "aeolian process domains, culminating in denudation chronology, applied geomorphology and land "
            "evaluation. Indonesian examples are central: the karst of Gunung Sewu and Maros-Pangkep, volcanic "
            "cones and calderas of the Ring of Fire, the Parangtritis parabolic dunes, and the coastal plains of "
            "the Sunda and Sahul shelves. Students train in landform interpretation from maps, DEMs and imagery, "
            "and in applying geomorphic analysis to planning and hazard zoning."
        ),
        "objectives": [
            "Explain the scope of geomorphology and its historical development from Davis to process studies.",
            "Differentiate endogenic and exogenic forces and their roles in landform genesis.",
            "Analyse weathering, mass wasting and erosion processes across fluvial, karst, volcanic, coastal and aeolian environments.",
            "Interpret landforms from topographic maps, DEMs and satellite imagery.",
            "Apply geomorphological analysis to land evaluation, spatial planning and hazard zoning in Indonesia.",
        ],
        "prerequisites": ["Basic Earth Science", "Introduction to Physical Geography", "Cartography and Map Interpretation"],
        "topics": [
            {
                "title": "Definition, scope and historical development",
                "subtopics": [
                    "Geomorphology as the study of landforms, processes and histories",
                    "Davis cycle of erosion: youth, maturity, old age",
                    "Penck's morphological analysis and slope replacement",
                    "Hack's dynamic equilibrium and graded time",
                    "Modern process geomorphology and the quantitative revolution",
                ],
            },
            {
                "title": "Endogenic and exogenic forces",
                "subtopics": [
                    "Tectonic uplift, folding, faulting and volcanism",
                    "Gravitational stress and crustal deformation",
                    "Exogenic denudation: weathering, erosion, transport, deposition",
                    "Orders of relief: continents, terranes, local landforms",
                    "Competition between uplift and denudation",
                ],
            },
            {
                "title": "Weathering and mass wasting",
                "subtopics": [
                    "Physical weathering: frost wedging, thermal expansion, salt weathering",
                    "Chemical weathering: hydrolysis, oxidation, carbonation, hydration",
                    "Biological weathering by roots and soil organisms",
                    "Creep, earthflows, slides and rock avalanches",
                    "Talus slopes and slope evolution",
                ],
            },
            {
                "title": "Fluvial landforms and drainage systems",
                "subtopics": [
                    "Valley development, meanders, oxbow lakes",
                    "Floodplains, terraces, alluvial fans, deltas",
                    "Drainage patterns: dendritic, trellis, radial, parallel",
                    "Strahler stream ordering and basin morphometry",
                    "Aggradation and degradation in Indonesian rivers",
                ],
            },
            {
                "title": "Karst geomorphology",
                "subtopics": [
                    "Limestone dissolution and karstification controls",
                    "Dolines, uvalas, poljes and cone karst",
                    "Caves, speleothems and karst hydrology",
                    "Gunung Sewu and Maros-Pangkep karst of Indonesia",
                    "Karst aquifers and groundwater vulnerability",
                ],
            },
            {
                "title": "Volcanic and tectonic landforms",
                "subtopics": [
                    "Stratovolcanoes, cinder cones, shield volcanoes",
                    "Calderas, lava plateaus and the Toba collapse",
                    "Lahar and pyroclastic deposit landforms",
                    "Fault scarps, horsts, grabens and rift valleys",
                    "Ring of Fire landform assemblages of Indonesia",
                ],
            },
            {
                "title": "Coastal and aeolian landforms",
                "subtopics": [
                    "Cliffs, wave-cut platforms and marine terraces",
                    "Beaches, spits, bars and tombolos",
                    "Mangrove coasts and tidal flats",
                    "Dune types and the Parangtritis parabolic dunes",
                    "Monsoon-driven longshore transport",
                ],
            },
            {
                "title": "Denudation chronology and applied geomorphology",
                "subtopics": [
                    "Polycyclic landscapes, planation surfaces, etchplains",
                    "Indonesian geomorphological regions",
                    "Land systems mapping and land evaluation",
                    "Geomorphic surveys for engineering and hazard work",
                    "Quantitative terrain analysis from DEMs",
                ],
            },
        ],
        "concepts": [
            "Endogenic and exogenic forces",
            "Weathering versus erosion",
            "Denudation",
            "Dynamic equilibrium",
            "Graded stream",
            "Karstification",
            "Lahar",
            "Longshore drift",
            "Geomorphic threshold",
            "Peneplain",
            "Land system",
        ],
        "theories": [
            "Davis geographical cycle of erosion",
            "Penck's slope replacement model",
            "Hack dynamic equilibrium model",
            "Magnitude-frequency concept (Wolman and Miller)",
            "Systems approach to geomorphic processes",
        ],
        "applications": [
            "Land evaluation for spatial planning (RTRW)",
            "Landslide and volcanic hazard zoning",
            "Coastal abrasion and engineering surveys",
            "Quarrying and mining environmental assessment",
            "Paleoenvironmental and archaeological reconstruction",
        ],
        "labs": [
            "Topographic map landform interpretation",
            "DEM-derived slope, aspect and curvature analysis",
            "Aerial photo and satellite interpretation of karst and volcanic terrain",
            "Drainage basin morphometry exercise",
        ],
        "fieldwork": [
            "Karst traverse in Gunung Sewu or Gunung Kidul",
            "Volcanic landform survey on Merapi's flanks",
            "Coastal geomorphology transect at Parangtritis or Pangandaran",
        ],
        "software": ["ArcGIS Pro", "QGIS", "SAGA GIS", "Surfer", "Google Earth"],
        "textbooks": [
            "Summerfield, M. A. (1991). Global Geomorphology. Longman.",
            "Selby, M. J. (1985). Earth's Changing Surface. Clarendon Press.",
            "Easterbrook, D. J. (1999). Surface Processes and Landforms. Prentice Hall.",
            "Huggett, R. J. (2016). Fundamentals of Geomorphology. Routledge.",
            "Strahler, A. and Strahler, A. (2006). Introducing Physical Geography. Wiley.",
        ],
        "competencies": [
            "Interpret landforms accurately from maps, DEMs and imagery",
            "Explain process-form relationships across environments",
            "Conduct and document landform field surveys",
            "Apply geomorphic analysis to planning and hazard zoning",
            "Communicate findings in technical geomorphological reports",
        ],
        "advanced": [
            "Quantitative process geomorphology and cosmogenic nuclide dating",
            "Karst hydrogeology and speleology",
            "Volcanic geomorphology and eruption process dynamics",
        ],
    },
    # ------------------------------------------------------------------ B-02
    {
        "code": "B-02",
        "division": "Physical Geography",
        "title": "Meteorology (Meteorologi)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 2-3",
        "credits": "2-3 SKS",
        "description": (
            "Meteorology studies the physical state and dynamic behaviour of the atmosphere and the weather "
            "phenomena it produces. The course proceeds from atmospheric composition and vertical structure "
            "through solar radiation, energy balance, temperature, humidity, condensation and cloud development "
            "to precipitation mechanisms, pressure systems and wind fields. It then analyses air masses, fronts "
            "and mid-latitude cyclones before concentrating on tropical weather: the ITCZ, easterly waves, "
            "tropical cyclones, thunderstorms and monsoon circulation over the Indonesian maritime continent. "
            "Practical units treat surface observation, radiosonde sounding, radar and satellite interpretation, "
            "synoptic coding and forecasting methods, culminating in the role of BMKG in Indonesia's aviation, "
            "marine and early-warning meteorological services."
        ),
        "objectives": [
            "Describe atmospheric composition, structure and the processes controlling weather.",
            "Explain radiation, energy balance and temperature controls.",
            "Analyse humidity, condensation, cloud genera and precipitation mechanisms.",
            "Interpret pressure systems, winds, air masses, fronts and tropical weather systems.",
            "Demonstrate surface observation, synoptic coding and basic forecasting techniques used by BMKG.",
        ],
        "prerequisites": ["Basic Earth Science", "Introduction to Physical Geography", "Basic Physics"],
        "topics": [
            {
                "title": "Atmosphere composition and structure",
                "subtopics": [
                    "Permanent gases, water vapour and aerosols",
                    "Troposphere, stratosphere, mesosphere, thermosphere, exosphere",
                    "Ozone layer and stratospheric protection",
                    "Environmental lapse rate and stability",
                    "Vertical profiles from radiosondes",
                ],
            },
            {
                "title": "Solar radiation and energy balance",
                "subtopics": [
                    "Insolation and the solar constant",
                    "Albedo, scattering and absorption",
                    "Greenhouse effect and net radiation",
                    "Global energy budget and heat transport",
                    "Radiation measurement instruments",
                ],
            },
            {
                "title": "Temperature and its controls",
                "subtopics": [
                    "Latitudinal and altitudinal controls",
                    "Continentality and maritime influence",
                    "Diurnal and annual temperature cycles",
                    "Indonesian equatorial temperature regime",
                    "Isotherm analysis",
                ],
            },
            {
                "title": "Humidity, condensation and clouds",
                "subtopics": [
                    "Vapour pressure, relative humidity, dew point",
                    "Fog, dew and frost formation",
                    "Ten cloud genera and classification",
                    "Adiabatic processes and atmospheric stability",
                    "Cloud observation in the tropics",
                ],
            },
            {
                "title": "Precipitation formation and types",
                "subtopics": [
                    "Collision-coalescence process",
                    "Bergeron ice-crystal process",
                    "Convective, frontal and orographic precipitation",
                    "Rainfall measurement and areal estimation",
                    "Deep convection over the maritime continent",
                ],
            },
            {
                "title": "Pressure and wind systems",
                "subtopics": [
                    "Pressure gradient and Coriolis forces",
                    "Geostrophic and gradient winds",
                    "Land and sea breezes, mountain and katabatic winds",
                    "Monsoon wind reversal",
                    "Wind observation and anemometry",
                ],
            },
            {
                "title": "Air masses, fronts and tropical systems",
                "subtopics": [
                    "Air mass source regions and properties",
                    "Cold, warm and occluded fronts",
                    "Mid-latitude wave cyclones",
                    "Easterly waves and tropical cyclone structure",
                    "Thunderstorms and squall lines",
                ],
            },
            {
                "title": "Observation, forecasting and BMKG",
                "subtopics": [
                    "Surface synoptic stations and SYNOP codes",
                    "Radiosonde and upper-air networks",
                    "Weather radar and satellite imagery",
                    "Forecasting methods: numerical, statistical, nowcasting",
                    "BMKG services and early warning",
                ],
            },
        ],
        "concepts": [
            "Environmental lapse rate",
            "Adiabatic cooling",
            "Dew point",
            "Albedo",
            "Geostrophic wind",
            "Coriolis effect",
            "Air mass",
            "Front",
            "Tropical cyclone",
            "Radiosonde",
            "Nowcasting",
        ],
        "theories": [
            "Geostrophic balance theory",
            "Norwegian cyclone model",
            "Bergeron-Findeisen precipitation process",
            "Air mass and front concept",
            "Chaos theory and ensemble forecasting",
        ],
        "applications": [
            "Aviation and marine weather services",
            "Agrometeorological advisories for farmers",
            "Cyclone and flood early warning",
            "Urban air quality and haze monitoring",
            "Wind and solar energy assessment",
        ],
        "labs": [
            "Surface observation and SYNOP coding exercise",
            "Skew-T log-P sounding analysis",
            "Satellite and radar image interpretation",
            "Cloud classification from photographs",
        ],
        "fieldwork": [
            "Visit to a BMKG weather station",
            "Land and sea breeze observation campaign",
            "Micrometeorological transect across contrasting surfaces",
        ],
        "software": ["GrADS", "MetPy", "Python", "R", "Google Earth"],
        "textbooks": [
            "Ahrens, C. D. (2019). Meteorology Today. Cengage Learning.",
            "Barry, R. G. and Chorley, R. J. (2016). Atmosphere, Weather and Climate. Routledge.",
            "Lutgens, F. K. and Tarbuck, E. J. (2019). The Atmosphere: An Introduction to Meteorology. Pearson.",
            "Wallace, J. M. and Hobbs, P. V. (2006). Atmospheric Science: An Introductory Survey. Academic Press.",
        ],
        "competencies": [
            "Read and code synoptic observations correctly",
            "Analyse soundings and interpret atmospheric stability",
            "Identify weather systems from satellite and radar data",
            "Prepare simple forecasts and warnings",
            "Relate tropical weather processes to Indonesian conditions",
        ],
        "advanced": [
            "Tropical meteorology and maritime continent convection research",
            "Numerical weather prediction and data assimilation",
            "Radar and satellite retrieval techniques",
        ],
    },
    # ------------------------------------------------------------------ B-03
    {
        "code": "B-03",
        "division": "Physical Geography",
        "title": "Climatology (Klimatologi)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 3-4",
        "credits": "3 SKS",
        "description": (
            "Climatology investigates the statistical behaviour of the atmosphere - mean states, variability and "
            "extremes - in contrast to meteorology's momentary weather focus. The course begins with climatic "
            "controls and data, then examines global circulation (Hadley, Ferrel and Polar cells, the ITCZ, jet "
            "streams) and the monsoon systems driving Indonesia's reversal between west and east wind seasons. "
            "Classification systems (Koppen with Indonesian type A climates Af, Am, Aw; Thornthwaite's moisture "
            "regime) are applied to Indonesian territory. Special attention is given to ENSO and the Indian Ocean "
            "Dipole as dominant drivers of Indonesian drought and flood years, followed by microclimate, urban "
            "climate, the Thornthwaite-Mather climatic water balance, agrometeorology, and climate change "
            "detection using long-term Indonesian records of equatorial, monsoonal and local rainfall regimes."
        ),
        "objectives": [
            "Distinguish climate from weather and handle climatic data, normals and homogeneity.",
            "Explain climatic controls and global circulation including the ITCZ and jet streams.",
            "Analyse monsoon systems and the Indonesian wind-season reversal.",
            "Classify climates using Koppen and Thornthwaite and map Indonesian climate types.",
            "Assess ENSO and IOD impacts and apply climatology to agrometeorology, water balance and climate change detection.",
        ],
        "prerequisites": ["Meteorology (B-02) or equivalent", "Introduction to Physical Geography", "Basic Statistics"],
        "topics": [
            {
                "title": "Climate versus weather and climatic data",
                "subtopics": [
                    "Timescales and the statistical definition of climate",
                    "Climate normals, means and extremes",
                    "Homogeneity testing of station records",
                    "Indonesian rainfall and temperature records",
                ],
            },
            {
                "title": "Climatic controls",
                "subtopics": [
                    "Latitude and solar geometry",
                    "Altitude and relief effects",
                    "Continentality and ocean currents",
                    "Land cover and human modification",
                ],
            },
            {
                "title": "Global atmospheric circulation",
                "subtopics": [
                    "Hadley, Ferrel and Polar cells",
                    "ITCZ and its seasonal migration",
                    "Subtropical highs and trade winds",
                    "Jet streams and Rossby waves",
                    "Walker circulation",
                ],
            },
            {
                "title": "Monsoon systems",
                "subtopics": [
                    "Asian and Australian monsoon drivers",
                    "Indonesian monsoon reversal between wind seasons",
                    "West monsoon (DJF) and east monsoon (JJA) rainfall",
                    "Monsoon onset, break and variability",
                ],
            },
            {
                "title": "Climate classification",
                "subtopics": [
                    "Koppen system and Indonesian type A climates (Af, Am, Aw)",
                    "Thornthwaite moisture-based classification",
                    "Oldeman agroclimate zones",
                    "Mapping climate regions of Indonesia",
                ],
            },
            {
                "title": "ENSO and the Indian Ocean Dipole",
                "subtopics": [
                    "El Nino, La Nina and the Southern Oscillation",
                    "Walker circulation shifts during events",
                    "Indian Ocean Dipole positive and negative phases",
                    "Drought, fire and flood impacts in Indonesia",
                    "Teleconnections and seasonal prediction",
                ],
            },
            {
                "title": "Local and applied climatology",
                "subtopics": [
                    "Microclimate and canopy climates",
                    "Urban heat island and air pollution climate",
                    "Thornthwaite-Mather climatic water balance",
                    "Agrometeorology and cropping calendars",
                ],
            },
            {
                "title": "Climate change and data analysis",
                "subtopics": [
                    "Trend detection and homogenization",
                    "Climate indices and extremes analysis",
                    "Downscaling and climate scenarios",
                    "Equatorial, monsoonal and local rainfall regimes",
                    "Climate adaptation planning in Indonesia",
                ],
            },
        ],
        "concepts": [
            "Climate normal",
            "ITCZ",
            "Monsoon",
            "ENSO",
            "Indian Ocean Dipole",
            "Potential evapotranspiration",
            "Climatic water balance",
            "Urban heat island",
            "Koppen climate type",
            "Rainfall regime",
            "Teleconnection",
        ],
        "theories": [
            "Koppen climate classification",
            "Thornthwaite classification and water balance model",
            "Hadley cell circulation theory",
            "Bjerknes ENSO hypothesis",
            "Oldeman agroclimate zoning",
        ],
        "applications": [
            "Integrated cropping calendar and agrometeorology",
            "Water resource and reservoir planning",
            "National climate change adaptation planning",
            "Building and urban climate design",
            "Climate-sensitive health and disease mapping",
        ],
        "labs": [
            "Rainfall and temperature time-series analysis",
            "Thornthwaite-Mather water balance computation",
            "Koppen classification mapping of Indonesia",
            "Climate trend and homogeneity testing",
        ],
        "fieldwork": [
            "On-site meteorological data collection",
            "Microclimate transect across rice field, forest and urban land",
            "Visit to a provincial BMKG climatology station",
        ],
        "software": ["R", "Python", "CDO", "ArcGIS", "New_LocClim (FAO)"],
        "textbooks": [
            "Hartmann, D. L. (2016). Global Physical Climatology. Elsevier.",
            "Critchfield, H. J. (1983). General Climatology. Prentice Hall.",
            "Trewartha, G. T. and Horn, L. H. (1980). An Introduction to Climate. McGraw-Hill.",
            "Barry, R. G. and Chorley, R. J. (2016). Atmosphere, Weather and Climate. Routledge.",
        ],
        "competencies": [
            "Process and validate long-term climate station data",
            "Compute and interpret climatic water balances",
            "Classify and map climate types including Indonesian regimes",
            "Diagnose ENSO and IOD impacts on local climate",
            "Design climate-sensitive land use recommendations",
        ],
        "advanced": [
            "Climate modelling and downscaling for Indonesia",
            "Paleoclimatology of the Indonesian archipelago",
            "Urban and boundary-layer climatology",
        ],
    },
    # ------------------------------------------------------------------ B-04
    {
        "code": "B-04",
        "division": "Physical Geography",
        "title": "Hydrology (Hidrologi dan Hidrogeografi)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 3-4",
        "credits": "3 SKS",
        "description": (
            "Hydrology and hydrogeography study water on Earth - its occurrence, circulation, distribution and "
            "management - bridging physical geography and water resource engineering. The course follows the "
            "hydrological cycle through precipitation measurement, interception, evapotranspiration, infiltration "
            "and runoff generation, then treats river regimes, flow measurement with rating curves and current "
            "meters, and storm hydrograph analysis including unit hydrograph techniques. Groundwater units cover "
            "aquifers, water tables, wells and Darcy's law, while basin analysis develops drainage morphometry "
            "(bifurcation ratio, drainage density). Applications concentrate on Indonesian conditions: floods and "
            "droughts, watershed (DAS) management and rehabilitation, major rivers such as the Kapuas, Mahakam, "
            "Musi, Bengawan Solo and Ciliwung, and lake systems including Toba, Maninjau, Poso and Tempe."
        ),
        "objectives": [
            "Explain the hydrological cycle and quantify basin water balances.",
            "Measure and analyse precipitation, evapotranspiration, infiltration and runoff.",
            "Measure river discharge with rating curves and analyse storm hydrographs.",
            "Characterise groundwater systems using aquifer concepts and Darcy's law.",
            "Apply hydrological analysis to flood, drought and DAS management problems in Indonesia.",
        ],
        "prerequisites": ["Introduction to Physical Geography", "Basic Mathematics", "GIS fundamentals"],
        "topics": [
            {
                "title": "Hydrological cycle and water balance",
                "subtopics": [
                    "Storages and fluxes of global water",
                    "Water balance equation at basin scale",
                    "Interception and surface storage",
                    "Indonesian water wealth and variability",
                ],
            },
            {
                "title": "Precipitation measurement and analysis",
                "subtopics": [
                    "Rain gauges and radar measurement",
                    "Areal estimation: Thiessen polygons, isohyets",
                    "Double-mass and record consistency analysis",
                    "Extreme rainfall and frequency analysis",
                ],
            },
            {
                "title": "Evaporation and evapotranspiration",
                "subtopics": [
                    "Open-water evaporation (Penman)",
                    "Potential and actual evapotranspiration",
                    "Penman-Monteith reference evapotranspiration",
                    "Lysimeters and evaporation pans",
                ],
            },
            {
                "title": "Infiltration and runoff generation",
                "subtopics": [
                    "Infiltration capacity: Horton and Green-Ampt models",
                    "Overland flow, throughflow, baseflow",
                    "Variable source areas",
                    "Land use effects on runoff",
                ],
            },
            {
                "title": "River regimes and flow measurement",
                "subtopics": [
                    "Rating curves and stage-discharge relations",
                    "Current meters, ADCP and dilution gauging",
                    "Flow duration and regime classification",
                    "Regimes of Indonesian rivers",
                ],
            },
            {
                "title": "Hydrographs and basin morphometry",
                "subtopics": [
                    "Storm hydrograph components and separation",
                    "Unit hydrograph theory and derivation",
                    "SCS curve number estimation",
                    "Bifurcation ratio, drainage density, form indices",
                ],
            },
            {
                "title": "Groundwater hydrology",
                "subtopics": [
                    "Aquifers: unconfined, confined, artesian",
                    "Water table and piezometric surfaces",
                    "Wells, cone of depression, pumping tests",
                    "Darcy's law and groundwater flow",
                ],
            },
            {
                "title": "Water management and Indonesian rivers",
                "subtopics": [
                    "Floods and droughts management",
                    "DAS (watershed) management and rehabilitation",
                    "Kapuas, Mahakam, Musi, Bengawan Solo, Ciliwung",
                    "Lakes: Toba, Maninjau, Poso, Tempe",
                    "Sedimentation and reservoir sustainability",
                ],
            },
        ],
        "concepts": [
            "Hydrological cycle",
            "Water balance",
            "Infiltration capacity",
            "Baseflow and stormflow",
            "Rating curve",
            "Unit hydrograph",
            "Aquifer",
            "Water table",
            "Darcy's law",
            "Drainage density",
            "Bifurcation ratio",
            "Evapotranspiration",
        ],
        "theories": [
            "Horton overland flow model",
            "Unit hydrograph theory (Sherman)",
            "Darcy's law of groundwater flow",
            "SCS curve number method",
            "Penman-Monteith evapotranspiration model",
        ],
        "applications": [
            "Flood forecasting and Jakarta flood control",
            "Irrigation scheduling and cropping support",
            "DAS rehabilitation and erosion control",
            "Groundwater exploitation planning",
            "Dam and reservoir operation",
        ],
        "labs": [
            "Discharge measurement with current meter and floats",
            "Hydrograph separation and unit hydrograph derivation",
            "Groundwater flow computation using Darcy's law",
            "DEM-based drainage morphometry",
        ],
        "fieldwork": [
            "Visit to a river gauging station",
            "Stream gauging campaign on a local river",
            "Water table survey of wells",
        ],
        "software": ["HEC-RAS", "HEC-HMS", "SWMM", "ArcGIS with Arc Hydro", "R"],
        "textbooks": [
            "Ward, R. C. and Robinson, M. (2000). Principles of Hydrology. McGraw-Hill.",
            "Chow, V. T., Maidment, D. R. and Mays, L. W. (1988). Applied Hydrology. McGraw-Hill.",
            "Dunne, T. and Leopold, L. B. (1978). Water in Environmental Planning. W. H. Freeman.",
            "Davie, T. (2008). Fundamentals of Hydrology. Routledge.",
        ],
        "competencies": [
            "Measure discharge and construct rating curves",
            "Analyse hydrographs and basin morphometry",
            "Estimate groundwater behaviour with Darcy's law",
            "Evaluate flood and drought risk at basin scale",
            "Propose sound DAS management and rehabilitation measures",
        ],
        "advanced": [
            "Catchment modelling with SWAT and MIKE SHE",
            "Hydrogeology and groundwater modelling",
            "Ecohydrology of tropical peatlands",
        ],
    },
    # ------------------------------------------------------------------ B-05
    {
        "code": "B-05",
        "division": "Physical Geography",
        "title": "Oceanography (Oseanografi)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 4-5",
        "credits": "2-3 SKS",
        "description": (
            "Oceanography introduces the scientific study of the world ocean across its physical, chemical, "
            "biological and geological branches. The course maps ocean basin morphology from continental shelves "
            "and slopes to abyssal plains and trenches, including the Sunda and Java trenches that frame "
            "Indonesia. Seawater properties (salinity, temperature, density) lead to ocean circulation - surface "
            "currents and the global thermohaline conveyor - with the Indonesian Throughflow through the "
            "Makassar, Lombok and Ombai passages highlighted as the key inter-ocean exchange. Tidal theory and "
            "harmonic analysis, wave generation and transformation (shoaling, refraction, diffraction), and "
            "coastal sediment processes connect the subject to Indonesian coastal geography. Final units address "
            "marine ecosystems (Coral Triangle reefs, mangroves, seagrass), marine resources, sea level change, "
            "and the roles of the Karimata, Java, Banda, Makassar and Lombok seas."
        ),
        "objectives": [
            "Outline the scope of ocean sciences and the morphology of ocean basins.",
            "Explain seawater properties and their stratification.",
            "Describe surface and thermohaline circulation including the Indonesian Throughflow.",
            "Analyse tides and wave transformation processes.",
            "Relate coastal processes and marine ecosystems to Indonesian marine management needs.",
        ],
        "prerequisites": ["Introduction to Physical Geography", "Basic Physics", "Hydrology (B-04, recommended)"],
        "topics": [
            {
                "title": "Scope of ocean sciences",
                "subtopics": [
                    "Physical, chemical, biological and geological branches",
                    "History of ocean exploration",
                    "Indonesian marine research tradition",
                    "Oceanography's links to geography and geology",
                ],
            },
            {
                "title": "Ocean basins and morphology",
                "subtopics": [
                    "Continental shelf, slope and rise",
                    "Abyssal plains and seamounts",
                    "Trenches: Sunda and Java trenches",
                    "Mid-ocean ridges and plate settings",
                ],
            },
            {
                "title": "Seawater properties",
                "subtopics": [
                    "Salinity distribution and measurement",
                    "Temperature stratification and the thermocline",
                    "Density and T-S diagrams",
                    "Light and sound in seawater",
                ],
            },
            {
                "title": "Ocean circulation",
                "subtopics": [
                    "Surface current systems and gyres",
                    "Ekman transport and upwelling",
                    "Thermohaline conveyor circulation",
                    "Indonesian Throughflow: Makassar, Lombok, Ombai passages",
                ],
            },
            {
                "title": "Tides",
                "subtopics": [
                    "Equilibrium and dynamic tidal theory",
                    "Semidiurnal, diurnal and mixed tides",
                    "Tidal harmonic analysis",
                    "Indonesian tidal patterns and applications",
                ],
            },
            {
                "title": "Waves",
                "subtopics": [
                    "Wave generation and characteristics",
                    "Shoaling, refraction and diffraction",
                    "Storm surge and swell propagation",
                    "Wave measurement and forecasting",
                ],
            },
            {
                "title": "Coastal processes and sediment budget",
                "subtopics": [
                    "Longshore drift and littoral cells",
                    "Sediment budget and shoreline change",
                    "Erosion and accretion on Indonesian coasts",
                    "Human interventions: groins, breakwaters, polders",
                ],
            },
            {
                "title": "Marine ecosystems and resources",
                "subtopics": [
                    "Coral reefs and the Coral Triangle",
                    "Mangroves and seagrass beds",
                    "Fisheries and marine resources",
                    "Sea level change and Indonesian seas: Karimata, Java, Banda, Makassar, Lombok",
                ],
            },
        ],
        "concepts": [
            "Salinity",
            "Thermocline",
            "T-S diagram",
            "Thermohaline circulation",
            "Indonesian Throughflow",
            "Ekman transport",
            "Tidal range",
            "Wave refraction",
            "Longshore drift",
            "Coral Triangle",
            "Sea level rise",
        ],
        "theories": [
            "Equilibrium tidal theory (Newton)",
            "Dynamic tidal harmonic analysis",
            "Ekman spiral and transport theory",
            "Thermohaline circulation model",
            "Littoral cell sediment budget concept",
        ],
        "applications": [
            "Integrated coastal zone management",
            "Port, harbour and reclamation design",
            "Tsunami and storm surge warning (InaTEWS)",
            "Marine spatial planning (RZWP3K)",
            "Fisheries and mariculture management",
        ],
        "labs": [
            "Salinity-temperature-density computation and T-S plotting",
            "Tidal harmonic analysis of gauge records",
            "Wave refraction and shoaling diagrams",
            "CTD profile data analysis",
        ],
        "fieldwork": [
            "Coastal oceanographic survey with CTD and current meter",
            "Coral reef health monitoring transect",
            "Tidal observation exercise",
        ],
        "software": ["ODV (Ocean Data View)", "Python", "MATLAB", "ArcGIS", "Surfer"],
        "textbooks": [
            "Trujillo, A. P. and Thurman, H. V. (2017). Essentials of Oceanography. Pearson.",
            "Pickard, G. L. and Emery, W. J. (1990). Descriptive Physical Oceanography. Pergamon Press.",
            "Garrison, T. S. (2016). Oceanography: An Invitation to Marine Science. Cengage Learning.",
            "Sverdrup, K. A., Duxbury, A. C. and Duxbury, A. B. (2006). An Introduction to the World's Oceans. McGraw-Hill.",
        ],
        "competencies": [
            "Interpret seawater property distributions and T-S diagrams",
            "Analyse tide gauge records and predict tides",
            "Explain wave transformation and coastal sediment processes",
            "Assess marine ecosystem status from survey data",
            "Contribute to marine spatial planning and coastal management",
        ],
        "advanced": [
            "Physical oceanography of the Indonesian seas and throughflow",
            "Ocean modelling and reanalysis products",
            "Coral reef and coastal ecosystem dynamics",
        ],
    },
    # ------------------------------------------------------------------ B-06
    {
        "code": "B-06",
        "division": "Physical Geography",
        "title": "Biogeography (Biogeografi)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 4-5",
        "credits": "2-3 SKS",
        "description": (
            "Biogeography analyses the spatial distribution of organisms across space and time, integrating "
            "ecological and historical explanations. The course builds from ecosystem concepts - energy flow, "
            "trophic levels, food webs, niches - through population and community processes (competition, "
            "primary and secondary succession) to the world's major biomes. Its core is the Indonesian "
            "archipelago as Wallace's realm: the Wallace, Weber and Lydekker lines and the tripartite division "
            "into Sundaland, Wallacea and Sahul. Zoogeography of the Indomalayan realm and phytogeography of "
            "tropical rainforest, monsoon forest and mangroves lead to island biogeography theory (MacArthur and "
            "Wilson) and its conservation applications. Indonesian endemics - Komodo, orangutan, anoa, birds of "
            "paradise - illustrate speciation and endemism, while deforestation, fragmentation and invasive "
            "species introduce conservation biogeography."
        ),
        "objectives": [
            "Explain biogeographic approaches from dispersalism to vicariance.",
            "Analyse ecosystem processes: energy flow, trophic structure, niches and succession.",
            "Describe biomes and tropical vegetation formations.",
            "Interpret the Wallace, Weber and Lydekker lines and Indonesian biogeographic regions.",
            "Apply island biogeography and conservation principles to Indonesian biodiversity problems.",
        ],
        "prerequisites": ["Introduction to Physical Geography", "Basic Ecology", "Geomorphology (B-01, recommended)"],
        "topics": [
            {
                "title": "Scope and development of biogeography",
                "subtopics": [
                    "Zoogeography and phytogeography traditions",
                    "Dispersalism versus vicariance debate",
                    "Biogeography in the archipelago context",
                    "Biogeography as bridge between ecology and geography",
                ],
            },
            {
                "title": "Ecosystem concepts",
                "subtopics": [
                    "Energy flow and trophic levels",
                    "Food webs and ecological pyramids",
                    "Ecological niches and habitats",
                    "Productivity gradients",
                ],
            },
            {
                "title": "Population and community ecology",
                "subtopics": [
                    "Population growth and regulation",
                    "Competition and predation",
                    "Primary and secondary succession",
                    "Climax and disturbance concepts",
                ],
            },
            {
                "title": "Biomes and vegetation belts",
                "subtopics": [
                    "Tropical rainforest, monsoon forest, savanna",
                    "Mangrove and coastal vegetation",
                    "Altitudinal zonation of tropical mountains",
                    "Indonesian vegetation formations",
                ],
            },
            {
                "title": "Wallace's realm and faunal boundaries",
                "subtopics": [
                    "Wallace Line and its faunal discontinuity",
                    "Weber and Lydekker lines",
                    "Sundaland, Wallacea and Sahul",
                    "Faunal transitions in Wallacea",
                ],
            },
            {
                "title": "Island biogeography theory",
                "subtopics": [
                    "MacArthur-Wilson immigration-extinction model",
                    "Species-area relationships",
                    "Island size, isolation and turnover",
                    "Application to nature reserve design",
                ],
            },
            {
                "title": "Indonesian biogeographic regions and endemism",
                "subtopics": [
                    "Indomalayan fauna characteristics",
                    "Endemic species: Komodo, orangutan, anoa, birds of paradise",
                    "Pleistocene refugia and dispersal routes",
                    "Megabiodiversity patterns",
                ],
            },
            {
                "title": "Conservation and change biogeography",
                "subtopics": [
                    "Deforestation and fragmentation in Indonesia",
                    "Invasive alien species",
                    "Protected area network design",
                    "Ecological corridors and restoration",
                ],
            },
        ],
        "concepts": [
            "Dispersal",
            "Vicariance",
            "Endemic species",
            "Wallace Line",
            "Trophic level",
            "Ecological succession",
            "Species-area relationship",
            "Biome",
            "Metapopulation",
            "Invasive species",
            "Biodiversity hotspot",
        ],
        "theories": [
            "Island biogeography theory (MacArthur and Wilson)",
            "Succession theory (Clements versus Gleason)",
            "Vicariance biogeography",
            "Species-area model (Arrhenius)",
            "Centre-of-origin concept",
        ],
        "applications": [
            "Protected area and park zoning",
            "Biodiversity corridor planning in Sumatra and Kalimantan",
            "Oil palm landscape management",
            "Invasive species monitoring and control",
            "Ecotourism planning",
        ],
        "labs": [
            "Species-area curve construction",
            "Food web and trophic diagram analysis",
            "Biogeographic regionalization mapping",
            "Succession chronosequence analysis",
        ],
        "fieldwork": [
            "Vegetation quadrat sampling",
            "Faunal inventory in a conservation area",
            "Mangrove transect survey",
        ],
        "software": ["ArcGIS", "QGIS", "MaxEnt", "R (vegan)", "DIVA-GIS"],
        "textbooks": [
            "Cox, C. B., Moore, P. D. and Ladle, R. J. (2016). Biogeography: An Ecological Approach. Wiley-Blackwell.",
            "Lomolino, M. V., Riddle, B. R. and Brown, J. H. (2017). Biogeography. Sinauer Associates.",
            "Whittaker, R. J. (1998). Island Biogeography: Ecology, Evolution and Conservation. Oxford University Press.",
            "Whitmore, T. C. (1998). An Introduction to Tropical Rain Forests. Oxford University Press.",
        ],
        "competencies": [
            "Explain distributions with both ecological and historical evidence",
            "Sample vegetation and fauna systematically in the field",
            "Map biogeographic regions and boundaries",
            "Apply species-area and island biogeography models",
            "Design evidence-based conservation and corridor proposals",
        ],
        "advanced": [
            "Phylogeography and molecular biogeography of Wallacea",
            "Macroecology and species distribution modelling",
            "Conservation planning under climate change",
        ],
    },
    # ------------------------------------------------------------------ B-07
    {
        "code": "B-07",
        "division": "Physical Geography",
        "title": "Soil Geography (Geografi Tanah)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 4-5",
        "credits": "2-3 SKS",
        "description": (
            "Soil geography examines soils as spatially distributed natural bodies produced by interacting "
            "forming factors - parent material, climate, organisms, relief and time. The course describes soil "
            "profiles and master horizons (O, A, E, B, C, R), then analyses physical properties (texture, "
            "structure, porosity, consistency), chemical properties (pH, cation exchange capacity, base "
            "saturation, organic matter) and soil water regimes. Classification compares USDA Soil Taxonomy - "
            "emphasising Oxisols, Ultisols and Andisols dominant in Indonesia - with the World Reference Base "
            "and Indonesian legacy systems. Indonesian soil geography is highlighted: andosols of volcanic Java, "
            "alluvial plains, peat domes of Kalimantan and Sumatra, and lateritic uplands. Final units cover "
            "soil survey and mapping, erosion with the USLE, fertility management, land evaluation under the FAO "
            "framework, and soil degradation."
        ),
        "objectives": [
            "Explain soil formation through the five forming factors and pedogenic processes.",
            "Describe and interpret soil profiles, horizons and field properties.",
            "Analyse physical, chemical and water-holding properties of soils.",
            "Classify soils using USDA Soil Taxonomy, WRB and Indonesian systems.",
            "Conduct soil surveys, apply the USLE for erosion, and perform FAO land evaluation.",
        ],
        "prerequisites": ["Introduction to Physical Geography", "Basic Chemistry", "Geomorphology (B-01, recommended)"],
        "topics": [
            {
                "title": "Soil formation and pedogenesis",
                "subtopics": [
                    "Five forming factors: climate, organisms, relief, parent material, time",
                    "Weathering and mineral transformations",
                    "Podzolization, laterization, calcification",
                    "Volcanic ash weathering to Andisols",
                ],
            },
            {
                "title": "Soil profile and horizons",
                "subtopics": [
                    "Master horizons O, A, E, B, C, R",
                    "Eluviation and illuviation",
                    "Profiles on volcanic and alluvial parent materials",
                    "Munsell colour and profile description",
                ],
            },
            {
                "title": "Physical properties",
                "subtopics": [
                    "Texture and the USDA triangle",
                    "Structure types and aggregates",
                    "Bulk density, porosity, consistency",
                    "Soil temperature and aeration",
                ],
            },
            {
                "title": "Chemical properties and soil water",
                "subtopics": [
                    "pH and buffering",
                    "Cation exchange capacity and base saturation",
                    "Organic matter and humus",
                    "Acid sulfate and saline soils",
                    "Field capacity, wilting point, available water",
                ],
            },
            {
                "title": "Soil classification",
                "subtopics": [
                    "USDA Soil Taxonomy orders",
                    "Oxisols, Ultisols and Andisols in Indonesia",
                    "Entisols, Inceptisols, Histosols, Spodosols",
                    "World Reference Base groups",
                    "Indonesian legacy classification (PPMK)",
                ],
            },
            {
                "title": "Indonesian soil geography",
                "subtopics": [
                    "Lateritic red-yellow podzolic uplands",
                    "Andosols of volcanic Java",
                    "Alluvial and marine sediments of coastal plains",
                    "Peat domes of Kalimantan and Sumatra",
                    "Karst soils and rendzinas",
                ],
            },
            {
                "title": "Soil survey and mapping",
                "subtopics": [
                    "Survey methods and mapping units",
                    "Map scales and legends",
                    "Remote sensing support for soil mapping",
                    "Digital soil mapping trends",
                ],
            },
            {
                "title": "Erosion, fertility and land evaluation",
                "subtopics": [
                    "USLE factors: R, K, LS, C, P",
                    "Soil fertility assessment and management",
                    "FAO framework for land evaluation",
                    "Degradation: acidification, subsidence, compaction",
                    "Peatland restoration challenges",
                ],
            },
        ],
        "concepts": [
            "Pedogenesis",
            "Master horizon",
            "Soil texture",
            "Cation exchange capacity",
            "Base saturation",
            "Field capacity",
            "Oxisol",
            "Andisol",
            "Histosol",
            "Universal Soil Loss Equation",
            "Land evaluation",
            "Peat subsidence",
        ],
        "theories": [
            "Jenny's state factor model (CLORPT)",
            "USDA Soil Taxonomy",
            "World Reference Base classification",
            "USLE (Wischmeier and Smith)",
            "FAO land evaluation framework",
        ],
        "applications": [
            "Agricultural land suitability mapping",
            "Peatland restoration and rewetting",
            "Erosion control planning in DAS",
            "Soil survey support for spatial planning",
            "Fertilizer and amendment recommendations",
        ],
        "labs": [
            "Texture by feel and hydrometer method",
            "pH and CEC determination",
            "Soil profile description with Munsell chart",
            "Soil water retention measurement",
        ],
        "fieldwork": [
            "Soil profile pit description in the field",
            "Toposequence (catena) survey",
            "Peat depth probing in a coastal lowland",
        ],
        "software": ["ArcGIS Pro", "QGIS", "R", "SAGA GIS", "Google Earth Engine"],
        "textbooks": [
            "Brady, N. C. and Weil, R. R. (2016). The Nature and Properties of Soils. Pearson.",
            "Jenny, H. (1994). The Soil Resource: Origin and Behavior. Springer.",
            "Birkeland, P. W. (1999). Soils and Geomorphology. Oxford University Press.",
            "Soil Survey Staff (2014). Keys to Soil Taxonomy. USDA Natural Resources Conservation Service.",
            "FAO (1976). A Framework for Land Evaluation. FAO Soils Bulletin 32.",
        ],
        "competencies": [
            "Describe soil profiles and horizons accurately in the field",
            "Determine key physical and chemical soil properties",
            "Classify soils with Soil Taxonomy and WRB terms",
            "Map soils and estimate USLE erosion rates",
            "Evaluate land suitability using the FAO framework",
        ],
        "advanced": [
            "Digital soil mapping and pedometrics",
            "Tropical peatland biogeochemistry",
            "Soil-geomorphology and quaternary studies",
        ],
    },
    # ------------------------------------------------------------------ B-08
    {
        "code": "B-08",
        "division": "Physical Geography",
        "title": "Environmental Physical Processes (Dinamika Fisik Lingkungan)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 5-6",
        "credits": "2-3 SKS",
        "description": (
            "Environmental physical processes analyses the land surface as an integrated process-response system "
            "in which energy and materials cascade among hillslopes, channels, coasts and aeolian environments. "
            "The course applies systems concepts - budgets, pathways, residence times, feedback mechanisms - to "
            "geomorphic dynamics, developing slope systems and river channel hydraulics including sediment "
            "transport competence, capacity and the Hjulstrom curve. Coastal and aeolian dynamics follow, with a "
            "brief periglacial survey for comparative completeness. Central themes are process rates, the "
            "magnitude-frequency concept, geomorphic thresholds and equilibrium, and human acceleration of "
            "physical processes through land use change. Applied units train field measurement - flow meters, "
            "sediment traps, slope stakes, erosion plots - and show how process studies underpin hazard "
            "assessment in Indonesian highlands, volcanic flanks and coastal zones."
        ),
        "objectives": [
            "Apply systems concepts to environmental energy and material flows.",
            "Analyse slope systems and river channel hydraulics with sediment transport principles.",
            "Explain coastal, aeolian and periglacial process dynamics comparatively.",
            "Use magnitude-frequency, threshold and feedback concepts in process interpretation.",
            "Design and conduct field process measurements for hazard and management purposes.",
        ],
        "prerequisites": ["Geomorphology (B-01)", "Hydrology (B-04)", "Basic Physics"],
        "topics": [
            {
                "title": "Integrated physical systems",
                "subtopics": [
                    "Systems concepts: open, closed, cascading",
                    "Energy and material budgets",
                    "Storage, pathways, residence times",
                    "Coupling between environmental spheres",
                ],
            },
            {
                "title": "Slope systems",
                "subtopics": [
                    "Slope form-process relationships",
                    "Mass movement thresholds and triggers",
                    "Hillslope hydrology linkage",
                    "Slope stability analysis basics",
                ],
            },
            {
                "title": "River channel dynamics",
                "subtopics": [
                    "Hydraulics: discharge, shear stress, velocity",
                    "Sediment transport competence and capacity",
                    "Hjulstrom curve and entrainment thresholds",
                    "Bedload, suspended load, bedforms",
                    "Channel adjustment and response",
                ],
            },
            {
                "title": "Coastal dynamics",
                "subtopics": [
                    "Wave-driven sediment transport",
                    "Storm response and recovery",
                    "Beach-dune interaction",
                    "Shoreline response to sea level rise",
                ],
            },
            {
                "title": "Aeolian and periglacial systems",
                "subtopics": [
                    "Wind erosion and transport modes",
                    "Dune and loess dynamics",
                    "Periglacial processes in brief",
                    "Tropical relevance of aeolian studies",
                ],
            },
            {
                "title": "Process rates, magnitudes and frequencies",
                "subtopics": [
                    "Magnitude-frequency analysis (Wolman and Miller)",
                    "Recurrence intervals and exceedance probability",
                    "Geomorphic thresholds (Schumm)",
                    "Reaction, relaxation and lag times",
                ],
            },
            {
                "title": "Feedback and human impact",
                "subtopics": [
                    "Positive and negative feedback mechanisms",
                    "Human acceleration of erosion and sedimentation",
                    "Channelization and river regulation effects",
                    "Land use change and process response",
                ],
            },
            {
                "title": "Applied process studies and field measurement",
                "subtopics": [
                    "Process studies for hazard assessment",
                    "Flow meters and discharge-sediment measurement",
                    "Sediment traps and turbidity sensors",
                    "Slope stakes and erosion plots",
                    "Instrumented catchment design",
                ],
            },
        ],
        "concepts": [
            "Open system",
            "Cascading flux",
            "Shear stress",
            "Sediment competence",
            "Sediment capacity",
            "Hjulstrom curve",
            "Magnitude-frequency concept",
            "Geomorphic threshold",
            "Feedback loop",
            "Residence time",
            "Process-response system",
        ],
        "theories": [
            "General systems theory in geomorphology",
            "Magnitude-frequency concept (Wolman and Miller)",
            "Hjulstrom entrainment curve",
            "Threshold theory (Schumm)",
            "Process-response model",
        ],
        "applications": [
            "Sediment yield estimation for reservoirs",
            "Erosion control design in highlands",
            "Floodplain and channel management",
            "Slope stabilization works",
            "Hazard assessment for infrastructure",
        ],
        "labs": [
            "Hjulstrom curve interpretation exercises",
            "Sediment grain-size analysis",
            "Erosion plot dataset analysis",
            "Flow meter calibration",
        ],
        "fieldwork": [
            "Erosion plot installation and monitoring",
            "Sediment trap deployment in a stream",
            "Slope stake and creep measurement",
            "Discharge and suspended sediment sampling",
        ],
        "software": ["HEC-RAS", "SWMM", "R", "Python", "ArcGIS"],
        "textbooks": [
            "Selby, M. J. (1985). Earth's Changing Surface. Clarendon Press.",
            "Summerfield, M. A. (1991). Global Geomorphology. Longman.",
            "Holden, J. (2017). An Introduction to Physical Geography and the Environment. Pearson.",
            "Trudgill, S. T. (1988). Soil and Vegetation Systems. Oxford University Press.",
        ],
        "competencies": [
            "Model environmental systems using budgets and feedbacks",
            "Compute hydraulic and sediment transport parameters",
            "Operate standard field process instruments",
            "Interpret magnitude-frequency and threshold behaviour",
            "Link process measurements to hazard and design decisions",
        ],
        "advanced": [
            "Experimental geomorphology and flume studies",
            "Sediment budget and connectivity research",
            "Coupled human-landscape process modelling",
        ],
    },
    # ------------------------------------------------------------------ B-09
    {
        "code": "B-09",
        "division": "Physical Geography",
        "title": "Landscape Ecology (Ekologi Lanskap)",
        "level": "S1-S2 bridging",
        "semester": "Typically Semester 6-7",
        "credits": "2 SKS",
        "description": (
            "Landscape ecology studies how spatial structure - the composition, configuration and arrangement of "
            "ecosystems - controls ecological processes across landscapes. The course defines landscape "
            "structure at pattern and scale, introduces the matrix-patch-corridor model and edge effects, and "
            "develops quantitative metrics of fragmentation and heterogeneity. Population perspectives follow "
            "through metapopulation dynamics, sources and sinks; disturbance regimes (fire, logging, flooding) "
            "explain patch dynamics; connectivity analysis and corridor design lead to ecological networks. "
            "GIS-based change analysis is practised on Indonesian cases: deforestation fragmentation in "
            "Kalimantan and Sumatra, plantation mosaics, degraded peatland landscapes, and the subak rice "
            "terraces of Bali as a sustainable cultural landscape. The course prepares students for "
            "landscape-level planning, restoration and biodiversity conservation using remote sensing and "
            "spatial analysis."
        ),
        "objectives": [
            "Explain landscape structure, pattern and scale relationships.",
            "Apply the matrix-patch-corridor model and landscape metrics.",
            "Analyse metapopulations, disturbance regimes and connectivity.",
            "Quantify landscape change from satellite time series.",
            "Evaluate Indonesian landscape problems and design corridor and restoration responses.",
        ],
        "prerequisites": ["Biogeography (B-06)", "GIS fundamentals", "Introduction to Physical Geography"],
        "topics": [
            {
                "title": "Landscape structure, pattern and scale",
                "subtopics": [
                    "Landscape definition and hierarchy",
                    "Grain, extent and scale dependence",
                    "Composition versus configuration",
                    "Spatial heterogeneity",
                ],
            },
            {
                "title": "Landscape elements",
                "subtopics": [
                    "Matrix dominance and its controls",
                    "Patches: origin, size, shape",
                    "Corridors and stepping stones",
                    "Edges and boundaries",
                ],
            },
            {
                "title": "Landscape metrics",
                "subtopics": [
                    "Patch density and size indices",
                    "Shape and contagion indices",
                    "Fragmentation indices",
                    "Edge effects and interior habitat",
                ],
            },
            {
                "title": "Metapopulation dynamics",
                "subtopics": [
                    "Extinction-colonization balance",
                    "Source and sink populations",
                    "Local versus regional persistence",
                    "Application to fragmented forests",
                ],
            },
            {
                "title": "Disturbance regimes",
                "subtopics": [
                    "Fire, logging and flood disturbance",
                    "Patch dynamics and succession mosaic",
                    "Resistance and resilience",
                    "Disturbance frequency and severity metrics",
                ],
            },
            {
                "title": "Connectivity and ecological networks",
                "subtopics": [
                    "Structural versus functional connectivity",
                    "Least-cost corridor modelling",
                    "Ecological network design",
                    "Green infrastructure",
                ],
            },
            {
                "title": "Landscape change analysis",
                "subtopics": [
                    "Land cover transition matrices",
                    "Change detection from satellite time series",
                    "Landscape simulation models",
                    "Accuracy assessment of change maps",
                ],
            },
            {
                "title": "Indonesian landscape issues",
                "subtopics": [
                    "Deforestation fragmentation in Kalimantan and Sumatra",
                    "Plantation landscape mosaics (oil palm, rubber)",
                    "Degraded peatland landscapes",
                    "Subak rice terraces as cultural landscape",
                    "Integration into landscape planning",
                ],
            },
        ],
        "concepts": [
            "Matrix-patch-corridor model",
            "Fragmentation",
            "Edge effect",
            "Metapopulation",
            "Connectivity",
            "Disturbance regime",
            "Landscape heterogeneity",
            "Grain and extent",
            "Ecological network",
            "Cultural landscape",
            "Patch dynamics",
        ],
        "theories": [
            "Island biogeography applied to habitat patches",
            "Metapopulation theory (Levins)",
            "Patch dynamics theory",
            "Hierarchy theory",
            "Forman's landscape mosaic and sustainability model",
        ],
        "applications": [
            "Ecological corridor and network design",
            "Protected area landscape planning",
            "Peatland restoration prioritization",
            "Agroecosystem and subak landscape management",
            "Spatial planning (RTRW/RDTR) input",
        ],
        "labs": [
            "FRAGSTATS landscape metric computation",
            "Landsat change detection and transition matrices",
            "Least-cost corridor mapping",
            "Spatial autocorrelation analysis",
        ],
        "fieldwork": [
            "Patch and corridor field validation",
            "Subak landscape observation in Bali",
            "Plantation mosaic structure survey",
        ],
        "software": ["FRAGSTATS", "ArcGIS Pro", "QGIS", "Guidos Toolbox", "R", "TerrSet (IDRISI)"],
        "textbooks": [
            "Forman, R. T. T. and Godron, M. (1986). Landscape Ecology. Wiley.",
            "Turner, M. G., Gardner, R. H. and O'Neill, R. V. (2001). Landscape Ecology in Theory and Practice. Springer.",
            "Farina, A. (2006). Principles and Methods in Landscape Ecology. Springer.",
            "Burel, F. and Baudry, J. (2003). Landscape Ecology: Concepts, Methods and Applications. Science Publishers.",
        ],
        "competencies": [
            "Characterise landscape structure quantitatively",
            "Compute and interpret fragmentation and connectivity metrics",
            "Detect and analyse landscape change from imagery",
            "Design corridors and ecological networks",
            "Critically assess Indonesian landscape transformation",
        ],
        "advanced": [
            "Landscape genetics and movement modelling",
            "Scenario simulation of land change",
            "Landscape sustainability science",
        ],
    },
    # ------------------------------------------------------------------ B-10
    {
        "code": "B-10",
        "division": "Physical Geography",
        "title": "Natural Hazards (Kebencanaan)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 5-6",
        "credits": "3 SKS",
        "description": (
            "Natural hazards (kebencanaan) examines the physical processes that threaten society and the human "
            "systems that amplify or reduce their impacts. It establishes precise definitions of hazard, "
            "vulnerability, exposure, risk, resilience and capacity, and classifies geological, "
            "hydrometeorological and biological hazards. Assessment methods include susceptibility, hazard and "
            "vulnerability mapping with scenario modelling. Indonesia - the world's most disaster-prone "
            "archipelago on the Pacific Ring of Fire - supplies the case base: the Aceh 2004 tsunami, "
            "Palu-Donggala 2018 earthquake and liquefaction, Merapi 2010 and Sinabung eruptions, Krakatau 1883 "
            "and the 2018 Sunda Strait tsunami, Jakarta flooding, and peatland fires and haze. The disaster "
            "management cycle, Indonesia's institutional system (BNPB, Law No. 24/2007), community-based "
            "disaster risk management and hazard-sensitive spatial planning conclude the course."
        ),
        "objectives": [
            "Define hazard, vulnerability, exposure, risk, resilience and capacity precisely.",
            "Classify geological, hydrometeorological and biological hazards.",
            "Apply susceptibility, hazard, vulnerability and risk mapping methods.",
            "Analyse major Indonesian disaster cases and their physical and social drivers.",
            "Evaluate the disaster management cycle, BNPB system, CBDRM and spatial planning instruments.",
        ],
        "prerequisites": ["Geomorphology (B-01)", "Meteorology (B-02) or Hydrology (B-04)", "GIS fundamentals"],
        "topics": [
            {
                "title": "Hazard concepts and terminology",
                "subtopics": [
                    "Hazard, vulnerability, exposure definitions",
                    "Risk equation: hazard x vulnerability x exposure",
                    "Resilience and coping capacity",
                    "Disaster versus emergency",
                ],
            },
            {
                "title": "Hazard classification",
                "subtopics": [
                    "Geological: earthquake, volcanic, landslide, subsidence",
                    "Hydrometeorological: flood, drought, storm surge, tornado, forest and peat fire",
                    "Biological: epidemics and pandemics",
                    "Complex and technological hazards",
                ],
            },
            {
                "title": "Earthquake and tsunami hazards",
                "subtopics": [
                    "Subduction tectonics and Indonesian seismicity",
                    "Magnitude, intensity (MMI) and ground shaking",
                    "Tsunami generation and run-up",
                    "Aceh 2004, Palu-Donggala 2018, Sunda Strait 2018",
                ],
            },
            {
                "title": "Volcanic hazards",
                "subtopics": [
                    "Pyroclastic flows, lahars, tephra fall",
                    "Merapi 2010 and Sinabung eruptions",
                    "Volcanic hazard zoning and monitoring",
                    "Krakatau 1883 and Anak Krakatau collapse",
                ],
            },
            {
                "title": "Floods, droughts and mass movements",
                "subtopics": [
                    "Jakarta flooding and coastal subsidence",
                    "Landslide susceptibility in Indonesian highlands",
                    "Drought, peatland fires and transboundary haze",
                    "Karst subsidence hazards",
                ],
            },
            {
                "title": "Hazard and risk assessment methods",
                "subtopics": [
                    "Susceptibility, hazard, vulnerability, risk mapping",
                    "Scenario and probabilistic modelling",
                    "Microzonation and exposure databases",
                    "InaSAFE and participatory assessment",
                ],
            },
            {
                "title": "Disaster management cycle and institutions",
                "subtopics": [
                    "Mitigation, preparedness, response, recovery",
                    "Law No. 24/2007 and BNPB-BPBD structure",
                    "Early warning systems (InaTEWS)",
                    "International frameworks (Sendai)",
                ],
            },
            {
                "title": "Community-based DRM and spatial planning",
                "subtopics": [
                    "Community-based disaster risk management",
                    "Evacuation planning and drills",
                    "Hazard-sensitive spatial planning (RTRW)",
                    "Building back better and resilience",
                ],
            },
        ],
        "concepts": [
            "Hazard",
            "Vulnerability",
            "Exposure",
            "Risk",
            "Resilience",
            "Coping capacity",
            "Susceptibility map",
            "Disaster management cycle",
            "Tsunami run-up",
            "Lahar",
            "Magnitude versus intensity",
            "Transboundary haze",
        ],
        "theories": [
            "Pressure and release (PAR) model",
            "Risk = hazard x vulnerability x exposure framework",
            "Disaster management cycle model",
            "Resilience theory",
        ],
        "applications": [
            "BNPB and BPBD risk assessment",
            "Evacuation route and shelter planning",
            "Hazard-based spatial planning",
            "Tsunami early warning (InaTEWS)",
            "Peat fire prevention programmes",
        ],
        "labs": [
            "Landslide susceptibility mapping with weighted overlay",
            "Flood inundation modelling in GIS",
            "Earthquake vulnerability and risk mapping",
            "Tsunami run-up scenario analysis",
        ],
        "fieldwork": [
            "Evacuation route audit in a local community",
            "Community risk assessment exercise (CBDRM)",
            "Visit to BPBD or a disaster-affected site",
        ],
        "software": ["ArcGIS", "QGIS", "InaSAFE", "HEC-RAS", "R"],
        "textbooks": [
            "Smith, K. and Petley, D. N. (2009). Environmental Hazards: Assessing Risk and Reducing Disaster. Routledge.",
            "Wisner, B., Blaikie, P., Cannon, T. and Davis, I. (2004). At Risk: Natural Hazards, People's Vulnerability and Disasters. Routledge.",
            "Bryant, E. (2005). Natural Hazards. Cambridge University Press.",
            "Cutter, S. L. (1993). Living with Risk: The Geography of Technological Hazards. Edward Arnold.",
        ],
        "competencies": [
            "Distinguish hazard, vulnerability, exposure and risk operationally",
            "Produce susceptibility and risk maps with GIS",
            "Interpret Indonesian disaster events scientifically",
            "Design community-based risk reduction actions",
            "Integrate hazard knowledge into spatial planning",
        ],
        "advanced": [
            "Probabilistic seismic and volcanic hazard analysis",
            "Disaster risk governance and policy studies",
            "Climate risk and compound hazard research",
        ],
    },
    # ------------------------------------------------------------------ B-11
    {
        "code": "B-11",
        "division": "Physical Geography",
        "title": "Earth Systems Science (Sistem Bumi)",
        "level": "S1-S2 bridging",
        "semester": "Typically Semester 7-8",
        "credits": "2 SKS",
        "description": (
            "Earth systems science treats the planet as a single interacting system of lithosphere, atmosphere, "
            "hydrosphere, biosphere, cryosphere and anthroposphere. The course develops feedback-loop analysis "
            "(positive and negative, including ice-albedo feedback), evaluates the Gaia hypothesis and its "
            "critique through the Daisyworld model, and quantifies Earth's radiation and energy balance. "
            "Biogeochemical cycles - carbon, nitrogen, water, phosphorus, sulfur - are traced through reservoirs "
            "and fluxes, leading to Earth system models of increasing complexity and to the monitoring networks "
            "and satellites that observe global change. Planetary boundaries, tipping points, deep time and the "
            "Anthropocene concept frame contemporary human-driven change. Indonesian contexts are emphasised: a "
            "tectonically active archipelago, carbon-rich tropical peat and coral ecosystems, and the marine "
            "heat budget of Indonesian seas."
        ),
        "objectives": [
            "Analyse Earth as an integrated system of interacting spheres.",
            "Model positive and negative feedback loops including ice-albedo feedback.",
            "Trace major biogeochemical cycles and their human perturbations.",
            "Evaluate the Gaia hypothesis, planetary boundaries and tipping point frameworks.",
            "Apply Earth system thinking to Indonesian environmental and global change problems.",
        ],
        "prerequisites": ["Meteorology (B-02)", "Climatology (B-03)", "Biogeography (B-06, recommended)"],
        "topics": [
            {
                "title": "Earth as a system",
                "subtopics": [
                    "Lithosphere, atmosphere, hydrosphere, biosphere",
                    "Cryosphere and anthroposphere",
                    "Spheres as interacting reservoirs",
                    "Emergent behaviour of the Earth system",
                ],
            },
            {
                "title": "Feedback loops",
                "subtopics": [
                    "Positive and negative feedback",
                    "Ice-albedo and water vapour feedback",
                    "Carbon cycle-climate feedbacks",
                    "Stability and oscillation",
                ],
            },
            {
                "title": "Gaia hypothesis and its critique",
                "subtopics": [
                    "Lovelock and Margulis proposal",
                    "Daisyworld model",
                    "Scientific critique and reception",
                    "Self-regulation versus emergent dynamics",
                ],
            },
            {
                "title": "Energy balance of the Earth system",
                "subtopics": [
                    "Solar input and terrestrial radiation",
                    "Greenhouse effect and radiative forcing",
                    "Global heat transport",
                    "Energy imbalance and warming",
                ],
            },
            {
                "title": "Biogeochemical cycles",
                "subtopics": [
                    "Carbon cycle: reservoirs and fluxes",
                    "Nitrogen and phosphorus cycles",
                    "Water cycle coupling",
                    "Sulfur cycle and aerosols",
                    "Human perturbation of cycles",
                ],
            },
            {
                "title": "Earth system models and monitoring",
                "subtopics": [
                    "Box models and the hierarchy to GCMs",
                    "Remote sensing of Earth systems",
                    "Global observation networks",
                    "Model validation and uncertainty",
                ],
            },
            {
                "title": "Planetary boundaries and tipping points",
                "subtopics": [
                    "Planetary boundaries framework (Rockstrom et al.)",
                    "Tipping elements and cascades",
                    "Deep time perspective",
                    "Anthropocene concept (Crutzen)",
                ],
            },
            {
                "title": "Indonesian Earth system contexts",
                "subtopics": [
                    "Tectonically active archipelago and carbon flux",
                    "Tropical peat and coral carbon storage",
                    "Marine heat budget of Indonesian seas",
                    "Monsoon as a regional climate engine",
                ],
            },
        ],
        "concepts": [
            "Earth system",
            "Positive feedback",
            "Negative feedback",
            "Biogeochemical cycle",
            "Carbon sink",
            "Radiative forcing",
            "Tipping point",
            "Planetary boundary",
            "Anthropocene",
            "Residence time",
            "Emergence",
        ],
        "theories": [
            "Gaia hypothesis (Lovelock and Margulis)",
            "Daisyworld model",
            "Planetary boundaries framework",
            "Anthropocene concept",
            "Earth system model hierarchy (box models to GCMs)",
        ],
        "applications": [
            "Global change assessment (IPCC style)",
            "Carbon accounting for peatlands",
            "Sustainability indicator monitoring",
            "Climate policy and mitigation analysis",
        ],
        "labs": [
            "Carbon cycle box model simulation",
            "Feedback loop diagramming exercise",
            "Planetary boundary indicator assessment",
            "Remote sensing time series with Google Earth Engine",
        ],
        "fieldwork": [
            "Peatland or coastal carbon site visit",
            "Atmospheric monitoring station visit",
            "Marine heat and reef monitoring observation",
        ],
        "software": ["Google Earth Engine", "Python", "R", "Stella (system dynamics)", "SNAP (Sentinel Application Platform)"],
        "textbooks": [
            "Kump, L. R., Kasting, J. F. and Crane, R. G. (2010). The Earth System. Pearson.",
            "Jacobson, M. C., Charlson, R. J., Rodhe, H. and Orians, G. H. (2000). Earth System Science: From Biogeochemical Cycles to Global Change. Academic Press.",
            "Lenton, T. M. (2016). Earth Systems Science: A Very Short Introduction. Oxford University Press.",
            "Schellnhuber, H. J. and Wenzel, V. (1998). Earth System Analysis. Springer.",
        ],
        "competencies": [
            "Frame environmental problems as coupled system problems",
            "Diagram and quantify feedback mechanisms",
            "Interpret biogeochemical cycle budgets",
            "Assess planetary boundary indicators critically",
            "Integrate Indonesian cases into Earth system analysis",
        ],
        "advanced": [
            "Earth system modelling and EMIC/GCM experimentation",
            "Tipping point and resilience mathematics",
            "Anthropocene stratigraphy and global change science",
        ],
    },
]
