"""Shared constants: firmware-PDF vector drawing (page 1) to unit millimetres.

Body outline on the drawing: outer left edge x = 333.57 pt, right corner 683.74 pt (centre line 508.655 pt),
rear edge y = 569.91 pt, front edge y = 769.42 pt. Scaled so the outer width equals the published 657 mm.
"""
X0_PT, Y0_PT = 333.57, 569.91
W_PT = 2 * (508.655 - 333.57)          # 350.17 pt
S = 657.0 / W_PT                       # mm per pt
W_MM = 657.0
D_MM = (769.42 - 569.91) * S           # 374.33 mm

def to_mm(x_pt, y_pt):
    return ((x_pt - X0_PT) * S, (y_pt - Y0_PT) * S)
