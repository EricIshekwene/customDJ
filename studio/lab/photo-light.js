// Keep the overhead softbox clear of the normal of flat screens. Changing
// the rig identifier invalidates older shots without changing any materials.
const angled=new Set(`ddj-flx10 xdj-az rane-performer rane-four reloop-ready
studio-mix motor-four split-decks ivory four-decks rig-io vinyl-pair
cdj-3000 cdj-3000x xdj-700 mixstream-pro-plus mixtrack-platinum-fx ns4fx omnis-duo djm-s11 djm-s7 djm-a9 djm-a7 djm-450 djm-250mk2 djm-v10 djm-v10-lf djm-750mk2 afterhours djm-900nxs2
sc-live-2 sc-live-4 sc6000-prime sc6000m-prime sc5000-prime traktor-s4-mk3 prime-2 prime-4-plus denon-dj-prime-4 prime-go-plus
rane-one-mkii rane-one rane-seventy-two-mkii rane-seventy rane-system-one rane-twelve-mkii
alphatheta-euphonia opus-quad xdj-xz xdj-rx3 x1850-prime`.split(/\s+/))
export const softboxAngle=id=>angled.has(id)?.55:0
export const rigFor=id=>softboxAngle(id)?'WebGL 3':'WebGL 1'
