# Color Palette

This page demonstrates the Depictio brand colors and how to use them in your applications.

## Brand Colors

The Depictio brand uses a consistent color palette to maintain visual identity across all platforms and applications.

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:14px;margin:1.4rem 0;">
  <div style="border-radius:10px;overflow:hidden;border:1px solid var(--md-default-fg-color--lightest);">
    <div style="background:#9966CC;height:80px;"></div>
    <div style="padding:8px 10px;line-height:1.4;"><strong>Purple</strong><br><code>#9966CC</code></div>
  </div>
  <div style="border-radius:10px;overflow:hidden;border:1px solid var(--md-default-fg-color--lightest);">
    <div style="background:#7A5DC7;height:80px;"></div>
    <div style="padding:8px 10px;line-height:1.4;"><strong>Violet</strong><br><code>#7A5DC7</code></div>
  </div>
  <div style="border-radius:10px;overflow:hidden;border:1px solid var(--md-default-fg-color--lightest);">
    <div style="background:#6495ED;height:80px;"></div>
    <div style="padding:8px 10px;line-height:1.4;"><strong>Blue</strong><br><code>#6495ED</code></div>
  </div>
  <div style="border-radius:10px;overflow:hidden;border:1px solid var(--md-default-fg-color--lightest);">
    <div style="background:#45B8AC;height:80px;"></div>
    <div style="padding:8px 10px;line-height:1.4;"><strong>Teal</strong><br><code>#45B8AC</code></div>
  </div>
  <div style="border-radius:10px;overflow:hidden;border:1px solid var(--md-default-fg-color--lightest);">
    <div style="background:#8BC34A;height:80px;"></div>
    <div style="padding:8px 10px;line-height:1.4;"><strong>Green</strong><br><code>#8BC34A</code></div>
  </div>
  <div style="border-radius:10px;overflow:hidden;border:1px solid var(--md-default-fg-color--lightest);">
    <div style="background:#F9CB40;height:80px;"></div>
    <div style="padding:8px 10px;line-height:1.4;"><strong>Yellow</strong><br><code>#F9CB40</code></div>
  </div>
  <div style="border-radius:10px;overflow:hidden;border:1px solid var(--md-default-fg-color--lightest);">
    <div style="background:#F68B33;height:80px;"></div>
    <div style="padding:8px 10px;line-height:1.4;"><strong>Orange</strong><br><code>#F68B33</code></div>
  </div>
  <div style="border-radius:10px;overflow:hidden;border:1px solid var(--md-default-fg-color--lightest);">
    <div style="background:#E6779F;height:80px;"></div>
    <div style="padding:8px 10px;line-height:1.4;"><strong>Pink</strong><br><code>#E6779F</code></div>
  </div>
  <div style="border-radius:10px;overflow:hidden;border:1px solid var(--md-default-fg-color--lightest);">
    <div style="background:#E53935;height:80px;"></div>
    <div style="padding:8px 10px;line-height:1.4;"><strong>Red</strong><br><code>#E53935</code></div>
  </div>
  <div style="border-radius:10px;overflow:hidden;border:1px solid var(--md-default-fg-color--lightest);">
    <div style="background:#000000;height:80px;"></div>
    <div style="padding:8px 10px;line-height:1.4;"><strong>Black</strong><br><code>#000000</code></div>
  </div>
</div>

## Plot palettes <span class="ver-badge">v1.24.0+</span> { #plot-palettes }

