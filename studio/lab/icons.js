const paths={
sliders:'M3 6h6m4 0h8M3 17h10m4 0h4M9 3h4v6H9zM13 14h4v6h-4z',
play:'M6 4l13 8-13 8z',
stack:'M2 7l10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5',
save:'M6 3h12v18l-6-4-6 4z',
export:'M12 15V3M7 8l5-5 5 5M4 14v6h16v-6',
undo:'M8 4L3 9l5 5M4 9h10a6 6 0 0 1 0 12',redo:'M16 4l5 5-5 5M20 9H10a6 6 0 0 0 0 12',
search:'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0zm-2 5 6 6',
edit:'M4 16L16 4l4 4L8 20l-5 1zM13 7l4 4',
move:'M12 2v20M2 12h20M9 5l3-3 3 3M9 19l3 3 3-3M5 9l-3 3 3 3M19 9l3 3-3 3',
target:'M20 12a8 8 0 1 1-16 0 8 8 0 0 1 16 0M12 1v6m0 10v6M1 12h6m10 0h6',
fit:'M3 8V3h5m8 0h5v5m0 8v5h-5m-8 0H3v-5M7 9h10v6H7z',
expand:'M4 10V4h6m4 0h6v6m0 4v6h-6m-4 0H4v-6',
plus:'M5 12h14M12 5v14',minus:'M5 12h14',close:'M6 6l12 12M6 18L18 6',
eye:'M2 12Q12-3 22 12Q12 27 2 12z M15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0',
right:'M9 5l7 7-7 7',left:'M15 5l-7 7 7 7',check:'M4 13l5 5L21 6',
swap:'M3 7h17l-4-4M21 17H4l4 4',
grid:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
disc:'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0M12 5a7 7 0 0 0-7 7m7 7a7 7 0 0 0 7-7',
trash:'M3 6h18M9 6V3h6v3M6 6l1 15h10l1-15M10 10v7m4-7v7',
download:'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',
copy:'M8 8h12v13H8zM4 16V3h12',
build:'M3 4h18v16H3zM9 4v16m6-16v16'
}
export const icon=k=>'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+paths[k]+'"/></svg>'
export const $=k=>document.getElementById(k)
export const esc=s=>String(s??'').replace(/[&<>"']/g,v=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[v]))
export const on=(id,fn)=>$(id).onclick=fn
export const press=(id,v)=>$(id).setAttribute('aria-pressed',String(v))
export const money=n=>n.toLocaleString('en-US',{style:'currency',currency:'USD',maximumFractionDigits:0})
