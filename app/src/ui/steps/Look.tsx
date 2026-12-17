import type { CSSProperties } from 'react';
import { useBuilder } from '../../core/store';
import type { Chassis, ChassisFinish, ChassisMaterial, SkinPattern } from '../../core/types';
import { Swatches, Switch } from '../controls/Inputs';
import { Field, Section } from '../controls/Section';
import { Slider } from '../controls/Slider';
import { Tiles } from '../controls/Tiles';
import type { TileOption } from '../controls/Tiles';

const MATERIALS: TileOption<ChassisMaterial>[] = [
  { value: 'abs', label: 'ABS', hint: 'Light, tough moulded plastic' },
  { value: 'polycarbonate', label: 'Polycarbonate', hint: 'Stronger plastic, takes gloss well' },
  { value: 'aluminum', label: 'Aluminum', hint: 'Cool, rigid, club-grade feel' },
  { value: 'steel', label: 'Steel', hint: 'Heavy and road-proof' },
];

const FINISHES: TileOption<ChassisFinish>[] = [
  { value: 'matte', label: 'Matte' },
  { value: 'satin', label: 'Satin' },
  { value: 'gloss', label: 'Gloss' },
  { value: 'brushed', label: 'Brushed' },
  { value: 'anodized', label: 'Anodized' },
];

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
  const skinVars = { '--a': skin.colorA, '--b': skin.colorB } as CSSProperties;
  const patternTiles: TileOption<SkinPattern>[] = PATTERNS.map((p) => ({
    ...p, preview: <span className="skin-preview" data-pattern={p.value} style={skinVars} />,
  }));

  return (
    <>
      <div className="step-intro">
        <h2 className="step-title">Make it yours</h2>
        <p className="step-sub">Materials, colours and finishes update on the model as you choose.</p>
      </div>

      <Section title="Body">
        <Field label="Material"><Tiles label="Body material" options={MATERIALS} value={chassis.material} onChange={(v) => a.setChassis({ material: v })} /></Field>
        <Field label="Finish"><Tiles label="Body finish" options={FINISHES} value={chassis.finish} onChange={(v) => a.setChassis({ finish: v })} columns={5} /></Field>
        <Field label="Colour"><Swatches label="Body colour" value={chassis.color} onChange={(v, t) => a.setChassis({ color: v }, t)} /></Field>
      </Section>

      <Section title="Faceplate" hint="The top panel your controls sit in.">
        <Field label="Material"><Tiles label="Faceplate material" options={MATERIALS} value={chassis.faceMaterial} onChange={(v) => a.setChassis({ faceMaterial: v })} /></Field>
        <Field label="Finish"><Tiles label="Faceplate finish" options={FINISHES} value={chassis.faceFinish} onChange={(v) => a.setChassis({ faceFinish: v })} columns={5} /></Field>
        <Field label="Colour"><Swatches label="Faceplate colour" value={chassis.faceColor} onChange={(v, t) => a.setChassis({ faceColor: v }, t)} /></Field>
      </Section>

      <Section title="Skin" hint="A printed pattern over the faceplate.">
        <Tiles label="Skin pattern" options={patternTiles} value={skin.pattern} onChange={(v) => a.setSkin({ pattern: v })} columns={3} />
        {skin.pattern !== 'none' && (
          <>
            <Field label="Colour A"><Swatches label="Skin colour A" value={skin.colorA} onChange={(v, t) => a.setSkin({ colorA: v }, t)} /></Field>
            <Field label="Colour B"><Swatches label="Skin colour B" value={skin.colorB} onChange={(v, t) => a.setSkin({ colorB: v }, t)} /></Field>
            <Slider label="Pattern scale" value={skin.scale} min={0.25} max={4} step={0.05} unit="×" onChange={(v, t) => a.setSkin({ scale: v }, t)} />
          </>
        )}
      </Section>

      <Section title="Side cheeks">
        <Tiles label="Side cheeks" options={CHEEKS} value={chassis.sideCheeks} onChange={(v) => a.setChassis({ sideCheeks: v })} columns={4} />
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
        <Field label="LED accent"><Swatches label="LED accent colour" value={look.accent} onChange={(v, t) => a.setLook({ accent: v }, t)} /></Field>
        <Slider label="LED glow" value={Math.round(look.glow * 100)} min={0} max={100} step={1} unit="%" onChange={(v, t) => a.setLook({ glow: v / 100 }, t)} />
      </Section>

      <Section title="Size" hint={mode === 'simple' ? 'Switch to Advanced to set exact dimensions.' : undefined}>
        {mode === 'advanced' && (
          <>
            <Slider label="Width" value={Math.round(chassis.width)} min={200} max={1200} step={5} unit="mm" onChange={(v, t) => a.setChassis({ width: v }, t)} />
            <Slider label="Depth" value={Math.round(chassis.depth)} min={150} max={600} step={5} unit="mm" onChange={(v, t) => a.setChassis({ depth: v }, t)} />
            <Slider label="Height" value={Math.round(chassis.height)} min={25} max={140} step={1} unit="mm" onChange={(v, t) => a.setChassis({ height: v }, t)} />
            <Slider label="Corner radius" value={chassis.corner} min={0} max={40} step={1} unit="mm" onChange={(v, t) => a.setChassis({ corner: v }, t)} />
            <Slider label="Tilt" help="Slopes the top up toward the back." value={chassis.tilt} min={0} max={15} step={0.5} unit="°" onChange={(v, t) => a.setChassis({ tilt: v }, t)} />
          </>
        )}
        <div className="button-row">
          <button type="button" className="btn btn-fill" onClick={a.fitChassis}>Fit body to layout</button>
          <button type="button" className="btn btn-fill" onClick={a.autoArrange}>Auto-arrange</button>
        </div>
      </Section>
    </>
  );
}
