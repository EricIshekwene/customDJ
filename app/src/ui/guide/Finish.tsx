/**
 * Build step, Finish chapter: everything that is colour, material and light (what the Look step offered, minus the
 * body shape, which is the Body chapter now). The camera drifts slowly round the thing being styled.
 */
import { useEffect, useMemo, useState } from 'react';
import type { CSSProperties } from 'react';
import { useBuilder } from '../../core/store';
import type { Chassis, ChassisFinish, ChassisMaterial, SkinPattern } from '../../core/types';
import { Swatches, Switch } from '../controls/Inputs';
import { Field, Section } from '../controls/Section';
import { Slider } from '../controls/Slider';
import { IconMoon, IconSun } from '../icons';
import { useUi } from '../uiState';
import { focusStage, viewStage } from './focus';
import { Segmented, Tiles } from '../controls/Tiles';
import type { TileOption } from '../controls/Tiles';
import { deltaText, estimateOf } from '../Toast';
import { artPlacement, useArtwork } from '../../core/artwork';
import { ArtThumb, ArtworkPicker, openArtFile } from '../controls/ArtworkPicker';
import { artPriceLine } from '../buildCode';

const MATERIALS: Array<{ value: ChassisMaterial; label: string; hint: string }> = [
  { value: 'abs', label: 'ABS', hint: 'Light, tough moulded plastic' },
  { value: 'polycarbonate', label: 'Polycarbonate', hint: 'Stronger plastic, takes gloss well' },
  { value: 'aluminum', label: 'Aluminium', hint: 'Cool, rigid, club-grade feel' },
  { value: 'steel', label: 'Steel', hint: 'Heavy and road-proof' },
];

const FINISHES: Array<{ value: ChassisFinish; label: string }> = [
  { value: 'matte', label: 'Matte' },
  { value: 'satin', label: 'Satin' },
  { value: 'gloss', label: 'Gloss' },
  { value: 'brushed', label: 'Brushed' },
  { value: 'anodized', label: 'Anodized' },
];

/** Apple colour cards: a swatch dot above a 12px label. The dot is drawn in the colour picked for that surface. */
function materialCards(color: string): TileOption<ChassisMaterial>[] {
  const vars = { '--dot': color || '#8e8e93' } as CSSProperties;
  return MATERIALS.map((m) => ({
    value: m.value, label: m.label,
    preview: <span className="finish-dot" data-material={m.value} style={vars} title={m.hint} />,
  }));
}

function finishCards(color: string): TileOption<ChassisFinish>[] {
  const vars = { '--dot': color || '#8e8e93' } as CSSProperties;
  return FINISHES.map((f) => ({
    value: f.value, label: f.label,
    preview: <span className="finish-dot" data-finish={f.value} style={vars} />,
  }));
}

const CHEEK_DOTS: Record<Chassis['sideCheeks'], string> = { none: 'none', wood: 'wood', aluminum: 'aluminum', color: 'color' };

const PATTERNS: Array<{ value: SkinPattern; label: string }> = [
  { value: 'none', label: 'None' }, { value: 'two-tone', label: 'Two-tone' }, { value: 'stripe', label: 'Stripe' },
  { value: 'carbon', label: 'Carbon' }, { value: 'camo', label: 'Camo' }, { value: 'gradient', label: 'Gradient' },
  { value: 'speckle', label: 'Speckle' }, { value: 'grid', label: 'Grid' }, { value: 'wood', label: 'Wood' },
  // round 11 (D9): the person's own picture over the whole top panel
  { value: 'artwork', label: 'Your own picture' },
];

const FITS: Array<{ value: 'cover' | 'contain'; label: string }> = [
  { value: 'cover', label: 'Fill the panel' },
  { value: 'contain', label: 'Show it whole' },
];

/** the "Your own picture" tile: the picture itself once there is one, a picture glyph before */
function ArtTilePreview({ id }: { id?: string }) {
  const art = useArtwork(id);
  return (
    <span className="skin-preview art-tile-preview" data-pattern="artwork">
      {art ? <ArtThumb art={art} className="art-tile-thumb" /> : (
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
          <rect x="3" y="4" width="18" height="16" rx="3" /><circle cx="9" cy="10" r="1.8" /><path d="M4 18l5-5 4 4 3-3 4 4" />
        </svg>
      )}
    </span>
  );
}

