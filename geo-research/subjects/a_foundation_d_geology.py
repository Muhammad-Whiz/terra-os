# -*- coding: utf-8 -*-
# Division A — Foundations of Geography (A-01 .. A-07)
# Division D — Geology and Earth Sciences (D-01 .. D-10)
# Subject data module for "The Complete Geography Knowledge & University Curriculum"
# Schema contract: /home/z/my-project/geo-research/data/SCHEMA.md

SUBJECTS = [
    # ------------------------------------------------------------------ A-01
    {
        "code": "A-01",
        "division": "Foundations of Geography",
        "title": "Introduction to Geography (Pengantar Geografi)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 1",
        "credits": "2-3 SKS",
        "description": (
            "Introduction to Geography establishes geography as the systematic science of spatial "
            "distribution and human-environment interaction on the Earth's surface. The course examines "
            "the nature and scope of geography, its four foundational traditions - spatial, area studies, "
            "earth science, and human-environment - and the internal organization of the discipline into "
            "physical, human, and geographic-technique branches. Students review how geography is placed "
            "within Indonesian curricula from secondary school through S1 geography programs, survey "
            "fields of specialization from geomorphology to regional development planning, and consider "
            "geography's relationships with neighboring sciences such as geology, economics, sociology, "
            "and earth system science. The module closes with an orientation to professional career paths "
            "in geospatial technology, spatial planning, environmental management, disaster management, "
            "research, and education, including the Indonesian institutions that employ geographers."
        ),
        "objectives": [
            "Explain the nature and scope of geography as an integrating spatial science",
            "Describe the four traditions and connect them to modern subfields",
            "Map the branches of geography and their characteristic methods",
            "Position geography within Indonesian curricula and higher education structures",
            "Assess relationships between geography and neighboring sciences",
            "Identify career paths and institutions that employ geographers",
        ],
        "prerequisites": [
            "None (introductory course)",
            "Junior secondary school geography",
        ],
        "topics": [
            {
                "title": "Nature and Scope of Geography",
                "subtopics": [
                    "Etymology and classical definitions (geo-graphein)",
                    "Geography as an integrating spatial science",
                    "Fundamental questions: what, where, why, so what",
                    "Scale hierarchy from local to global",
                    "Geography between natural and social sciences",
                ],
            },
            {
                "title": "The Four Traditions of Geography",
                "subtopics": [
                    "Spatial tradition: geometry, location, movement",
                    "Area studies tradition: regional description and synthesis",
                    "Earth science tradition: physical geography roots",
                    "Human-environment tradition: man-land relations",
                    "Critiques and extensions of Pattison's 1964 model",
                ],
            },
            {
                "title": "Branches of Geography",
                "subtopics": [
                    "Physical geography subfields: geomorphology to biogeography",
                    "Human geography subfields: urban, economic, social",
                    "Geographic techniques: cartography, GIS, remote sensing",
                    "Regional geography as the integrative branch",
                    "Hybrid fields: hazards, medical, tourism geography",
                ],
            },
            {
                "title": "Geography in Indonesian Curricula",
                "subtopics": [
                    "Geography in the secondary Kurikulum Merdeka",
                    "Geography as an SMA elective specialization",
                    "S1 geography curriculum structure and SKS load",
                    "Graduate profiles and KKNI competency standards",
                    "Geography education (LPTK) teacher programs",
                ],
            },
            {
                "title": "Geography and Other Sciences",
                "subtopics": [
                    "Earth system science and geology linkages",
                    "Economics and regional science intersections",
                    "Sociology, demography, and spatial behavior",
                    "Ecology and environmental science bridges",
                    "Geomatics engineering and information technology",
                ],
            },
            {
                "title": "Geographic Methods Overview",
                "subtopics": [
                    "Field observation and landscape interpretation",
                    "Cartography and map reading fundamentals",
                    "Remote sensing and aerial imagery",
                    "Statistical and spatial data analysis",
                    "Qualitative and survey-based methods",
                ],
            },
            {
                "title": "Careers for Geographers",
                "subtopics": [
                    "GIS and the geospatial industry",
                    "Government agencies: Bappeda, BIG, BPS, BNPB",
                    "Environmental consulting and AMDAL practice",
                    "Research institutions and universities",
                    "Geography teaching and curriculum development",
                ],
            },
        ],
        "concepts": [
            "Spatial science",
            "Region and regional synthesis",
            "Human-environment interaction",
            "Scale and generalization",
            "Four traditions (Pattison, 1964)",
            "Branches of geography",
            "Space and place",
            "Landscape",
            "Location and distribution",
            "Geographic synthesis",
        ],
        "theories": [
            "Pattison's four traditions model (1964)",
            "Environmental determinism versus possibilism",
            "Geography as bridging (chorological) science",
            "Spatial science paradigm",
        ],
        "applications": [
            "Geospatial services in BIG and BPS operations",
            "Disaster risk analysis for BNPB and BPBD",
            "Spatial planning support in Bappeda offices",
            "AMDAL environmental impact consulting",
            "Secondary school geography teaching",
        ],
        "labs": [
            "Atlas and map reading exercises",
            "Thematic map of Indonesian population distribution",
            "Comparative analysis of geography curricula",
            "Campus-area spatial observation exercise",
        ],
        "fieldwork": [
            "Local field walk observing physical and human patterns",
            "Interview with a practicing Indonesian geographer",
        ],
        "software": [
            "Google Earth Pro",
            "QGIS (introductory)",
            "Microsoft Excel",
            "ArcGIS Online",
        ],
        "textbooks": [
            "Getis, A., Getis, J., & Fellmann, J. D. (2018). Introduction to Geography (15th ed.). McGraw-Hill Education.",
            "Haggett, P. (2001). Geography: A Global Synthesis. Prentice Hall.",
            "Dahlman, C. T., & Renwick, W. H. (2018). Introduction to Geography: People, Places, and Environment. Pearson.",
            "de Blij, H. J. (2012). Why Geography Matters: More Than Ever. Oxford University Press.",
            "Sumaatmadja, S. (1981). Studi Geografi: Suatu Pendekatan dan Analisis Keruangan. Penerbit ITB.",
        ],
        "competencies": [
            "Explain geography's scope and its four traditions",
            "Map the branches and fields of geography",
            "Relate geography to Indonesian curriculum policy",
            "Analyze interdisciplinary linkages of geography",
            "Evaluate career pathways and professional roles",
        ],
        "advanced": [
            "History and philosophy of geographic thought (A-02)",
            "Advanced spatial analysis and GIScience",
            "Interdisciplinary sustainability research",
        ],
    },
    # ------------------------------------------------------------------ A-02
    {
        "code": "A-02",
        "division": "Foundations of Geography",
        "title": "History and Philosophy of Geographic Thought (Sejarah dan Filsafat Pemikiran Geografi)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 1-2",
        "credits": "2-3 SKS",
        "description": (
            "This course traces the intellectual development of geography from classical antiquity to "
            "contemporary critical scholarship. Students examine Greek and Roman foundations in Strabo and "
            "Ptolemy, medieval Islamic geography through Al-Idrisi and Ibn Battuta, and the cartographic "
            "transformation of the Age of Exploration. The course follows the discipline's modernization "
            "through Humboldt and Ritter, Ratzel's anthropogeography, Vidal de la Blache's regional "
            "synthesis, Hettner's chorology, the Hartshorne-Schaefer exceptionalism debate, the "
            "quantitative revolution, and humanistic, radical, and critical turns. Special attention is "
            "given to the institutional development of geography in Indonesia, from colonial surveying of "
            "the Indies to the founding of the Faculty of Geography at Universitas Gadjah Mada in 1950 "
            "and the discipline's current roles in national planning and disaster studies."
        ),
        "objectives": [
            "Trace the development of geographic thought from antiquity to the present",
            "Compare major philosophical positions within the discipline",
            "Evaluate the Hartshorne-Schaefer exceptionalism debate",
            "Explain the impacts of the quantitative and critical turns",
            "Connect global intellectual history to the development of Indonesian geography",
        ],
        "prerequisites": [
            "Introduction to Geography",
        ],
        "topics": [
            {
                "title": "Classical Foundations",
                "subtopics": [
                    "Greek geography from Herodotus to Strabo",
                    "Ptolemy's Geographia and coordinate mapping",
                    "Roman and medieval encyclopedic traditions",
                    "T-O maps and Christian cosmography",
                    "Legacy of classical regional description",
                ],
            },
            {
                "title": "Islamic Geography",
                "subtopics": [
                    "Al-Khwarizmi and mathematical geography",
                    "Al-Idrisi's world maps and the Tabula Rogeriana",
                    "Travel geography: Ibn Battuta; Ibn Khaldun's asabiyyah insights",
                    "Trade-route geography of the Malay archipelago",
                    "Transmission into European Renaissance thought",
                ],
            },
            {
                "title": "Age of Exploration",
                "subtopics": [
                    "Iberian voyages and the expansion of world maps",
                    "Mercator projection and navigational cartography",
                    "Columbian exchange and global regional knowledge",
                    "Enlightenment encyclopedias and travel accounts",
                    "Varenius and early systematic geography",
                ],
            },
            {
                "title": "Humboldt, Ritter, and Professionalization",
                "subtopics": [
                    "Humboldt's physical science, isotherms, and Kosmos",
                    "Ritter's comparative regional geography",
                    "German university institutionalization",
                    "Geographical societies and the exploration era",
                    "Ratzel's anthropogeography and environmental determinism",
                ],
            },
            {
                "title": "French School and Anglo-American Debates",
                "subtopics": [
                    "Vidal de la Blache, possibilism, and genres de vie",
                    "Pays studies and regional monographs",
                    "Hettner's chorological conception",
                    "Hartshorne's areal differentiation synthesis",
                    "Schaefer's 1953 critique and the exceptionalism debate",
                ],
            },
            {
                "title": "Twentieth-Century Transformations",
                "subtopics": [
                    "Quantitative revolution and spatial science",
                    "Walter Isard and regional science",
                    "Humanistic geography: Tuan, Relph, place",
                    "Radical and Marxist geography: Harvey",
                    "Positivism and its critics",
                ],
            },
            {
                "title": "Contemporary and Indonesian Development",
                "subtopics": [
                    "Critical, post-structural, and postcolonial geography",
                    "GIScience and the digital turn",
                    "Colonial topographic surveying of the Indies",
                    "Faculty of Geography UGM founded 1950",
                    "Geography in Indonesian planning and disaster studies",
                ],
            },
        ],
        "concepts": [
            "Chorology",
            "Areal differentiation",
            "Possibilism",
            "Environmental determinism",
            "Landscape (Landschaft)",
            "Positivism",
            "Quantitative revolution",
            "Exceptionalism",
            "Critical geography",
            "Paradigm shift",
        ],
        "theories": [
            "Possibilism (Vidal de la Blache)",
            "Exceptionalism debate (Hartshorne versus Schaefer)",
            "Positivism and spatial science",
            "Humanistic geography of place and lifeworld",
            "Radical and Marxist critique (Harvey)",
        ],
        "applications": [
            "Historical analysis of Indonesian spatial planning doctrine",
            "Critical review of regional development narratives",
            "Curriculum design for geography education",
            "Archival and heritage map research",
            "Policy discourse analysis",
        ],
        "labs": [
            "Reading primary excerpts (Strabo, Ptolemy, Ibn Battuta)",
            "Comparative study of historical world maps",
            "Seminar debate: Hartshorne versus Schaefer",
            "Timeline construction of geographic thought",
        ],
        "fieldwork": [
            "Visit to a map archive or university map library",
            "Museum visit on colonial cartography",
        ],
        "software": [
            "David Rumsey Map Collection (online)",
            "Archive and library databases",
            "Zotero reference manager",
            "Presentation and visualization tools",
        ],
        "textbooks": [
            "Martin, G. J. (2005). All Possible Worlds: A History of Geographical Ideas (4th ed.). Oxford University Press.",
            "Livingstone, D. N. (1992). The Geographical Tradition. Blackwell.",
            "Johnston, R. J. (1997). Geography and Geographers: Anglo-American Human Geography since 1945 (6th ed.). Arnold.",
            "Peet, R. (1998). Modern Geographical Thought. Blackwell.",
            "Hartshorne, R. (1939). The Nature of Geography. Association of American Geographers.",
        ],
        "competencies": [
            "Trace major stages of geographic thought",
            "Compare competing philosophies of the discipline",
            "Evaluate the exceptionalism debate critically",
            "Relate global developments to Indonesian geography",
            "Critically analyze geographic texts and maps",
        ],
        "advanced": [
            "Poststructural and postcolonial geography",
            "History of cartography",
            "Historiography of Indonesian science",
        ],
    },
    # ------------------------------------------------------------------ A-03
    {
        "code": "A-03",
        "division": "Foundations of Geography",
        "title": "Principles, Concepts, and Approaches in Geography (Prinsip, Konsep, dan Pendekatan Geografi)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 1-2",
        "credits": "2 SKS",
        "description": (
            "This course systematizes the principles, core concepts, and analytic approaches that give "
            "geography its methodological identity. It reviews the classical Indonesian didactic triad - "
            "prinsip penyebaran (distribution), prinsip korrelasi (interrelation), and prinsip deskripsi "
            "(description) - alongside the international canon of spatial concepts. Students learn to "
            "operationalize location, distance, direction, region, scale, space, place, landscape, "
            "movement, accessibility, and interaction as analytic variables, and to select among spatial "
            "analysis, ecological, regional complex (kompleks kewilayahan), and dynamic physical and "
            "dynamic social approaches. The course trains explicit formulation of geographic questions - "
            "what, where, why, and so what - and demonstrates through Indonesian case studies of "
            "urbanization, plantation agriculture, and coastal disaster risk how each approach frames "
            "evidence, explanation, and prescription differently."
        ),
        "objectives": [
            "Apply the distribution, correlation, and description principles to cases",
            "Operationalize core geographic concepts in analysis",
            "Select appropriate approaches for specific geographic problems",
            "Formulate explicit geographic questions and hypotheses",
            "Synthesize explanations that integrate several approaches",
        ],
        "prerequisites": [
            "Introduction to Geography",
        ],
        "topics": [
            {
                "title": "Geographic Principles (Prinsip Geografi)",
                "subtopics": [
                    "Prinsip penyebaran: distribution of phenomena",
                    "Prinsip korrelasi: interrelation among phenomena",
                    "Prinsip deskripsi: description before explanation",
                    "The Indonesian didactic corpus in textbooks",
                    "From principles to geographic questions",
                ],
            },
            {
                "title": "Core Concepts I: Location and Distance",
                "subtopics": [
                    "Absolute versus relative location",
                    "Distance: metric, cost, cognitive",
                    "Direction and orientation",
                    "Accessibility and connectivity",
                    "Site and situation",
                ],
            },
            {
                "title": "Core Concepts II: Space and Region",
                "subtopics": [
                    "Space: absolute, relative, relational",
                    "Place and sense of place",
                    "Region: formal, functional, perceptual",
                    "Scale: local to global",
                    "Landscape as integrative object",
                ],
            },
            {
                "title": "Core Concepts III: Interaction and Movement",
                "subtopics": [
                    "Movement and flows",
                    "Spatial interaction and gravity ideas",
                    "Distance decay",
                    "Diffusion of innovations",
                    "Networks and connectivity",
                ],
            },
            {
                "title": "Approaches in Geographic Analysis",
                "subtopics": [
                    "Spatial analysis approach",
                    "Ecological approach (man-environment)",
                    "Regional complex (kompleks kewilayahan) approach",
                    "Dynamic physical approach",
                    "Dynamic social approach",
                ],
            },
            {
                "title": "Choosing and Combining Approaches",
                "subtopics": [
                    "Framing what-where-why questions",
                    "Matching approach to research problem",
                    "Case: urban growth in Indonesian cities",
                    "Case: plantation and paddy land-use change",
                    "Case: disaster risk in coastal zones",
                ],
            },
            {
                "title": "Geographic Explanation and Synthesis",
                "subtopics": [
                    "Description, analysis, interpretation, prescription",
                    "Modeling and generalization",
                    "Levels of analysis from individual to global",
                    "Writing geographic arguments",
                    "Ethics and values in geographic research",
                ],
            },
        ],
        "concepts": [
            "Distribution",
            "Correlation",
            "Location",
            "Distance decay",
            "Region",
            "Scale",
            "Space and place",
            "Landscape",
            "Accessibility",
            "Spatial interaction",
            "Kompleks kewilayahan",
        ],
        "theories": [
            "Tobler's First Law of Geography",
            "Central place theory (Christaller)",
            "Von Thunen's agricultural location model",
            "Determinism versus possibilism",
            "Systems and ecological frameworks",
        ],
        "applications": [
            "Local government spatial profiling",
            "School geography lesson design",
            "Regional development problem analysis",
            "Environmental and hazard assessment frameworks",
        ],
        "labs": [
            "Applying the three principles to one Indonesian case",
            "Concept mapping of geographic core concepts",
            "Comparative case analysis by approach",
            "Structured geographic question formulation",
        ],
        "fieldwork": [
            "Village-level observation using the monographic frame",
            "Market or transit-hub interaction survey",
        ],
        "software": [
            "QGIS",
            "Google Earth Pro",
            "Microsoft Excel",
            "Concept-mapping tools (e.g., XMind)",
            "ArcGIS Online",
        ],
        "textbooks": [
            "Getis, A., Getis, J., & Fellmann, J. D. (2018). Introduction to Geography (15th ed.). McGraw-Hill Education.",
            "Abler, R., Adams, J. S., & Gould, P. (1972). Spatial Organization: The Geographer's View of the World. Prentice Hall.",
            "Johnston, R. J., Gregory, D., Pratt, G., & Watts, M. (Eds.). (2000). The Dictionary of Human Geography (4th ed.). Blackwell.",
            "Sumaatmadja, S. (1981). Studi Geografi: Suatu Pendekatan dan Analisis Keruangan. Penerbit ITB.",
            "Haggett, P. (1965). Locational Analysis in Human Geography. Edward Arnold.",
        ],
        "competencies": [
            "Apply distribution, correlation, and description principles",
            "Operationalize core geographic concepts",
            "Select appropriate analytic approaches",
            "Formulate rigorous geographic questions",
            "Synthesize multi-approach explanations",
        ],
        "advanced": [
            "Spatial econometrics and regional science",
            "Landscape and political ecology",
            "Geographic ontology and GIScience theory",
        ],
    },
    # ------------------------------------------------------------------ A-04
    {
        "code": "A-04",
        "division": "Foundations of Geography",
        "title": "Spatial Thinking and Basic Spatial Analysis (Berpikir Spasial dan Analisis Keruangan Dasar)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 1-2",
        "credits": "2-3 SKS",
        "description": (
            "Spatial Thinking and Basic Spatial Analysis develops the cognitive core of geographic "
            "reasoning: the ability to perceive, represent, and analyze patterns and processes across "
            "space. The course treats fundamental spatial concepts - location, distance, direction, "
            "adjacency, contiguity - cognitive and mental maps, and the distinction between spatial "
            "pattern and spatial process. Students classify point, line, area, and surface phenomena; "
            "analyze distance decay, agglomeration, accessibility, and spatial interaction; and receive "
            "an accessible introduction to spatial autocorrelation using Moran's I. Laboratory sessions "
            "emphasize reading and criticizing choropleth maps, understanding scale effects and "
            "generalization, and recognizing the modifiable areal unit problem. Applications use "
            "Indonesian datasets, from urban market clusters to district-level poverty and population "
            "maps, so that spatial reasoning is practiced on real geographies."
        ),
        "objectives": [
            "Reason spatially about patterns, processes, and relationships",
            "Read and critique thematic maps, including choropleth schemes",
            "Compute and interpret basic spatial statistics such as Moran's I",
            "Analyze distance decay, agglomeration, and spatial interaction",
            "Recognize scale effects, MAUP, and ecological fallacy in analysis",
        ],
        "prerequisites": [
            "Introduction to Geography",
            "Basic statistics",
        ],
        "topics": [
            {
                "title": "Foundations of Spatial Thinking",
                "subtopics": [
                    "Spatial concepts: location, distance, adjacency",
                    "Spatial reasoning in problem solving",
                    "Cognitive maps and spatial cognition",
                    "Mental maps and place perception",
                    "Lynch's elements: paths, edges, districts, nodes, landmarks",
                ],
            },
            {
                "title": "Spatial Patterns and Processes",
                "subtopics": [
                    "Pattern versus process distinction",
                    "Point patterns: dispersion and clustering",
                    "Line patterns: networks and flows",
                    "Area patterns: density and fragmentation",
                    "Surfaces: continuous fields and gradients",
                ],
            },
            {
                "title": "Distance, Interaction, Agglomeration",
                "subtopics": [
                    "Distance decay and friction of distance",
                    "Gravity and potential models",
                    "Agglomeration economies and clustering",
                    "Core-periphery tendencies",
                    "Accessibility measures",
                ],
            },
            {
                "title": "Introduction to Spatial Statistics",
                "subtopics": [
                    "Spatial autocorrelation concept",
                    "Moran's I intuition and interpretation",
                    "Nearest-neighbor statistics",
                    "Hot spots and outliers",
                    "Limits of spatial inference",
                ],
            },
            {
                "title": "Reading Thematic Maps",
                "subtopics": [
                    "Choropleth classification schemes",
                    "Proportional symbols and dot maps",
                    "Color, perception, and misreading",
                    "Map critique exercises",
                    "Ethics of map communication",
                ],
            },
            {
                "title": "Scale and Generalization",
                "subtopics": [
                    "Scale effects on pattern visibility",
                    "Modifiable areal unit problem (MAUP)",
                    "Ecological fallacy",
                    "Generalization and symbolization",
                    "Multi-scale analysis strategies",
                ],
            },
            {
                "title": "Applied Spatial Problem Solving",
                "subtopics": [
                    "Facility location reasoning",
                    "Service area and catchment analysis",
                    "Equity and access case studies",
                    "Indonesian district poverty mapping",
                    "Retail market catchment estimation",
                ],
            },
        ],
        "concepts": [
            "Cognitive map",
            "Distance decay",
            "Agglomeration",
            "Spatial autocorrelation",
            "Pattern and process",
            "Point, line, area, surface",
            "Scale",
            "Generalization",
            "Modifiable areal unit problem",
            "Accessibility",
            "Mental map",
        ],
        "theories": [
            "Tobler's First Law of Geography",
            "Gravity model of spatial interaction",
            "Lynch's imageability framework",
            "Aggregation and MAUP theory",
            "Central place logic (introduction)",
        ],
        "applications": [
            "District-level poverty and welfare mapping",
            "Retail and market catchment analysis",
            "Health facility accessibility assessment",
            "Evacuation and public service coverage planning",
        ],
        "labs": [
            "Choropleth map reading and critique",
            "Moran's I computation on Indonesian district data",
            "Cognitive map sketching exercise",
            "Nearest-neighbor point pattern analysis",
        ],
        "fieldwork": [
            "Campus-area cognitive mapping survey",
            "Market cluster observation in a local town",
        ],
        "software": [
            "QGIS",
            "GeoDa",
            "R (sf, spdep packages)",
            "Google Earth Pro",
            "Microsoft Excel",
        ],
        "textbooks": [
            "Golledge, R. G., & Stimson, R. J. (1997). Spatial Behavior: A Geographic Perspective. Guilford Press.",
            "de Smith, M. J., Goodchild, M. F., & Longley, P. A. (2018). Geospatial Analysis (6th ed.). Winchelsea Press.",
            "National Research Council. (2006). Learning to Think Spatially. National Academies Press.",
            "Longley, P. A., Goodchild, M. F., Maguire, D. J., & Rhind, D. W. (2015). Geographic Information Science and Systems (4th ed.). Wiley.",
            "Kitchin, R., & Freundschuh, S. (Eds.). (2000). Cognitive Mapping: Past, Present and Future. Routledge.",
        ],
        "competencies": [
            "Reason spatially about patterns and processes",
            "Interpret choropleth and thematic maps critically",
            "Compute basic spatial statistics",
            "Recognize scale and aggregation effects",
            "Apply spatial reasoning to practical problems",
        ],
        "advanced": [
            "Spatial econometrics",
            "Geostatistics and kriging",
            "Spatial cognition and GIS usability research",
        ],
    },
    # ------------------------------------------------------------------ A-05
    {
        "code": "A-05",
        "division": "Foundations of Geography",
        "title": "Geographic Data and Information (Data dan Informasi Geografis)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 2-3",
        "credits": "2-3 SKS",
        "description": (
            "Geographic Data and Information introduces the data foundations of modern geographic "
            "practice. The course distinguishes spatial (geometric) data from attribute data, surveys "
            "acquisition channels including census and survey statistics, field observation, topographic "
            "and thematic mapping, remote sensing, and volunteered geographic information, and examines "
            "measurement scales (nominal, ordinal, interval, ratio) that condition mapping and analysis. "
            "Students learn georeferencing fundamentals - coordinate systems, datums including the "
            "Indonesian DGN-95, map projections - and standards for metadata, interoperability, and "
            "quality (accuracy, precision, completeness, currency, consistency). The course reviews big "
            "geodata streams and Indonesia's national geospatial information infrastructure (IGN) managed "
            "by BIG, the One Map Policy, INA-Geoportal services, and BPS statistical products, showing "
            "how reliable geographic data underpin evidence-based spatial planning and disaster "
            "management in Indonesia."
        ),
        "objectives": [
            "Classify spatial and attribute data and their sources",
            "Apply measurement scales to geographic variables",
            "Georeference datasets using national datums and projections",
            "Document metadata and evaluate data quality",
            "Use Indonesian geospatial infrastructure and BPS data services",
        ],
        "prerequisites": [
            "Introduction to Geography",
            "Basic statistics",
        ],
        "topics": [
            {
                "title": "Nature of Geographic Data",
                "subtopics": [
                    "Spatial data: geometry and topology",
                    "Attribute data: themes and indicators",
                    "Raster versus vector representations",
                    "Data models and structures",
                    "Spatial reference and coordinates",
                ],
            },
            {
                "title": "Data Sources",
                "subtopics": [
                    "Census and population data (BPS Sensus Penduduk)",
                    "Survey data: Susenas, Podes",
                    "Topographic and thematic maps",
                    "Remote sensing imagery products (Landsat, Sentinel)",
                    "Volunteered and social-sensing data",
                ],
            },
            {
                "title": "Scales of Measurement",
                "subtopics": [
                    "Nominal and categorical data",
                    "Ordinal ranking data",
                    "Interval data",
                    "Ratio data",
                    "Implications for mapping and statistics",
                ],
            },
            {
                "title": "Georeferencing Fundamentals",
                "subtopics": [
                    "Coordinate systems and datums",
                    "DGN-95 Indonesian national geodetic datum",
                    "Map projections and distortions",
                    "Geocoding and address matching",
                    "Transformation and image registration",
                ],
            },
            {
                "title": "Metadata and Data Quality",
                "subtopics": [
                    "Metadata standards (ISO 19115)",
                    "Positional and attribute accuracy",
                    "Completeness, currency, consistency",
                    "Lineage and provenance",
                    "Error propagation awareness",
                ],
            },
            {
                "title": "Big Geodata",
                "subtopics": [
                    "GPS traces and mobility data",
                    "Social media geosensing",
                    "Satellite big data and cloud analytics",
                    "Data mining challenges",
                    "Privacy and research ethics",
                ],
            },
            {
                "title": "Indonesian Geospatial Infrastructure",
                "subtopics": [
                    "IGN: Informasi Geospasial Nasional (BIG)",
                    "One Map Policy (Kebijakan Satu Peta)",
                    "Thematic geospatial information standards",
                    "INA-Geoportal and open data services",
                    "Institutional roles: BIG, BPS, line ministries",
                ],
            },
        ],
        "concepts": [
            "Spatial versus attribute data",
            "Vector and raster",
            "Datum and projection",
            "Metadata",
            "Data quality",
            "Scale of measurement",
            "Georeferencing",
            "Geocoding",
            "Big geodata",
            "IGN (Informasi Geospasial Nasional)",
            "One Map Policy",
        ],
        "theories": [
            "Data-information-knowledge hierarchy (DIKW)",
            "ISO geographic information standards model",
            "FAIR data principles",
            "Tobler's First Law as an analytic assumption",
        ],
        "applications": [
            "Statistical mapping support for BPS products",
            "Disaster data services for BNPB and BPBD",
            "Land administration under the One Map Policy",
            "Environmental monitoring with satellite imagery",
        ],
        "labs": [
            "Downloading and documenting BPS district data",
            "Georeferencing a scanned topographic map",
            "Building metadata for a dataset",
            "Raster-vector conversion exercise",
        ],
        "fieldwork": [
            "Field data collection with GPS",
            "Ground-truthing satellite imagery locally",
        ],
        "software": [
            "QGIS",
            "ArcGIS Pro",
            "Google Earth Engine",
            "PostgreSQL/PostGIS",
            "Microsoft Excel",
        ],
        "textbooks": [
            "Longley, P. A., Goodchild, M. F., Maguire, D. J., & Rhind, D. W. (2015). Geographic Information Science and Systems (4th ed.). Wiley.",
            "DeMers, M. N. (2009). Fundamentals of Geographic Information Systems (4th ed.). Wiley.",
            "Lo, C. P., & Yeung, A. K. W. (2007). Concepts and Techniques of Geographic Information Systems (2nd ed.). Prentice Hall.",
            "Kitchin, R. (2014). The Data Revolution: Big Data, Open Data, Data Infrastructures and Their Consequences. Sage.",
            "Kraak, M.-J., & Ormeling, F. (2010). Cartography: Visualization of Spatial Data (3rd ed.). Guilford Press.",
        ],
        "competencies": [
            "Classify geographic data types and sources",
            "Apply measurement scales to geographic variables",
            "Georeference data using Indonesian datums",
            "Document metadata and evaluate quality",
            "Access national geospatial infrastructure services",
        ],
        "advanced": [
            "Spatial databases and data engineering",
            "Satellite image analytics pipelines",
            "Geospatial data governance and law",
        ],
    },
    # ------------------------------------------------------------------ A-06
    {
        "code": "A-06",
        "division": "Foundations of Geography",
        "title": "Geography and Interdisciplinary Studies (Geografi dan Studi Interdisipliner)",
        "level": "S1-S2 bridging",
        "semester": "Typically Semester 4-6",
        "credits": "2 SKS",
        "description": (
            "Geography and Interdisciplinary Studies positions geography as a bridging science that "
            "integrates physical, social, and technical knowledge around questions of space, place, and "
            "environment. The course maps the discipline's interfaces with geology and earth sciences, "
            "biology and ecology, economics and regional science, sociology, urban and regional planning, "
            "geomatics engineering, and public health. Students study the human-environment tradition "
            "from determinism and possibilism through cultural and political ecology to contemporary "
            "sustainability science and coupled human-earth system frameworks, and learn design "
            "strategies for interdisciplinary research: problem framing, concept integration, boundary "
            "objects, mixed methods, and team-based workflows. Indonesian applications include integrated "
            "watershed management, transboundary haze, disaster risk governance, and the health geography "
            "of vector-borne disease, illustrating how geographers synthesize knowledge across "
            "disciplinary boundaries for policy."
        ),
        "objectives": [
            "Explain geography's interfaces with natural, social, and technical sciences",
            "Trace the human-environment tradition from determinism to sustainability science",
            "Design interdisciplinary research questions and mixed-method workflows",
            "Analyze Indonesian environmental cases requiring cross-disciplinary synthesis",
            "Communicate effectively across disciplinary audiences",
        ],
        "prerequisites": [
            "Introduction to Geography",
            "Physical geography fundamentals",
            "Human geography fundamentals",
        ],
        "topics": [
            {
                "title": "Geography as a Bridging Science",
                "subtopics": [
                    "Integration across natural, social, technical domains",
                    "Chorology and synthesis traditions",
                    "Boundary crossing as method",
                    "Disciplinarity, interdisciplinarity, transdisciplinarity",
                    "Risks and rewards of integration",
                ],
            },
            {
                "title": "Links with Natural Sciences",
                "subtopics": [
                    "Geology: hazards, resources, landforms",
                    "Biology: biogeography and ecosystems",
                    "Climatology and atmospheric science",
                    "Soil science and land evaluation",
                    "Hydrology and water resources",
                ],
            },
            {
                "title": "Links with Social Sciences",
                "subtopics": [
                    "Economics: location theory and regional science",
                    "Sociology: spatial behavior and segregation",
                    "Demography and population geography",
                    "Political science: territory and governance",
                    "Anthropology: culture and place",
                ],
            },
            {
                "title": "Links with Engineering and Health",
                "subtopics": [
                    "Geomatics and surveying engineering",
                    "Urban and regional planning",
                    "Medical geography and public health",
                    "Epidemiology of vector-borne disease",
                    "Disaster engineering and risk reduction",
                ],
            },
            {
                "title": "Human-Environment Tradition",
                "subtopics": [
                    "From determinism to possibilism",
                    "Cultural ecology",
                    "Political ecology",
                    "Resilience and vulnerability frameworks",
                    "Earth system and Anthropocene debates",
                ],
            },
            {
                "title": "Interdisciplinary Research Design",
                "subtopics": [
                    "Problem framing across disciplines",
                    "Concept integration and boundary objects",
                    "Mixed-methods strategies",
                    "Team science workflows",
                    "Indonesian cases: watersheds, haze, coastal risk",
                    "Sustainability science orientation",
                ],
            },
        ],
        "concepts": [
            "Interdisciplinarity",
            "Boundary object",
            "Human-environment interaction",
            "Vulnerability and resilience",
            "Sustainability science",
            "Land change science",
            "Medical geography",
            "Geomatics",
            "Political ecology",
            "Anthropocene",
        ],
        "theories": [
            "Coupled human-environment systems framework",
            "Social-ecological systems framework (Ostrom)",
            "Political ecology",
            "Sustainability science (Kates and colleagues)",
            "Land change science",
        ],
        "applications": [
            "Integrated watershed management studies",
            "Transboundary haze analysis",
            "Disaster risk governance research",
            "Health mapping of malaria and dengue",
            "AMDAL multi-disciplinary assessment teams",
        ],
        "labs": [
            "Interdisciplinary concept-mapping exercise",
            "Mixed-methods design workshop",
            "Joint analysis of watershed case data",
            "Policy brief drafting",
        ],
        "fieldwork": [
            "Multi-stakeholder site visit (watershed or coastal)",
            "Interviews across sectoral agencies",
        ],
        "software": [
            "QGIS",
            "R (statistical analysis)",
            "NVivo (qualitative coding)",
            "Mendeley/Zotero reference managers",
        ],
        "textbooks": [
            "Turner, B. L., Clark, W. C., Kates, R. W., Richards, J. F., Mathews, J. T., & Meyer, W. B. (Eds.). (1990). The Earth as Transformed by Human Action. Cambridge University Press.",
            "Goudie, A. S. (2018). Human Impact on the Natural Environment (8th ed.). Wiley-Blackwell.",
            "Moran, E. F. (2016). People and Nature: An Introduction to Human Ecological Relations (2nd ed.). Wiley-Blackwell.",
            "Castree, N. (2014). Making Sense of Nature. Routledge.",
            "Braun, B., & Castree, N. (Eds.). (1998). Remaking Reality: Nature at the Millennium. Routledge.",
        ],
        "competencies": [
            "Explain geography's interfaces with cognate disciplines",
            "Design interdisciplinary research questions",
            "Apply human-environment frameworks",
            "Integrate mixed methods in case studies",
            "Communicate across disciplinary audiences",
        ],
        "advanced": [
            "Sustainability transitions research",
            "Earth system governance",
            "Health geography and spatial epidemiology",
        ],
    },
    # ------------------------------------------------------------------ A-07
    {
        "code": "A-07",
        "division": "Foundations of Geography",
        "title": "Regional Geography and Area Monographs (Geografi Regional dan Monografi)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 3-5",
        "credits": "3 SKS",
        "description": (
            "Regional Geography and Area Monographs trains students to describe, delimit, and synthesize "
            "regions. The course examines the concept of region, distinctions among formal (uniform), "
            "functional (nodal), and perceptual (vernacular) regions, and regionalization methods from "
            "indicator weighting and overlay to statistical clustering. It gives special weight to the "
            "monograph method (metode monografik), long used in Indonesian geographic education and "
            "regional planning documentation, and to techniques of regional synthesis writing that "
            "integrate physical, social, and economic conditions. Students survey world regional "
            "geography and then apply the monographic method to Indonesian macro-regions - Java, "
            "Sumatra, Kalimantan, Sulawesi, Papua, and Bali-Nusa Tenggara - producing structured regional "
            "portraits that connect natural conditions, population, livelihood systems, and regional "
            "development policy."
        ),
        "objectives": [
            "Define and delimit formal, functional, and perceptual regions",
            "Apply indicator and clustering methods of regionalization",
            "Prepare monographic documents using the metode monografik",
            "Write integrated regional syntheses with cartographic support",
            "Compare Indonesian macro-regions and connect analysis to planning",
        ],
        "prerequisites": [
            "Introduction to Geography",
            "Geographic principles and concepts",
        ],
        "topics": [
            {
                "title": "Concept and Theory of Region",
                "subtopics": [
                    "Region as analytic and planning unit",
                    "Formal (uniform) regions",
                    "Functional (nodal) regions",
                    "Perceptual (vernacular) regions",
                    "Region-building and regional identity",
                ],
            },
            {
                "title": "Regionalization Methods",
                "subtopics": [
                    "Indicator selection and weighting",
                    "Overlay and composite indexing",
                    "Statistical clustering and typologies",
                    "Boundary delimitation problems",
                    "Scale and aggregation effects",
                ],
            },
            {
                "title": "Monograph Method (Metode Monografik)",
                "subtopics": [
                    "Historical use in Indonesian geography",
                    "Standard monographic components",
                    "Physical condition sections",
                    "Population and livelihood sections",
                    "Infrastructure and institutional sections",
                ],
            },
            {
                "title": "Regional Synthesis Writing",
                "subtopics": [
                    "Systematic versus thematic organization",
                    "Integrating physical and human evidence",
                    "Regional problems and potentials",
                    "Development strategy formulation",
                    "Referencing and cartographic support",
                ],
            },
            {
                "title": "World Regional Geography Overview",
                "subtopics": [
                    "Major world realms and defining criteria",
                    "Development contrasts and typologies",
                    "Globalization and regional restructuring",
                    "Case realms: East Asia, South Asia, Africa",
                    "Comparative regional method",
                ],
            },
            {
                "title": "Indonesian Regional Geography I",
                "subtopics": [
                    "Java: volcanic core and demographic weight",
                    "Sumatra: Barisan axis and plantation coasts",
                    "Kalimantan: basins, peatlands, extractive economy",
                    "Sulawesi: four arms, nickel frontier, Wallace's Line",
                ],
            },
            {
                "title": "Indonesian Regional Geography II",
                "subtopics": [
                    "Papua: highlands, southern savannas, autonomy issues",
                    "Bali-Nusa Tenggara: seasonal tropics and tourism",
                    "Wallace and Weber biogeographic lines",
                    "Provincial disparity and center-region relations",
                    "Monographic study of one selected region",
                ],
            },
        ],
        "concepts": [
            "Region",
            "Regionalization",
            "Monograph method",
            "Formal region",
            "Functional region",
            "Perceptual region",
            "Regional synthesis",
            "Wallace's Line",
            "Regional disparity",
            "Area studies",
        ],
        "theories": [
            "Formal-functional-perceptual regional taxonomy",
            "Sequence occupance (Whittlesey)",
            "Core-periphery and dependency perspectives",
            "World-systems theory (introduction)",
            "Regional disparity and convergence models",
        ],
        "applications": [
            "District and provincial regional profiles",
            "RTRW spatial planning support documents",
            "Tourism area monographs",
            "Regional investment potential studies",
        ],
        "labs": [
            "Indicator-based regionalization of Indonesian provinces",
            "Monograph outline construction",
            "Regional synthesis writing workshop",
            "Comparative world realm analysis",
        ],
        "fieldwork": [
            "Village or district monographic field study",
            "Regional observation traverse (market, port, farm)",
        ],
        "software": [
            "QGIS",
            "Microsoft Excel",
            "SPSS or R (clustering)",
            "Google Earth Pro",
        ],
        "textbooks": [
            "de Blij, H. J., Muller, P. O., & Nijman, J. (2014). Geography: Realms, Regions, and Concepts (16th ed.). Wiley.",
            "Hartshorne, R. (1959). Perspective on the Nature of Geography. Rand McNally.",
            "Minshull, R. (1967). Regional Geography: Theory and Practice. Hutchinson.",
            "Fisher, C. A. (1964). South-East Asia: A Social, Economic and Political Geography. Methuen.",
        ],
        "competencies": [
            "Delimit and classify regions with data",
            "Prepare monographic regional documents",
            "Write integrated regional syntheses",
            "Compare Indonesian macro-regions systematically",
            "Connect regional analysis to planning policy",
        ],
        "advanced": [
            "Regional science and spatial econometrics",
            "Indonesian area studies",
            "Critical regionalism and region-making research",
        ],
    },
    # ------------------------------------------------------------------ D-01
    {
        "code": "D-01",
        "division": "Geology and Earth Sciences",
        "title": "Introduction to Geology (Geologi Umum)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 1",
        "credits": "3 SKS",
        "description": (
            "Introduction to Geology presents the scope and unifying concepts of geological science as "
            "the foundation for earth science study. The course surveys Earth's internal structure - "
            "crust, mantle, and core - the rock cycle, the distinction between minerals and rocks, and "
            "the organization of geological time using relative and radiometric dating. Students learn "
            "uniformitarianism as the methodological key to reading landscapes and strata, receive an "
            "overview of plate tectonics as the master framework for geological processes, and are "
            "introduced to geological maps, cross-sections, and field relationships. The course closes "
            "with the geology of Indonesia, emphasizing the stable Sunda Shelf, the active volcanic arcs "
            "of the Sunda-Banda system, and the collision zones of Sulawesi, the Molucca Sea, and Banda, "
            "which make the archipelago a natural laboratory for geological study."
        ),
        "objectives": [
            "Describe Earth's internal structure and major materials",
            "Apply relative and radiometric dating logic to geologic problems",
            "Explain plate tectonics as the unifying framework",
            "Read and interpret introductory geological maps",
            "Summarize the geological framework of Indonesia",
        ],
        "prerequisites": [
            "High school earth science",
        ],
        "topics": [
            {
                "title": "Scope of Geology",
                "subtopics": [
                    "Physical and historical geology branches",
                    "Economic geology and resources",
                    "Engineering and environmental geology",
                    "Geology as a historical science",
                    "Methods: observation, mapping, dating",
                ],
            },
            {
                "title": "Earth's Internal Structure",
                "subtopics": [
                    "Crust: oceanic and continental",
                    "Mantle and its compositional zones",
                    "Core and the geodynamo",
                    "Moho, Gutenberg, and Lehmann discontinuities",
                    "Evidence from seismology and meteorites",
                ],
            },
            {
                "title": "Minerals and Rocks",
                "subtopics": [
                    "Mineral definition and properties",
                    "Rock-forming mineral groups",
                    "Igneous, sedimentary, metamorphic classes",
                    "Rock cycle and material transfer",
                    "Hand specimen basics",
                ],
            },
            {
                "title": "Geological Time",
                "subtopics": [
                    "Relative dating principles",
                    "Radiometric dating and isotopes",
                    "Structure of the geologic time scale",
                    "Deep time and the age of Earth",
                    "Rates of geological processes",
                ],
            },
            {
                "title": "Uniformitarianism and Geologic Reasoning",
                "subtopics": [
                    "Hutton, Playfair, and Lyell",
                    "Actualism and process analogy",
                    "Catastrophism debate",
                    "Reading landscapes as records",
                    "Limits of uniformitarian inference",
                ],
            },
            {
                "title": "Plate Tectonics Overview",
                "subtopics": [
                    "Lithosphere and plate boundaries",
                    "Divergent, convergent, transform settings",
                    "Hotspots and intraplate activity",
                    "Tectonic control of rock distribution",
                    "Tectonics as unifying theory",
                ],
            },
            {
                "title": "Geologic Maps and Indonesian Geology",
                "subtopics": [
                    "Map elements and rock units",
                    "Cross-sections and block diagrams",
                    "Sunda Shelf and the stable core",
                    "Active volcanic arcs of the Sunda-Banda system",
                    "Collision zones: Sulawesi, Molucca Sea, Banda",
                ],
            },
        ],
        "concepts": [
            "Crust, mantle, core",
            "Rock cycle",
            "Mineral versus rock",
            "Geologic time scale",
            "Uniformitarianism",
            "Plate boundary",
            "Unconformity",
            "Geologic map",
            "Sunda Shelf",
            "Radiometric dating",
        ],
        "theories": [
            "Uniformitarianism (actualism)",
            "Plate tectonics",
            "Rock cycle model",
            "Radioactive decay and isotope dating",
            "Nebular origin of the Earth",
        ],
        "applications": [
            "Geotechnical site investigation support",
            "Mineral and energy resource exploration",
            "Groundwater and geothermal assessment",
            "Hazard evaluation for spatial planning",
        ],
        "labs": [
            "Mineral and rock hand-specimen identification",
            "Geologic map reading exercises",
            "Cross-section sketching",
            "Relative dating sequence problems",
        ],
        "fieldwork": [
            "Local outcrop visit and description",
            "Campus-area building stone and rock survey",
        ],
        "software": [
            "Google Earth Pro",
            "QGIS",
            "Mindat.org mineral database",
            "Stereonet (introductory)",
            "Cross-section drafting tools",
        ],
        "textbooks": [
            "Tarbuck, E. J., & Lutgens, F. K. (2015). Earth Science (14th ed.). Pearson.",
            "Grotzinger, J., & Jordan, T. H. (2014). Understanding Earth (7th ed.). W. H. Freeman.",
            "Skinner, B. J., & Porter, S. C. (1995). The Dynamic Earth: An Introduction to Physical Geology. Wiley.",
            "Plummer, C. C., Carlson, D. H., & Hammersley, L. (2013). Physical Geology (14th ed.). McGraw-Hill.",
        ],
        "competencies": [
            "Describe Earth structure and materials",
            "Apply relative and radiometric dating logic",
            "Explain plate tectonic settings",
            "Read simple geological maps",
            "Relate tectonics to Indonesian geology",
        ],
        "advanced": [
            "Geochemistry and isotope geology",
            "Geophysics and seismology",
            "Basin analysis and sedimentology",
        ],
    },
    # ------------------------------------------------------------------ D-02
    {
        "code": "D-02",
        "division": "Geology and Earth Sciences",
        "title": "Mineralogy (Mineralogi)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 2-3",
        "credits": "2-3 SKS",
        "description": (
            "Mineralogy examines the composition, crystal structure, and physical properties of minerals "
            "as the building blocks of rocks and ores. The course covers crystallography - lattices, the "
            "seven crystal systems, Miller indices - and mineral chemistry, emphasizing ionic substitution, "
            "solid solution, and the silicate groups from nesosilicates to tectosilicates. Students master "
            "hand-specimen identification using hardness, cleavage, fracture, luster, streak, habit, and "
            "specific gravity, and extend this to optical and instrumental identification with the "
            "polarizing microscope, X-ray diffraction, and microanalysis. The course surveys rock-forming "
            "minerals, accessory minerals, and economically significant ore minerals, then situates them "
            "in Indonesia's mineral endowment: the nickel laterites of Sulawesi and Halmahera, Bangka-"
            "Belitung tin placers, Bintan bauxite, epithermal gold, and the porphyry copper-gold systems "
            "of Grasberg and Batu Hijau."
        ),
        "objectives": [
            "Explain crystal structures and mineral chemistry",
            "Classify silicate groups by structure",
            "Identify minerals from physical and optical properties",
            "Distinguish rock-forming and ore minerals",
            "Assess Indonesian mineral resources and their settings",
        ],
        "prerequisites": [
            "Introduction to Geology",
            "General chemistry",
        ],
        "topics": [
            {
                "title": "Crystallography",
                "subtopics": [
                    "Crystal lattices and unit cells",
                    "Seven crystal systems and thirty-two classes",
                    "Miller indices and crystal forms",
                    "Symmetry elements",
                    "Polymorphism and pseudomorphism",
                ],
            },
            {
                "title": "Mineral Chemistry",
                "subtopics": [
                    "Ionic substitution and solid solution",
                    "Coordination and charge balance",
                    "Reading mineral formulas",
                    "Major rock-forming element behavior",
                    "Stability relations (introduction)",
                ],
            },
            {
                "title": "Silicate Mineral Groups",
                "subtopics": [
                    "Nesosilicates: olivine, garnet",
                    "Sorosilicates and cyclosilicates",
                    "Inosilicates: pyroxene and amphibole",
                    "Phyllosilicates: micas and clay minerals",
                    "Tectosilicates: quartz, feldspars, feldspathoids",
                ],
            },
            {
                "title": "Physical Properties and Identification",
                "subtopics": [
                    "Mohs hardness and scratch tests",
                    "Cleavage, fracture, parting",
                    "Luster, streak, color",
                    "Habit and twinning",
                    "Specific gravity and magnetism",
                ],
            },
            {
                "title": "Analytical Identification Methods",
                "subtopics": [
                    "Polarizing microscope basics",
                    "X-ray diffraction (XRD)",
                    "Electron microscopy and microprobe",
                    "Spectroscopic techniques",
                    "Systematic hand-specimen workflow",
                ],
            },
            {
                "title": "Rock-Forming and Ore Minerals; Indonesian Resources",
                "subtopics": [
                    "Framework silicates of common rocks",
                    "Accessory minerals",
                    "Ore minerals: sulfides, oxides, hydroxides",
                    "Nickel laterites of Sulawesi and Halmahera",
                    "Bangka-Belitung tin and Bintan bauxite",
                    "Porphyry Cu-Au systems: Grasberg, Batu Hijau",
                ],
            },
        ],
        "concepts": [
            "Crystal structure",
            "Solid solution",
            "Silicate tetrahedron",
            "Mohs hardness",
            "Cleavage",
            "Luster",
            "Polymorph",
            "Ore mineral",
            "Laterite",
            "Porphyry deposit",
        ],
        "theories": [
            "Bowen's reaction series (mineral stability)",
            "Crystal field theory of color and magnetism",
            "Solid solution and phase rule relations",
            "Goldschmidt's geochemical classification",
        ],
        "applications": [
            "Mineral exploration and ore characterization",
            "Industrial mineral evaluation",
            "Construction and ceramic material testing",
            "Museum curation and geoheritage",
        ],
        "labs": [
            "Hand-specimen identification of twenty common minerals",
            "Cleavage and hardness measurement drills",
            "Optical thin section observation (introductory)",
            "XRD pattern interpretation demonstration",
        ],
        "fieldwork": [
            "Outcrop mineral collection exercise",
            "Visit to a mining area or geological museum",
        ],
        "software": [
            "Mindat.org database",
            "XRD interpretation software",
            "CrystalMaker",
            "ImageJ (grain measurement)",
            "Microsoft Excel",
        ],
        "textbooks": [
            "Klein, C., & Dutrow, B. (2007). Manual of Mineral Science (23rd ed.). Wiley.",
            "Klein, C., & Philpotts, A. (2013). Earth Materials: Introduction to Mineralogy and Petrology. Cambridge University Press.",
            "Nesse, W. D. (2000). Introduction to Mineralogy. Oxford University Press.",
            "Deer, W. A., Howie, R. A., & Zussman, J. (2013). An Introduction to the Rock-Forming Minerals (3rd ed.). Mineralogical Society of Great Britain and Ireland.",
            "Wenk, H.-R., & Bulakh, A. (2016). Minerals: Their Constitution and Origin (2nd ed.). Cambridge University Press.",
        ],
        "competencies": [
            "Identify common minerals by properties",
            "Classify silicate structures",
            "Interpret basic XRD data",
            "Relate minerals to rock types and ores",
            "Assess Indonesian mineral endowments",
        ],
        "advanced": [
            "Crystallography and structure refinement",
            "Ore deposit geochemistry",
            "Clay mineralogy and soil science",
        ],
    },
    # ------------------------------------------------------------------ D-03
    {
        "code": "D-03",
        "division": "Geology and Earth Sciences",
        "title": "Petrology (Petrologi)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 3-4",
        "credits": "3 SKS",
        "description": (
            "Petrology studies the origin, classification, and evolution of igneous, sedimentary, and "
            "metamorphic rocks. The igneous segment treats magma generation and differentiation, Bowen's "
            "reaction series, classification by mineralogy and chemistry (QAPF and TAS schemes), and "
            "diagnostic textures. The sedimentary segment covers weathering, transport, deposition, and "
            "diagenesis, from siliciclastic detrital rocks to carbonates and chemical sediments. The "
            "metamorphic segment analyzes heat-pressure-fluid controls on metamorphism, metamorphic "
            "grades, and facies from zeolite to eclogite. Training centers on the petrographic microscope, "
            "using optical properties - relief, pleochroism, birefringence, extinction - to identify "
            "minerals and textures in thin section. Indonesian examples include the arc andesites and "
            "basalts of the Sunda arc, caldera pyroclastics of Toba and Krakatau, and the high-grade "
            "metamorphic terrains of eastern Indonesia."
        ),
        "objectives": [
            "Classify igneous, sedimentary, and metamorphic rocks",
            "Explain magma evolution and Bowen's reaction series",
            "Describe diagenesis and metamorphic facies",
            "Identify minerals and textures in thin section",
            "Interpret the petrogenesis of Indonesian volcanic rocks",
        ],
        "prerequisites": [
            "Introduction to Geology",
            "Mineralogy",
            "General chemistry",
        ],
        "topics": [
            {
                "title": "Igneous Rocks and Magma",
                "subtopics": [
                    "Melting mechanisms in mantle and crust",
                    "Magma composition and volatile content",
                    "Crystallization and fractional processes",
                    "Bowen's reaction series",
                    "Intrusive versus extrusive settings",
                ],
            },
            {
                "title": "Igneous Classification and Textures",
                "subtopics": [
                    "Mineralogical classification (QAPF)",
                    "Chemical classification (TAS)",
                    "Textures: aphanitic, phaneritic, porphyritic",
                    "Vesicular, glassy, pyroclastic textures",
                    "Naming rocks from basalt to rhyolite",
                ],
            },
            {
                "title": "Sedimentary Rocks and Diagenesis",
                "subtopics": [
                    "Weathering, transport, deposition",
                    "Siliciclastic classes and textures",
                    "Carbonates and evaporites",
                    "Diagenesis: compaction, cementation, recrystallization",
                    "Sedimentary structures",
                ],
            },
            {
                "title": "Metamorphism",
                "subtopics": [
                    "Agents: heat, pressure, fluids",
                    "Metamorphic grades and index minerals",
                    "Facies from zeolite to eclogite",
                    "Foliation and porphyroblasts",
                    "Metamorphic reactions",
                ],
            },
            {
                "title": "Petrographic Microscope",
                "subtopics": [
                    "Thin section preparation",
                    "Relief and pleochroism",
                    "Birefringence and interference colors",
                    "Extinction angles and twinning",
                    "Michel-Levy chart and plagioclase zoning",
                ],
            },
            {
                "title": "Volcanic Rocks of Indonesia",
                "subtopics": [
                    "Sunda arc calc-alkaline andesites",
                    "Basalts of back-arc and oceanic settings",
                    "Pumice and pyroclastic deposits of Toba and Krakatau",
                    "Silicic lavas and obsidian",
                    "Lahar and reworked volcanic deposits",
                ],
            },
            {
                "title": "Petrogenetic Interpretation",
                "subtopics": [
                    "Magma series: tholeiitic, calc-alkaline, alkaline",
                    "Tectonic discrimination diagrams",
                    "Assimilation and magma mixing",
                    "Evidence from phenocryst assemblages",
                    "Linking petrography to plate setting",
                ],
            },
        ],
        "concepts": [
            "Magma",
            "Fractional crystallization",
            "QAPF diagram",
            "Diagenesis",
            "Metamorphic facies",
            "Thin section",
            "Birefringence",
            "Andesite",
            "Pumice",
            "Porphyritic texture",
            "Index mineral",
        ],
        "theories": [
            "Bowen's reaction series",
            "Magmatic differentiation theory",
            "Metamorphic facies concept",
            "TAS and QAPF classification systems",
            "Walther's Law of facies",
        ],
        "applications": [
            "Geothermal resource evaluation",
            "Aggregates and dimension stone sourcing",
            "Volcanic hazard product characterization",
            "Hydrocarbon reservoir petrography",
        ],
        "labs": [
            "Thin section identification suite",
            "QAPF classification exercise",
            "Sedimentary rock identification",
            "Metamorphic facies assignment from assemblages",
        ],
        "fieldwork": [
            "Outcrop petrography and sampling in volcanic terrain",
            "Geological museum collections study",
        ],
        "software": [
            "Digital petrographic microscopy systems",
            "TAS/QAPF plotting tools",
            "ImageJ (texture analysis)",
            "Mindat.org database",
            "Microsoft Excel",
        ],
        "textbooks": [
            "Winter, J. D. (2014). An Introduction to Igneous and Metamorphic Petrology (2nd ed.). Prentice Hall.",
            "Blatt, H., Tracy, R. J., & Owens, B. E. (2006). Petrology: Igneous, Sedimentary, and Metamorphic (3rd ed.). W. H. Freeman.",
            "Boggs, S. (2009). Petrology of Sedimentary Rocks (2nd ed.). Cambridge University Press.",
            "Best, M. G. (2003). Igneous and Metamorphic Petrology (2nd ed.). Blackwell.",
            "MacKenzie, W. S., & Guilford, C. (1980). Atlas of Rock-Forming Minerals in Thin Section. Longman.",
        ],
        "competencies": [
            "Classify igneous rocks by mineralogy and chemistry",
            "Identify sedimentary and metamorphic rocks",
            "Use the petrographic microscope confidently",
            "Interpret petrogenetic histories",
            "Characterize Indonesian volcanic rocks",
        ],
        "advanced": [
            "Experimental petrology and thermobarometry",
            "Geochemistry and isotope tracing",
            "Volcanic petrology and melt inclusions",
        ],
    },
    # ------------------------------------------------------------------ D-04
    {
        "code": "D-04",
        "division": "Geology and Earth Sciences",
        "title": "Structural Geology (Geologi Struktur)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 4-5",
        "credits": "3 SKS",
        "description": (
            "Structural Geology analyzes the deformation of rocks and the architecture of the Earth's "
            "crust. The course builds from stress and strain concepts through brittle structures - "
            "joints, faults, fault rocks - and ductile structures - folds, foliations, lineations, shear "
            "zones - to unconformities and their stratigraphic significance. Students learn strike-and-dip "
            "notation, field data collection and plotting on stereonets and rose diagrams, structural "
            "cross-section construction, and the interpretation of deformation regimes from regional "
            "kinematics. Applications draw on the Indonesian structural setting: the great Sumatran Fault "
            "and Barisan pull-apart basins, the Meratus ophiolite suture of Kalimantan, strike-slip "
            "systems of Sulawesi such as the Palu-Koro and Matano faults, and the thrust nappe structures "
            "of the Banda orogen in Seram and Timor, with attention to active fault mapping for hazard "
            "assessment."
        ),
        "objectives": [
            "Explain stress, strain, and deformation regimes",
            "Measure and classify faults, folds, and joints",
            "Record orientations and analyze data on stereonets",
            "Construct structural cross-sections",
            "Relate structures to the Indonesian structural setting",
        ],
        "prerequisites": [
            "Introduction to Geology",
            "Petrology (basic)",
            "Mathematics (trigonometry)",
        ],
        "topics": [
            {
                "title": "Stress and Strain",
                "subtopics": [
                    "Stress: normal and shear components",
                    "Principal stresses and deviatoric stress",
                    "Strain: dilation and distortion",
                    "Elastic versus plastic behavior",
                    "Brittle-ductile transition and rheology",
                ],
            },
            {
                "title": "Brittle Structures",
                "subtopics": [
                    "Joints and joint systems",
                    "Fault geometry and terminology",
                    "Normal, reverse, strike-slip faults",
                    "Fault rocks: gouge, breccia, cataclasite",
                    "Paleostress inversion basics",
                ],
            },
            {
                "title": "Ductile Structures",
                "subtopics": [
                    "Fold geometry and classification",
                    "Fold mechanisms: buckling and flow",
                    "Foliations and cleavage",
                    "Lineations and shear-sense indicators",
                    "Mylonites and shear zones",
                ],
            },
            {
                "title": "Unconformities and Contacts",
                "subtopics": [
                    "Types: angular, disconformity, nonconformity",
                    "Recognition in field and on maps",
                    "Hiatus and the missing record",
                    "Intrusive contacts",
                    "Structural significance of unconformities",
                ],
            },
            {
                "title": "Field Measurement and Analysis",
                "subtopics": [
                    "Strike and dip conventions",
                    "Compass-clinometer technique",
                    "Stereonet plotting of planes and lines",
                    "Rose diagrams of structural data",
                    "Structural cross-section construction",
                ],
            },
            {
                "title": "Indonesian Structural Setting",
                "subtopics": [
                    "Sumatran Fault and Barisan pull-apart basins",
                    "Meratus suture and ophiolite belt",
                    "Sulawesi strike-slip systems: Palu-Koro, Matano",
                    "Banda orogen thrusting in Seram and Timor",
                    "Active fault mapping and neotectonics",
                ],
            },
        ],
        "concepts": [
            "Stress",
            "Strain",
            "Strike and dip",
            "Fault",
            "Fold",
            "Foliation",
            "Shear zone",
            "Unconformity",
            "Stereonet",
            "Paleostress",
            "Cataclasite",
        ],
        "theories": [
            "Mohr-Coulomb failure criterion",
            "Anderson's theory of faulting",
            "Ramsay's fold classification",
            "Strain ellipsoid model",
            "Progressive deformation theory",
        ],
        "applications": [
            "Active fault assessment for hazard zoning",
            "Structural control of ore deposits",
            "Slope stability and tunneling studies",
            "Reservoir fracture characterization",
        ],
        "labs": [
            "Stereonet plotting of field orientations",
            "Fault and fold classification from data",
            "Cross-section construction (introduction to balancing)",
            "Clay and sand deformation simulations",
        ],
        "fieldwork": [
            "Strike-and-dip measurement campaigns at outcrops",
            "Fault zone description and sketching",
        ],
        "software": [
            "Stereonet (Allmendinger)",
            "FaultKin",
            "Stereo32",
            "QGIS",
            "Move (introductory)",
        ],
        "textbooks": [
            "Fossen, H. (2016). Structural Geology (2nd ed.). Cambridge University Press.",
            "Davis, G. H., Reynolds, S. J., & Kluth, C. F. (2011). Structural Geology of Rocks and Regions (3rd ed.). Wiley.",
            "Twiss, R. J., & Moores, E. M. (2007). Structural Geology (2nd ed.). W. H. Freeman.",
            "Ramsay, J. G., & Huber, M. I. (1987). The Techniques of Modern Structural Geology, Volume 2: Folds and Fractures. Academic Press.",
            "Marshak, S., & Mitra, G. (1988). Basic Methods of Structural Geology. Prentice Hall.",
        ],
        "competencies": [
            "Measure and record structural orientations",
            "Classify faults and folds from field data",
            "Construct structural cross-sections",
            "Analyze deformation regimes",
            "Relate structures to Indonesian tectonics",
        ],
        "advanced": [
            "Microstructures and metamorphic deformation",
            "Geomechanics and numerical modeling",
            "Balanced cross-sections and restoration",
        ],
    },
    # ------------------------------------------------------------------ D-05
    {
        "code": "D-05",
        "division": "Geology and Earth Sciences",
        "title": "Plate Tectonics and Geodynamics (Tektonik Lempeng dan Geodinamika)",
        "level": "S1-S2 bridging",
        "semester": "Typically Semester 5-6",
        "credits": "3 SKS",
        "description": (
            "Plate Tectonics and Geodynamics develops the kinematic and dynamic theory that unifies earth "
            "science. The course reviews lithosphere-asthenosphere rheology, isostasy, plate kinematics on "
            "a sphere, and the three boundary classes - divergent, convergent, and transform - with their "
            "characteristic structures, magmatism, and seismicity. It treats subduction zones in detail, "
            "along with hotspots and mantle plumes, and the Wilson cycle from continental rifting through "
            "ocean opening, closure, and orogeny. Historical evidence from Wegener's continental drift to "
            "seafloor spreading and the Vine-Matthews hypothesis is reinterpreted in modern plate terms. "
            "The framework is then applied to Indonesia: the Sunda Shelf microcontinent, the Banda "
            "arc-continent collision, the Molucca Sea collision complex, the Sulawesi triple junction "
            "region, and the Neogene tectonic evolution of the archipelago."
        ),
        "objectives": [
            "Explain lithosphere-asthenosphere rheology and isostasy",
            "Compute relative plate motions with Euler poles",
            "Characterize divergent, convergent, and transform boundaries",
            "Evaluate hotspot and Wilson cycle evidence",
            "Analyze Indonesian tectonic systems and their evolution",
        ],
        "prerequisites": [
            "Introduction to Geology",
            "Structural Geology",
            "Physics (mechanics)",
        ],
        "topics": [
            {
                "title": "Lithosphere and Rheology",
                "subtopics": [
                    "Lithosphere versus asthenosphere",
                    "Isostasy: Airy and Pratt models",
                    "Flexural rigidity of plates",
                    "Heat flow and geotherms",
                    "Mantle convection debate",
                ],
            },
            {
                "title": "Plate Kinematics",
                "subtopics": [
                    "Euler poles and rotations on a sphere",
                    "Relative plate motion vectors",
                    "GPS geodesy and plate velocities",
                    "Plate reconstruction methods",
                    "Paleomagnetism as kinematic evidence",
                ],
            },
            {
                "title": "Divergent and Transform Boundaries",
                "subtopics": [
                    "Continental rifting and passive margins",
                    "Mid-ocean ridges and seafloor spreading",
                    "Transform faults and fracture zones",
                    "Oceanic plateaus",
                    "Rift and sag basin development",
                ],
            },
            {
                "title": "Convergent Boundaries and Subduction",
                "subtopics": [
                    "Benioff zones and slab geometry",
                    "Arc magmatism and accretionary wedges",
                    "Back-arc basins",
                    "Obduction and ophiolites",
                    "Continent-continent collision",
                ],
            },
            {
                "title": "Hotspots and the Wilson Cycle",
                "subtopics": [
                    "Mantle plume hypothesis",
                    "Hotspot tracks and aseismic ridges",
                    "Stages of the Wilson cycle",
                    "Supercontinent cycles",
                    "Large igneous provinces",
                ],
            },
            {
                "title": "Historical Development of the Theory",
                "subtopics": [
                    "Wegener's continental drift",
                    "Seafloor spreading: Hess, Vine-Matthews",
                    "Plate paradigm consolidation in the 1960s",
                    "Mobilism versus fixism",
                    "Modern refinements: microplates, diffuse deformation",
                ],
            },
            {
                "title": "Indonesian Tectonics",
                "subtopics": [
                    "Sunda Shelf and the Sundaland block",
                    "Banda arc-continent collision",
                    "Molucca Sea collision complex",
                    "Sulawesi triple junction region",
                    "Neogene evolution and palinspastic reconstructions",
                ],
            },
        ],
        "concepts": [
            "Lithosphere",
            "Asthenosphere",
            "Subduction",
            "Wilson cycle",
            "Euler pole",
            "Hotspot",
            "Accretionary wedge",
            "Back-arc basin",
            "Triple junction",
            "Sunda Shelf",
            "Banda arc",
        ],
        "theories": [
            "Plate tectonics theory",
            "Wilson cycle",
            "Mantle plume hypothesis",
            "Isostasy models (Airy, Pratt, flexure)",
            "Vine-Matthews seafloor spreading hypothesis",
        ],
        "applications": [
            "Seismic and tsunami source analysis",
            "Mineral exploration targeting by tectonic setting",
            "Geothermal field siting",
            "Basin evolution studies for hydrocarbons",
        ],
        "labs": [
            "Plate motion vector calculations",
            "Paleomagnetic pole reconstruction exercise",
            "Magnetic anomaly profile interpretation",
            "Tectonic map analysis of Southeast Asia",
        ],
        "fieldwork": [
            "Field visit to tectonically active terrain",
            "Fault scarp and terrace offset observation",
        ],
        "software": [
            "GPlates",
            "Stereonet (Allmendinger)",
            "GPS velocity processing tools (introductory)",
            "QGIS",
            "Google Earth Pro",
        ],
        "textbooks": [
            "Turcotte, D. L., & Schubert, G. (2014). Geodynamics (3rd ed.). Cambridge University Press.",
            "Kearey, P., Klepeis, K. A., & Vine, F. J. (2009). Global Tectonics (3rd ed.). Wiley-Blackwell.",
            "Cox, A., & Hart, R. B. (1986). Plate Tectonics: How It Works. Blackwell Scientific Publications.",
            "Frisch, W., Meschede, M., & Blakey, R. C. (2011). Plate Tectonics: Continental Drift and Mountain Building. Springer.",
            "Condie, K. C. (2011). Earth as an Evolving Planetary System (2nd ed.). Elsevier.",
        ],
        "competencies": [
            "Explain plate boundary processes",
            "Compute relative plate motions",
            "Interpret paleomagnetic and geodetic evidence",
            "Reconstruct past plate configurations",
            "Analyze Indonesian tectonic systems",
        ],
        "advanced": [
            "Numerical geodynamic modeling",
            "Seismic tomography of the mantle",
            "Southeast Asian tectonic reconstructions",
        ],
    },
    # ------------------------------------------------------------------ D-06
    {
        "code": "D-06",
        "division": "Geology and Earth Sciences",
        "title": "Stratigraphy (Stratigrafi)",
        "level": "S1 undergraduate core",
        "semester": "Typically Semester 4-5",
        "credits": "3 SKS",
        "description": (
            "Stratigraphy provides the principles and methods for organizing layered rocks in space and "
            "time. The course presents stratigraphic fundamentals - superposition, original horizontality, "
            "lateral continuity, faunal succession - and the three formal branches: lithostratigraphy "
            "(group, formation, member, bed), biostratigraphy (index fossils and biozones), and "
            "chronostratigraphy (GSSP-defined stages and the geologic time scale). Students learn to "
            "recognize and interpret unconformities, apply facies analysis and Walther's Law to "
            "reconstruct depositional environments, and construct stratigraphic columns and correlation "
            "panels. The course surveys the stratigraphic architecture of Indonesian sedimentary basins - "
            "from Paleozoic sequences of Sumatra and Borneo to Tertiary coal measures and carbonate "
            "buildups of the Sunda and Banda basins - and introduces the national stratigraphic code of "
            "the IAGI used in official formation nomenclature."
        ),
        "objectives": [
            "Apply fundamental stratigraphic principles",
            "Define and correlate lithostratigraphic units",
            "Use biostratigraphy for age control",
            "Interpret unconformities and sequence architecture",
            "Construct stratigraphic columns and correlation panels",
        ],
        "prerequisites": [
            "Introduction to Geology",
            "Petrology",
        ],
        "topics": [
            {
                "title": "Stratigraphic Principles",
                "subtopics": [
                    "Superposition and original horizontality",
                    "Lateral continuity",
                    "Faunal succession",
                    "Cross-cutting relations and inclusions",
                    "Facies concept and Walther's Law",
                ],
            },
            {
                "title": "Lithostratigraphy",
                "subtopics": [
                    "Hierarchy: group, formation, member, bed",
                    "Type sections and boundary criteria",
                    "Formation definition practice",
                    "Lithofacies mapping",
                    "Indonesian formation nomenclature",
                ],
            },
            {
                "title": "Biostratigraphy",
                "subtopics": [
                    "Index fossils and biozones",
                    "Foraminifera and nannofossil zonation",
                    "Palynology in tropical basins",
                    "Biozone types",
                    "Limits of biostratigraphic correlation",
                ],
            },
            {
                "title": "Chronostratigraphy and Time",
                "subtopics": [
                    "GSSP concept and the time scale",
                    "Stages, series, and systems",
                    "Magnetostratigraphy",
                    "Chemostratigraphy and cyclostratigraphy",
                    "Radiometric calibration",
                ],
            },
            {
                "title": "Unconformities and Sequences",
                "subtopics": [
                    "Unconformity types and recognition",
                    "Sequence stratigraphy basics",
                    "Systems tracts",
                    "Flooding and exposure surfaces",
                    "Base-level controls",
                ],
            },
            {
                "title": "Indonesian Stratigraphic Record",
                "subtopics": [
                    "Paleozoic sequences of Sumatra and Borneo",
                    "Mesozoic terranes of eastern Indonesia",
                    "Tertiary basins: Sunda, Central Sumatra, East Java",
                    "Coal measures and carbonate buildups",
                    "Quaternary volcanic and coastal units",
                    "IAGI national stratigraphic code",
                ],
            },
        ],
        "concepts": [
            "Lithostratigraphy",
            "Biostratigraphy",
            "Chronostratigraphy",
            "Formation",
            "Unconformity",
            "Facies",
            "Biozone",
            "GSSP",
            "Systems tract",
            "Type section",
        ],
        "theories": [
            "Principle of faunal succession",
            "Walther's Law of facies",
            "Sequence stratigraphy (Vail model)",
            "Geologic time scale framework",
            "Gradualism-catastrophism synthesis",
        ],
        "applications": [
            "Hydrocarbon exploration and reservoir correlation",
            "Coal seam correlation",
            "Groundwater aquifer mapping",
            "Definition of mapping units in geological surveys",
        ],
        "labs": [
            "Stratigraphic column construction from logs",
            "Fossil-based correlation exercise",
            "Unconformity identification on maps",
            "Facies analysis from core photographs",
        ],
        "fieldwork": [
            "Measured stratigraphic section in the field",
            "Outcrop logging and sampling for microfossils",
        ],
        "software": [
            "SedLog (log drawing)",
            "Strater (Golden Software)",
            "QGIS",
            "Microsoft Excel",
            "Micropaleontological image databases",
        ],
        "textbooks": [
            "Boggs, S. (2012). Principles of Sedimentology and Stratigraphy (5th ed.). Pearson.",
            "Nichols, G. (2009). Sedimentology and Stratigraphy (2nd ed.). Wiley-Blackwell.",
            "Prothero, D. R., & Schwab, F. (2014). Sedimentary Geology: An Introduction to Sedimentary Rocks and Stratigraphy (3rd ed.). W. H. Freeman.",
            "Miall, A. D. (2016). Stratigraphy: A Modern Synthesis. Springer.",
            "Salvador, A. (Ed.). (1994). International Stratigraphic Guide (2nd ed.). Geological Society of America.",
        ],
        "competencies": [
            "Apply stratigraphic principles to successions",
            "Define and map lithostratigraphic units",
            "Correlate sections with biostratigraphy",
            "Interpret unconformities and sequences",
            "Construct columns and correlation panels",
        ],
        "advanced": [
            "Advanced sequence stratigraphy",
            "Magnetostratigraphy and cyclostratigraphy",
            "Southeast Asian basin stratigraphy research",
        ],
    },
    # ------------------------------------------------------------------ D-07
    {
        "code": "D-07",
        "division": "Geology and Earth Sciences",
        "title": "Earth History (Sejarah Bumi)",
        "level": "S1-S2 bridging",
        "semester": "Typically Semester 5-6",
        "credits": "2-3 SKS",
        "description": (
            "Earth History reconstructs the physical and biological evolution of the planet across deep "
            "time. The course proceeds through the Precambrian - Archean crust formation, banded iron "
            "formations, the Great Oxidation Event, and stromatolites - the Paleozoic Cambrian explosion "
            "and coal forests, the Mesozoic age of dinosaurs with Pangaea breakup, and the Cenozoic "
            "mammalian and climatic radiation into the Quaternary ice ages. Mass extinctions, especially "
            "the end-Permian and end-Cretaceous events, receive focused treatment. The course then "
            "assembles the regional story: Gondwana and Laurasia, Tethyan paleogeography, and the "
            "stepwise Cenozoic formation of the Indonesian archipelago from the drifting of the Sunda "
            "block, arc volcanism, and the Australia-Timor collision. The Quaternary closes the sequence "
            "with sea-level change, Sunda Shelf exposure, and the fossil hominins of Sangiran and Flores."
        ),
        "objectives": [
            "Sequence major events of Earth history",
            "Interpret fossil, isotopic, and paleogeographic evidence",
            "Explain causes and effects of mass extinctions",
            "Reconstruct the formation of the Indonesian archipelago",
            "Apply deep-time reasoning to Quaternary and present change",
        ],
        "prerequisites": [
            "Introduction to Geology",
            "Stratigraphy",
        ],
        "topics": [
            {
                "title": "Precambrian Earth",
                "subtopics": [
                    "Archean crust and cratons",
                    "Banded iron formations",
                    "Great Oxidation Event",
                    "Proterozoic supercontinents (Rodinia)",
                    "Earliest fossils and stromatolites",
                ],
            },
            {
                "title": "Paleozoic Life and Climates",
                "subtopics": [
                    "Cambrian explosion",
                    "Ordovician-Silurian glaciation",
                    "Devonian plants and fishes",
                    "Carboniferous coal forests",
                    "End-Permian mass extinction",
                ],
            },
            {
                "title": "Mesozoic World",
                "subtopics": [
                    "Triassic recovery and Pangaea",
                    "Jurassic seas and ammonites",
                    "Cretaceous greenhouse climates",
                    "K-Pg extinction and the impact hypothesis",
                    "Gondwana fragmentation begins",
                ],
            },
            {
                "title": "Cenozoic and Quaternary",
                "subtopics": [
                    "Mammalian radiation",
                    "Paleogene-Neogene cooling",
                    "Quaternary ice ages and isotope records",
                    "Holocene climate stability",
                    "Human evolution context",
                ],
            },
            {
                "title": "Mass Extinctions",
                "subtopics": [
                    "The Big Five overview",
                    "End-Permian causes and evidence",
                    "End-Cretaceous impact evidence",
                    "Recovery intervals",
                    "Extinction selectivity",
                ],
            },
            {
                "title": "Gondwana, Laurasia, and Tethys",
                "subtopics": [
                    "Supercontinent assembly and breakup",
                    "Gondwana fragments in Southeast Asia",
                    "Tethyan paleogeography",
                    "Derivation of the Sunda block",
                    "Biogeographic consequences: Wallace's Line",
                ],
            },
            {
                "title": "Formation of the Indonesian Archipelago",
                "subtopics": [
                    "Paleozoic-Mesozoic terrane assembly",
                    "Neogene arc volcanism and rifting",
                    "Australia-Timor collision timing",
                    "Quaternary sea levels and Sunda Shelf exposure",
                    "Fossil hominins: Sangiran and Flores",
                    "Present-day active geodynamics",
                ],
            },
        ],
        "concepts": [
            "Deep time",
            "Stromatolite",
            "Cambrian explosion",
            "Mass extinction",
            "Gondwana",
            "Laurasia",
            "Tethys",
            "Quaternary",
            "Index fossil",
            "Sunda block",
            "Wallace's Line",
        ],
        "theories": [
            "Plate tectonics as historical framework",
            "Supercontinent cycle",
            "Mass extinction causation models",
            "Isotope-based paleoclimate reconstruction",
            "Uniformitarianism and actualism",
        ],
        "applications": [
            "Source rock evaluation for fossil fuels",
            "Paleoclimate analogs for future change",
            "UNESCO geopark and geoheritage development",
            "Quaternary sea-level context for coastal planning",
        ],
        "labs": [
            "Geologic time scale construction",
            "Fossil identification exercise",
            "Oxygen isotope curve interpretation",
            "Paleogeographic map reconstruction",
        ],
        "fieldwork": [
            "Fossil site visit (e.g., Sangiran or local outcrops)",
            "Quaternary terrace and coastal evidence survey",
        ],
        "software": [
            "TimeScale Creator (TSCreator)",
            "Paleobiology Database navigator",
            "GPlates",
            "QGIS",
            "Google Earth Pro",
        ],
        "textbooks": [
            "Stanley, S. M., & Luczaj, J. A. (2015). Earth System History (4th ed.). W. H. Freeman.",
            "Prothero, D. R. (2013). Bringing Fossils to Life: An Introduction to Paleobiology (2nd ed.). Columbia University Press.",
            "Levin, H. L. (2013). The Earth Through Time (10th ed.). Wiley.",
            "Wicander, R., & Monroe, J. S. (2016). Historical Geology (8th ed.). Cengage Learning.",
            "Gradstein, F. M., Ogg, J. G., Schmitz, M. D., & Ogg, G. M. (2012). The Geologic Time Scale 2012. Elsevier.",
        ],
        "competencies": [
            "Sequence major events in Earth history",
            "Interpret fossil and isotope evidence",
            "Explain mass extinction mechanisms",
            "Reconstruct Indonesian archipelago evolution",
            "Apply deep-time reasoning to modern change",
        ],
        "advanced": [
            "Paleobiology and macroevolution",
            "Paleoclimatology and proxy analysis",
            "Tectonostratigraphic evolution of Southeast Asia",
        ],
    },
    # ------------------------------------------------------------------ D-08
    {
        "code": "D-08",
        "division": "Geology and Earth Sciences",
        "title": "Seismology (Seismologi)",
        "level": "S1-S2 bridging",
        "semester": "Typically Semester 6-7",
        "credits": "3 SKS",
        "description": (
            "Seismology examines earthquake physics, wave propagation, and seismotectonic hazard. The "
            "course covers elastic rebound and fault rupture, body and surface seismic waves, and the "
            "instruments and networks that record them. Students distinguish magnitude scales (Richter "
            "local magnitude, moment magnitude) from intensity scales, including Modified Mercalli "
            "intensity as applied in Indonesian practice (MMI-56), and learn earthquake location and "
            "focal mechanism basics. The regional segment analyzes Indonesian seismic hazard: the Sumatra "
            "megathrust and its great earthquakes of 2004-2010, shallow fault earthquakes on Java such as "
            "Cianjur 2022 and Yogyakarta 2006, and strike-slip systems such as Palu-Koro, whose 2018 "
            "event produced catastrophic liquefaction. The course connects seismology to engineering "
            "through site effects, building response, seismic microzonation, and tsunami early warning "
            "within InaTEWS."
        ),
        "objectives": [
            "Explain earthquake physics and seismic wave behavior",
            "Locate earthquakes and distinguish magnitude from intensity",
            "Interpret focal mechanisms and earthquake catalogs",
            "Analyze Indonesian seismic hazard cases",
            "Connect seismology to building response and early warning",
        ],
        "prerequisites": [
            "Introduction to Geology",
            "Plate Tectonics",
            "Physics (waves and mechanics)",
        ],
        "topics": [
            {
                "title": "Earthquake Physics",
                "subtopics": [
                    "Elastic rebound theory",
                    "Fault friction and stick-slip behavior",
                    "Stress accumulation and rupture",
                    "Seismic moment and slip",
                    "Aftershock sequences and Omori law",
                ],
            },
            {
                "title": "Seismic Waves",
                "subtopics": [
                    "P and S body waves",
                    "Surface waves: Rayleigh, Love",
                    "Dispersion and attenuation",
                    "Wave paths and travel-time curves",
                    "Interior structure from seismology",
                ],
            },
            {
                "title": "Magnitude and Intensity",
                "subtopics": [
                    "Richter local magnitude (ML)",
                    "Moment magnitude (Mw)",
                    "Modified Mercalli intensity (MMI)",
                    "Indonesian intensity practice (MMI-56)",
                    "Magnitude-intensity relations",
                ],
            },
            {
                "title": "Instruments and Networks",
                "subtopics": [
                    "Seismometer and seismograph design",
                    "Broadband and strong-motion arrays",
                    "Earthquake location methods",
                    "Focal mechanisms (beachballs)",
                    "Catalogs and international databases",
                ],
            },
            {
                "title": "Earthquake Distribution and Tectonics",
                "subtopics": [
                    "Global seismic belts",
                    "Megathrust events and recurrence",
                    "Shallow crustal and intraplate earthquakes",
                    "Induced seismicity (brief)",
                    "Paleoseismology and trenching",
                ],
            },
            {
                "title": "Indonesian Seismic Hazard",
                "subtopics": [
                    "Sumatra megathrust: 2004, 2005, 2007, 2010 events",
                    "Java fault earthquakes: Cianjur 2022, Yogyakarta 2006",
                    "Palu-Koro 2018 and the liquefaction disaster",
                    "Banda arc seismicity",
                    "National hazard maps (Ministry of PUPR)",
                ],
            },
            {
                "title": "Hazard, Building Response, Early Warning",
                "subtopics": [
                    "Site effects and ground amplification",
                    "Building response and vulnerability",
                    "Seismic microzonation",
                    "Tsunami early warning: InaTEWS",
                    "Earthquake early warning compared (Japan)",
                ],
            },
        ],
        "concepts": [
            "Elastic rebound",
            "Seismic moment",
            "P wave and S wave",
            "Magnitude",
            "Intensity (MMI)",
            "Focal mechanism",
            "Megathrust",
            "Liquefaction",
            "Site amplification",
            "InaTEWS",
            "Paleoseismology",
        ],
        "theories": [
            "Elastic rebound theory (Reid)",
            "Seismic source and moment tensor theory",
            "Gutenberg-Richter frequency-magnitude law",
            "Omori aftershock decay law",
        ],
        "applications": [
            "Seismic microzonation for Indonesian cities",
            "Building code support (SNI 1726)",
            "Tsunami warning operations",
            "Post-earthquake damage assessment",
        ],
        "labs": [
            "Earthquake location from travel times",
            "Focal mechanism plotting",
            "Magnitude computation exercise",
            "Intensity assignment from damage reports",
        ],
        "fieldwork": [
            "Post-earthquake reconnaissance (when feasible)",
            "Active fault trace mapping locally",
        ],
        "software": [
            "SeisComP (introductory)",
            "SWARM (USGS)",
            "Python or MATLAB wave analysis",
            "QGIS",
            "SAC (introductory)",
        ],
        "textbooks": [
            "Stein, S., & Wysession, M. (2003). An Introduction to Seismology, Earthquakes, and Earth Structure. Blackwell.",
            "Shearer, P. M. (2009). Introduction to Seismology (2nd ed.). Cambridge University Press.",
            "Mussett, A. E., & Khan, M. A. (2000). Looking into the Earth: An Introduction to Geological Geophysics. Cambridge University Press.",
            "Bolt, B. A. (1999). Earthquakes (4th ed.). W. H. Freeman.",
            "Scholz, C. H. (2002). The Mechanics of Earthquakes and Faulting (2nd ed.). Cambridge University Press.",
        ],
        "competencies": [
            "Explain earthquake source physics",
            "Locate earthquakes and compute magnitudes",
            "Distinguish magnitude from intensity",
            "Analyze Indonesian seismic hazard cases",
            "Link seismology to engineering mitigation",
        ],
        "advanced": [
            "Seismic tomography",
            "Source inversion research",
            "Earthquake early warning engineering",
        ],
    },
    # ------------------------------------------------------------------ D-09
    {
        "code": "D-09",
        "division": "Geology and Earth Sciences",
        "title": "Volcanology (Vulkanologi)",
        "level": "S1-S2 bridging",
        "semester": "Typically Semester 6-7",
        "credits": "3 SKS",
        "description": (
            "Volcanology studies magma generation, eruption dynamics, volcanic products, and hazard "
            "mitigation. The course explains melting mechanisms - decompression, flux melting, heat "
            "transfer - and magma evolution, then analyzes eruption styles from effusive Hawaiian basaltic "
            "activity to explosive Strombolian, Vulcanian, and Plinian eruptions, quantified by the "
            "Volcanic Explosivity Index. Volcanic products - lavas, tephra, pyroclastic density currents, "
            "lahars - and landforms from shield volcanoes to stratovolcanoes and calderas are treated "
            "systematically. Monitoring techniques combine seismicity, deformation, gas geochemistry, and "
            "remote sensing into multiparameter assessment. The Indonesian focus covers Ring of Fire "
            "tectonics and landmark eruptions of Merapi 2010, Krakatau 1883 and 2018, Samalas 1257, "
            "Tambora 1815, and the Toba supereruption, with mitigation practice anchored in PVMBG's "
            "observatory network, hazard maps, sabo dam engineering, and community-based preparedness."
        ),
        "objectives": [
            "Explain magma generation and eruption dynamics",
            "Classify eruption styles using the VEI",
            "Identify volcanic products and landforms",
            "Interpret monitoring data for volcanic activity",
            "Assess hazards and PVMBG mitigation practice in Indonesia",
        ],
        "prerequisites": [
            "Introduction to Geology",
            "Petrology",
            "Plate Tectonics",
        ],
        "topics": [
            {
                "title": "Magma Generation and Evolution",
                "subtopics": [
                    "Decompression, flux, and heat-transfer melting",
                    "Flux melting in subduction zones",
                    "Fractional crystallization and evolution",
                    "Volatile content and gas exsolution",
                    "Magma ascent and storage",
                ],
            },
            {
                "title": "Eruption Styles and VEI",
                "subtopics": [
                    "Effusive Hawaiian eruptions",
                    "Strombolian and Vulcanian activity",
                    "Plinian and ultra-Plinian eruptions",
                    "Volcanic Explosivity Index (VEI)",
                    "Phreatic and phreatomagmatic events",
                ],
            },
            {
                "title": "Volcanic Products",
                "subtopics": [
                    "Lava flows and lava domes",
                    "Tephra fall and dispersal",
                    "Pyroclastic density currents",
                    "Lahars and volcanic flooding",
                    "Volcanic gases and aerosols",
                ],
            },
            {
                "title": "Volcano Types and Landforms",
                "subtopics": [
                    "Shield volcanoes",
                    "Stratovolcanoes",
                    "Calderas and collapse structures",
                    "Maars and tuff rings",
                    "Monogenetic volcanic fields",
                ],
            },
            {
                "title": "Monitoring Techniques",
                "subtopics": [
                    "Volcano seismicity and tremor",
                    "Deformation: tilt, EDM, GNSS, InSAR",
                    "Gas geochemistry: SO2, CO2",
                    "Thermal and satellite remote sensing",
                    "Multiparameter integration",
                ],
            },
            {
                "title": "Indonesian Volcanism",
                "subtopics": [
                    "Ring of Fire and the Sunda-Banda arcs",
                    "Merapi: 2010 eruption and lahars",
                    "Krakatau 1883 and 2018 flank collapse",
                    "Samalas 1257 and Tambora 1815",
                    "Toba supereruption",
                ],
            },
            {
                "title": "Hazard Mitigation and PVMBG",
                "subtopics": [
                    "Volcanic hazard maps and zoning",
                    "PVMBG observatories and alert levels",
                    "Sabo dams and lahar control",
                    "Community-based preparedness",
                    "Aviation and tourism risk management",
                ],
            },
        ],
        "concepts": [
            "VEI",
            "Pyroclastic flow",
            "Lahar",
            "Tephra",
            "Caldera",
            "Stratovolcano",
            "Flux melting",
            "Vulcanian eruption",
            "Sabo dam",
            "Alert level",
            "PVMBG",
        ],
        "theories": [
            "Volcanic Explosivity Index (Newhall & Self, 1982)",
            "Pyroclastic flow dynamics models",
            "Magma chamber evolution theory",
            "Volcanic crisis management frameworks",
        ],
        "applications": [
            "Volcanic hazard zoning for land use",
            "Aviation ash advisory support",
            "Geothermal exploration",
            "Lahar engineering mitigation",
        ],
        "labs": [
            "Tephra grain-size analysis",
            "Volcano morphology mapping from DEMs",
            "Simple eruption column modeling",
            "Tremor signal observation exercise",
        ],
        "fieldwork": [
            "Volcano observatory visit (e.g., Merapi)",
            "Volcanic deposit traverse and logging",
        ],
        "software": [
            "Satellite InSAR processors",
            "Python or MATLAB signal analysis",
            "QGIS",
            "SWARM (seismic display)",
            "Google Earth Pro",
        ],
        "textbooks": [
            "Schmincke, H.-U. (2004). Volcanism. Springer.",
            "Sigurdsson, H., Houghton, B., McNutt, S., Rymer, H., & Stix, J. (Eds.). (2015). The Encyclopedia of Volcanoes (2nd ed.). Academic Press.",
            "Parfitt, E. A., & Wilson, L. (2008). Fundamentals of Physical Volcanology. Wiley-Blackwell.",
            "Francis, P., & Oppenheimer, C. (2004). Volcanoes (2nd ed.). Oxford University Press.",
            "Cas, R. A. F., & Wright, J. V. (1987). Volcanic Successions: Modern and Ancient. Unwin Hyman.",
        ],
        "competencies": [
            "Explain magma generation and eruption styles",
            "Classify volcanic products and landforms",
            "Interpret monitoring data streams",
            "Assess volcanic hazards in Indonesian settings",
            "Apply PVMBG mitigation frameworks",
        ],
        "advanced": [
            "Physical volcanology modeling",
            "Volcanic ash dispersal forecasting",
            "Volcanic crisis communication research",
        ],
    },
    # ------------------------------------------------------------------ D-10
    {
        "code": "D-10",
        "division": "Geology and Earth Sciences",
        "title": "Geological Mapping (Pemetaan Geologi)",
        "level": "S1 undergraduate core (field-intensive)",
        "semester": "Typically Semester 5-6",
        "credits": "2-3 SKS",
        "description": (
            "Geological Mapping trains the craft of observing, recording, and synthesizing geology in the "
            "field. The course teaches the elements of geological maps - base maps, lithological and "
            "structural symbols, legends, and cross-sections - and field techniques: compass-clinometer "
            "use, strike-and-dip measurement, outcrop description and logging, sample selection, and "
            "GPS-based traverse mapping. Students learn to distinguish lithological and structural units, "
            "construct geological cross-sections from map data using structure contours and the "
            "three-point problem, and iterate from field observations to interpretive maps and reports. "
            "The course surveys geological survey methods from systematic national programs to resource-"
            "scale mapping and reviews Indonesian standards, including the Geological Survey Institute's "
            "systematic quadrangle mapping and the 1:25,000 high-resolution geological map program of "
            "Badan Geologi, preparing students for field mapping responsibilities in industry and "
            "government."
        ),
        "objectives": [
            "Produce geological maps at defined scales and standards",
            "Measure orientations accurately with a compass-clinometer",
            "Describe and log outcrops systematically",
            "Construct geological cross-sections from field data",
            "Interpret maps for exploration and engineering purposes",
        ],
        "prerequisites": [
            "Introduction to Geology",
            "Structural Geology",
            "Stratigraphy",
        ],
        "topics": [
            {
                "title": "Elements of Geological Maps",
                "subtopics": [
                    "Base maps and topographic control",
                    "Lithological units and symbols",
                    "Structural symbols and orientations",
                    "Legend, scale, and marginalia",
                    "Color and pattern conventions",
                ],
            },
            {
                "title": "Field Mapping Techniques",
                "subtopics": [
                    "Traverse and outcrop-based strategies",
                    "Notebook conventions and sketches",
                    "GPS and smartphone position fixing",
                    "Airphoto and satellite pre-mapping",
                    "Mapping scale selection",
                ],
            },
            {
                "title": "Compass-Clinometer and Measurements",
                "subtopics": [
                    "Strike and dip measurement",
                    "Trend and plunge of lines",
                    "Field notation systems",
                    "Azimuth versus quadrant conventions",
                    "Error sources and cross-checking",
                ],
            },
            {
                "title": "Outcrop Description and Sampling",
                "subtopics": [
                    "Outcrop logging structure",
                    "Lithology, contacts, and weathering",
                    "Structural data collection",
                    "Sample selection and labeling",
                    "Photography with scale references",
                ],
            },
            {
                "title": "Cross-Sections and Interpretation",
                "subtopics": [
                    "Choosing section lines",
                    "Projecting dips and structure contours",
                    "Constructing subsurface geometry",
                    "Three-point problem practice",
                    "Uncertainty and alternative interpretations",
                ],
            },
            {
                "title": "Survey Methods and Indonesian Standards",
                "subtopics": [
                    "Systematic geological survey programs",
                    "Geological Survey Institute quadrangle mapping",
                    "1:25,000 high-resolution mapping (Badan Geologi)",
                    "Sheet conventions and publication standards",
                    "Reporting and map compilation",
                ],
            },
        ],
        "concepts": [
            "Geological map",
            "Strike and dip",
            "Lithological unit",
            "Outcrop",
            "Traverse",
            "Structure contour",
            "Three-point problem",
            "Cross-section",
            "Quadrangle sheet",
            "Field notebook",
        ],
        "theories": [
            "Superposition applied to mapping",
            "Structure contour method",
            "Three-point problem geometry",
            "Map projection and georeferencing principles",
            "Uniformitarian reasoning in field interpretation",
        ],
        "applications": [
            "Mineral exploration mapping",
            "Engineering geology site mapping",
            "Geothermal field characterization",
            "Hazard and land-use support mapping",
        ],
        "labs": [
            "Strike-and-dip measurement drills",
            "Three-point problem exercises",
            "Cross-section construction from maps",
            "Outcrop sketching workshop",
        ],
        "fieldwork": [
            "Multi-day supervised geological mapping exercise",
            "Independent quadrangle-scale mapping project",
        ],
        "software": [
            "QGIS",
            "ArcGIS Pro",
            "Stereonet (Allmendinger)",
            "FieldMove Clino (digital field mapping)",
            "Google Earth Pro",
        ],
        "textbooks": [
            "Compton, R. R. (1985). Geology in the Field. Wiley.",
            "Lisle, R. J., Brabham, P., & Barnes, J. W. (2011). Basic Geological Mapping (5th ed.). Wiley.",
            "McClay, K. R. (1987). The Mapping of Geological Structures. Wiley.",
            "Maltman, A. (1990). Geological Maps: An Introduction. Chapman & Hall.",
            "Butler, B. C. M., & Bell, A. M. (1988). Interpretation of Geological Maps. Longman.",
        ],
        "competencies": [
            "Operate a compass-clinometer accurately",
            "Describe and log outcrops systematically",
            "Produce field geological maps at set scales",
            "Construct geological cross-sections",
            "Compile maps to Indonesian survey standards",
        ],
        "advanced": [
            "Digital field mapping workflows",
            "Structural mapping in complex terrains",
            "Three-dimensional geological modeling",
        ],
    },
]
