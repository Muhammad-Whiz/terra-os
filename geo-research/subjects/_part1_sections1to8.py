# -*- coding: utf-8 -*-
"""Indonesian geography chapter, case studies, glossary, and bibliography.

Phase 5 data module for "The Complete Geography Knowledge & University Curriculum"
(Indonesian geography education). Defines four top-level variables:

- SECTIONS:     sixteen chapter sections on Indonesian geography
- CASE_STUDIES: twelve academic case studies
- GLOSSARY:     150 alphabetically ordered (term, definition) tuples, A to Z
- BIBLIOGRAPHY: curated real references in four categories

Pure Python 3 data structures; no external dependencies. Only real, verifiable
works are cited; no invented DOIs, ISBNs, or page counts.
"""

SECTIONS = [
    {
        "title": "Geological Structure and Tectonic Framework of Indonesia",
        "intro": "Indonesia is assembled from the interaction of three great plates, and its islands record the entire repertoire of convergent-margin geology. This section maps the tectonic framework — subduction zones, triple junction, shelves and sutures — that explains the archipelago's form. It closes with the geologic provinces that organise both scientific study and mineral-resource geography.",
        "body": [
            "Indonesia's geological architecture is the product of convergence between three major lithospheric plates. The Indo-Australian plate moves north-northeast at roughly six to seven centimetres per year, subducting beneath the Eurasian (Sunda) margin along the Sunda Trench that flanks Sumatra and Java. Farther east, the Australian continental margin collides with island arcs around the Banda Sea, while the Pacific and Philippine Sea plates interact through the Molucca Sea collision zone, producing some of the fastest crustal deformation measured anywhere on Earth.",
            "Around Sulawesi these plate motions meet near a triple junction, generating an extraordinarily complex mosaic of microplates, rotating blocks and double-sided subduction. In the Molucca Sea the small Molucca Sea plate is being consumed simultaneously beneath the Sangihe Arc to the west and the Halmahera Arc to the east — a globally rare configuration that has uplifted melanges and ultramafic massifs across eastern Sulawesi and Maluku. Rapid block rotation, strike-slip faults such as Palu-Koro and Matano, and young volcanism in North Sulawesi all record this dynamic setting.",
            "In sharp contrast, the Sunda and Sahul shelves are stable foreland platforms. The Sunda Shelf — a shallow extension of Asian continental crust beneath the Java, Natuna and southern South China seas — links Sumatra, Java and Kalimantan, and was exposed as the plains of Sundaland during Pleistocene sea-level lowstands. The Sahul Shelf similarly connects Papua to northern Australia beneath the shallow Arafura and Timor seas. These stable areas host platform sediments and old granite provinces, exemplified by the tin-bearing granites exposed on Bangka and Belitung.",
            "Indonesia's arc systems and suture zones record a long history of ocean closure. The Sunda Arc forms a classic subduction zone with an accretionary forearc, forearc islands such as Mentawai, and a volcanic inner arc. The Banda Arc is bent into a reversed U where arc-continent collision with the Australian margin is in progress, beautifully exposed in Timor, Seram and the Wetar thrust zone. The Meratus suture in southeastern Kalimantan preserves Jurassic ophiolites, while the Sulawesi and Banda sutures juxtapose Australian continental fragments — Buton, Seram, Timor — against arc terranes.",
            "Geologists conventionally partition the country into geologic provinces — stable Sunda Shield areas, active Sumatra, Java, Kalimantan, the Lesser Sunda Islands, Sulawesi, Maluku and Papua — following Hamilton's foundational 1979 synthesis and its modern successors. Each province carries a characteristic metallogenic signature: porphyry copper-gold systems along active magmatic arcs (Grasberg in Papua, Batu Hijau in Sumbawa), tin granites on the Sunda Shelf, and nickel-cobalt laterites developed over ultramafic terranes in Sulawesi and Halmahera. Provinces therefore anchor both academic geology and resource-based regional planning.",
        ],
        "key_terms": [
            "plate tectonics: theory that the lithosphere is divided into moving plates whose interactions build most major geological features",
            "subduction zone: boundary where oceanic lithosphere descends beneath an adjacent plate, generating trenches, earthquakes and arc volcanism",
            "Sunda Shelf: shallow extension of the Asian continental platform beneath the seas between Sumatra, Java, Kalimantan and the Malay Peninsula",
            "Sahul Shelf: shallow continental shelf linking Papua with northern Australia beneath the Arafura and Timor seas",
            "Banda Arc: reversed U-shaped island arc around the Banda Sea formed by arc-continent collision with the Australian margin",
            "suture zone: belt where formerly separated terranes have been welded together, often marked by ophiolites and melanges",
            "ophiolite: fragment of oceanic crust and mantle emplaced onto continental or island-arc crust during collision",
            "forearc basin: sedimentary basin situated between the volcanic arc and the trench of a subduction system",
        ],
        "case_refs": [
            "Lake Toba: felsic climax of prolonged Sunda Arc magmatism and the youngest known supereruption",
            "Timor and Seram: textbook exposure of arc-continent collision and ophiolite emplacement",
            "Bangka-Belitung: Sunda Shelf granite province underlying Indonesia's historic tin belt",
            "Grasberg, Papua: giant porphyry copper-gold deposit at the active Australian margin",
        ],
    },
    {
        "title": "Tectonics, Earthquakes, and Volcanism",
        "intro": "The same convergence that built the archipelago makes it one of Earth's most active seismic and volcanic regions. This section reviews megathrust segmentation, active faults and volcanic provinces, and the monitoring systems that manage them. Particular attention falls on well-documented events that define Indonesian hazard science.",
        "body": [
            "The great Sumatran and Javan megathrust is segmented, and each segment carries its own rupture history and hazard budget. The Aceh-Andaman segment produced the magnitude 9.1-9.3 earthquake of 26 December 2004; adjacent Nias ruptured in 2005, Bengkulu in 2007, and the Mentawai patch in 2010 with a devastating tsunami earthquake. A locked, long-overdue segment beneath the Siberut-Mentawai islands remains a widely cited seismic gap capable of a magnitude 8.5-plus event. The Java and Banda megathrusts lack historical giants yet host significant tsunamigenic earthquakes, such as those of 1994 and 2006.",
            "Onshore, slip partitioning of oblique subduction drives the Great Sumatran Fault, a roughly 1,900-kilometre right-lateral structure whose segments have produced repeated destructive events. In Sulawesi, the fast-slipping Palu-Koro and Matano faults dominate regional seismicity; the 2018 Palu earthquake demonstrated how a strike-slip rupture in a soft basin can reach supershear speeds and generate catastrophic shaking, a bay tsunami and massive liquefaction. Other active structures — the Lembang fault near Bandung, the Opak fault in Yogyakarta, and shallow faults around Cianjur — show that moderate events can be lethal where buildings are vulnerable.",
            "Indonesia's volcanism concentrates along the Sunda Arc, the Banda Arc and the Halmahera Arc, all expressions of subduction. With more than 127 active volcanoes the archipelago forms a central link of the Pacific Ring of Fire. Typical stratocones such as Merapi, Semeru and Agung produce pyroclastic flows, lahars and ashfall that repeatedly affect dense Javanese populations, while submarine volcanism adds tsunami hazards, as Anak Krakatau demonstrated in 2018. Continuous monitoring by the Centre for Volcanology and Geological Hazard Mitigation, now surfaced through the MAGMA Indonesia platform, underpins national warning practice.",
            "Caldera systems mark the extreme end of the spectrum. Toba erupted around 74,000 years ago with a volcanic explosivity index of eight, blanketing South Asia in ash and leaving the world's largest volcanic lake. Krakatau's 1883 collapse reshaped the Sunda Strait, and its successor cone Anak Krakatau grew from 1927 until its 2018 flank collapse. Tambora on Sumbawa produced the largest historical eruption in 1815. Together these systems make Indonesian volcanology a global reference, from resurgent caldera studies to geopark development and hazard tourism.",
        ],
        "key_terms": [
            "megathrust: gently dipping plate-boundary fault along which an oceanic plate slides beneath an overriding plate, capable of magnitude 9 ruptures",
            "seismic gap: segment of an active fault identified as locked and late in its rupture cycle, hence accumulating high future hazard",
            "slip partitioning: division of oblique plate convergence into trench-normal subduction and trench-parallel strike-slip faulting",
            "stratovolcano: steep, cone-shaped volcano built of alternating lava and pyroclastic layers, typical of subduction arcs",
            "caldera: large collapse depression formed when a magma chamber is rapidly evacuated, as at Toba and Krakatau",
            "pyroclastic flow: fast, hot gravity current of ash, pumice and gas descending volcano flanks during explosive eruptions",
            "tsunami earthquake: earthquake that generates a tsunami disproportionately large for its magnitude, usually by slow rupture within shallow sediments",
            "Volcanic Explosivity Index (VEI): logarithmic scale rating eruption magnitude by ejected volume, column height and explosiveness",
        ],
        "case_refs": [
            "Aceh-Andaman 2004: full-margin megathrust rupture and Indian Ocean tsunami",
            "Palu-Koro 2018: supershear strike-slip earthquake with tsunami and liquefaction",
            "Merapi 2010: archetypal arc-stratocone crisis managed with staged evacuation",
            "Krakatau 1883 and Anak Krakatau 2018: caldera collapse and flank-failure tsunamis in one strait",
        ],
    },
    {
        "title": "Indonesian Climate and Monsoon Systems",
        "intro": "Straddling the equator between two oceans and two continents, Indonesia's climates range from perpetually wet equatorial regimes to monsoonal and semi-arid types. This section explains the monsoon reversal, the migrating ITCZ and the teleconnections that govern rainfall. It ends with the classical rainfall-regime classification still used in Indonesian teaching.",
        "body": [
            "Most of western and central Indonesia — Sumatra, Kalimantan, western Java, Papua — lies within the equatorial (Af) climate type: rainfall exceeds about 2,000 millimetres annually with no pronounced dry season, convection fires almost daily, and afternoon thunderstorms dominate the diurnal rhythm. Rainfall there is governed less by seasonal winds than by the interplay of local convection, sea breezes and the passage of the Intertropical Convergence Zone, so monthly totals fluctuate but rarely collapse into a true dry season.",
            "The monsoon reverses the region twice yearly. From roughly December to February, northwesterly monsoon winds carry moist air across the equator, drenching Java, southern Sumatra and the Lesser Sunda Islands. From June to August the flow reverses to easterly and southeasterly winds out of Australia; these months bring the marked dry season to Java, Bali, Nusa Tenggara and southern Sulawesi, while windward west coasts of Sumatra remain wet. Monsoon onset over Java typically occurs between late October and December, with substantial year-to-year variability.",
            "The Intertropical Convergence Zone migrates with the overhead sun, usually crossing Indonesia twice a year and organising the twin wet seasons of the monsoonal calendar. The Madden-Julian Oscillation superimposes thirty-to-sixty-day wet and break phases, while orographic lifting builds rainfall maxima above 3,500 millimetres on the windward west coast of Sumatra and rain shadows on lee coasts. Island geometry therefore produces sharp inter-island contrasts over short distances, from wet equatorial Borneo to the semi-arid interior of Sumba.",
            "Interannual variability is dominated by ENSO and the Indian Ocean Dipole. El Nino years — 1982-83, 1997-98, 2015 and 2019 — bring severe drought, depressed rice harvests and catastrophic land and peat fires; La Nina years amplify rainfall and flood risk, as in Jakarta's January 2020 flood. A positive IOD cools the eastern Indian Ocean and suppresses rainfall over Sumatra and Java; the 2019 co-occurrence of El Nino and a strong positive IOD produced one of the driest years on record. These teleconnections make seasonal forecasting central to food and fire management.",
            "Following Schmidt and Ferguson, Indonesian climatology classifies rainfall regimes by the ratio of dry months: type A is equatorial with no dry month, type B is monsoonal with a pronounced double wet season (most of Java), type C is intermediate, and type D has a single wet season typical of eastern Nusa Tenggara and parts of Maluku. Observational records show steady warming since the mid-twentieth century, delayed monsoon onsets, and intensifying extreme rainfall, while projections consistently indicate more frequent drought-flood whiplash and rising heat stress across the archipelago.",
        ],
        "key_terms": [
            "monsoon: seasonally reversing wind system that switches regional rainfall between wet northwest and dry southeast monsoon phases",
            "Intertropical Convergence Zone (ITCZ): near-equatorial belt of converging trade winds and deep convection that migrates seasonally with the thermal equator",
            "ENSO: El Nino-Southern Oscillation, the Pacific ocean-atmosphere cycle whose warm and cold phases drive Indonesian drought and flood years",
            "Indian Ocean Dipole: east-west sea-surface temperature seesaw of the Indian Ocean that modulates Indonesian rainfall independently of ENSO",
            "Schmidt-Ferguson classification: Indonesian rainfall-regime classification based on the ratio of dry months, labelled types A through D",
            "orographic precipitation: rainfall generated when moist winds are forced upward over terrain, producing windward maxima and lee rain shadows",
            "Madden-Julian Oscillation: eastward-moving 30-60 day tropical pulse that alternates active convection and dry breaks",
            "climate normal: thirty-year statistical average of climate elements used as a baseline for anomaly assessment",
        ],
        "case_refs": [
            "2015 drought-fires: El Nino plus positive IOD amplified peat burning and haze",
            "Java type B regime: double-peak monsoonal rainfall underpinning rice double-cropping",
            "Sumba and eastern NTT: single-peak sub-1,000 mm regimes with savanna vegetation",
            "West Sumatra west coast: orographic rainfall maxima exceeding 3,500 mm annually",
        ],
    },
    {
        "title": "Rivers, Lakes, and Watersheds (DAS)",
        "intro": "Indonesia's river and lake systems reflect island-scale differences in geology, relief and climate. This section surveys the major basins of each island, the distinctive natural lakes and the engineered reservoirs of Java. It concludes with the DAS framework through which watersheds are planned and rehabilitated.",
        "body": [
            "Kalimantan's rivers dominate Indonesia's fluvial geography by discharge and length. The Kapuas of West Kalimantan, about 1,143 kilometres long, is the country's longest river, draining an immense equatorial basin through swampy lowlands. The Mahakam of East Kalimantan carries sediments and brown water through floodplain lakes to a distributary delta fringed by mangroves, while the Barito and Kahayan systems of the south thread vast peat swamps whose drainage is strongly tidal. These low-gradient rivers experience seasonal overbank flooding that sustains fisheries, river transport and floating-district livelihoods.",
            "Sumatra's major rivers — Musi, Batanghari, Indragiri, Kampar — descend from Barisan highlands into the broad, swampy east-coast floodplain, where backswamps, oxbow lakes and tidal wetlands dominate; their basins host extensive peat and transmigrant tidal rice land. Java's rivers instead radiate from volcanic centres, yielding short, steep, sediment-rich streams: the Ciliwung flows through Jakarta; the Progo and Serayu drain the Menoreh and Dieng uplands; the Brantas loops around Mounts Kelud and Kawi before reaching the Java Sea; and the Bengawan Solo, at 548 kilometres Java's longest, crosses eastern Java's lowlands.",
            "Natural lakes record Indonesia's structural variety. Toba, a tectono-volcanic caldera roughly 1,130 square kilometres in area, is the world's largest volcanic lake, with Samosir as a resurgent dome; Maninjau and Kerinci are smaller calderas. Tectonic basins hold Singkarak and Poso, while the Malili chain — Matano, Mahalona, Towuti and neighbours — comprises ancient, deep lakes famous for endemic species. Shallow floodplain lakes such as Tempe in South Sulawesi expand dramatically each wet season, and Sentani occupies a tectonic trough near Jayapura in Papua.",
            "Artificial reservoirs have reshaped Java's water economy. On the Citarum, the Saguling, Cirata and Jatiluhur (Ir. H. Djuanda) dams form a cascade supplying hydropower, irrigation and raw water toward Jabodetabek, though all three suffer severe sedimentation and eutrophication. Kedung Ombo, impounding the upper Progo-Serang confluence in Central Java, became emblematic of resettlement controversy in the late 1980s. The Brantas cascade in East Java, engineered since the 1960s, integrates flood control, irrigation and power, and basin authorities (BBWS and BWS) now coordinate multi-purpose management nationwide.",
            "Watersheds (daerah aliran sungai, DAS) are the operational unit of Indonesian river management. The environment ministry designates nationally prioritised DAS — more than one hundred basins with critical land, high erosion or strategic value — and directs rehabilitation, reforestation and erosion control there. Upstream-downstream linkages are decisive: degraded volcanic uplands deliver sediment that shortens reservoir life and worsens lowland floods, so integrated DAS management connects forest policy, agriculture and urban water supply. Persistent institutional overlap among ministries, provinces and basin authorities remains the central governance challenge.",
        ],
        "key_terms": [
            "daerah aliran sungai (DAS): watershed bounded by topographic divides, the operational unit of Indonesian river and land management",
            "dendritic drainage: tree-like branching stream network typical of uniform lithology and gentle slopes",
            "backswamp: poorly drained lowland beside a river where floodwater ponds, common on Sumatra's east coast",
            "distributary: channel branching away from a main river toward the sea, characteristic of deltas like the Mahakam",
            "caldera lake: lake occupying a collapse depression above a drained magma chamber, such as Toba and Maninjau",
            "multi-purpose reservoir: dammed storage designed jointly for hydropower, irrigation, flood control and water supply",
            "sediment yield: mass of sediment exported by a basin per unit area per year, sensitive to land cover and slope",
            "priority watershed: DAS designated nationally for rehabilitation owing to critical land, erosion or strategic water functions",
        ],
        "case_refs": [
            "Lake Toba: caldera lake as geomorphic archive and geopark economy",
            "Malili lakes: ancient tectonic lakes with spectacular endemism",
            "Citarum cascade: Saguling-Cirata-Jatiluhur reservoir system under sedimentation stress",
            "Kedung Ombo: 1980s reservoir resettlement controversy shaping Indonesian dam policy",
        ],
    },
    {
        "title": "Archipelagic Geography and Marine Realm",
        "intro": "As the world's largest archipelagic state, Indonesia's geography is as much marine as terrestrial. This section examines island statistics and groupings, the archipelagic-state doctrine and sea lanes, and the straits that carry global shipping. It closes with the Indonesian Throughflow and the Coral Triangle's biological supremacy.",
        "body": [
            "Indonesia spans roughly 5,100 kilometres east to west as the world's largest archipelagic state. The national island register compiled by the Geospatial Information Agency (BIG) records 17,504 islands, of which about 16,056 had been named by the late 2010s; earlier official statements cited 17,508, and the register continues to be refined. Five major islands — Sumatra, Java (with Madura), Kalimantan, Sulawesi and Papua — contain the bulk of land area and population, while the Great Sunda group and the Lesser Sunda (Nusa Tenggara) chain organise the historical geography of Insulindia.",
            "Indonesia pioneered the archipelagic state doctrine in international law. The 1957 Djuanda Declaration asserted that the seas between islands are integral national territory, codified in the 1960 baselines law and finally recognised in Part IV of the 1982 United Nations Convention on the Law of the Sea (UNCLOS). Archipelagic baselines drawn between outermost points enclose archipelagic waters of roughly three million square kilometres; with the exclusive economic zone, about three-quarters of national territory is sea, making marine jurisdiction a core geography of sovereignty, resources and transport.",
            "Three designated archipelagic sea lanes (ALKI I, II and III) guarantee innocent passage across the archipelago under UNCLOS Article 53. ALKI II — Lombok Strait, Makassar Strait and the Sulawesi Sea — is the deep-draft trunk route, while ALKI I threads the Sunda Strait toward the South China Sea. Together with the Malacca Strait, one of the world's busiest shipping chokepoints, these corridors position Indonesia astride critical energy and container flows between the Indian and Pacific oceans, and make sea-lane security a standing concern of naval geography.",
            "Oceanographically, the Indonesian seas form the only low-latitude connection between two global oceans. The Indonesian Throughflow transfers warm, relatively fresh Pacific water through Makassar Strait, the Banda Sea and the Lesser Sunda passages into the Indian Ocean, moving several Sverdrups on average and exporting heat and salt that influence global climate. Its monsoon modulation and interannual ENSO sensitivity make the throughflow a key element of physical oceanography and climate science, monitored by international mooring programmes since the 1990s.",
            "The marine realm is biologically supreme: the archipelago sits at the heart of the Coral Triangle, the global centre of marine biodiversity for corals, reef fishes and mangrove-associated fauna. Coastal seas support a top-two global marine capture fishery, extensive seaweed and pearl farming, and tourism economies from Raja Ampat to Wakatobi. Managing this domain requires marine spatial planning, protection of outermost small islands, and blue-economy policies that reconcile shipping lanes, fisheries, energy and conservation across thousands of inhabited islands.",
        ],
        "key_terms": [
            "archipelagic state: UNCLOS-recognised state constituted wholly by one or more archipelagos, with baselines enclosing inter-island waters as archipelagic waters",
            "archipelagic baseline: line joining outermost island points from which archipelagic waters, territorial sea and EEZ are measured",
            "archipelagic sea lanes (ALKI): designated corridors of innocent passage through Indonesian archipelagic waters under UNCLOS Article 53",
            "exclusive economic zone (EEZ): 200-nautical-mile zone granting sovereign rights over resources seaward of the territorial sea",
            "chokepoint: narrow, high-traffic strait whose closure would disrupt global shipping, exemplified by Malacca",
            "Indonesian Throughflow: net transfer of warm Pacific surface water through Indonesian straits into the Indian Ocean",
            "Coral Triangle: Indo-Pacific region centred on Indonesia, the Philippines and Papua hosting the world's maximum coral and reef-fish diversity",
            "marine spatial planning: systematic zoning of sea uses to balance shipping, fisheries, energy and conservation",
        ],
        "case_refs": [
            "ALKI II: Lombok-Makassar deep-draft corridor critical for large vessels bypassing Malacca",
            "Malacca Strait: world-leading chokepoint shaping Indonesian port and security geography",
            "Roughly 92 outermost small islands: sovereignty frontiers of naming and service provision",
            "Raja Ampat and Wakatobi: flagship marine protected areas within the Coral Triangle",
        ],
    },
    {
        "title": "Biodiversity and Biogeographic Zones",
        "intro": "Indonesia lies at the world's greatest biogeographic crossroads, where Asian and Australian faunas meet across deep seas. This section defines the Sundaland, Wallacea and Sahul zones and the Wallace, Weber and Lydekker lines that frame them. It then assesses megadiversity, endemic centres, forest types and the conservation network.",
        "body": [
            "Indonesian biodiversity is organised by three biogeographic realms. Sundaland — Sumatra, Java, Kalimantan, Bali and the Malay Peninsula — rests on the Sunda Shelf and carries rich Asian fauna: tigers, elephants, orangutans, hornbills and dipterocarp-dominated lowland forests. Wallacea — Sulawesi, Nusa Tenggara and Maluku — comprises deep-water islands where limited immigration, long isolation and adaptive radiation produced extraordinary endemism, from macaques and babirusa to maleo megapodes. Sahul — Papua and the Aru Islands — shares Australian affinities, with monotremes, marsupials and birds of paradise.",
            "Three boundary lines frame the transition. The Wallace Line, sketched from Alfred Russel Wallace's 1850s voyages, runs between Bali and Lombok and through Makassar Strait, marking the abrupt faunal break where deep water blocked Sundaic mammals. The Weber Line marks the approximate balance point of Asian and Australian faunal influence east of Wallacea. The Lydekker Line follows the Sahul Shelf edge west of Papua and Aru, bounding true Australian fauna. Together they made the archipelago a cradle of island-biogeography thinking later formalised by MacArthur and Wilson.",
            "Indonesia is one of the world's seventeen megadiverse countries, with tens of thousands of vascular plants and thousands of vertebrates, many endemic. Centres of endemism concentrate in ancient, isolated settings: the Malili lakes of Sulawesi hold endemic fish, snail and shrimp radiations; Sulawesi's mountains host distinctive mammals; Papua's highlands and the Vogelkop support peerless bird diversity; and Sumatra sustains orangutans, Sumatran tigers and small surviving rhinoceros populations. Java protects the last Javan rhinoceros in Ujung Kulon, numbering only a few dozen individuals.",
            "Forest types track the climatic gradient. Lowland dipterocarp rainforest dominates Sundaland; peat swamp and freshwater swamp forests blanket eastern Sumatra, Kalimantan and southern Papua; montane and subalpine vegetation rises through Papua's Snow Mountains; mangroves line tidal coasts; and Nusa Tenggara's dry climate supports monsoon forest and savanna, exemplified by Baluran. Flagship species — Komodo dragons, orangutans, tigers, rhinos, anoa and birds of paradise — anchor national and global conservation attention.",
            "Principal threats include deforestation, fragmentation, wildlife trafficking, invasive species and climate stress. The conservation network responds with more than fifty national parks — Gunung Leuser, Ujung Kulon, Komodo, Lorentz and Kerinci Seblat among the largest — plus biosphere reserves, Ramsar wetlands and UNESCO sites. REDD+ schemes, moratorium maps and social forestry add policy instruments, while community-based management and ecotourism attempt to convert standing biodiversity into sustainable rural income. Long-term success depends on restoring ecological connectivity across fragmented production landscapes.",
        ],
        "key_terms": [
            "Sundaland: biogeographic region on the Sunda Shelf comprising Sumatra, Java, Kalimantan, Bali and the Malay Peninsula, with rich Asian fauna",
            "Wallacea: central Indonesian island group between the Wallace and Lydekker lines, marked by deep-water isolation and high endemism",
            "Sahul: biogeographic region linking Papua and Australia across the Sahul Shelf, with Australian-type fauna",
            "Wallace Line: faunal boundary between Bali and Lombok and through Makassar Strait marking the edge of Sundaic Asian fauna",
            "Weber Line: line of approximate faunal balance between Asian and Australian elements east of Wallacea",
            "Lydekker Line: boundary along the Sahul Shelf edge west of Papua bounding Australian fauna",
            "endemism: restriction of a species to a defined geographic area, often the product of isolation and adaptive radiation",
            "megadiverse country: state recognised among the world's richest in total and endemic species",
        ],
        "case_refs": [
            "Malili lakes: ancient-lake species radiations of fish, snails and shrimp",
            "Ujung Kulon: last refuge of the Javan rhinoceros",
            "Lorentz National Park: complete altitudinal sequence from mangrove to equatorial glacier",
            "Komodo National Park: dry-island megafauna and heritage tourism",
        ],
    },
    {
        "title": "Indonesian Forests and Land Cover",
        "intro": "Forests are Indonesia's dominant land cover and its central environmental policy arena. This section explains the formal forest estate, the documented history of deforestation and the exceptional peatland and mangrove resources. It ends with the commodity drivers and the policy trajectory toward the FOLU Net Sink 2030 goal.",
        "body": [
            "Indonesian forests are governed through a formal estate (kawasan hutan) of roughly 120-125 million hectares, classified under the 1999 Forestry Law into production forest (hutan produksi), limited-production forest, protection forest (hutan lindung) and conservation forest (hutan konservasi). Official monitoring by the Ministry of Environment and Forestry placed remaining forest cover at about 96 million hectares in 2020, with roughly two-thirds retained as primary forest. The discrepancy between estate and actual cover records decades of conversion, degradation and contested tenure.",
            "The history of change is well documented. Deforestation averaged roughly half a million to over one million hectares per year from the 1990s through the mid-2010s, peaking around the 1997-98 fires and the decentralised logging boom of the 2000s. After 2016 official net loss fell sharply — to around 115 thousand hectares in 2019-2020 — though independent satellite estimates run higher and secondary-forest degradation remains extensive. Rates are spatially uneven, concentrated in Sumatra, Kalimantan and the Papua lowlands.",
            "Peatlands and mangroves carry exceptional weight. Indonesian peat — mapped between roughly 15 and 24 million hectares depending on method — includes deep domes in Central Kalimantan, Riau, West Kalimantan and Papua storing carbon on the order of tens of gigatonnes; drainage causes oxidation, subsidence and fire. Mangroves cover roughly three million hectares, among the world's largest extents, providing blue carbon, storm protection and fishery nurseries. Both ecosystems are now central to national climate accounting.",
            "Commodity expansion is the dominant driver. Oil palm planted area grew from about two million hectares in 1990 to roughly sixteen to seventeen million hectares, making Indonesia the top producer with around three-fifths of global output and about half to three-fifths of world exports. Pulpwood plantations, illegal logging legacies, smallholder slash-and-burn agriculture, mining and road networks complete the driver set, interacting with weak enforcement and ambiguous village tenure.",
            "Policy has shifted from exploitation toward sustainability. The 2011 moratorium on new licences in primary forest and peatland (Inpres 10/2011) was repeatedly extended and made permanent in 2019. The Peatland Restoration Agency (BRG, now BRGDI) rewets degraded domes, and sustainable palm oil certification (ISPO and RSPO) targets market access. The flagship FOLU Net Sink 2030 programme aims for net-zero emissions from forestry and other land use by 2030, backed by social forestry, moratorium maps and satellite monitoring.",
        ],
        "key_terms": [
            "kawasan hutan: state-designated forest estate classified by function into production, protection and conservation forest",
            "hutan produksi: production forest allocated for timber and plantation utilisation under concession or community schemes",
            "hutan lindung: protection forest maintained primarily for hydrological regulation, erosion control and life-support functions",
            "hutan konservasi: conservation forest comprising nature reserves, wildlife sanctuaries and national parks",
            "peat dome: raised, dome-shaped tropical peatland whose high water table sustains deep carbon accumulation",
            "mangrove: salt-tolerant intertidal forest delivering carbon storage, coastal protection and nursery habitat",
            "FOLU Net Sink 2030: national programme targeting net-zero greenhouse emissions from forestry and other land use by 2030",
            "moratorium: presidential instruction suspending new licences in primary forest and peatland, first issued in 2011",
        ],
        "case_refs": [
            "2015 peat fire crisis: drained Central Kalimantan domes as the haze epicentre",
            "Ketapang palm frontier: plantation expansion, smallholder schemes and habitat fragmentation",
            "Ex-Mega Rice Project: canal network legacy rewetted by the peat restoration agency",
            "Demak mangrove restoration: community-based coastal defence on Java's north coast",
        ],
    },
    {
        "title": "Coastal and Marine Geography",
        "intro": "With the longest coastline on Earth, Indonesia is defined by coasts as much as by interior landscapes. This section describes coastal types and deltas, the legal framework for coastal and small-island management, and the outermost-island frontier. It closes with hazard and sea-level-rise pressures on the archipelago's shores.",
        "body": [
            "Indonesia claims the world's longest coastline, commonly cited at about 108,000 kilometres, wrapping every island in distinctive coastal forms. Alluvial and mangrove-dominated coasts front eastern Sumatra, Kalimantan and southern Papua; deltaic plains form at the mouths of great rivers; volcanic coasts plunge steeply along southern Java; coral-fringed shores dominate the eastern islands; and karst cliffs occur at Gunung Sewu and Misool. Beach-ridge plains, tombolos and lagoons complete the spectrum, so coastal geomorphology changes character over short distances.",
            "Deltas anchor the coastal economy. The Mahakam delta is a distributary maze of mangrove islets, tidal channels and oil infrastructure; the Musi mouth carries Palembang's river trade through tidal swampland; the Brantas delta near Surabaya is heavily engineered and urbanised; and the joint Progo-Serang mouth on Java's south coast meets high-energy surf. Delta cities face subsidence, salinity intrusion and sediment starvation, making delta management a pressing applied-geography field.",
            "The legal framework rests on the 2007 Coastal and Small Islands Law as amended in 2014, which mandates zoning plans for coastal zones and small islands (RZWP3K) and empowers provincial governments. After the 2020 Job Creation Law, coastal zoning is being integrated with terrestrial spatial plans (RTRW) into unified marine-terrestrial planning. Mangrove greenbelts, coastal protection forests and community-based management are the main structural and social instruments against erosion and storms.",
            "Small islands are an administrative specialty: among the 17,504 registered islands, roughly 92 outermost islands (pulau terluar) mark maritime boundaries and sovereignty. Their sparse populations, thin services and exposure to smuggling and illegal fishing make them governance frontiers, addressed through naming programmes, border outposts and connectivity subsidies. At the same time, island clusters such as Wakatobi and Raja Ampat pilot marine protected area economies that convert biodiversity into local revenue.",
            "Climate change compounds coastal hazard. Sea-level rise accelerates relative drowning where land subsides, most visibly in North Jakarta; abrasion strips Java's north coast around Semarang and Demak; and the 2018 Palu and Sunda Strait tsunamis reminded planners that low-lying coasts are also disaster zones. Adaptation now blends ecosystem-based defences, elevation planning, early warning and blue-carbon restoration within marine spatial plans.",
        ],
        "key_terms": [
            "coastline: measured length of the land-sea interface, maximal for Indonesia among all countries",
            "delta: depositional landform built where a river debouches into the sea, splitting into distributaries",
            "mangrove greenbelt: legally protected coastal mangrove strip functioning as storm buffer and erosion control",
            "RZWP3K: Rencana Zonasi Wilayah Pesisir dan Pulau-Pulau Kecil, the statutory zoning plan for coastal zones and small islands",
            "pulau terluar: outermost small islands at the edge of national jurisdiction, strategic for boundaries and sovereignty",
            "abrasion: coastal erosion removing beach and cliff material, severe on Java's north coast",
            "sea level rise: long-term increase in mean sea level, locally amplified by land subsidence",
            "blue carbon: carbon sequestered in mangroves, seagrass beds and tidal marshes",
        ],
        "case_refs": [
            "North Jakarta: subsidence and sea wall debate on a sinking megacity coast",
            "Palu Bay 2018: tsunami-struck small-city coast with liquefied shorelines",
            "Gunung Sewu coast: karst cliffs and caves on Java's southern shore",
            "Wakatobi: small-island marine protected area economy",
        ],
    },