const CHEEKS: TileOption<Chassis['sideCheeks']>[] = [
  { value: 'none', label: 'None' }, { value: 'wood', label: 'Wood' }, { value: 'aluminum', label: 'Aluminium' }, { value: 'color', label: 'Colour' },
];

export function FinishChapter() {
  const chassis = useBuilder((s) => s.build.chassis);
  const look = useBuilder((s) => s.build.look);
  const dark = useUi((s) => s.dark);
  const a = useBuilder.getState();
  const skin = chassis.skin;
  const build = useBuilder((s) => s.build);
  // what a printed skin adds to the estimate, from the real engine
  const skinPrice = useMemo(() => {
    try {
      const withSkin = (pattern: SkinPattern) => estimateOf({ ...build, chassis: { ...build.chassis, skin: { ...build.chassis.skin, pattern } } });
      return deltaText(withSkin('stripe') - withSkin('none'));
    } catch { return ''; }
  }, [build]);
  const skinVars = { '--a': skin.colorA, '--b': skin.colorB } as CSSProperties;
  // "Your own picture": a tap with no picture yet opens the file chooser from that tap (R6-15) and shows the picker;
  // the skin changes once a picture is in. Closing the chooser without a file puts the tile back (R6-14)
  const [wantArt, setWantArt] = useState(false);
  const [incoming, setIncoming] = useState<File | null>(null);
  const artOn = skin.pattern === 'artwork' || wantArt;
  const patternTiles: TileOption<SkinPattern>[] = PATTERNS.map((p) => ({
    ...p, preview: p.value === 'artwork' ? <ArtTilePreview id={skin.art} /> : <span className="skin-preview" data-pattern={p.value} style={skinVars} />,
  }));
  const pickPattern = (v: SkinPattern): void => {
    if (v !== 'artwork') { setWantArt(false); a.setSkin({ pattern: v }); return; }
    if (skin.art) { setWantArt(false); a.setSkin({ pattern: 'artwork' }); return; }
    setWantArt(true);
    void openArtFile().then((f) => { if (f) setIncoming(f); else setWantArt(false); });
  };
  const place = artPlacement(skin);
  // placement fields are fields of the skin; the store merges them like any skin field
  const setPlace = (patch: Partial<Chassis['skin']>, transient?: boolean): void => a.setSkin(patch, transient);
  // what the picture skin adds, and the name of its line on the price sheet (CORE11's cost line, read defensively)
  const artPrice = useMemo(() => {
    try {
      const withArt = { ...build, chassis: { ...build.chassis, skin: { ...build.chassis.skin, pattern: 'artwork' as SkinPattern, art: build.chassis.skin.art ?? 'art-probe00' } } };
      const none = { ...build, chassis: { ...build.chassis, skin: { ...build.chassis.skin, pattern: 'none' as SkinPattern } } };
      return { delta: deltaText(estimateOf(withArt) - estimateOf(none)), line: artPriceLine(withArt, 'skin') };
    } catch { return { delta: '', line: '' }; }
  }, [build]);

  const bodyMaterials = materialCards(chassis.color);
  const bodyFinishes = finishCards(chassis.color);
  const faceMaterials = materialCards(chassis.faceColor);
  const faceFinishes = finishCards(chassis.faceColor);
  const cheekCards: TileOption<Chassis['sideCheeks']>[] = CHEEKS.map((c) => ({
    ...c, preview: <span className="finish-dot" data-cheek={CHEEK_DOTS[c.value]} style={{ '--dot': chassis.cheekColor || '#8e8e93' } as CSSProperties} />,
  }));
  const hintOf = (m: ChassisMaterial) => MATERIALS.find((x) => x.value === m)?.hint;

  // the camera goes to the thing being styled, and drifts slowly round it while options are tried
  const lookAt = (e: React.SyntheticEvent): void => {
    const title = (e.target as HTMLElement).closest?.('.section')?.querySelector('.section-title')?.textContent ?? '';
    const { width: W, depth: D } = useBuilder.getState().build.chassis;
    const whole = { x: 0, y: 0, w: W, h: D };
    if (title === 'Body') focusStage({ rect: whole, face: 'front', orbit: true, pad: 30 }, { again: false });
    else if (title === 'Faceplate' || title === 'Skin') focusStage({ rect: whole, face: 'top', orbit: true, pad: 10 }, { again: false });
    else if (title === 'Side cheeks') focusStage({ rect: { x: 0, y: 0, w: Math.min(60, W / 4), h: D }, face: 'top', orbit: true, pad: 50 }, { again: false });
    else if (title === 'Controls') focusStage({ rect: { x: W * 0.2, y: D * 0.2, w: W * 0.6, h: D * 0.6 }, face: 'top', orbit: true, pad: 20 }, { again: false });
    else if (title === 'Lighting') focusStage({ rect: whole, face: 'top', orbit: true, pad: 40 }, { again: false });
  };
  // opening the chapter starts the slow turn
  useEffect(() => { viewStage('drift'); }, []);

  return (
    <div className="finish-chapter" onPointerDownCapture={lookAt} onFocusCapture={lookAt}>
      <Section title="Body">
        <span className="param-anchor" data-param="material" />
        <Field label="Material" help={hintOf(chassis.material)}>
          <div className="finish-cards" data-materials><Tiles label="Body material" options={bodyMaterials} value={chassis.material} onChange={(v) => a.setChassis({ material: v })} columns={bodyMaterials.length === 4 ? 4 : 3} /></div>
        </Field>
        <span className="param-anchor" data-param="finish" />
        <Field label="Finish">
          <div className="finish-cards"><Tiles label="Body finish" options={bodyFinishes} value={chassis.finish} onChange={(v) => a.setChassis({ finish: v })} columns={3} /></div>
        </Field>
        <span className="param-anchor" data-param="color" />
        <Field label="Colour"><Swatches label="Body colour" value={chassis.color} onChange={(v, t) => a.setChassis({ color: v }, t)} /></Field>
      </Section>

      <Section title="Faceplate" hint="The top panel your controls sit in.">
        <span className="param-anchor" data-param="faceMaterial" />
        <Field label="Material" help={hintOf(chassis.faceMaterial)}>
          <div className="finish-cards" data-materials><Tiles label="Faceplate material" options={faceMaterials} value={chassis.faceMaterial} onChange={(v) => a.setChassis({ faceMaterial: v })} columns={faceMaterials.length === 4 ? 4 : faceMaterials.length === 2 ? 2 : 3} /></div>
        </Field>
        <span className="param-anchor" data-param="faceFinish" />
        <Field label="Finish">
          <div className="finish-cards"><Tiles label="Faceplate finish" options={faceFinishes} value={chassis.faceFinish} onChange={(v) => a.setChassis({ faceFinish: v })} columns={3} /></div>
        </Field>
        <span className="param-anchor" data-param="faceColor" />
        <Field label="Colour" help={skin.pattern !== 'none' ? 'Covered by the skin pattern. To see this colour, change Colour A under Skin or set the pattern to None.' : undefined}>
          <div className={skin.pattern !== 'none' ? 'covered-control' : undefined}>
            <Swatches label="Faceplate colour" value={chassis.faceColor} onChange={(v, t) => a.setChassis({ faceColor: v }, t)} />
          </div>
        </Field>
      </Section>

      <Section title="Skin" hint="A printed pattern, or your own picture, over the faceplate.">
        <span className="param-anchor" data-param="pattern" />
        <div className="finish-cards skin-cards"><Tiles label="Skin pattern" options={patternTiles} value={wantArt ? 'artwork' : skin.pattern} onChange={pickPattern} columns={3} /></div>
        {skinPrice && !artOn && <p className="option-price num">Any pattern adds about {skinPrice} to the estimate. “None” adds nothing.</p>}
        {artOn && (
          <div className="art-skin" data-param="art">
            <ArtworkPicker
              value={skin.pattern === 'artwork' ? skin.art : undefined}
              label="top panel"
              incoming={incoming}
              onPick={(art) => { setWantArt(false); setIncoming(null); a.setSkin({ pattern: 'artwork', art: art.id }); }}
              onRemove={() => { setWantArt(false); a.setSkin({ pattern: 'none' }); }}
              note="Printed in full colour over the whole top panel. Your picture stays on this device: a build code does not carry it."
            />
            {skin.pattern === 'artwork' && (
              <>
                <Field label="Fit">
                  <Segmented id="art-fit" label="How the picture fits" options={FITS} value={place.fit} onChange={(v) => setPlace({ fit: v })} />
                </Field>
                <Slider label="Size" value={Math.round(place.scale * 100)} min={25} max={400} step={5} unit="%" onChange={(v, t) => setPlace({ scale: v / 100 }, t)} />
                <Slider label="Left to right" value={Math.round(place.posX * 100)} min={0} max={100} step={1} unit="%" onChange={(v, t) => setPlace({ posX: v / 100 }, t)} />
                <Slider label="Back to front" value={Math.round(place.posY * 100)} min={0} max={100} step={1} unit="%" onChange={(v, t) => setPlace({ posY: v / 100 }, t)} />
                <Field label="Behind the picture" help="Fills the panel round the picture and shows through its see-through parts.">
                  <Swatches label="Colour behind the picture" value={skin.colorA} onChange={(v, t) => a.setSkin({ colorA: v }, t)} />
                </Field>
              </>
            )}
            {artPrice.delta && <p className="option-price num">Your own picture adds about {artPrice.delta} to the estimate{artPrice.line ? `, as “${artPrice.line}” on the price sheet` : ''}.</p>}
          </div>
        )}
        {skin.pattern !== 'none' && !artOn && (
          <>
            <span className="param-anchor" data-param="colorA" />
        <Field label="Colour A"><Swatches label="Skin colour A" value={skin.colorA} onChange={(v, t) => a.setSkin({ colorA: v }, t)} /></Field>
            <span className="param-anchor" data-param="colorB" />
        <Field label="Colour B"><Swatches label="Skin colour B" value={skin.colorB} onChange={(v, t) => a.setSkin({ colorB: v }, t)} /></Field>
            <Slider label="Pattern scale" value={skin.scale} min={0.25} max={4} step={0.05} unit="×" onChange={(v, t) => a.setSkin({ scale: v }, t)} />
          </>
        )}
      </Section>

      <span className="param-anchor" data-param="sideCheeks" />
      <Section title="Side cheeks">
        <div className="finish-cards"><Tiles label="Side cheeks" options={cheekCards} value={chassis.sideCheeks} onChange={(v) => a.setChassis({ sideCheeks: v })} columns={4} /></div>
        {chassis.sideCheeks === 'color' && (
            <Field label="Cheek colour"><Swatches label="Cheek colour" value={chassis.cheekColor} onChange={(v, t) => a.setChassis({ cheekColor: v }, t)} /></Field>
        )}
      </Section>

      <Section title="Controls">
        <span className="param-anchor" data-param="capColor" />
        <Field label="Knob and fader caps"><Swatches label="Cap colour" value={look.capColor} onChange={(v, t) => a.setLook({ capColor: v }, t)} /></Field>
        <span className="param-anchor" data-param="buttonColor" />
        <Field label="Buttons"><Swatches label="Button colour" value={look.buttonColor} onChange={(v, t) => a.setLook({ buttonColor: v }, t)} /></Field>
        <span className="param-anchor" data-param="padColor" />
        <Field label="Pads"><Swatches label="Pad colour" value={look.padColor} onChange={(v, t) => a.setLook({ padColor: v }, t)} /></Field>
        <span className="param-anchor" data-param="legends" />
        <Field label="Printed legends" help="Labels such as CUE and SYNC beside each control." inline>
          <Switch label="Printed legends" checked={look.legends} onChange={(v) => a.setLook({ legends: v })} />
        </Field>
        {look.legends && (
            <Field label="Legend colour"><Swatches label="Legend colour" value={look.legendColor} onChange={(v, t) => a.setLook({ legendColor: v }, t)} /></Field>
        )}
      </Section>

      <Section title="Lighting" hint="The colour and strength of the LEDs.">
        <span className="param-anchor" data-param="accent" />
        <Field label="LED accent"><Swatches label="LED accent colour" value={look.accent} onChange={(v, t) => a.setLook({ accent: v }, t)} /></Field>
        <span className="param-anchor" data-param="glow" />
        <Slider label="LED brightness" value={Math.round(look.glow * 100)} min={0} max={100} step={1} unit="%" onChange={(v, t) => a.setLook({ glow: v / 100 }, t)} />
        {/* round 12 (owner): dark mode is the app's theme only; the unit is drawn the same. The same switch as the sun and moon on the stage */}
        <button type="button" className="dark-switch" role="switch" aria-checked={dark} data-param="dark" onClick={() => useUi.getState().toggleDark()}>
          <span className="dark-switch-icon" aria-hidden="true">{dark ? <IconMoon size={18} /> : <IconSun size={18} />}</span>
          <span className="dark-switch-text">
            <span className="dark-switch-title">Dark mode</span>
            <span className="dark-switch-sub">{dark ? 'The app is in dark colours. Tap to go back to light.' : 'Shows the app in dark colours. The unit looks the same.'}</span>
          </span>
          <span className="dark-switch-knob" aria-hidden="true" />
        </button>
      </Section>

    </div>
  );
}
