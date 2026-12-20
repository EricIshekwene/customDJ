import { intents, review } from './review.js'

const styles = `
dialog.dj-advice{width:min(94%,690px);color:#15181e;max-height:90dvh;padding:22px}
.dj-advice .da-head,.dj-advice .da-wrap,.dj-advice .da-actions,.dj-advice .da-sum{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.dj-advice h2{font-size:22px;letter-spacing:-.55px;flex:1}
.dj-advice button{font-size:13px;border:1px solid var(--border)}
.dj-advice button.da-primary{background:var(--blue);color:white;border-color:transparent}
.dj-advice .da-head{margin-bottom:14px}
.dj-advice .da-wrap{gap:14px;justify-content:space-between;padding-bottom:15px}
.dj-advice .da-wrap label{display:flex;align-items:center;gap:7px;font-size:13px;margin:0}
.dj-advice select{max-width:100%;font:inherit;color:inherit;padding:8px;border-radius:8px;border:1px solid #d8dce4;background:white}
.dj-advice input[type=checkbox]{width:15px;height:15px;accent-color:var(--blue)}
.dj-advice .da-sum{background:#f2f5fa;border-radius:10px;padding:12px 14px;gap:8px 18px;font-size:13px}
.dj-advice .da-sum span:before{content:'✓';font-weight:700;color:#147558;margin-right:6px}
.dj-advice .da-sum .da-gap:before{content:'○';color:#b65816}
.dj-advice .da-list article{padding:16px 0;border-bottom:1px solid var(--border)}
.dj-advice .da-list article h3{font-size:15px;margin:0;letter-spacing:-.12px;color:inherit}
.dj-advice .da-list article p{margin:6px 0;color:#535f74;line-height:1.52;font-size:13px}
.dj-advice .da-list article small{color:#616c80;display:block;margin:7px 0;line-height:1.45;font-size:12px}
.dj-advice .da-note{color:var(--sub);font-size:12px;margin:13px 0 0;line-height:1.5}
.dj-advice .da-actions{margin-top:9px;gap:8px}
.dj-advice .da-kicker{font-size:11px;letter-spacing:.65px;font-weight:650;text-transform:uppercase;margin-bottom:4px;color:#42619b}
.dj-advice .da-warning{color:#a04c00}
.dj-advice .da-error{color:#b13236}
.dj-advice [role=status]{font-weight:550;color:#25604c;line-height:1.4;font-size:13px;margin-top:10px}
.dj-advice [role=status]:empty{display:none}
.dj-advice .da-ok{display:block;color:#16684d;font-weight:600;padding:20px 0 12px}
@media(max-width:500px){dialog.dj-advice{padding:16px}.dj-advice .da-head{gap:7px}.dj-advice h2{font-size:19px}.dj-advice button{padding:8px}}
`
const template = `
<div class="da-head"><h2 id="advice-title">Design review</h2><button data-undo hidden>Undo fix</button><button data-done>Done</button></div>
<div class="da-wrap"><label>Instrument<select aria-label="Instrument purpose"></select></label><label><input type="checkbox">Plan onboard audio</label></div>
<div class="da-sum" aria-label="Checklist"></div>
<div role="status"></div>
<div class="da-list"></div>
<div class="da-note">These checks use playback assignments, measured parts and available panel space. They cannot verify the wiring, circuits or internal fit. Suggestions never block export.</div>`
const severity = { error: 'Spacing issue', warning: 'Worth a look', info: 'Optional' }
const node = (tag, copy, cls) => {
  const el = document.createElement(tag)
  el.textContent = copy
  if (cls) el.className = cls
  return el
}

