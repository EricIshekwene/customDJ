/**
 * Build step, Finish chapter: everything that is colour, material and light (what the Look step offered, minus the
 * body shape, which is the Body chapter now). The camera drifts slowly round the thing being styled.
 */
import { useEffect, useMemo } from 'react';
import type { CSSProperties } from 'react';
import { useBuilder } from '../../core/store';
import type { Chassis, ChassisFinish, ChassisMaterial, SkinPattern } from '../../core/types';
import { Swatches, Switch } from '../controls/Inputs';
import { Field, Section } from '../controls/Section';
import { Slider } from '../controls/Slider';
import { IconMoon, IconSun } from '../icons';
import { useUi } from '../uiState';
import { focusStage, viewStage } from './focus';
import { Tiles } from '../controls/Tiles';
import type { TileOption } from '../controls/Tiles';
import { deltaText, estimateOf } from '../Toast';

const MATERIALS: Array<{ value: ChassisMaterial; label: string; hint: string }> = [
  { value: 'abs', label: 'ABS', hint: 'Light, tough moulded plastic' },
  { value: 'polycarbonate', label: 'Polycarbonate', hint: 'Stronger plastic, takes gloss well' },
  { value: 'aluminum', label: 'Aluminum', hint: 'Cool, rigid, club-grade feel' },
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
];

const CHEEKS: TileOption<Chassis['sideCheeks']>[] = [
  { value: 'none', label: 'None' }, { value: 'wood', label: 'Wood' }, { value: 'aluminum', label: 'Aluminum' }, { value: 'color', label: 'Color' },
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
  const patternTiles: TileOption<SkinPattern>[] = PATTERNS.map((p) => ({
    ...p, preview: <span className="skin-preview" data-pattern={p.value} style={skinVars} />,
  }));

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
          <div className="finish-cards"><Tiles label="Body material" options={bodyMaterials} value={chassis.material} onChange={(v) => a.setChassis({ material: v })} columns={3} /></div>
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
          <div className="finish-cards"><Tiles label="Faceplate material" options={faceMaterials} value={chassis.faceMaterial} onChange={(v) => a.setChassis({ faceMaterial: v })} columns={3} /></div>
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

      <Section title="Skin" hint="A printed pattern over the faceplate.">
        <span className="param-anchor" data-param="pattern" />
        <div className="finish-cards skin-cards"><Tiles label="Skin pattern" options={patternTiles} value={skin.pattern} onChange={(v) => a.setSkin({ pattern: v })} columns={3} /></div>
        {skinPrice && <p className="option-price num">Any pattern adds about {skinPrice} to the estimate. “None” adds nothing.</p>}
        {skin.pattern !== 'none' && (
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
        <Slider label="LED glow" value={Math.round(look.glow * 100)} min={0} max={100} step={1} unit="%" onChange={(v, t) => a.setLook({ glow: v / 100 }, t)} />
        {/* the lights only show what they do in the dark: one switch, the same one as the sun and moon on the stage */}
        <button type="button" className="dark-switch" role="switch" aria-checked={dark} data-param="dark" onClick={() => useUi.getState().toggleDark()}>
          <span className="dark-switch-icon" aria-hidden="true">{dark ? <IconMoon size={18} /> : <IconSun size={18} />}</span>
          <span className="dark-switch-text">
            <span className="dark-switch-title">See it in the dark</span>
            <span className="dark-switch-sub">{dark ? 'The room is dark and every light glows. Tap to turn the lights back on.' : 'Turns the room dark so pads, rings and screens glow.'}</span>
          </span>
          <span className="dark-switch-knob" aria-hidden="true" />
        </button>
      </Section>

    </div>
  );
}