Figures, cards and advanced visualizations draw from one of six plot palettes, each with
8 categorical slots, a sequential and a diverging ramp, in a light and a dark variant that
keep the same hue per slot. Every pair of slots stays distinct under deuteranopia,
protanopia and tritanopia. Pick one with `plots.palette` in
[Branding](../usage/administration/branding.md#plot-palettes). Colours below are read
from the palette source at v1.24.0; each card shows the 8 slots, then the sequential and
the diverging ramp.

### Marque (default) { #palette-marque }

`marque`: The depictio brand colours, nudged only as far as needed to stay distinct under every colour-vision deficiency.

<div class="plot-palette">
  <div class="plot-palette-mode" style="background:#FFFFFF;color:#343A40;"><small>Light</small><div class="plot-palette-chips"><span title="#925FC4" style="background:#925FC4;"></span><span title="#F68B33" style="background:#F68B33;"></span><span title="#37ADA1" style="background:#37ADA1;"></span><span title="#F288C0" style="background:#F288C0;"></span><span title="#6495ED" style="background:#6495ED;"></span><span title="#EBD244" style="background:#EBD244;"></span><span title="#6EC863" style="background:#6EC863;"></span><span title="#E53935" style="background:#E53935;"></span></div><div class="plot-palette-ramp" title="sequential" style="background:linear-gradient(90deg,#F9F2FE,#E1CDF4,#C9A8E7,#AF84D6,#9262BC,#7640A1,#5E2D86,#47226B,#331851);"></div><div class="plot-palette-ramp" title="diverging" style="background:linear-gradient(90deg,#0A6455,#178673,#53A593,#87C1B3,#BDDAD2,#F2F2F2,#F0D4C2,#ECB592,#DF9564,#C97436,#AC5708);"></div></div>
  <div class="plot-palette-mode" style="background:#1A1B1E;color:#C1C2C5;"><small>Dark</small><div class="plot-palette-chips"><span title="#A262C4" style="background:#A262C4;"></span><span title="#F68B33" style="background:#F68B33;"></span><span title="#45B8AC" style="background:#45B8AC;"></span><span title="#D76A92" style="background:#D76A92;"></span><span title="#73A5FF" style="background:#73A5FF;"></span><span title="#F9CB40" style="background:#F9CB40;"></span><span title="#82C466" style="background:#82C466;"></span><span title="#E63A36" style="background:#E63A36;"></span></div><div class="plot-palette-ramp" title="sequential" style="background:linear-gradient(90deg,#221C2B,#3B2850,#563476,#73449A,#8E61B6,#AA7ED3,#C39EE5,#DABFF1,#F0E1FC);"></div><div class="plot-palette-ramp" title="diverging" style="background:linear-gradient(90deg,#69CDB7,#4EAE9A,#33917E,#2D7163,#324E47,#2E2E2E,#624634,#995E35,#C57740,#E3935C,#FBB180);"></div></div>
</div>

??? note "Marque hex codes"

    | Slot | Light | Dark |
    | ---: | --- | --- |
    | 1 | `#925FC4` | `#A262C4` |
    | 2 | `#F68B33` | `#F68B33` |
    | 3 | `#37ADA1` | `#45B8AC` |
    | 4 | `#F288C0` | `#D76A92` |
    | 5 | `#6495ED` | `#73A5FF` |
    | 6 | `#EBD244` | `#F9CB40` |
    | 7 | `#6EC863` | `#82C466` |
    | 8 | `#E53935` | `#E63A36` |

### Signature { #palette-signature }

`signature`: Violet, orange, deep teal, pink, blue, gold, sage, brick: a denser, drawn identity.

<div class="plot-palette">
  <div class="plot-palette-mode" style="background:#FFFFFF;color:#343A40;"><small>Light</small><div class="plot-palette-chips"><span title="#604EA1" style="background:#604EA1;"></span><span title="#D77118" style="background:#D77118;"></span><span title="#1D6D71" style="background:#1D6D71;"></span><span title="#E085B1" style="background:#E085B1;"></span><span title="#2D7EBB" style="background:#2D7EBB;"></span><span title="#CCA956" style="background:#CCA956;"></span><span title="#698E5D" style="background:#698E5D;"></span><span title="#AA4538" style="background:#AA4538;"></span></div><div class="plot-palette-ramp" title="sequential" style="background:linear-gradient(90deg,#F5F3FE,#D7D0FA,#B8AEF1,#998CE2,#7C6AC8,#6049AE,#4A3591,#372974,#261D57);"></div><div class="plot-palette-ramp" title="diverging" style="background:linear-gradient(90deg,#12625E,#1F847F,#4BA5A0,#83C1BD,#BBD9D7,#F2F2F2,#EFD4C1,#EBB790,#DD9760,#C67630,#A55D18);"></div></div>
  <div class="plot-palette-mode" style="background:#1A1B1E;color:#C1C2C5;"><small>Dark</small><div class="plot-palette-chips"><span title="#997AE6" style="background:#997AE6;"></span><span title="#EEA250" style="background:#EEA250;"></span><span title="#27C2AD" style="background:#27C2AD;"></span><span title="#F1AFCC" style="background:#F1AFCC;"></span><span title="#7EABE5" style="background:#7EABE5;"></span><span title="#D8CC8C" style="background:#D8CC8C;"></span><span title="#62A269" style="background:#62A269;"></span><span title="#FD7B7D" style="background:#FD7B7D;"></span></div><div class="plot-palette-ramp" title="sequential" style="background:linear-gradient(90deg,#1E1D2D,#302C55,#463A7F,#5F4CA5,#7968C2,#9485DF,#B1A4EF,#CDC3F8,#E9E4FE);"></div><div class="plot-palette-ramp" title="diverging" style="background:linear-gradient(90deg,#60CCC5,#45AEA8,#28908B,#26706C,#304E4C,#2E2E2E,#614733,#985F31,#C3793B,#E09457,#FEB073);"></div></div>
</div>

??? note "Signature hex codes"

    | Slot | Light | Dark |
    | ---: | --- | --- |
    | 1 | `#604EA1` | `#997AE6` |
    | 2 | `#D77118` | `#EEA250` |
    | 3 | `#1D6D71` | `#27C2AD` |
    | 4 | `#E085B1` | `#F1AFCC` |
    | 5 | `#2D7EBB` | `#7EABE5` |
    | 6 | `#CCA956` | `#D8CC8C` |
    | 7 | `#698E5D` | `#62A269` |
    | 8 | `#AA4538` | `#FD7B7D` |

### Douce { #palette-douce }

`douce`: Lighter, calmer editorial tones.

<div class="plot-palette">
  <div class="plot-palette-mode" style="background:#FFFFFF;color:#343A40;"><small>Light</small><div class="plot-palette-chips"><span title="#7F71C9" style="background:#7F71C9;"></span><span title="#E1A987" style="background:#E1A987;"></span><span title="#029284" style="background:#029284;"></span><span title="#E97FA0" style="background:#E97FA0;"></span><span title="#23719C" style="background:#23719C;"></span><span title="#C8B751" style="background:#C8B751;"></span><span title="#5C8C5B" style="background:#5C8C5B;"></span><span title="#A74B3E" style="background:#A74B3E;"></span></div><div class="plot-palette-ramp" title="sequential" style="background:linear-gradient(90deg,#F5F4FE,#D6D0FA,#B7AEF1,#988CE2,#7B6BC9,#5F49AF,#493692,#362974,#251D57);"></div><div class="plot-palette-ramp" title="diverging" style="background:linear-gradient(90deg,#006359,#078679,#4FA599,#85C1B7,#BCDAD4,#F2F2F2,#F1D3C2,#EDB593,#E09566,#C97439,#AD560F);"></div></div>
  <div class="plot-palette-mode" style="background:#1A1B1E;color:#C1C2C5;"><small>Dark</small><div class="plot-palette-chips"><span title="#8F85DB" style="background:#8F85DB;"></span><span title="#F4C9AD" style="background:#F4C9AD;"></span><span title="#3AA7A3" style="background:#3AA7A3;"></span><span title="#F8A3C5" style="background:#F8A3C5;"></span><span title="#81ADDD" style="background:#81ADDD;"></span><span title="#CFC16A" style="background:#CFC16A;"></span><span title="#79A480" style="background:#79A480;"></span><span title="#D27564" style="background:#D27564;"></span></div><div class="plot-palette-ramp" title="sequential" style="background:linear-gradient(90deg,#1D1D2D,#302C55,#463A7F,#5E4CA6,#7869C3,#9386E0,#AFA5F0,#CBC4F9,#E8E4FF);"></div><div class="plot-palette-ramp" title="diverging" style="background:linear-gradient(90deg,#64CCBD,#49AEA0,#2D9184,#2A7167,#314E49,#2E2E2E,#624634,#9A5E36,#C67742,#E3925E,#FCB082);"></div></div>
</div>

??? note "Douce hex codes"

    | Slot | Light | Dark |
    | ---: | --- | --- |
    | 1 | `#7F71C9` | `#8F85DB` |
    | 2 | `#E1A987` | `#F4C9AD` |
    | 3 | `#029284` | `#3AA7A3` |
    | 4 | `#E97FA0` | `#F8A3C5` |
    | 5 | `#23719C` | `#81ADDD` |
    | 6 | `#C8B751` | `#CFC16A` |
    | 7 | `#5C8C5B` | `#79A480` |
    | 8 | `#A74B3E` | `#D27564` |

### Joaillerie { #palette-joaillerie }

`joaillerie`: Deep, saturated jewel tones.

<div class="plot-palette">
  <div class="plot-palette-mode" style="background:#FFFFFF;color:#343A40;"><small>Light</small><div class="plot-palette-chips"><span title="#473EAB" style="background:#473EAB;"></span><span title="#C37725" style="background:#C37725;"></span><span title="#018D55" style="background:#018D55;"></span><span title="#8B1B30" style="background:#8B1B30;"></span><span title="#3B6BAB" style="background:#3B6BAB;"></span><span title="#C9A41F" style="background:#C9A41F;"></span><span title="#367006" style="background:#367006;"></span><span title="#D16CC9" style="background:#D16CC9;"></span></div><div class="plot-palette-ramp" title="sequential" style="background:linear-gradient(90deg,#F3F4FF,#D0D2FC,#ADB1F4,#8C90E6,#6E6FCC,#524EB3,#3D3A95,#2D2D76,#1D2059);"></div><div class="plot-palette-ramp" title="diverging" style="background:linear-gradient(90deg,#0A6541,#37855F,#63A481,#91C1A5,#C1D9CB,#F2F2F2,#EFD4C1,#EAB78F,#DC975F,#C6772E,#A45D16);"></div></div>
  <div class="plot-palette-mode" style="background:#1A1B1E;color:#C1C2C5;"><small>Dark</small><div class="plot-palette-chips"><span title="#797BFD" style="background:#797BFD;"></span><span title="#F3AC69" style="background:#F3AC69;"></span><span title="#1CBE9D" style="background:#1CBE9D;"></span><span title="#E86882" style="background:#E86882;"></span><span title="#67A4F4" style="background:#67A4F4;"></span><span title="#EDCF2B" style="background:#EDCF2B;"></span><span title="#65A436" style="background:#65A436;"></span><span title="#F4B1EF" style="background:#F4B1EF;"></span></div><div class="plot-palette-ramp" title="sequential" style="background:linear-gradient(90deg,#1B1E2E,#2A2E56,#3C3D82,#5250A9,#6C6DC6,#878AE3,#A5A8F3,#C4C6FB,#E4E6FE);"></div><div class="plot-palette-ramp" title="diverging" style="background:linear-gradient(90deg,#7CCBA1,#62AD86,#49906B,#3C7055,#374E41,#2E2E2E,#614732,#976030,#C27A3A,#E09556,#FEB172);"></div></div>
</div>

??? note "Joaillerie hex codes"

    | Slot | Light | Dark |
    | ---: | --- | --- |
    | 1 | `#473EAB` | `#797BFD` |
    | 2 | `#C37725` | `#F3AC69` |
    | 3 | `#018D55` | `#1CBE9D` |
    | 4 | `#8B1B30` | `#E86882` |
    | 5 | `#3B6BAB` | `#67A4F4` |
    | 6 | `#C9A41F` | `#EDCF2B` |
    | 7 | `#367006` | `#65A436` |
    | 8 | `#D16CC9` | `#F4B1EF` |

### Terre { #palette-terre }

`terre`: Warm natural tones with the brand violet and teal as accents.

<div class="plot-palette">
  <div class="plot-palette-mode" style="background:#FFFFFF;color:#343A40;"><small>Light</small><div class="plot-palette-chips"><span title="#605583" style="background:#605583;"></span><span title="#D17A0B" style="background:#D17A0B;"></span><span title="#266F6C" style="background:#266F6C;"></span><span title="#A35A4E" style="background:#A35A4E;"></span><span title="#227AB7" style="background:#227AB7;"></span><span title="#C4A65F" style="background:#C4A65F;"></span><span title="#506D05" style="background:#506D05;"></span><span title="#CD83A7" style="background:#CD83A7;"></span></div><div class="plot-palette-ramp" title="sequential" style="background:linear-gradient(90deg,#F6F3FE,#D9CFF9,#BCACEF,#9F8ADF,#8268C5,#6647AC,#50338F,#3C2772,#2A1C56);"></div><div class="plot-palette-ramp" title="diverging" style="background:linear-gradient(90deg,#11625F,#1E8480,#4BA5A1,#83C1BD,#BBD9D7,#F2F2F2,#EED5C0,#E9B88D,#DA995D,#C47929,#A35F0E);"></div></div>
  <div class="plot-palette-mode" style="background:#1A1B1E;color:#C1C2C5;"><small>Dark</small><div class="plot-palette-chips"><span title="#B499EB" style="background:#B499EB;"></span><span title="#FED2AC" style="background:#FED2AC;"></span><span title="#35A7A0" style="background:#35A7A0;"></span><span title="#C28C84" style="background:#C28C84;"></span><span title="#648DB4" style="background:#648DB4;"></span><span title="#E9AA3A" style="background:#E9AA3A;"></span><span title="#7BA155" style="background:#7BA155;"></span><span title="#EDA4D4" style="background:#EDA4D4;"></span></div><div class="plot-palette-ramp" title="sequential" style="background:linear-gradient(90deg,#1F1D2D,#332B54,#4B387D,#644AA3,#7F66C0,#9A83DD,#B5A2ED,#D0C2F7,#EAE3FE);"></div><div class="plot-palette-ramp" title="diverging" style="background:linear-gradient(90deg,#5FCCC7,#44AEA9,#27908C,#26706D,#304E4C,#2E2E2E,#604731,#96612D,#C07B36,#DE9653,#FCB26F);"></div></div>
</div>

??? note "Terre hex codes"

    | Slot | Light | Dark |
    | ---: | --- | --- |
    | 1 | `#605583` | `#B499EB` |
    | 2 | `#D17A0B` | `#FED2AC` |
    | 3 | `#266F6C` | `#35A7A0` |
    | 4 | `#A35A4E` | `#C28C84` |
    | 5 | `#227AB7` | `#648DB4` |
    | 6 | `#C4A65F` | `#E9AA3A` |
    | 7 | `#506D05` | `#7BA155` |
    | 8 | `#CD83A7` | `#EDA4D4` |

### Froide { #palette-froide }

`froide`: Blues, teals and violets first; warm hues as late accents.

<div class="plot-palette">
  <div class="plot-palette-mode" style="background:#FFFFFF;color:#343A40;"><small>Light</small><div class="plot-palette-chips"><span title="#176FC4" style="background:#176FC4;"></span><span title="#42A59A" style="background:#42A59A;"></span><span title="#624A8A" style="background:#624A8A;"></span><span title="#1E7B5A" style="background:#1E7B5A;"></span><span title="#2BBCE4" style="background:#2BBCE4;"></span><span title="#D58B4B" style="background:#D58B4B;"></span><span title="#955077" style="background:#955077;"></span><span title="#A04034" style="background:#A04034;"></span></div><div class="plot-palette-ramp" title="sequential" style="background:linear-gradient(90deg,#EFF6FE,#BDD9FC,#8DBCF4,#5E9EE5,#357ECC,#105FAA,#044B86,#083B65,#022B4B);"></div><div class="plot-palette-ramp" title="diverging" style="background:linear-gradient(90deg,#5F4589,#7D66A5,#9C88C2,#B9ABD7,#D5CEE5,#F2F2F2,#BEE3DD,#85D4CA,#43BFB2,#23A195,#1F8278);"></div></div>
  <div class="plot-palette-mode" style="background:#1A1B1E;color:#C1C2C5;"><small>Dark</small><div class="plot-palette-chips"><span title="#5AA6FD" style="background:#5AA6FD;"></span><span title="#5FF8C9" style="background:#5FF8C9;"></span><span title="#947EC2" style="background:#947EC2;"></span><span title="#3EAF86" style="background:#3EAF86;"></span><span title="#8ECCE8" style="background:#8ECCE8;"></span><span title="#F4B581" style="background:#F4B581;"></span><span title="#C98CB8" style="background:#C98CB8;"></span><span title="#D87A6B" style="background:#D87A6B;"></span></div><div class="plot-palette-ramp" title="sequential" style="background:linear-gradient(90deg,#13212D,#113455,#074881,#105EA9,#367BC6,#5598E3,#7FB4F3,#ABCFFC,#DAE9FE);"></div><div class="plot-palette-ramp" title="diverging" style="background:linear-gradient(90deg,#C1A9EE,#A38DCE,#8772AE,#695A87,#4A4359,#2E2E2E,#2C5650,#1F7F75,#1DA296,#2CC0B2,#54DDCE);"></div></div>
</div>

??? note "Froide hex codes"

    | Slot | Light | Dark |
    | ---: | --- | --- |
    | 1 | `#176FC4` | `#5AA6FD` |
    | 2 | `#42A59A` | `#5FF8C9` |
    | 3 | `#624A8A` | `#947EC2` |
    | 4 | `#1E7B5A` | `#3EAF86` |
    | 5 | `#2BBCE4` | `#8ECCE8` |
    | 6 | `#D58B4B` | `#F4B581` |
    | 7 | `#955077` | `#C98CB8` |
    | 8 | `#A04034` | `#D87A6B` |


## Using the Colors in Your Code

### Python

```python
# Colors definition for Python applications
colors = {
    "purple": "#9966CC",
    "violet": "#7A5DC7",
    "blue": "#6495ED",
    "teal": "#45B8AC",
    "green": "#8BC34A",
    "yellow": "#F9CB40",
    "orange": "#F68B33",
    "pink": "#E6779F",
    "red": "#E53935",
    "black": "#000000",
}

# Color combinations
color_sequences = {
    "main": [colors["purple"], colors["blue"], colors["teal"], colors["green"],
            colors["yellow"], colors["orange"], colors["pink"]],
    "cool": [colors["purple"], colors["violet"], colors["blue"], colors["teal"]],
    "warm": [colors["yellow"], colors["orange"], colors["red"], colors["pink"]],
    "alert": [colors["green"], colors["yellow"], colors["orange"], colors["red"]],
}

# Example usage with Plotly
import plotly.express as px

fig = px.scatter(df, x="x", y="y", color="group",
                 color_discrete_sequence=color_sequences["main"])
```

### React (Mantine)

```tsx
// Register the palette as a Mantine colour, then use it by name.
import { Button, MantineProvider, createTheme } from "@mantine/core";

const theme = createTheme({
  colors: {
    depictio: [
      "#f2f6fd", "#e0e9fa", "#bed2f5", "#99b9f0", "#7aa4ec",
      "#6495ed", "#5a8ad4", "#4a73b0", "#3b5c8d", "#2b456a",
    ],
  },
  primaryColor: "depictio",
});

<MantineProvider theme={theme}>
  <Button>Primary Action</Button>
</MantineProvider>;
```

### CSS

```css
:root {
  --depictio-purple: #9966cc;
  --depictio-violet: #7a5dc7;
  --depictio-blue: #6495ed;
  --depictio-teal: #45b8ac;
  --depictio-green: #8bc34a;
  --depictio-yellow: #f9cb40;
  --depictio-orange: #f68b33;
  --depictio-pink: #e6779f;
  --depictio-red: #e53935;
  --depictio-black: #000000;
}

.btn-primary {
  background-color: var(--depictio-blue);
  color: white;
}

.btn-danger {
  background-color: var(--depictio-red);
  color: white;
}

.btn-success {
  background-color: var(--depictio-green);
  color: white;
}
```