export function createAdviceEditor({
  db,
  getRecipe,
  apply,
  select,
  notify = () => {},
  available = () => true,
}) {
  const dialog = document.createElement('dialog')
  dialog.className = 'dj-advice'
  dialog.setAttribute('aria-labelledby', 'advice-title')
  dialog.innerHTML = '<style>' + styles + '</style>' + template
  document.body.append(dialog)
  const el = (s) => dialog.querySelector(s)
  const choice = el('select'),
    onboard = el('input'),
    status = el('[role=status]'),
    list = el('.da-list'),
    summary = el('.da-sum')
  const undo = el('[data-undo]')
  const done = el('[data-done]')
  choice.append(
    new Option('Auto', 'auto'),
    ...Object.entries(intents).map(([k, name]) => new Option(name, k)),
  )
  let prior = null,
    busy = false,
    stale = '',
    lastBase = '',
    destroyed = false
  function close() {
    if (dialog.open && !busy) dialog.close()
  }
  function setBusy(value) {
    busy = value
    dialog.setAttribute('aria-busy', String(value))
    for (const b of dialog.querySelectorAll('button,select,input')) b.disabled = value
  }
  const key = () => JSON.stringify(getRecipe())
  async function change(next, revert = false) {
    if (busy || destroyed) return
    if (stale !== key()) {
      refresh()
      status.textContent = 'Your design changed. Review the updated suggestions.'
      return
    }
    const before = structuredClone(getRecipe())
    setBusy(true)
    try {
      if ((await apply(structuredClone(next))) === false)
        throw Error('Could not apply the proposed change.')
      prior = revert ? null : { before, after: key() }
      status.textContent = revert
        ? 'Previous design restored.'
        : 'Design updated. Check the revised panel or undo this fix.'
      refresh()
      dialog.scrollTop = 0
    } catch (e) {
      status.textContent = e.message
    } finally {
      setBusy(false)
    }
  }
  function renderCard(issue) {
    const { fix } = issue
    const article = document.createElement('article')
    article.append(
      node('div', severity[issue.severity], 'da-kicker da-' + issue.severity),
      node('h3', issue.title),
      node('p', issue.detail),
    )
    const actions = node('div', '', 'da-actions')
    if (fix) {
      if (fix.donor) {
        const d = db.devices.get(fix.donor),
          pos = fix.position
        const location =
          pos.z !== undefined
            ? ' · ' + Math.round(-pos.z) + ' mm below the top'
            : ' · ' + Math.round(pos.x) + ' × ' + Math.round(pos.y) + ' mm from rear left'
        article.append(node('small', 'From ' + (d?.name || fix.donor) + location))
      } else if (fix.position)
        article.append(node('small', 'Uses the nearest free spot on the same panel.'))
      const applyOne = node('button', fix.label, 'da-primary')
      applyOne.onclick = () => change(fix.next)
      actions.append(applyOne)
    }
    if (issue.ids.length && select) {
      const inspect = node('button', 'Show control')
      inspect.onclick = () => {
        close()
        select(issue.ids[0])
      }
      actions.append(inspect)
    }
    if (actions.childElementCount) article.append(actions)
    return article
  }
  function refresh() {
    if (!dialog.open || destroyed) return
    const c = getRecipe()
    if (!c) return
    if (lastBase !== c.base) {
      choice.value = 'auto'
      onboard.checked = false
      lastBase = c.base
    }
    if (prior?.after !== key()) prior = null
    undo.hidden = !prior
    const verdict = review(db, c, { intent: choice.value, onboard: onboard.checked, available })
    stale = key()
    choice.options[0].textContent = 'Auto · ' + intents[verdict.detected]
    onboard.parentElement.hidden = verdict.intent === 'standalone'
    summary.replaceChildren(
      ...verdict.checklist.map((row) => node('span', row.label, row.ok ? '' : 'da-gap')),
    )
    list.replaceChildren(...verdict.issues.map(renderCard))
    if (!verdict.issues.length) list.append(node('div', 'No gaps found for this instrument.', 'da-ok'))
  }
  function open() {
    if (destroyed) return
    status.textContent = ''
    if (!dialog.open) dialog.showModal()
    try {
      refresh()
      dialog.scrollTop = 0
    } catch {
      close()
      notify('Could not review this design.')
    }
  }
  choice.onchange = onboard.onchange = () => {
    status.textContent = ''
    refresh()
  }
  undo.onclick = () => {
    if (prior) change(prior.before, true)
  }
  done.onclick = close
  dialog.addEventListener('keydown', (e) => e.stopPropagation())
  dialog.addEventListener('cancel', (e) => {
    if (busy) e.preventDefault()
  })
  dialog.addEventListener('click', (e) => {
    if (e.target !== dialog) return
    const r = dialog.getBoundingClientRect()
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) close()
  })
  return {
    open,
    close,
    refresh,
    destroy() {
      destroyed = true
      dialog.remove()
    },
  }
}
