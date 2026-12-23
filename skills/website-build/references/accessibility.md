# Accessibility: WCAG 2.2 and contrast

Contents: WCAG 2.2 and WCAG 3 (status, new in 2.2) · OKLCH contrast algorithm (WCAG 2 ratio)

## WCAG 2.2 and WCAG 3

Status
- WCAG 2.2 is the standard to meet (AA). It is also ISO/IEC 40500:2025 (October 2025).
- 4.1.1 Parsing was removed in 2.2; don't test for it.
- WCAG 3 is a Working Draft (latest 2026-09-10), expected 2028–2030 at the earliest; it doesn't replace WCAG 2.
- WCAG 3's contrast method is "yet to be determined". APCA was dropped from the draft in July 2023.
- So: WCAG 2 contrast is the pass mark. APCA is a second look for dark UI and thin type; never ship a pair that fails WCAG 2.

New in 2.2, as checks
- A focused control is never fully hidden by the page's own sticky bars, panels, toasts or popovers (2.4.11 AA).
- Better: no part hidden (2.4.12 AAA).
- Focus ring area ≥ a 2 px outline of the control, contrast ≥ 3:1 between focused and unfocused (2.4.13 AAA; aim for it).
- Every drag action has a single-pointer, non-drag way: move, resize, reorder, slider (2.5.7 AA).
- Mark anchor targets that a script made focusable, so they can be styled apart from controls. Use a visually hidden heading only for a section with no title.
- Pointer targets ≥ 24×24 px, or 24 px spacing circles that don't overlap (2.5.8 AA).
- Help (contact link, chat, docs) sits in the same place and order on every page (3.2.6 A).
- Nothing typed once is asked again in the same flow: name, email, address are filled or offered (3.3.7 A).
- Sign-in needs no memory or puzzle test without an alternative; paste and password managers work; no image-puzzle CAPTCHA without another way (3.3.8 AA).

## OKLCH contrast algorithm

Input: two colours as `oklch(L C h)`, L in 0–1, C ≥ 0, h in degrees. Opaque only; for a transparent colour, first blend it over its background in normal (gamma-encoded) sRGB, as browsers do, then convert.

1. OKLCH → OKLab
   - a = C·cos(h·π/180)
   - b = C·sin(h·π/180)
2. OKLab → LMS (cube-root space)
   - l′ = L + 0.3963377774·a + 0.2158037573·b
   - m′ = L − 0.1055613458·a − 0.0638541728·b
   - s′ = L − 0.0894841775·a − 1.2914855480·b
   - l = l′³, m = m′³, s = s′³
3. LMS → linear sRGB
   - R = +4.0767416621·l − 3.3077115913·m + 0.2309699292·s
   - G = −1.2684380046·l + 2.6097574011·m − 0.3413193965·s
   - B = −0.0041960863·l − 0.7034186147·m + 1.7076147010·s
4. Gamut: if any of R, G, B is outside 0–1, the colour is outside sRGB. Clamp each to 0–1 for the check (what most browsers show on sRGB screens), and flag the token: it should be brought into gamut.
5. WCAG 2 relative luminance (inputs are already linear, so no transfer curve):
   - Y = 0.2126·R + 0.7152·G + 0.0722·B
6. WCAG 2 ratio: with Y1 the lighter, Y2 the darker,
   - ratio = (Y1 + 0.05) / (Y2 + 0.05), range 1–21
   - Pass: ≥ 4.5 normal text; ≥ 3 large text (≥ 24 px, or ≥ 18.67 px bold), icons, field edges, focus rings.
   - Text under 24 px (18.67 px bold) needs 4.5.

Placeholder text and coloured status text need 4.5:1 like any other text.

A second look for dark interfaces and thin type: APCA, a newer method that is not a W3C standard. Its formula has its own licence, so use its author's tool, https://apcacontrast.com, and never let it overrule a WCAG 2 fail.

Check values: white on black gives 21.0; oklch(0.9 0 0) on oklch(0.2 0 0) gives 13.4.
