# Annotation Guidelines v1

## Classes
1. crack_structural_damage
2. erosion
3. chipping
4. lightning_visible_damage
5. surface_anomaly

## Label only when
A visible abnormal area on the blade surface or edge is clearly distinguishable from normal texture, lighting, or background.

## Do not label
- shadows
- glare
- reflections
- normal texture
- motion blur artifacts
- unclear tiny spots with no confidence

## Bounding box rule
Draw a reasonably tight box around the visible damage.
Do not include too much background.

## Partially visible damage
Label only if enough is visible to identify it.

## Multiple defects
Use separate boxes if clearly separate.

## Uncertain cases
Do not guess silently.