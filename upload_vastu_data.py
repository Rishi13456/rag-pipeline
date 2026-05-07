from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer
from qdrant_client.models import Distance, VectorParams

model = SentenceTransformer('all-MiniLM-L6-v2')
client = QdrantClient(path="qdrant_data")

collection_name = "vastu_rules"

client.recreate_collection(
    collection_name=collection_name,
    vectors_config=VectorParams(size=384, distance=Distance.COSINE),
)

chunks = []
    # ---------------- KITCHEN ----------------
chunks.extend([
{
    "text": "Kitchen should ideally be placed in South-East (SE) direction as it represents the fire element and brings prosperity, health, and stability.",
    "room": "Kitchen",
    "direction": "SE",
    "type": "placement",
    "severity": "Critical"
},
{
    "text": "In a South-East kitchen, place the stove in the SE corner so that cooking is done facing East. Keep sink in North or North-East to separate fire and water elements.",
    "room": "Kitchen",
    "direction": "SE",
    "type": "design_rules",
    "severity": "Critical"
},

{
    "text": "North-West is the best alternative direction for kitchen when South-East is not available, as it supports airflow and heat distribution.",
    "room": "Kitchen",
    "direction": "NW",
    "type": "placement",
    "severity": "High"
},
{
    "text": "In North-West kitchen, place stove in SE part of the room and sink in North or North-East. Keep the area ventilated and uncluttered.",
    "room": "Kitchen",
    "direction": "NW",
    "type": "design_rules",
    "severity": "High"
},

{
    "text": "South direction is acceptable for kitchen placement as it supports fire energy when designed properly.",
    "room": "Kitchen",
    "direction": "S",
    "type": "placement",
    "severity": "Medium"
},
{
    "text": "In South kitchen, keep stove in SE side, avoid placing sink near stove, and use warm colors to balance fire element.",
    "room": "Kitchen",
    "direction": "S",
    "type": "design_rules",
    "severity": "Medium"
},

{
    "text": "East direction is acceptable for kitchen as it receives sunlight and supports energy flow.",
    "room": "Kitchen",
    "direction": "E",
    "type": "placement",
    "severity": "Medium"
},
{
    "text": "In East kitchen, place stove in SE portion, sink in North or North-East, and ensure proper sunlight and ventilation.",
    "room": "Kitchen",
    "direction": "E",
    "type": "design_rules",
    "severity": "Medium"
},

{
    "text": "West direction can be used for kitchen especially in open layouts, but requires proper balancing of elements.",
    "room": "Kitchen",
    "direction": "W",
    "type": "placement",
    "severity": "Medium"
},
{
    "text": "In West kitchen, place stove in SE side, sink in North or North-East, and ensure ventilation from North side.",
    "room": "Kitchen",
    "direction": "W",
    "type": "design_rules",
    "severity": "Medium"
},

{
    "text": "North-East direction is not recommended for kitchen as it creates conflict between fire and water elements.",
    "room": "Kitchen",
    "direction": "NE",
    "type": "restriction",
    "severity": "Critical"
},
{
    "text": "If kitchen is in North-East, keep the area light, place stove in SE portion of the room, and use remedies like mirrors or crystals.",
    "room": "Kitchen",
    "direction": "NE",
    "type": "remedy",
    "severity": "Critical"
},

{
    "text": "North direction is not recommended for kitchen as it may negatively affect financial stability.",
    "room": "Kitchen",
    "direction": "N",
    "type": "restriction",
    "severity": "Critical"
},
{
    "text": "If kitchen is in North, place stove in SE portion, keep heavy items in South or West, and use light colors to balance energy.",
    "room": "Kitchen",
    "direction": "N",
    "type": "remedy",
    "severity": "High"
},

{
    "text": "South-West direction is highly discouraged for kitchen as it disturbs stability and relationships.",
    "room": "Kitchen",
    "direction": "SW",
    "type": "restriction",
    "severity": "Critical"
},

{
    "text": "If kitchen is in South-West, avoid placing stove in SW corner, use cooling colors, and balance energy using plants or water elements outside the kitchen.",
    "room": "Kitchen",
    "direction": "SW",
    "type": "remedy",
    "severity": "Critical"
}
])

   
# -------- BEDROOM (ALL DIRECTIONS) --------
chunks.extend([


{
    "text": "Master bedroom should ideally be placed in South-West direction as it provides stability, strength and good health.",
    "room": "Bedroom",
    "direction": "SW",
    "category": "placement",
    "priority": "Critical"
},
{
    "text": "Sleeping with head towards South is ideal as it aligns with Earth's magnetic field and promotes deep sleep.",
    "room": "Bedroom",
    "direction": "S",
    "category": "design_rule",
    "priority": "Critical"
},
{
    "text": "Sleeping with head towards East is beneficial for clarity, learning and positive energy.",
    "room": "Bedroom",
    "direction": "E",
    "category": "design_rule",
    "priority": "High"
},
{
    "text": "Bedroom in West direction is acceptable and can provide stability and financial growth if properly designed.",
    "room": "Bedroom",
    "direction": "W",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "Bedroom in North-West is suitable for guests or children as it promotes movement and temporary stay.",
    "room": "Bedroom",
    "direction": "NW",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "Avoid placing bedroom in North-East as it is a spiritual zone and may disturb peace and mental balance.",
    "room": "Bedroom",
    "direction": "NE",
    "category": "restriction",
    "priority": "Critical"
},
{
    "text": "Avoid sleeping with head towards North as it can cause health issues and disturbed sleep.",
    "room": "Bedroom",
    "direction": "N",
    "category": "restriction",
    "priority": "Critical"
},
{
    "text": "Avoid placing bedroom in South-East as it is governed by fire element and may cause stress and conflicts.",
    "room": "Bedroom",
    "direction": "SE",
    "category": "restriction",
    "priority": "High"
},

# -------- BEDROOM DESIGN RULES --------

{
    "text": "Bed should be placed along South or West wall with head facing South or East for optimal energy alignment.",
    "room": "Bedroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "Critical"
},
{
    "text": "Heavy furniture like wardrobes should be placed on South, West or South-West walls for stability.",
    "room": "Bedroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},
{
    "text": "Windows should be placed on North or East walls to allow natural light and positive airflow.",
    "room": "Bedroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},
{
    "text": "Mirrors should not face the bed as they can disturb sleep and reflect negative energy.",
    "room": "Bedroom",
    "direction": "General",
    "category": "restriction",
    "priority": "High"
},
{
    "text": "Avoid placing electronic devices near the bed head as it disturbs sleep and energy balance.",
    "room": "Bedroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "Medium"
},
{
    "text": "Use light and calming colors like pastel shades in bedroom to promote relaxation and peace.",
    "room": "Bedroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "Medium"
},

# -------- BEDROOM REMEDIES --------

{
    "text": "If bedroom is in North-East, keep the area light and clutter-free and use mirrors or water elements outside the room to balance energy.",
    "room": "Bedroom",
    "direction": "NE",
    "category": "remedy",
    "priority": "High"
},
{
    "text": "If bedroom is in South-East, use cool colors like blue or green and place bed away from fire zone to reduce heat energy.",
    "room": "Bedroom",
    "direction": "SE",
    "category": "remedy",
    "priority": "High"
},
{
    "text": "If bedroom is in North direction, ensure bed head faces South or East and maintain light colors to balance energy.",
    "room": "Bedroom",
    "direction": "N",
    "category": "remedy",
    "priority": "Medium"
},
])
# -------- MAIN ENTRANCE (ALL DIRECTIONS) --------
chunks.extend([
{
    "text": "Main entrance in North-East direction is ideal as it attracts maximum positive energy, prosperity and spiritual growth.",
    "room": "Entrance",
    "direction": "NE",
    "category": "placement",
    "priority": "Critical"
},
{
    "text": "Main entrance in North direction is highly favorable as it is associated with wealth and career growth.",
    "room": "Entrance",
    "direction": "N",
    "category": "placement",
    "priority": "High"
},
{
    "text": "Main entrance in East direction is highly auspicious as it brings health, energy and positive sunlight.",
    "room": "Entrance",
    "direction": "E",
    "category": "placement",
    "priority": "High"
},
{
    "text": "Main entrance in West direction is acceptable and can provide stability if designed with proper lighting and ventilation.",
    "room": "Entrance",
    "direction": "W",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "Main entrance in North-West direction is acceptable and can bring opportunities and movement if balanced properly.",
    "room": "Entrance",
    "direction": "NW",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "Avoid placing main entrance in South-East direction as it may cause stress and conflicts due to fire element imbalance.",
    "room": "Entrance",
    "direction": "SE",
    "category": "restriction",
    "priority": "High"
},
{
    "text": "Avoid placing main entrance in South direction as it may lead to financial loss and instability.",
    "room": "Entrance",
    "direction": "S",
    "category": "restriction",
    "priority": "High"
},
{
    "text": "Avoid placing main entrance in South-West direction as it brings negative energy, conflicts and instability.",
    "room": "Entrance",
    "direction": "SW",
    "category": "restriction",
    "priority": "Critical"
},

# -------- MAIN ENTRANCE DESIGN RULES --------

{
    "text": "Main door should be the largest door in the house and should open inward in clockwise direction to attract positive energy.",
    "room": "Entrance",
    "direction": "General",
    "category": "design_rule",
    "priority": "Critical"
},
{
    "text": "Entrance area should be clean, clutter-free and well-lit to allow smooth energy flow.",
    "room": "Entrance",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},
{
    "text": "Use auspicious symbols like Om, Swastika or Ganesha near the entrance to enhance positivity.",
    "room": "Entrance",
    "direction": "General",
    "category": "design_rule",
    "priority": "Medium"
},
{
    "text": "Use light and warm colors like white, yellow or brown at the entrance to attract positive energy.",
    "room": "Entrance",
    "direction": "General",
    "category": "design_rule",
    "priority": "Medium"
},

# -------- MAIN ENTRANCE REMEDIES --------

{
    "text": "If entrance is in South-East, balance fire energy using cool colors like blue or green and place water elements nearby.",
    "room": "Entrance",
    "direction": "SE",
    "category": "remedy",
    "priority": "High"
},
{
    "text": "If entrance is in South, use strong lighting, earthy colors and protective symbols to reduce negative effects.",
    "room": "Entrance",
    "direction": "S",
    "category": "remedy",
    "priority": "High"
},
{
    "text": "If entrance is in South-West, use heavy wooden doors, keep area clean and place protective symbols to stabilize energy.",
    "room": "Entrance",
    "direction": "SW",
    "category": "remedy",
    "priority": "Critical"
}
])
# -------- TERRACE (ALL DIRECTIONS) --------
chunks.extend([

{
    "text": "North-East terrace is ideal for plants, puja area and water features as it attracts positive energy and spiritual growth.",
    "room": "Terrace",
    "direction": "NE",
    "category": "placement",
    "priority": "Critical"
},
{
    "text": "East terrace is ideal for morning sunlight, plants and seating areas as it promotes health and positivity.",
    "room": "Terrace",
    "direction": "E",
    "category": "placement",
    "priority": "High"
},
{
    "text": "North terrace is good for light seating and plants as it provides gentle sunlight and good airflow.",
    "room": "Terrace",
    "direction": "N",
    "category": "placement",
    "priority": "High"
},
{
    "text": "South-East terrace is acceptable for fire-related activities like outdoor kitchen, solar panels or BBQ setup.",
    "room": "Terrace",
    "direction": "SE",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "South-West terrace is suitable for heavy installations like water tanks and solar equipment as it provides stability.",
    "room": "Terrace",
    "direction": "SW",
    "category": "placement",
    "priority": "High"
},
{
    "text": "West terrace is acceptable for solar panels and gardening but requires proper ventilation and heat management.",
    "room": "Terrace",
    "direction": "W",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "North-West terrace is suitable for light activities like seating or laundry and promotes airflow and movement.",
    "room": "Terrace",
    "direction": "NW",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "Avoid using South terrace heavily as it receives intense heat and can create imbalance in energy.",
    "room": "Terrace",
    "direction": "S",
    "category": "restriction",
    "priority": "High"
},

# -------- TERRACE DESIGN RULES --------

{
    "text": "Place plants, garden or water features in North-East area of terrace for maximum positive energy.",
    "room": "Terrace",
    "direction": "General",
    "category": "design_rule",
    "priority": "Critical"
},
{
    "text": "Place heavy items like water tanks and solar panels in South-West or West area of terrace.",
    "room": "Terrace",
    "direction": "General",
    "category": "design_rule",
    "priority": "Critical"
},
{
    "text": "Avoid placing heavy objects in North-East as it blocks positive energy flow.",
    "room": "Terrace",
    "direction": "NE",
    "category": "restriction",
    "priority": "Critical"
},
{
    "text": "Keep terrace clean, open and clutter-free to maintain positive energy flow.",
    "room": "Terrace",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},
{
    "text": "Ensure proper drainage and ventilation in terrace to avoid water stagnation and negative energy.",
    "room": "Terrace",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},

# -------- TERRACE REMEDIES --------

{
    "text": "If heavy items are placed in North-East terrace, shift them to South-West and keep NE clean and open.",
    "room": "Terrace",
    "direction": "NE",
    "category": "remedy",
    "priority": "Critical"
},
{
    "text": "If terrace is too hot in South direction, use shade, plants and light colors to reduce heat energy.",
    "room": "Terrace",
    "direction": "S",
    "category": "remedy",
    "priority": "High"
},
{
    "text": "If North-West terrace is too windy, use plants, screens or wind chimes to balance airflow.",
    "room": "Terrace",
    "direction": "NW",
    "category": "remedy",
    "priority": "Medium"
},
{
    "text": "Use lighting, plants and decor elements to balance energy across all terrace directions.",
    "room": "Terrace",
    "direction": "General",
    "category": "remedy",
    "priority": "Medium"
}
])
# -------- KIDS ROOM (ALL DIRECTIONS) --------
chunks.extend([

{
    "text": "Kids room is ideal in East direction as it promotes learning, growth and positive energy.",
    "room": "Kids Room",
    "direction": "E",
    "category": "placement",
    "priority": "Critical"
},
{
    "text": "West direction is also ideal for kids room as it enhances focus and creativity.",
    "room": "Kids Room",
    "direction": "W",
    "category": "placement",
    "priority": "High"
},
{
    "text": "North-West direction is ideal for older children as it promotes independence and movement.",
    "room": "Kids Room",
    "direction": "NW",
    "category": "placement",
    "priority": "High"
},
{
    "text": "North direction is acceptable for kids room and supports growth and opportunities.",
    "room": "Kids Room",
    "direction": "N",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "South-West direction is mixed for kids room and may cause heaviness but can provide stability if balanced.",
    "room": "Kids Room",
    "direction": "SW",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "Avoid placing kids room in South-East as it may cause stress, anger and restlessness.",
    "room": "Kids Room",
    "direction": "SE",
    "category": "restriction",
    "priority": "High"
},
{
    "text": "Avoid placing kids room in South direction as it may cause overheating and discomfort.",
    "room": "Kids Room",
    "direction": "S",
    "category": "restriction",
    "priority": "High"
},
{
    "text": "North-East can be used cautiously but should be kept light and free of heavy items.",
    "room": "Kids Room",
    "direction": "NE",
    "category": "placement",
    "priority": "Low"
},

# -------- KIDS ROOM DESIGN RULES --------

{
    "text": "Bed should be placed with head facing South or East for better sleep and growth.",
    "room": "Kids Room",
    "direction": "General",
    "category": "design_rule",
    "priority": "Critical"
},
{
    "text": "Study table should be placed facing East or North to improve concentration.",
    "room": "Kids Room",
    "direction": "General",
    "category": "design_rule",
    "priority": "Critical"
},
{
    "text": "Heavy furniture should be placed on South or West walls.",
    "room": "Kids Room",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},
{
    "text": "Windows should be placed in North or East direction for light and ventilation.",
    "room": "Kids Room",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},
{
    "text": "Avoid placing mirror directly facing the bed.",
    "room": "Kids Room",
    "direction": "General",
    "category": "restriction",
    "priority": "Medium"
},

# -------- KIDS ROOM REMEDIES --------

{
    "text": "If kids room is in South-East, use cool colors and add plants to balance fire energy.",
    "room": "Kids Room",
    "direction": "SE",
    "category": "remedy",
    "priority": "High"
},
{
    "text": "If kids room is in South, ensure proper ventilation and use light colors to reduce heat.",
    "room": "Kids Room",
    "direction": "S",
    "category": "remedy",
    "priority": "High"
},
{
    "text": "If kids room is in South-West, use bright colors and active decor to reduce heaviness.",
    "room": "Kids Room",
    "direction": "SW",
    "category": "remedy",
    "priority": "Medium"
},
{
    "text": "Keep North-East corner clean and light to maintain positive energy.",
    "room": "Kids Room",
    "direction": "NE",
    "category": "remedy",
    "priority": "Medium"
}
])
# -------- BATHROOM (ALL DIRECTIONS) --------
chunks.extend([


{
    "text": "Bathroom in North-West direction is ideal as it supports proper drainage and aligns with air and water flow.",
    "room": "Bathroom",
    "direction": "NW",
    "category": "placement",
    "priority": "Critical"
},
{
    "text": "Bathroom in North direction is acceptable and supports natural drainage and light.",
    "room": "Bathroom",
    "direction": "N",
    "category": "placement",
    "priority": "High"
},
{
    "text": "Bathroom in East direction is acceptable as it allows sunlight and natural drying.",
    "room": "Bathroom",
    "direction": "E",
    "category": "placement",
    "priority": "High"
},
{
    "text": "Bathroom in West direction is acceptable especially for attached bathrooms in bedrooms.",
    "room": "Bathroom",
    "direction": "W",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "Bathroom in South direction can be used with caution and proper remedies.",
    "room": "Bathroom",
    "direction": "S",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "Avoid placing bathroom in North-East as it disturbs spiritual and positive energy.",
    "room": "Bathroom",
    "direction": "NE",
    "category": "restriction",
    "priority": "Critical"
},
{
    "text": "Avoid placing bathroom in South-West as it causes instability and health issues.",
    "room": "Bathroom",
    "direction": "SW",
    "category": "restriction",
    "priority": "Critical"
},
{
    "text": "Avoid placing bathroom in the center of the house as it disrupts overall energy balance.",
    "room": "Bathroom",
    "direction": "Center",
    "category": "restriction",
    "priority": "Critical"
},

# -------- BATHROOM DESIGN RULES --------

{
    "text": "Toilet seat should be aligned along North-South axis with user facing North or South.",
    "room": "Bathroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "Critical"
},
{
    "text": "Shower, taps and wash basin should be placed in North or East direction.",
    "room": "Bathroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "Critical"
},
{
    "text": "Bathroom door should ideally face North or East and remain closed when not in use.",
    "room": "Bathroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},
{
    "text": "Ensure proper ventilation with exhaust fan or window in East or North direction.",
    "room": "Bathroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},
{
    "text": "Use light colors like white, cream, light blue or green to maintain positive energy.",
    "room": "Bathroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "Medium"
},
{
    "text": "Ensure water drainage slopes towards North or East direction.",
    "room": "Bathroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},

# -------- BATHROOM REMEDIES --------

{
    "text": "If bathroom is in North-East, keep it extremely clean, use salt bowls or pyramids and keep door closed.",
    "room": "Bathroom",
    "direction": "NE",
    "category": "remedy",
    "priority": "Critical"
},
{
    "text": "If bathroom is in South-West, apply strong remedies like salt placement, mirrors and proper isolation.",
    "room": "Bathroom",
    "direction": "SW",
    "category": "remedy",
    "priority": "Critical"
},
{
    "text": "If bathroom is in South, use light colors, proper ventilation and energy-balancing elements.",
    "room": "Bathroom",
    "direction": "S",
    "category": "remedy",
    "priority": "High"
},
{
    "text": "Maintain cleanliness and avoid leaks or broken items to prevent negative energy.",
    "room": "Bathroom",
    "direction": "General",
    "category": "remedy",
    "priority": "High"
}
])
# -------- LIVING ROOM (ALL DIRECTIONS) --------
chunks.extend([

{
    "text": "Living room in North-East direction is ideal as it attracts positive energy, peace and spiritual balance.",
    "room": "Living Room",
    "direction": "NE",
    "category": "placement",
    "priority": "Critical"
},
{
    "text": "Living room in North direction is ideal as it promotes wealth, prosperity and positive energy flow.",
    "room": "Living Room",
    "direction": "N",
    "category": "placement",
    "priority": "High"
},
{
    "text": "Living room in East direction is ideal as it brings sunlight, health and energetic atmosphere.",
    "room": "Living Room",
    "direction": "E",
    "category": "placement",
    "priority": "High"
},
{
    "text": "Living room in North-West direction is acceptable and promotes social interaction and movement.",
    "room": "Living Room",
    "direction": "NW",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "Living room in West direction is acceptable and provides stability if properly ventilated.",
    "room": "Living Room",
    "direction": "W",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "Living room in South-East direction is acceptable only in south-facing homes and should be balanced carefully.",
    "room": "Living Room",
    "direction": "SE",
    "category": "placement",
    "priority": "Low"
},
{
    "text": "Avoid placing living room in South-West as it may cause heaviness, laziness and imbalance.",
    "room": "Living Room",
    "direction": "SW",
    "category": "restriction",
    "priority": "High"
},
{
    "text": "Avoid placing living room in South direction as it may create stress, heat and discomfort.",
    "room": "Living Room",
    "direction": "S",
    "category": "restriction",
    "priority": "High"
},

# -------- LIVING ROOM DESIGN RULES --------

{
    "text": "Seating arrangement should be placed so that people face North or East direction.",
    "room": "Living Room",
    "direction": "General",
    "category": "design_rule",
    "priority": "Critical"
},
{
    "text": "Heavy furniture like cabinets and TV units should be placed on South or West walls.",
    "room": "Living Room",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},
{
    "text": "Windows should be placed in North or East direction to allow natural light and airflow.",
    "room": "Living Room",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},
{
    "text": "Use light and soothing colors like white, cream, light blue or green to enhance positivity.",
    "room": "Living Room",
    "direction": "General",
    "category": "design_rule",
    "priority": "Medium"
},
{
    "text": "Electronics like TV should ideally be placed in South-East direction.",
    "room": "Living Room",
    "direction": "SE",
    "category": "design_rule",
    "priority": "Medium"
},
{
    "text": "Keep the living room clean, open and clutter-free to maintain positive energy flow.",
    "room": "Living Room",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},

# -------- LIVING ROOM REMEDIES --------

{
    "text": "If living room is in South-West, use light colors and add mirrors or water elements to balance energy.",
    "room": "Living Room",
    "direction": "SW",
    "category": "remedy",
    "priority": "High"
},
{
    "text": "If living room is in South, use cool colors, proper ventilation and add plants to reduce heat energy.",
    "room": "Living Room",
    "direction": "S",
    "category": "remedy",
    "priority": "High"
},
{
    "text": "If living room is in South-East, balance fire energy using green plants and avoid excessive red colors.",
    "room": "Living Room",
    "direction": "SE",
    "category": "remedy",
    "priority": "Medium"
},
{
    "text": "Use mirrors, plants and lighting to balance energy in non-ideal living room directions.",
    "room": "Living Room",
    "direction": "General",
    "category": "remedy",
    "priority": "Medium"
}
])
# -------- MASTER BEDROOM (ALL DIRECTIONS) --------
chunks.extend([

{
    "text": "Master bedroom should ideally be placed in South-West direction as it provides stability, authority and long-term prosperity.",
    "room": "Master Bedroom",
    "direction": "SW",
    "category": "placement",
    "priority": "Critical"
},
{
    "text": "Master bedroom in South direction is also ideal as it promotes good health, restful sleep and strength.",
    "room": "Master Bedroom",
    "direction": "S",
    "category": "placement",
    "priority": "High"
},
{
    "text": "Master bedroom in West direction is acceptable and can provide stability and financial growth.",
    "room": "Master Bedroom",
    "direction": "W",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "Master bedroom in North direction is acceptable but requires careful bed placement to avoid negative effects.",
    "room": "Master Bedroom",
    "direction": "N",
    "category": "placement",
    "priority": "Medium"
},
{
    "text": "Master bedroom in East direction is less preferred but can be used if other options are unavailable.",
    "room": "Master Bedroom",
    "direction": "E",
    "category": "placement",
    "priority": "Low"
},
{
    "text": "Avoid placing master bedroom in North-East as it may cause instability and health issues.",
    "room": "Master Bedroom",
    "direction": "NE",
    "category": "restriction",
    "priority": "Critical"
},
{
    "text": "Avoid placing master bedroom in North-West as it may cause restlessness and instability.",
    "room": "Master Bedroom",
    "direction": "NW",
    "category": "restriction",
    "priority": "High"
},
{
    "text": "Avoid placing master bedroom in South-East as it may lead to conflicts and stress due to fire element.",
    "room": "Master Bedroom",
    "direction": "SE",
    "category": "restriction",
    "priority": "High"
},

# -------- MASTER BEDROOM DESIGN RULES --------

{
    "text": "Bed should be placed in South-West area of the room with head facing South or East.",
    "room": "Master Bedroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "Critical"
},
{
    "text": "Sleeping with head towards South is ideal for deep sleep and energy balance.",
    "room": "Master Bedroom",
    "direction": "S",
    "category": "design_rule",
    "priority": "Critical"
},
{
    "text": "Sleeping with head towards East promotes positivity and mental clarity.",
    "room": "Master Bedroom",
    "direction": "E",
    "category": "design_rule",
    "priority": "High"
},
{
    "text": "Avoid sleeping with head towards North as it can cause health issues and disturbed sleep.",
    "room": "Master Bedroom",
    "direction": "N",
    "category": "restriction",
    "priority": "Critical"
},
{
    "text": "Heavy furniture like wardrobes and safes should be placed on South or West walls.",
    "room": "Master Bedroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},
{
    "text": "Windows should be placed on North or East walls for proper ventilation and natural light.",
    "room": "Master Bedroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "High"
},
{
    "text": "Mirrors should not face the bed as they disturb sleep and reflect energy.",
    "room": "Master Bedroom",
    "direction": "General",
    "category": "restriction",
    "priority": "High"
},
{
    "text": "Use calm and light colors like beige, cream, light blue or pastel shades for peaceful environment.",
    "room": "Master Bedroom",
    "direction": "General",
    "category": "design_rule",
    "priority": "Medium"
},

# -------- MASTER BEDROOM REMEDIES --------

{
    "text": "If master bedroom is in North-East, keep it light, clutter-free and use mirrors or water elements outside the room.",
    "room": "Master Bedroom",
    "direction": "NE",
    "category": "remedy",
    "priority": "Critical"
},
{
    "text": "If master bedroom is in North-West, use heavy furniture and earthy tones to stabilize energy.",
    "room": "Master Bedroom",
    "direction": "NW",
    "category": "remedy",
    "priority": "High"
},
{
    "text": "If master bedroom is in South-East, use cool colors and avoid fire elements to reduce stress and imbalance.",
    "room": "Master Bedroom",
    "direction": "SE",
    "category": "remedy",
    "priority": "High"
},
{
    "text": "If master bedroom is in North, ensure bed head faces South or East and maintain proper ventilation.",
    "room": "Master Bedroom",
    "direction": "N",
    "category": "remedy",
    "priority": "Medium"
}
])


    # 👉 PASTE ALL ABOVE CHUNKS HERE (Kitchen + Bedroom + etc)
for chunk in chunks:
    if "severity" in chunk:
        chunk["priority"] = chunk.pop("severity")
    #DEBUG
print("TOTAL CHUNKS:", len(chunks))
from qdrant_client.models import PointStruct

points = []

for i, chunk in enumerate(chunks):
    embedding = model.encode(chunk["text"]).tolist()

    points.append(
        PointStruct(
            id=i,
            vector=embedding,
            payload=chunk
        )
    )

client.upsert(
    collection_name=collection_name,
    points=points
)

print("✅ All Vastu direction + room data uploaded successfully!")
client.close()