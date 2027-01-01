# Use identical fixed thresholds across reporting periods.
bands = [
    (0, HexColor("C9E6E5"), "Below 40"),
    (40, HexColor("83C6C9"), "40 to 79"),
    (80, HexColor("3B9EA6"), "80 to 119"),
    (120, HexColor("086573"), "120 and above"),
]
region_map = MapOfTheContiguousUnitedStatesOfAmerica(fill_color=HexColor("E7EAEC"), stroke_color=WHITE, line_width=0.5)
for state, (_, current) in sales.items():
    current_band = max((band for band in bands if current >= band[0]), key=lambda band: band[0])
    region_map.set_fill_color(current_band[1], state)
region_map = region_map.scale_to_fit((495, 267))
