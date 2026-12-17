import { useMemo } from 'react';
import type { CSSProperties } from 'react';
import { SIZE_LIMITS } from '../../core/defaults';
import { useBuilder } from '../../core/store';
import type { Chassis, ChassisFinish, ChassisMaterial, SkinPattern } from '../../core/types';
import { Swatches, Switch } from '../controls/Inputs';
import { Field, Section, StepTitle } from '../controls/Section';
import { Slider } from '../controls/Slider';
import { Tiles } from '../controls/Tiles';
import type { TileOption } from '../controls/Tiles';
import { autoArrangeWithToast, deltaText, estimateOf, fitBodyWithToast } from '../Toast';
import { PlayLock } from '../PlayLock';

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

export default function LookStep() {
  const chassis = useBuilder((s) => s.build.chassis);
  const look = useBuilder((s) => s.build.look);
  const mode = useBuilder((s) => s.mode);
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

  return (
    <PlayLock>
      <StepTitle lead="Look." tail="Make it yours." sub="Materials, colours and finishes update on the model as you choose." />

      <Section title="Body">
        <Field label="Material" help={hintOf(chassis.material)}>
          <div className="finish-cards"><Tiles label="Body material" options={bodyMaterials} value={chassis.material} onChange={(v) => a.setChassis({ material: v })} columns={3} /></div>
        </Field>
        <Field label="Finish">
          <div className="finish-cards"><Tiles label="Body finish" options={bodyFinishes} value={chassis.finish} onChange={(v) => a.setChassis({ finish: v })} columns={3} /></div>
        </Field>
        <Field label="Colour"><Swatches label="Body colour" value={chassis.color} onChange={(v, t) => a.setChassis({ color: v }, t)} /></Field>
      </Section>

      <Section title="Faceplate" hint="The top panel your controls sit in.">
        <Field label="Material" help={hintOf(chassis.faceMaterial)}>
          <div className="finish-cards"><Tiles label="Faceplate material" options={faceMaterials} value={chassis.faceMaterial} onChange={(v) => a.setChassis({ faceMaterial: v })} columns={3} /></div>
        </Field>
        <Field label="Finish">
          <div className="finish-cards"><Tiles label="Faceplate finish" options={faceFinishes} value={chassis.faceFinish} onChange={(v) => a.setChassis({ faceFinish: v })} columns={3} /></div>
        </Field>
        <Field label="Colour" help={skin.pattern !== 'none' ? 'Covered by the skin pattern. To see this colour, change Colour A under Skin or set the pattern to None.' : undefined}>
          <div className={skin.pattern !== 'none' ? 'covered-control' : undefined}>
            <Swatches label="Faceplate colour" value={chassis.faceColor} onChange={(v, t) => a.setChassis({ faceColor: v }, t)} />
          </div>
        </Field>
      </Section>

      <Section title="Skin" hint="A printed pattern over the faceplate.">
        <div className="finish-cards skin-cards"><Tiles label="Skin pattern" options={patternTiles} value={skin.pattern} onChange={(v) => a.setSkin({ pattern: v })} columns={3} /></div>
        {skinPrice && <p className="option-price num">Any pattern adds about {skinPrice} to the estimate. “None” adds nothing.</p>}
        {skin.pattern !== 'none' && (
          <>
            <Field label="Colour A"><Swatches label="Skin colour A" value={skin.colorA} onChange={(v, t) => a.setSkin({ colorA: v }, t)} /></Field>
            <Field label="Colour B"><Swatches label="Skin colour B" value={skin.colorB} onChange={(v, t) => a.setSkin({ colorB: v }, t)} /></Field>
            <Slider label="Pattern scale" value={skin.scale} min={0.25} max={4} step={0.05} unit="×" onChange={(v, t) => a.setSkin({ scale: v }, t)} />
          </>
        )}
      </Section>

      <Section title="Side cheeks">
        <div className="finish-cards"><Tiles label="Side cheeks" options={cheekCards} value={chassis.sideCheeks} onChange={(v) => a.setChassis({ sideCheeks: v })} columns={4} /></div>
        {chassis.sideCheeks === 'color' && (
          <Field label="Cheek colour"><Swatches label="Cheek colour" value={chassis.cheekColor} onChange={(v, t) => a.setChassis({ cheekColor: v }, t)} /></Field>
        )}
      </Section>

      <Section title="Controls">
        <Field label="Knob and fader caps"><Swatches label="Cap colour" value={look.capColor} onChange={(v, t) => a.setLook({ capColor: v }, t)} /></Field>
        <Field label="Buttons"><Swatches label="Button colour" value={look.buttonColor} onChange={(v, t) => a.setLook({ buttonColor: v }, t)} /></Field>
        <Field label="Pads"><Swatches label="Pad colour" value={look.padColor} onChange={(v, t) => a.setLook({ padColor: v }, t)} /></Field>
        <Field label="Printed legends" help="Labels such as CUE and SYNC beside each control." inline>
          <Switch label="Printed legends" checked={look.legends} onChange={(v) => a.setLook({ legends: v })} />
        </Field>
        {look.legends && (
          <Field label="Legend colour"><Swatches label="Legend colour" value={look.legendColor} onChange={(v, t) => a.setLook({ legendColor: v }, t)} /></Field>
        )}
      </Section>

      <Section title="Lighting" hint="The colour and strength of the LEDs.">
        <Field label="LED accent"><Swatches label="LED accent colour" value={look.accent} onChange={(v, t) => a.setLook({ accent: v }, t)} /></Field>
        <Slider label="LED glow" value={Math.round(look.glow * 100)} min={0} max={100} step={1} unit="%" onChange={(v, t) => a.setLook({ glow: v / 100 }, t)} />
      </Section>

      <Section title="Size" hint={mode === 'simple' ? 'Switch to Advanced to set exact dimensions.' : undefined}>
        {mode === 'advanced' && (
          <>
            <Slider label="Width" value={Math.round(chassis.width)} min={SIZE_LIMITS.width[0]} max={SIZE_LIMITS.width[1]} step={5} unit="mm" onChange={(v, t) => a.setChassis({ width: v }, t)} />
            <Slider label="Depth" value={Math.round(chassis.depth)} min={SIZE_LIMITS.depth[0]} max={SIZE_LIMITS.depth[1]} step={5} unit="mm" onChange={(v, t) => a.setChassis({ depth: v }, t)} />
            <Slider label="Height" value={Math.round(chassis.height)} min={SIZE_LIMITS.height[0]} max={SIZE_LIMITS.height[1]} step={1} unit="mm" onChange={(v, t) => a.setChassis({ height: v }, t)} />
            <Slider label="Corner radius" value={chassis.corner} min={0} max={40} step={1} unit="mm" onChange={(v, t) => a.setChassis({ corner: v }, t)} />
            <Slider label="Tilt" help="Slopes the top up toward the back." value={chassis.tilt} min={0} max={15} step={0.5} unit="°" onChange={(v, t) => a.setChassis({ tilt: v }, t)} />
          </>
        )}
        <div className="pill-row">
          <button type="button" className="btn btn-small btn-fill" onClick={fitBodyWithToast}>Fit body to layout</button>
          <button type="button" className="btn btn-small btn-fill" onClick={autoArrangeWithToast}>Auto-arrange</button>
        </div>
      </Section>
    </PlayLock>
  );
}
