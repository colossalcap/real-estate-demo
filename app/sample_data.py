"""Static content shown on the demo pages in place of live data."""

LISTINGS = [
    {
        "photo_id": "106399",
        "kind": "Landed Property",
        "address": "453 Phan Van Tri St., Ward 7, Dist. 5",
        "agent": "Kelly Rowan",
    },
    {
        "photo_id": "323780",
        "kind": "Villa",
        "address": "A44 Dong Da",
        "agent": "Josiah Barclay",
    },
    {
        "photo_id": "1029599",
        "kind": "Landed Property",
        "address": "T10-10A Lu Gia St., Ward 15, Dist. 11",
        "agent": "Evelyn Martinez",
    },
]

AGENTS = [
    {"name": "Felicity", "photo": "portrait-2.png"},
    {"name": "Hanna", "photo": "portrait-3.png"},
    {"name": "Paisley", "photo": "portrait-4.png"},
    {"name": "Ruby", "photo": "portrait-5.png"},
]

_CITIES = [
    "Bac Lieu", "Ben Thuy", "Ben Tre", "Buon Me Thuot", "Cam Ranh", "Can Tho",
    "Cao Lanh", "Cho Lon", "Con Son", "Da Lat", "Da Nang", "Ha Long", "Hai Duong",
    "Haiphong", "Hanoi", "Ho Chi Minh City", "Hoa Binh", "Hue", "Kon Tum", "Lao Cai",
]
_PRICES = [f"${price:,}" for price in range(50_000, 1_000_001, 50_000)]

# Label and options of each dropdown in the Explore search bar.
SEARCH_FILTERS = [
    ("Buy", ["Buy", "Buy Land", "Rent", "Commercial", "Sold"]),
    ("Where would you like to live?", _CITIES),
    (
        "All property types",
        ["Apartments", "Villas", "Officetels", "Condotels", "Landed Property"],
    ),
    ("Min Price", _PRICES),
    ("Max Price", _PRICES[1:]),
    ("Rooms", ["1 Room"] + [f"{count}+ Rooms" for count in range(2, 11)]),
    ("Baths", ["1 Bath"] + [f"{count}+ Baths" for count in range(2, 11)]),
]

SORT_OPTIONS = [
    "Listed Date (Oldest to Newest)",
    "Price (Low to High)",
    "Price (High to Low)",
    "City (A-Z)",
    "City (Z-A)",
]
