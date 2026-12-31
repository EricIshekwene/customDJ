"""Control list read from the manual's page-2 vector overview (work/p2.json, made by ../tools/pdf_vectors.py dump).
Each entry: id, kind (circle|rect), centre in pt, size in pt (w,h or dia). Left deck values; the right deck is found by
the same paths shifted (dx_right). Mixer values as drawn. Used by measure_top.py to seed the render search."""
DX_RIGHT = 291.0  # 386.1 - 95.0 (autoloop), 388.58 - 97.49 (CUE): the right deck is the left deck moved right (not mirrored)
DECK = [  # id, kind, cx, cy, w, h
 ('vinyl', 'rect', 96.84, 153.56, 13.584, 5.731), ('slip', 'rect', 114.28, 153.56, 13.584, 5.731), ('quant', 'rect', 131.72, 153.56, 13.582, 5.731),
 ('jog', 'circle', 152.53, 225.47, 116.612, 115.97),
 ('autoloop', 'circle', 95.0, 286.37, 8.113, 8.07),
 ('loop_in', 'rect', 91.68, 302.52, 7.521, 4.94), ('loop_out', 'rect', 102.82, 302.52, 7.521, 4.94),
 ('sync', 'rect', 205.76, 295.17, 17.17, 5.731),
 ('shift', 'rect', 97.49, 319.71, 17.17, 5.729), ('mode_hotcue', 'rect', 121.94, 319.71, 17.174, 5.729), ('mode_loop', 'rect', 142.52, 319.71, 17.173, 5.729),
 ('mode_slicer', 'rect', 163.11, 319.71, 17.172, 5.729), ('mode_sampler', 'rect', 183.7, 319.71, 17.173, 5.729),
 ('cue', 'rect', 97.49, 337.23, 17.17, 14.995), ('play', 'rect', 97.49, 357.34, 17.17, 14.995),
 ('pad1', 'rect', 121.94, 336.57, 17.174, 17.076), ('pad2', 'rect', 142.52, 336.57, 17.173, 17.076), ('pad3', 'rect', 163.11, 336.57, 17.172, 17.076), ('pad4', 'rect', 183.7, 336.57, 17.173, 17.076),
 ('pad5', 'rect', 121.94, 357.92, 17.174, 17.074), ('pad6', 'rect', 142.52, 357.92, 17.173, 17.074), ('pad7', 'rect', 163.11, 357.92, 17.172, 17.074), ('pad8', 'rect', 183.7, 357.92, 17.173, 17.074),
 ('pitch', 'rect', 205.87, 340.52, 14.791, 15.198),   # cap; slot x 205.88, y 316.96..365.11 (48.145 pt)
]
MIXER = [
 ('load_1', 'rect', 279.41, 151.58, 16.26, 6.302), ('load_2', 'rect', 316.65, 151.58, 16.259, 6.302),
 ('browse', 'circle', 298.03, 164.41, 13.179, 13.106),   # ring outer 22.774
 ('gain_1', 'circle', 263.97, 165.44, 15.999, 15.913), ('gain_2', 'circle', 332.08, 165.44, 15.996, 15.912),
 ('assistant', 'rect', 298.03, 191.78, 16.259, 6.302),
 ('eq_high_1', 'circle', 263.97, 191.78, 15.999, 15.911), ('eq_high_2', 'circle', 332.08, 191.78, 15.996, 15.913),
 ('eq_mid_1', 'circle', 263.97, 218.11, 15.999, 15.911), ('eq_mid_2', 'circle', 332.08, 218.11, 15.996, 15.912),
 ('eq_low_1', 'circle', 263.97, 244.45, 15.999, 15.915), ('eq_low_2', 'circle', 332.08, 244.45, 15.996, 15.915),
 ('vu', 'rect', 298.04, 226.66, 29.247, 52.845),
 ('fx1', 'rect', 292.31, 269.48, 7.521, 7.215), ('fx2', 'rect', 303.75, 269.48, 7.52, 7.215), ('fx3', 'rect', 292.31, 280.92, 7.521, 7.219), ('fx4', 'rect', 303.75, 280.92, 7.52, 7.219),
 ('filter_1', 'circle', 263.97, 275.71, 15.587, 15.501), ('filter_2', 'circle', 332.08, 275.71, 15.587, 15.501),
 ('cue_1', 'rect', 263.97, 298.04, 16.261, 6.302), ('beatmatch_guide', 'rect', 298.03, 298.04, 16.259, 6.302), ('cue_2', 'rect', 332.09, 298.04, 16.263, 6.3),
 ('fader_1', 'rect', 264.04, 328.0, 17.985, 9.681), ('fader_2', 'rect', 332.62, 328.0, 17.985, 9.681),  # caps; slots 2.353 x 36.276 pt centred
 ('crossfader', 'rect', 297.83, 362.61, 9.735, 17.886),  # cap; slot 36.477 x 2.34
 ('mic_vol', 'circle', 236.96, 178.0, 16.002, 15.912), ('mic_high', 'circle', 236.96, 204.34, 16.002, 15.911), ('mic_low', 'circle', 236.96, 230.67, 16.002, 15.913),
 ('aux_vol', 'circle', 236.96, 262.54, 16.002, 15.912), ('aux_filter', 'circle', 236.96, 288.87, 16.002, 15.909),
 ('master_vol', 'circle', 359.1, 178.0, 15.998, 15.913), ('master_vu', 'rect', 359.09, 215.29, 10.628, 30.103), ('master_cue', 'rect', 359.1, 238.63, 16.26, 6.303),
 ('cue_mix', 'circle', 359.1, 262.54, 15.998, 15.909), ('phones_vol', 'circle', 359.1, 288.88, 15.998, 15.913),
]
BODY_PT = (76.897, 140.59, 519.18, 376.538)  # outline bbox incl. 1.341 pt stroke
LINES_PT = {'deck_l_mixer_x': 224.57, 'mixer_deck_r_x': 371.48, 'centre_l_x': 251.54, 'centre_r_x': 344.51,
            'deck_beat_section_y0': 274.14, 'deck_pad_section_y0': 310.76, 'mixer_fx_y0': 263.18, 'mixer_fx_y1': 287.51, 'left_col_split_y': 246.44}
